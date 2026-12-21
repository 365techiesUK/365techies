<?php
/**
 * 365 Techies - post-visit Google-review email (OUR replacement for SimplyBook's
 * built-in feedback email).
 *
 * WHY: SimplyBook's feedback email can only be edited in their admin UI and links
 * customers to SimplyBook's own review page. This file replaces it end-to-end:
 * pcm-sb-callback.php records every booking into a queue here, and ~1 day after
 * the appointment ends we send OUR email - Google review link only, our wording,
 * editable in git in seconds.
 *
 * SAFE MODE: $RV_LIVE = false suppresses ALL customer sends (the queue still
 * builds; entries stay askable for 14 days after each visit).
 *
 * GO-LIVE CHECKLIST (before flipping $RV_LIVE to true):
 *  1. Switch OFF SimplyBook's own feedback email (Settings -> Email and SMS),
 *     or customers get two review asks.
 *  2. Verify deliverability at an EXTERNAL mailbox (Gmail), not just info@ -
 *     info@ is hosted on the same server, so local delivery can hide SPF/DKIM
 *     failures. Check Authentication-Results: dkim=pass + aligned spf.
 *     (SiteGround SPF/DKIM/DMARC setup is an open owner TODO - do it first.)
 *  3. Booking intake: confirm the SimplyBook form offers a marketing opt-out
 *     line (PECR soft opt-in requires an opt-out chance at collection time).
 *  4. House habit: always CANCEL no-shows / phone-cancellations in SimplyBook -
 *     the webhook then suppresses their email automatically.
 *  5. Opt-out replies ("no thanks" to info@): action them the same day via the
 *     ?optout action below (or just ask Claude to do it).
 *
 * HTTP modes (when this file is the entry script; when included by the callback
 * with RV_LIB defined, only the functions load):
 *   ?run=1                - process the due queue now. Unauthenticated BY DESIGN:
 *                           idempotent (per-entry state machine under an exclusive
 *                           lock, per-run cap, 60s min interval, 9am-8pm window),
 *                           so the worst an abuser achieves is doing the daily
 *                           cron's work early. Anonymous callers get {"ok":true}
 *                           only; add &s=<admin pass> for the detailed stats.
 *   ?test=1|done|confirm|change|cancel|remind
 *                         - send that exact customer email to info@365techies.co.uk.
 *                           Rate-limited 1 per 10 min per kind. An ADMIN-authenticated
 *                           caller may add &to=<address>&s=<admin pass> to send a real
 *                           unforwarded copy to an external mailbox (Gmail) or a checker
 *                           like mail-tester.com - the only way to prove SPF/DKIM/DMARC,
 *                           since a FORWARDED copy authenticates the forwarder, not us.
 *
 *  6. RECOMMENDED: set the SiteGround cron for pcm-bkpoll.php (every 5 min) - it
 *     is the near-real-time engine for job-done emails after a booking is marked
 *     Completed. Without it, sends ride the 2-hourly GitHub cron + booking events.
 *   ?reviewed=<email>&s=<admin pass>        - record that they have already left a
 *   ?reviewed=<email>&undo=1&s=<admin pass>   review, so we stop asking (Google
 *                                             allows only one per customer)
 *   ?optout=<email>&s=<admin pass>          - suppress an address (a "no thanks"
 *   ?optout=<email>&undo=1&s=<admin pass>     reply); undo re-allows it.
 *
 * Server-only data (gitignored + htaccess-denied): api/pcm-reviewq.json
 * Mail transport: api/pcm-smtp.php if configured (same sender as the portal
 * sign-in codes), else PHP mail() with an explicit -f envelope sender.
 */

$RV_LIVE = true;    // LIVE 2026-07-25: SimplyBook's own feedback request was set to Disable
                    // (and its "thank you for reviewing" message unticked), so there is no
                    // double-ask. Reviews now go to Google only.
$DN_LIVE = true;    // LIVE 2026-07-25: SimplyBook has no equivalent email, so nothing to clash.
$RM_LIVE = false;   // <-- day-before reminders. SimplyBook's own reminder MUST stay switched on
                    //     until ours has run clean for 2 weeks - if our cron dies silently and
                    //     theirs is already off, nobody gets reminded and people miss visits.
$RM_SHADOW = true;  // 27 Oct 2026 (owner: "do the lot"): the 2-week trial. While $RM_LIVE is false, each reminder we
                    //     WOULD send is marked 'shadow' and listed in Slack ("Reminder trial - nothing sent"), to
                    //     check against SimplyBook's own reminders. Every upcoming booking is now in the queue
                    //     (pcm-bkpoll.php seeds them), so the list should match SimplyBook's one for one.
$CF_LIVE = true;    // LIVE 2026-09-07: ours run IN PARALLEL with SimplyBook's from today; the customer
                    //     had been getting only SimplyBook's (this flag sat false since July).
                    //     Original rule, still in force: when flipped, ours run IN
                    //     PARALLEL with SimplyBook's for 2-4 weeks of real bookings; only then
                    //     switch SB's client notifications off ONE TYPE AT A TIME, a week apart.
                    //     SB's confirmation must NEVER go off before ours is proven live.
$SR_LIVE = true;    // <-- six-weekly SERVICE REPORT email. Queued the moment PC Service Professional
                    //     uploads a report (pcm.php reportup kind=service); sent by the next cron tick
                    //     inside 09:00-20:00. Shipped OFF 2026-09-09 morning; flipped ON the same day
                    //     at the owner's word after the sample was read ("email checked flip it go").
$SR_LIVE_SINCE = 1788953400;   // 2026-09-09 11:30 UTC - the flip. Reports that arrived while the
                    //     feature was dark are HELD (st=held, why=pre_flip), never sent: a customer
                    //     must not get a surprise email about a visit from before the switch.
$SR_LINK_DAYS = 30; // how long the "View the full report" link in that email keeps working

$RV_Q = __DIR__ . '/pcm-reviewq.json';
$RV_ASK_WINDOW = 1209600;   // visits stay askable for 14 days after they end; older = too late
/* How long after a visit ends before we ask. Was 86400 (next day), briefly 3600.
   Steve's call on 30 Jul 2026: 30 minutes - ask while the machine is visibly
   working and we are still fresh in mind. A day later they have moved on and it
   reads as admin rather than as the people who just fixed it.

   This is a FLOOR, not a promise. The send still waits for the 9am-8pm window
   below, so a job finished at 7.45pm is asked at 9am rather than at night, and it
   still waits for the next cron tick (~5 min). Raise it if asks ever start
   feeling pushy - one number, nothing else to change. */
$RV_ASK_DELAY = 1800;

/* How long before the SAME person may be asked for a review again. Google allows
   one review per customer, EVER - so a customer on 6-weekly service who has already
   reviewed us cannot leave another however often we ask. At the old 14 days they
   were asked after every single visit, roughly nine times a year, for something they
   had already done. Twelve months means at most one ask a year, and the 'reviewed'
   marker below stops it entirely for anyone we know has left one.
   ⚠️ MUST stay smaller than the $q['last'] prune window in rv_record() - if stamps
   are pruned before the cooldown expires, the cooldown silently stops working. */
$RV_ASK_COOLDOWN = 31536000;   // 365 days

/* The review link, in ONE place. This is the documented writereview form built on
   our verified Place ID. If the owner prefers the short link Google generates at
   Read reviews -> Get more reviews -> Copy, paste it here and nothing else changes. */
$RV_REVIEW_URL = 'https://search.google.com/local/writereview?placeid=ChIJlTb8YRuic0gRCRczduB8OFI';

/* ---- BACKFILL (see the header note) --------------------------------------
   Ships OFF. While false, bf_process() still walks the real customer list and
   reports what it WOULD do - a census - but sends nothing. */
$BF_LIVE = true;    // LIVE 2026-08-11 on the owner's word: "5 a day and no back catalogue"
/* Who is eligible. 'plan' = a current paying relationship. 'catalogue' = dormant
   past customers; adding it is the owner's relationship call, not a code change
   we make for them. OWNER DECIDED 2026-08-11: plan only, no back catalogue. Do
   not add 'catalogue' without asking again. */
$BF_SEGMENTS = array('plan');
/* Sends per calendar day across the whole backfill. Judgement, not policy - no
   primary source gives a safe rate. Owner set 5, then 10, on 2026-08-11. */
$BF_DAY_CAP = 10;

/* Plausibility rail on the segmentation guess. bf_seed() decides who is a 'plan'
   customer by reading field names this code has never seen in the real database.
   If that guess is too generous, dormant back-catalogue customers get classified
   as 'plan' and emailed - precisely what the owner excluded. GoCardless carries
   roughly 93 per-PC Direct Debit customers, so a plan segment far above that means
   the guess is wrong. Refuse to send and say so, rather than finding out from a
   customer's inbox. Raise this only after confirming the real figure. */
$BF_PLAN_MAX = 150;
/* Never ask these addresses (family, friends, staff, our own accounts): conflict
   -of-interest reviews are removable by Google. Lower-case, one per line. */
$BF_EXCLUDE = array('info@365techies.co.uk');

/* ---- "WE'RE NOW ON LINKEDIN" one-off email ---------------------------------
   Owner, 25 Oct 2026: "go with the website mailer, but don't post anything out quite
   yet, because we haven't even got any posts on our LinkedIn page". The backfill's
   pattern exactly: plan customers only, a read-only seed, opt-outs honoured, a day cap,
   and a census (no sends) while off. It is MARKETING, not mail about the service they
   pay for, so every copy carries the one-click unsubscribe and overrides the shell's
   legal line. Shipped OFF; switched ON 1 Nov 2026 once the page had posts. It ends
   by itself on $LA_UNTIL, so a customer who joins next spring is never told "we're now
   on LinkedIn". */
$LA_LIVE = true;           // ON (owner, 1 Nov 2026: "switch it on", after the test to info@ looked right)
$LA_DAY_CAP = 10;          // per day, the same pace as the backfill
$LA_UNTIL = 1798675200;    // 31 Dec 2026 00:00 UTC: no seeding or sending after this
$LA_PLAN_MAX = 150;        // the same plausibility rail as $BF_PLAN_MAX
$LA_EXCLUDE = array('info@365techies.co.uk');

/* ---- "WOULD YOU RATE 365 PC MANAGER?" Microsoft Store review ask ------------
   Owner, 1 Nov 2026: "build the review email". Asks EVERY customer whose computer PC
   Manager has seen lately for an honest Microsoft Store rating: never only the happy
   ones, and nothing offered in return (Microsoft Store Policies: no ratings
   manipulation; UK DMCC Act 2024 and the CMA's guidance: no incentivised or cherry-picked
   reviews). The LinkedIn email's pattern: a read-only seed, opt-outs honoured, one email
   per inbox ever, a day cap, and a census (no sends) while off. Two more rails so nobody
   gets two of our marketing emails close together: nothing before $MSR_FROM, and never
   within $MSR_GAP of the LinkedIn email reaching the same inbox. */
$MSR_LIVE = true;          // ON (owner, 1 Nov 2026: "switch it on", after the info@ test); still nothing before $MSR_FROM
$MSR_DAY_CAP = 10;         // per day, the LinkedIn email's pace
$MSR_FROM = 1794355200;    // 11 Nov 2026 00:00 UTC: nothing is sent before this (the LinkedIn email runs until about then)
$MSR_UNTIL = 1801353600;   // 31 Jan 2027 00:00 UTC: no seeding or sending after this
$MSR_GAP = 1209600;        // 14 days: never this soon after the LinkedIn email reached the same inbox
$MSR_SEEN_DAYS = 45;       // "uses PC Manager" = one of their linked computers checked in within this many days
$MSR_MAX = 150;            // the same plausibility rail as $LA_PLAN_MAX
$MSR_EXCLUDE = array('info@365techies.co.uk');
$MSR_STORE_ID = 'XP99J1CFV8W876';   // 365 PC Manager on the Microsoft Store

if (!function_exists('rvq_open')) {

date_default_timezone_set('Europe/London');   // SimplyBook datetimes are company-local

// ---- queue file: same lock + tmp-rename discipline as pcm-data.json ----
function rvq_open() {
    global $RV_Q;
    /* REFUSE to work on an empty path rather than quietly inventing a queue.
       If this file is included from inside a function, $RV_Q is bound to that
       function's locals and this global is unset. fopen(null.'.lock') then opens
       a stray '.lock' in the working directory, file_exists(null) reports false,
       and the caller gets a perfectly usable EMPTY queue that it can add to and
       "save" nowhere. That is how the portal welcome silently did nothing for two
       days while reporting success (see the note at the top of pcm-booking.php).
       Returning the same (null, null) as a lock failure means every caller
       already handles it: wc_record returns false, and false is never recorded
       as done. A wrong answer must be louder than no answer. */
    if (!is_string($RV_Q) || $RV_Q === '') {
        @error_log('365: rvq_open called with no $RV_Q - pcm-review.php was included at function scope');
        return array(null, null);
    }
    $lk = @fopen($RV_Q . '.lock', 'c');
    if (!$lk || !@flock($lk, LOCK_EX)) return array(null, null);
    $q = array();
    if (file_exists($RV_Q)) {
        $raw = (string)@file_get_contents($RV_Q);
        if ($raw !== '') {
            $q = json_decode($raw, true);
            // refuse-to-wipe: a file we can't parse must never be replaced with an
            // empty queue (that would destroy the opt-out list) - bail out instead
            if (!is_array($q)) { @flock($lk, LOCK_UN); @fclose($lk); return array(null, null); }
        }
    }
    if (!isset($q['q']) || !is_array($q['q'])) $q['q'] = array();
    if (!isset($q['last']) || !is_array($q['last'])) $q['last'] = array();
    if (!isset($q['optout']) || !is_array($q['optout'])) $q['optout'] = array();
    /* Customers known to have left a review already. Keyed by sha1(email) like the
       opt-out list. Suppresses REVIEW ASKS ONLY - confirmations, reminders and
       job-done emails are unaffected. Set via ?reviewed=<email> (admin). */
    if (!isset($q['reviewed']) || !is_array($q['reviewed'])) $q['reviewed'] = array();
    if (!isset($q['bf']) || !is_array($q['bf'])) $q['bf'] = array();          // backfill ledger, keyed by customer key
    if (!isset($q['bf_day']) || !is_array($q['bf_day'])) $q['bf_day'] = array();   // date => sends, for the daily cap
    if (!isset($q['sr']) || !is_array($q['sr'])) $q['sr'] = array();            // six-weekly service report emails, keyed kh-machine-ts
    if (!isset($q['la']) || !is_array($q['la'])) $q['la'] = array();            // "we're now on LinkedIn" ledger, keyed by customer key
    if (!isset($q['la_day']) || !is_array($q['la_day'])) $q['la_day'] = array();   // date => sends, for its day cap
    if (!isset($q['msr']) || !is_array($q['msr'])) $q['msr'] = array();          // Store review ask ledger, keyed by customer key
    if (!isset($q['msr_day']) || !is_array($q['msr_day'])) $q['msr_day'] = array();   // date => sends, for its day cap
    /* Per-install salt for unsubscribe tokens, generated once on first use so the
       feature needs no new secret file and no owner step. Kept in the queue, which
       is already gitignored and .htaccess-denied. */
    if (empty($q['salt'])) {
        $q['salt'] = function_exists('random_bytes')
            ? bin2hex(random_bytes(16))
            : sha1(uniqid('rv', true) . microtime(true));
    }
    return array($lk, $q);
}
function rvq_save($q) {
    global $RV_Q;
    // json_encode returns FALSE on invalid UTF-8 - and false would coerce to '' and
    // silently WIPE the queue (including the opt-out list). Substitute bad bytes if
    // the flag exists, and refuse to write at all rather than write an empty file.
    $flags = defined('JSON_INVALID_UTF8_SUBSTITUTE') ? JSON_INVALID_UTF8_SUBSTITUTE : 0;
    $j = json_encode($q, $flags);
    if ($j === false || $j === '') return;
    $tmp = $RV_Q . '.' . getmypid() . '.tmp';
    if (@file_put_contents($tmp, $j, LOCK_EX) !== false) @rename($tmp, $RV_Q);
}
function rvq_close($lk) { if ($lk) { @flock($lk, LOCK_UN); @fclose($lk); } }

// UTF-8-safe 60-char name truncation: a raw byte substr can cut a multibyte
// character in half, and one bad byte would poison json_encode for the whole queue.
function rv_clean_name($name) {
    $nm = trim(preg_replace('/[\x00-\x1F\x7F]+/', ' ', (string)$name));
    if (function_exists('mb_substr')) return mb_substr($nm, 0, 60, 'UTF-8');
    if (strlen($nm) <= 60) return $nm;                // nothing cut - nothing to repair
    $nm = substr($nm, 0, 60);
    $nm = preg_replace('/[\x80-\xBF]+$/', '', $nm);   // dangling continuation bytes
    $nm = preg_replace('/[\xC0-\xFF]$/', '', $nm);    // dangling lead byte
    return $nm;
}

// ---- called by pcm-sb-callback.php on every booking create/change/cancel ----
// $endTs = unix time the appointment ENDS (0 = unknown). Cancel marks the entry so
// a cancelled visit never gets a "how did we do?" email.
function rv_record($bid, $email, $name, $endTs, $type, $startTs = 0, $svc = '') {
    global $RV_ASK_WINDOW;
    $bid = preg_replace('/[^0-9]/', '', (string)$bid);
    $email = strtolower(trim((string)$email));
    if ($bid === '' || $email === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) return;
    list($lk, $q) = rvq_open();
    if (!$lk) return;
    // prune on BOTH stamps (a far-advance booking's created stamp ages long before
    // its visit happens - keying the prune on ts alone would delete it early)
    foreach ($q['q'] as $k => $v) {
        $age = max((isset($v['ts']) ? $v['ts'] : 0), (isset($v['end']) ? $v['end'] : 0));
        if ($age < time() - 7776000) unset($q['q'][$k]);
    }
    /* Keep ask stamps longer than $RV_ASK_COOLDOWN (400 days vs 365): pruning a stamp
       while its cooldown is still running would let the same customer be asked again. */
    foreach ($q['last'] as $k => $v) if ($v < time() - 34560000) unset($q['last'][$k]);
    $cur = isset($q['q'][$bid]) ? $q['q'][$bid] : null;
    if ($type === 'cancel') {
        if ($cur && (!isset($cur['st']) || $cur['st'] !== 'sent')) { $q['q'][$bid]['st'] = 'cancelled'; rvq_save($q); }
    } else {
        // never resurrect an already-handled entry (a late "change"/duplicate webhook
        // after we emailed, cancelled, or superseded it), and never (re)create an entry
        // whose visit already ended outside the ask window (an admin editing an OLD
        // booking months later must not trigger a "thanks for having us" email).
        $lateEnd = ($endTs > 0 && $endTs < time() - $RV_ASK_WINDOW);
        $protected = $cur && in_array((isset($cur['st']) ? $cur['st'] : ''), array('sent', 'sending', 'cancelled', 'skipped'), true);
        // ...but a REINSTATED booking (cancelled, then un-cancelled in SimplyBook for a future
        // date) must come back to life, or the customer hears nothing at all from then on
        if ($protected && (isset($cur['st']) ? $cur['st'] : '') === 'cancelled' && $startTs > time()) $protected = false;
        if (!$lateEnd && (!$cur || !$protected)) {
            $q['q'][$bid] = array(
                'em' => $email,
                'nm' => rv_clean_name($name),
                'end' => (int)$endTs,
                'bs' => (int)$startTs,                       // appointment START (day-before reminder)
                'sv' => rv_clean_name($svc),                 // service name, for the reminder text
                'rm' => ($cur && isset($cur['rm'])) ? $cur['rm'] : 'pending',
                'ts' => ($cur && isset($cur['ts'])) ? $cur['ts'] : time(),   // keep original created stamp
                'st' => 'pending',
                'tries' => ($cur && isset($cur['tries'])) ? $cur['tries'] : 0,
            );
            // carry the job-done email state across the rebuild - without this, any
            // 'change' webhook after the job-done email sent would reset dn to pending
            // and the customer would get a second "All wrapped up" email
            // rm_snd/rm_tries MUST be carried: dropping them makes an in-flight 'sending'
            // look instantly stale, and a concurrent run would send a second reminder
            // 'rec' (28 Oct 2026): when SimplyBook made the booking - the series tag rv_cancel_sweep matches on
            if ($cur) foreach (array('dn', 'dn_snd', 'dn_ts', 'dn_tries', 'cf', 'rm_snd', 'rm_ts', 'rm_tries', 'rec') as $dk)
                if (isset($cur[$dk])) $q['q'][$bid][$dk] = $cur[$dk];
            // a MOVED appointment must be reminded about again - the customer was reminded
            // of a time that no longer exists (fresh try budget with it)
            if ($cur && (int)(isset($cur['bs']) ? $cur['bs'] : 0) !== (int)$startTs) {
                $q['q'][$bid]['rm'] = 'pending';
                $q['q'][$bid]['rm_tries'] = 0;
                unset($q['q'][$bid]['rm_snd']);
            }
            rvq_save($q);
        }
    }
    rvq_close($lk);
}

// Was this booking already queued, and when? Lets the SimplyBook callback tell a
// booking WE just took (already announced in Slack by the book action) apart from one
// entered in SimplyBook by hand, which nothing else would announce.
/* The visit's start time as the queue holds it now, or null when we have never seen this booking. The callback reads
   it BEFORE rv_record overwrites it, so cf_notify can tell a real move from an edit that changed nothing (27 Oct 2026). */
function rv_peek_start($bid) {
    $bid = preg_replace('/[^0-9]/', '', (string)$bid);
    if ($bid === '') return null;
    list($lk, $q) = rvq_open();
    if (!$lk) return null;
    $e = isset($q['q'][$bid]) ? $q['q'][$bid] : null;
    rvq_close($lk);
    return ($e && !empty($e['bs'])) ? (int)$e['bs'] : null;
}
function rv_seen($bid) {
    $bid = preg_replace('/[^0-9]/', '', (string)$bid);
    if ($bid === '') return 0;
    list($lk, $q) = rvq_open();
    if (!$lk) return 0;
    $e = isset($q['q'][$bid]) ? $q['q'][$bid] : null;
    rvq_close($lk);
    return ($e && isset($e['ts'])) ? (int)$e['ts'] : 0;
}

/* Every upcoming SimplyBook booking, into the queue, so OUR day-before reminder covers them all (27 Oct 2026).
   The queue only hears of a booking from the callback (made or changed since it went in) or a Completed status.
   The six-weekly plan visits were booked as recurring series long before either, so our reminder would have
   missed every one of them. pcm-bkpoll.php hands over the rows it already fetched and anything missing is added,
   marked so that nothing but the reminder sees it:
     st 'seeded'   rv_process asks only about 'pending' and dn_process skips 'seeded': no review ask, no job-done
                   email. A webhook or a Completed status re-records it as a normal booking, as before.
     cf cr/h       cf_notify reads these as already confirmed, so an edit that does not move it stays silent
     ts a day ago  not "booked under 4h ago" for the reminder, not "ours" for the callback's Slack check
   A seed whose time has changed in SimplyBook is moved with it (and reminded afresh); anything else already in
   the queue is never touched. Returns how many were added. */
function rv_seed($rows) {
    if (!is_array($rows) || !$rows) return 0;
    list($lk, $q) = rvq_open();
    if (!$lk) return 0;
    list($q, $n, $dirty) = rv_seed_into($q, $rows, time());
    if ($dirty) rvq_save($q);
    rvq_close($lk);
    return $n;
}

/* ---- one-click unsubscribe ------------------------------------------------
   PECR reg 22 wants a simple means of refusing at the time of EVERY send. The
   existing "reply no thanks" line is that, but it needs a human to action it -
   and the one that gets missed is the one that matters. The URL carries only
   sha1(email) (which is already the opt-out key) plus an HMAC over it, so no
   plaintext address ever appears in a link, an access log or a referrer. */
function rv_unsub_token($eh, $salt) { return substr(hash_hmac('sha256', 'unsub|' . $eh, (string)$salt), 0, 24); }
function rv_unsub_url($email, $salt) {
    $eh = sha1(strtolower(trim((string)$email)));
    return 'https://365techies.co.uk/api/pcm-review.php?u=' . $eh . '&t=' . rv_unsub_token($eh, $salt);
}
/* Reads the salt without holding the lock across anything slow. */
function rv_salt() {
    list($lk, $q) = rvq_open();
    if (!$lk) return '';
    $s = isset($q['salt']) ? (string)$q['salt'] : '';
    rvq_save($q);   // persists a salt generated by rvq_open on first ever call
    rvq_close($lk);
    return $s;
}

// ---- the email itself (ONE place to edit wording) ----
function rv_first($name) {
    $t = trim((string)$name);
    $parts = ($t === '') ? array('') : preg_split('/\s+/', $t);
    $t = preg_replace("/[^A-Za-z'\\-]/", '', $parts[0]);
    if ($t === '' || strlen($t) > 20) return 'there';
    return strtoupper($t[0]) . substr($t, 1);
}
function rv_subject() { return 'How did we do? (30 seconds, genuinely)'; }
function rv_body($first, $to = '', $salt = '') {
    global $RV_REVIEW_URL;
    // Wording rules (do not regress): the review ask is UNCONDITIONAL - no "if
    // you're happy" steering (Google policy bans selectively soliciting positive
    // reviews), no incentives (unlawful, UK DMCC Act). Service recovery comes
    // AFTER the ask. Opener says "booking us in", not "having us in" - it must
    // read honestly even for a no-show we didn't hear about.
    return 'Hi ' . $first . ",\r\n\r\n"
    . "Thanks for booking us in recently - we hope everything is running exactly\r\n"
    . "as it should be.\r\n\r\n"
    . "Would you leave us a quick Google review? Honest feedback takes about 30\r\n"
    . "seconds, every single one gets read by us, and it's how other local people\r\n"
    . "find a firm they can trust:\r\n\r\n"
    . $RV_REVIEW_URL . "\r\n\r\n"
    . "And if anything wasn't right, please just reply to this email or call\r\n"
    . "01202 775566 and we'll sort it - we'd always rather hear it from you\r\n"
    . "first.\r\n\r\n"
    . "Thanks again,\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n\r\n"
    . "P.S. We've rebuilt our website, and it's full of free tools you can use\r\n"
    . "any time: test your WiFi room by room, check any website's health, and\r\n"
    . "see your bookings and reports in your own customer portal:\r\n"
    . "https://365techies.co.uk\r\n\r\n"
    . "(Prefer not to get the occasional follow-up like this? Just reply\r\n"
    . "\"no thanks\" and we'll switch them off"
    . (($to !== '' && $salt !== '') ? ", or click here:\r\n" . rv_unsub_url($to, $salt) . "\r\n" : ".\r\n")
    . ")\r\n";
}

/** The review ask in the house style. Same wording rules as rv_body above:
    unconditional, no steering, no incentive, recovery AFTER the ask. */
function rv_body_html($first, $to = '', $salt = '') {
    global $RV_REVIEW_URL;
    $blocks = array(
        rv_h_p('Hi ' . rv_h($first) . ','),
        rv_h_p('Thanks for booking us in recently. We hope everything is running exactly as it should be.'),
        rv_h_p('Would you leave us a quick Google review? Honest feedback takes about 30 seconds, every single one gets read by us, and it is how other local people find a firm they can trust.'),
        rv_h_cta('Leave a Google review', $RV_REVIEW_URL),
        rv_h_note('And if anything was not right, please just reply to this email or call '
            . '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a> '
            . 'and we will sort it. We would always rather hear it from you first.'),
        rv_h_panel('While you are here',
            'We have rebuilt our website, and it is full of free tools you can use any time: test your WiFi room by room, '
          . 'check any website&rsquo;s health, and see your bookings, reports and invoices in '
          . '<a href="https://365techies.co.uk/portal/" style="color:#1266a8;font-weight:600;text-decoration:none;">your own customer portal</a>.'),
    );
    // The referral offer is deliberately ABSENT here: rewarding a recommendation
    // is lawful, rewarding a REVIEW is not (UK DMCC Act), so it must never ride
    // in the same email as the ask. See the note on rv_body.
    $unsub = 'Prefer not to get the occasional follow-up like this? Just reply &ldquo;no thanks&rdquo; and we will switch them off'
           . (($to !== '' && $salt !== '')
              ? ', or <a href="' . rv_h(rv_unsub_url($to, $salt)) . '" style="color:#7c8aa5;text-decoration:underline;">click here</a>.'
              : '.');
    return rv_html_shell(array(
        'title' => 'How did we do?',
        'eyebrow' => 'How did we do?',
        'heading' => 'How did we do?',
        'preview' => 'Thirty seconds, genuinely - and if anything was not right, tell us first.',
        'blocks' => $blocks,
        'footnote' => $unsub,
    ));
}

/* ---- the payment thank-you (owner, 3 Nov 2026: David's "Thank you for your payment" email, "and it asks them for a
   review ... so we can get more reviews from our new customers"). Sent from the staff portal's "Send a thank-you"
   (pcm-invq.php action=receipt), never automatically. It replaces QuickBooks' own payment receipt email, whose wording
   QuickBooks does not let us change; QuickBooks' receipt PDF rides along as an attachment when QuickBooks gives one.
   The thank-you itself always goes. The review part rides along only for someone the review emails may ask: not opted
   out, not marked reviewed, not asked in $RV_ASK_COOLDOWN. It stamps the same $q['last'], so the post-visit ask and
   this one never both reach the same person. Same wording rules as rv_body: unconditional, no incentive, no referral
   offer in the same email, the "tell us if anything was not right" line AFTER the ask. */
$TY_ASK = true;   // false = thank-yous without the review part
function ty_subject($nums) {
    return 'Thank you - payment received' . ($nums ? ' (invoice ' . implode(', ', $nums) . ')' : '');
}
function ty_money($amt) { return "\xC2\xA3" . number_format((float)$amt, 2); }
function ty_facts($amt, $nums, $paidTs) {
    $f = array('Amount received' => ty_money($amt));
    if ($nums) $f[count($nums) > 1 ? 'Invoices' : 'Invoice'] = implode(', ', $nums);
    if ($paidTs > 0) $f['Date'] = date('l j F Y', $paidTs);
    return $f;
}
/* 13 Nov 2026 (owner): every thank-you also says the job has 30 days' aftercare, that we can help with anything else, and
   where we are on LinkedIn. $offer (a NEW customer whose job had no service, see invq_offer_default): their Windows computer's
   check-up with 365 PC Manager, included with the job. An email with that offer never carries the review ask (ty_send drops
   it): no offer of any kind next to a review ask - their review is asked for later, by the usual follow-ups. */
function ty_offer_lines() {
    return array('As you\'re new to 365 Techies, your job also includes a check-up for your Windows computer. Download our 365 PC Manager from the Microsoft Store, then let us know, and we\'ll give the computer a full service: updating out-of-date programs (a common way in for hackers), checking your backups are working, and making sure everything is secure.',
                 msr_web_url());
}
function ty_body($first, $amt, $nums, $paidTs, $ask, $attached, $to = '', $salt = '', $offer = false) {
    global $RV_REVIEW_URL;
    $t = 'Hi ' . $first . ",\r\n\r\n"
       . "Thank you for your payment. This email confirms we have received it:\r\n\r\n";
    foreach (ty_facts($amt, $nums, $paidTs) as $k => $v) $t .= '  ' . $k . ': ' . $v . "\r\n";
    $t .= "\r\n" . ($attached ? "Your receipt is attached.\r\n\r\n" : '')
       . "Thank you for choosing us - we really appreciate it.\r\n\r\n";
    if ($offer && !$ask) { list($ol, $ou) = ty_offer_lines(); $t .= wordwrap($ol, 100, "\r\n") . "\r\n\r\n" . $ou . "\r\n\r\n"; }
    if ($ask) $t .= "One small favour: would you leave us a quick Google review? Honest feedback takes about\r\n"
       . "30 seconds, every single one gets read by us, and it's how other local people find a\r\n"
       . "firm they can trust:\r\n\r\n" . $RV_REVIEW_URL . "\r\n\r\n";
    $t .= "If you have any questions, or anything wasn't right with this job, just reply to this email or call\r\n"
       . "01202 775566 (texts: 07520 615332) in the next 30 days and we'll sort it out - that's included.\r\n"
       . "And if there's anything else we can help with, just let us know.\r\n\r\n"
       . "Thanks again,\r\n"
       . "David & Steve\r\n"
       . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
       . "01202 775566 - info@365techies.co.uk - https://365techies.co.uk\r\n"
       . "What our customers say: https://365techies.co.uk/reviews/\r\n"
       . "Tips and news on LinkedIn: " . rv_linkedin_url() . "\r\n";
    if ($ask) $t .= "\r\n(Prefer not to get the occasional follow-up like this? Just reply \"no thanks\" and we'll switch them off"
       . (($to !== '' && $salt !== '') ? ", or click here:\r\n" . rv_unsub_url($to, $salt) . "\r\n" : ".\r\n") . ")\r\n";
    return $t;
}
function ty_body_html($first, $amt, $nums, $paidTs, $ask, $attached, $to = '', $salt = '', $offer = false) {
    global $RV_REVIEW_URL;
    $tel = '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a>';
    $blocks = array(
        rv_h_p('Hi ' . rv_h($first) . ','),
        rv_h_p('Thank you for your payment. This email confirms we have received it.'),
        rv_h_facts(ty_facts($amt, $nums, $paidTs)),
    );
    if ($attached) $blocks[] = rv_h_p('Your receipt is attached.');
    $blocks[] = rv_h_p('Thank you for choosing us &ndash; we really appreciate it.');
    if ($offer && !$ask) {
        list($ol, $ou) = ty_offer_lines();
        $blocks[] = rv_h_p(rv_h($ol));
        $blocks[] = rv_h_cta('Get 365 PC Manager', $ou);
    }
    if ($ask) {
        $blocks[] = rv_h_p('One small favour: would you leave us a quick Google review? Honest feedback takes about 30 seconds, every single one gets read by us, and it is how other local people find a firm they can trust.');
        $blocks[] = rv_h_cta('Leave a Google review', $RV_REVIEW_URL);
    }
    $blocks[] = rv_h_note('If you have any questions, or anything was not right with this job, just reply to this email or call ' . $tel
        . ' (texts: 07520&nbsp;615332) in the next 30 days and we will sort it out &ndash; that is included. And if there is anything else we can help with, just let us know.');
    $blocks[] = rv_h_p('<a href="https://365techies.co.uk/reviews/" style="color:#1266a8;font-weight:600;text-decoration:none;">See what our customers say</a>'
        . ' &middot; <a href="' . rv_h(rv_linkedin_url()) . '" style="color:#1266a8;font-weight:600;text-decoration:none;">Tips and news on LinkedIn</a>');
    $unsub = '';
    if ($ask) $unsub = 'Prefer not to get the occasional follow-up like this? Just reply &ldquo;no thanks&rdquo; and we will switch them off'
        . (($to !== '' && $salt !== '')
           ? ', or <a href="' . rv_h(rv_unsub_url($to, $salt)) . '" style="color:#7c8aa5;text-decoration:underline;">click here</a>.' : '.');
    return rv_html_shell(array(
        'title' => 'Thank you for your payment',
        'eyebrow' => 'Payment received',
        'heading' => 'Thank you for your payment',
        'preview' => ty_money($amt) . ' received' . ($nums ? ' for invoice ' . implode(', ', $nums) : '') . ' - thank you.',
        'blocks' => $blocks,
        'footnote' => $unsub,
    ));
}
/** Send one thank-you. $pdf = QuickBooks' receipt (raw bytes) or ''. -> array(ok, asked) */
function ty_send($to, $name, $amt, $nums, $paidTs, $pdfName = '', $pdf = '', $offer = false) {
    global $RV_ASK_COOLDOWN, $RV_LIVE, $TY_ASK;
    $to = strtolower(trim((string)$to));
    if (!filter_var($to, FILTER_VALIDATE_EMAIL)) return array(false, false);
    $eh = sha1($to); $ask = false; $prov = 0; $salt = ''; $before = null;
    $offer = (bool)$offer;
    list($lk, $q) = $offer ? array(null, null) : rvq_open();   // the check-up offer: no review ask, so the queue isn't touched (or stamped)
    if ($lk) {   // no lock = no ask: the thank-you still goes, the review part never risks a double
        $salt = isset($q['salt']) ? (string)$q['salt'] : '';
        $ask = $TY_ASK && $RV_LIVE && !isset($q['optout'][$eh]) && !isset($q['reviewed'][$eh])
            && (isset($q['last'][$eh]) ? (int)$q['last'][$eh] : 0) <= time() - $RV_ASK_COOLDOWN;
        if ($ask) { $before = isset($q['last'][$eh]) ? $q['last'][$eh] : null; $prov = time(); $q['last'][$eh] = $prov; }   // provisional, under the lock (as rv_process)
        rvq_save($q);
        rvq_close($lk);
    }
    $att = ($pdf !== '' && $pdfName !== '');
    $f = rv_first($name);
    $ok = rv_send_raw($to, ty_subject($nums), ty_body($f, $amt, $nums, $paidTs, $ask, $att, $to, $salt, $offer), $att ? $pdfName : '', $att ? $pdf : '',
        ty_body_html($f, $amt, $nums, $paidTs, $ask, $att, $to, $salt, $offer), $att ? 'application/pdf' : '');
    if (!$ok && $prov) {   // release our provisional stamp so a later ask is not blocked for a year
        list($lk2, $q2) = rvq_open();
        if ($lk2) {
            if ((isset($q2['last'][$eh]) ? (int)$q2['last'][$eh] : 0) === $prov) {
                if ($before === null) unset($q2['last'][$eh]); else $q2['last'][$eh] = $before;
                rvq_save($q2);
            }
            rvq_close($lk2);
        }
    }
    return array((bool)$ok, $ok && $ask);
}

/* ---- WELCOME email, with the invoice (13 Nov 2026, owner: the check-up offer "is supposed to be added to ... when we send
   the invoice to customers"). QuickBooks' invoice email has ONE wording for every customer, so a NEW customer whose job had
   no service (invq_offer_default) gets this short email from us straight after it: the portal's Approve & send
   (pcm-invq.php action=send), ticked or not by the person sending. The offer is ty_offer_lines(), word for word. No review
   ask, ever (no offer next to one), so the review queue is not touched: the thank-you after they pay asks as usual. */
function iw_subject() { return 'Welcome to 365 Techies - a check-up for your computer'; }
function iw_body($first, $num = '') {
    list($ol, $ou) = ty_offer_lines();
    return 'Hi ' . $first . ",\r\n\r\n"
       . 'Thank you for choosing 365 Techies. Your invoice' . ($num !== '' ? ' ' . $num : '') . " is on its way to you in a separate email.\r\n\r\n"
       . wordwrap($ol, 100, "\r\n") . "\r\n\r\n" . $ou . "\r\n\r\n"
       . "To let us know, just reply to this email or call 01202 775566 (texts: 07520 615332).\r\n\r\n"
       . "Thanks again,\r\n"
       . "David & Steve\r\n"
       . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
       . "01202 775566 - info@365techies.co.uk - https://365techies.co.uk\r\n"
       . "What our customers say: https://365techies.co.uk/reviews/\r\n"
       . "Tips and news on LinkedIn: " . rv_linkedin_url() . "\r\n";
}
function iw_body_html($first, $num = '') {
    list($ol, $ou) = ty_offer_lines();
    $tel = '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a>';
    return rv_html_shell(array(
        'title' => 'Welcome to 365 Techies',
        'eyebrow' => 'Welcome',
        'heading' => 'Welcome to 365 Techies',
        'preview' => 'Your job includes a check-up for your Windows computer.',
        'blocks' => array(
            rv_h_p('Hi ' . rv_h($first) . ','),
            rv_h_p('Thank you for choosing 365 Techies. Your invoice' . ($num !== '' ? ' ' . rv_h($num) : '') . ' is on its way to you in a separate email.'),
            rv_h_p(rv_h($ol)),
            rv_h_cta('Get 365 PC Manager', $ou),
            rv_h_note('To let us know, just reply to this email or call ' . $tel . ' (texts: 07520&nbsp;615332).'),
            rv_h_p('<a href="https://365techies.co.uk/reviews/" style="color:#1266a8;font-weight:600;text-decoration:none;">See what our customers say</a>'
                . ' &middot; <a href="' . rv_h(rv_linkedin_url()) . '" style="color:#1266a8;font-weight:600;text-decoration:none;">Tips and news on LinkedIn</a>'),
        ),
    ));
}
/** Send one welcome email with the invoice. $name = their first name (or their name); $num = the invoice number. -> bool
 *  (iw_ = invoice welcome; wc_ further down is the portal's own welcome email.) */
function iw_send($to, $name, $num = '') {
    // the test suite's stub, so its live-path checks never reach a real mail server
    if (isset($GLOBALS['IW_TEST_SEND']) && is_callable($GLOBALS['IW_TEST_SEND'])) return (bool)call_user_func($GLOBALS['IW_TEST_SEND'], $to, $name, $num);
    $to = strtolower(trim((string)$to));
    if (!filter_var($to, FILTER_VALIDATE_EMAIL)) return false;
    $f = rv_first($name);
    $num = preg_replace('/[^A-Za-z0-9\/-]/', '', (string)$num);
    return (bool)rv_send_raw($to, iw_subject(), iw_body($f, $num), '', '', iw_body_html($f, $num));
}

// ---- "job done" email: sent when the booking is marked Completed (portal staff
// action or SimplyBook admin, mirrored into bkmeta by pcm-bkpoll.php), or 3h after
// the visit ends as a fallback for jobs nobody marks. The customer's one-stop
// record: portal link + make-it-right promise + soft referral seed (NO reward
// mentioned - the formal referral scheme awaits the owner's reward decision).
function dn_subject() { return 'All wrapped up - your visit record from 365 Techies'; }
function dn_body($first, $svc = '', $ts = 0) {
    /* The visit itself, when we know it. This email calls itself a visit record,
       so it had better contain the visit: without these two lines two records for
       two different jobs are word-for-word identical, which is exactly how a
       customer with two bookings reads them as us sending the same thing twice. */
    $facts = '';
    $when = rv_h_when($ts);
    if ($svc !== '')  $facts .= '  What we did: ' . $svc . "\r\n";
    if ($when !== '') $facts .= '  When: ' . $when . "\r\n";
    if ($facts !== '') $facts = "Your visit:\r\n" . $facts . "\r\n";
    return 'Hi ' . $first . ",\r\n\r\n"
    . "Thanks for booking us in - this email keeps everything from your booking\r\n"
    . "in one place.\r\n\r\n"
    . $facts
    . "Your customer portal has it all together - your bookings, any reports\r\n"
    . "we've written for you, and the quickest ways to reach us:\r\n\r\n"
    . "https://365techies.co.uk/portal/\r\n\r\n"
    . "And the bit that matters most: if anything isn't behaving the way it\r\n"
    . "should, just reply to this email or ring 01202 775566 and we'll make it\r\n"
    . "right. That's the point of using a family firm.\r\n\r\n"
    . "Thanks again,\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n\r\n"
    // NOTE: the referral offer lives HERE and must never appear in the review-ask
    // email (rv_body). Rewarding a recommendation is perfectly lawful; rewarding a
    // REVIEW is not (UK DMCC Act), so the two must stay firmly apart.
    . "P.S. If someone you know is battling their computer, we'd love an\r\n"
    . "introduction - and there's something in it for both of you:\r\n\r\n"
    . "  - They get their first Computer Service & Health Check free\r\n"
    . "  - You get a month free on your support plan\r\n\r\n"
    . "Just pass on our number and ask them to mention your name, so we know\r\n"
    . "who to thank. 01202 775566.\r\n";
}

/** The same message, in the house style. Sent alongside the text above. */
function dn_body_html($first, $svc = '', $ts = 0) {
    $facts = array();
    if ($svc !== '') $facts['What we did'] = $svc;
    $when = rv_h_when($ts);
    if ($when !== '') $facts['When'] = $when;
    $blocks = array(
        rv_h_p('Hi ' . rv_h($first) . ','),
        rv_h_p('Thanks for booking us in. This email keeps everything from your visit in one place.'),
        rv_h_facts($facts),
        rv_h_p('Your customer portal has the rest of it together: your bookings, any reports we have written for you, your invoices, and the quickest ways to reach us.'),
        rv_h_cta('Open my 365 portal', 'https://365techies.co.uk/portal/'),
        rv_h_note('And the bit that matters most: if anything is not behaving the way it should, just reply to this email or ring '
            . '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a> '
            . 'and we will make it right. That is the point of using a family firm.'),
    );
    return rv_html_shell(array(
        'title' => 'Your visit record',
        'eyebrow' => 'Your visit record',
        'heading' => 'All wrapped up',
        'preview' => 'Everything from your visit in one place, and how to reach us if anything is not right.',
        'blocks' => $blocks,
        'after' => rv_h_referral(),
    ));
}

// ---- day-before reminder. SimplyBook fires no webhook for reminders (they are purely
// time-based), so this is our own scheduler: every queue run looks for appointments
// starting in the next ~40 hours and reminds once each. Deliberately NOT sent for a
// booking made in the last few hours - the confirmation email already just landed.
function rm_subject($when) { return 'Reminder: we are seeing you ' . $when; }
function rm_body($first, $svc, $ts) {
    $day = date('l j F', $ts);
    $tm = ltrim(date('g:ia', $ts), '0');
    return 'Hi ' . $first . ",\r\n\r\n"
    . "Just a quick reminder of your appointment with us:\r\n\r\n"
    . '  What:  ' . ($svc !== '' ? $svc : 'your 365 Techies visit') . "\r\n"
    . '  When:  ' . $day . ' at ' . $tm . "\r\n\r\n"
    . "A few things that help us get you sorted quickly:\r\n\r\n"
    . "  - Leave the computer switched on and connected to the internet, and\r\n"
    . "    plug in your backup drive if you have one.\r\n"
    . "  - Have any passwords you know to hand (we will only ever ask for them\r\n"
    . "    in person, or during the appointment you booked with us - never in an\r\n"
    . "    out-of-the-blue phone call, whoever the caller says they are).\r\n"
    . "  - Jot down anything odd the machine has been doing, and roughly when it\r\n"
    . "    started. The little details often solve it fastest.\r\n"
    . "  - If it is a laptop, leave it plugged in so the battery is not flat.\r\n\r\n"
    . "We will phone you before we arrive (or before we connect, for a remote\r\n"
    . "session) - we never turn up or connect out of the blue.\r\n\r\n"
    . "Need to move or cancel it? Your portal does both in a couple of taps -\r\n"
    . "https://365techies.co.uk/portal/ - or just ring 01202 775566.\r\n\r\n"
    . "See you then,\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n";
}
function rm_process($cap = 8) {
    global $RM_LIVE, $RM_SHADOW;
    $h = (int)date('G');
    if (!defined('RV_ANY_HOUR') && ($h < 9 || $h >= 20)) return array('skip' => 'quiet_hours');   // RV_ANY_HOUR: defined by CLI tests only
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['rmrun_ts']) ? $q['rmrun_ts'] : 0) > time() - 60) { rvq_close($lk); return array('skip' => 'ran_recently'); }
    $q['rmrun_ts'] = time();

    $picked = array(); $due = 0; $shadow = array();
    foreach ($q['q'] as $bid => $e) {
        $rm = isset($e['rm']) ? $e['rm'] : 'pending';
        if ((isset($e['st']) ? $e['st'] : '') === 'cancelled') { if ($rm === 'pending') $q['q'][$bid]['rm'] = 'skipped'; continue; }
        $retryable = ($rm === 'sending' && (isset($e['rm_snd']) ? $e['rm_snd'] : 0) < time() - 600 && (isset($e['rm_tries']) ? $e['rm_tries'] : 0) < 3);
        if ($rm !== 'pending' && !$retryable) continue;
        $bs = isset($e['bs']) ? (int)$e['bs'] : 0;
        if ($bs <= 0) continue;
        if ($bs < time() + 21600) { if ($bs < time()) $q['q'][$bid]['rm'] = 'skipped'; continue; }   // <6h away (or past): too late to be useful
        if ($bs > time() + 108000) continue;                                     // >30h away: not yet (keeps morning visits on the day-before run)
        if ((isset($e['ts']) ? $e['ts'] : 0) > time() - 14400) continue;         // booked <4h ago: the confirmation just landed
        if ((isset($e['rm_tries']) ? $e['rm_tries'] : 0) >= 3) continue;
        $em = isset($e['em']) ? $e['em'] : '';
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        // NOTE: the opt-out list is deliberately NOT consulted here. It records people who
        // asked to stop the marketing-class follow-ups; a reminder for an appointment they
        // booked is transactional, and suppressing it would make customers miss visits.
        $due++;
        if ($RM_LIVE && count($picked) < $cap) {
            $q['q'][$bid]['rm'] = 'sending';
            $q['q'][$bid]['rm_snd'] = time();
            $q['q'][$bid]['rm_tries'] = (isset($e['rm_tries']) ? $e['rm_tries'] : 0) + 1;
            $picked[$bid] = array('em' => $em, 'nm' => isset($e['nm']) ? $e['nm'] : '',
                                  'sv' => isset($e['sv']) ? $e['sv'] : '', 'bs' => $bs);
        } elseif (!$RM_LIVE && !empty($RM_SHADOW)) {   // the trial: write down who, send nothing
            $q['q'][$bid]['rm'] = 'shadow';
            $q['q'][$bid]['rm_ts'] = time();
            $shadow[] = rv_clean_name(isset($e['nm']) && $e['nm'] !== '' ? $e['nm'] : 'someone') . ' (' . date('D j M g:ia', $bs) . ')';
        }
    }
    rvq_save($q);
    rvq_close($lk);

    if (!$RM_LIVE) {
        if ($shadow) rv_slack(':ghost: *Reminder trial - nothing sent.* Ours would have reminded ' . count($shadow) . ': ' . implode(', ', array_slice($shadow, 0, 20))
            . (count($shadow) > 20 ? ' and ' . (count($shadow) - 20) . ' more' : '') . '. SimplyBook sent its own - check they match.');
        return array('mode' => !empty($RM_SHADOW) ? 'shadow' : 'safe', 'due_waiting' => $due, 'shadow' => count($shadow), 'sent' => 0);
    }

    $sent = 0; $failed = 0;
    foreach ($picked as $bid => $p) {
        $when = (date('Y-m-d', $p['bs']) === date('Y-m-d')) ? 'today' : ((date('Y-m-d', $p['bs']) === date('Y-m-d', time() + 86400)) ? 'tomorrow' : ('on ' . date('l', $p['bs'])));
        $ok = rv_send_raw($p['em'], rm_subject($when), rm_body(rv_first($p['nm']), $p['sv'], $p['bs']), '', '', rm_body_html(rv_first($p['nm']), $p['sv'], $p['bs']));
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        if (isset($q2['q'][$bid]) && (isset($q2['q'][$bid]['rm']) ? $q2['q'][$bid]['rm'] : '') === 'sending') {
            if ($ok) { $q2['q'][$bid]['rm'] = 'sent'; $q2['q'][$bid]['rm_ts'] = time(); $sent++; }
            else { $q2['q'][$bid]['rm'] = ((isset($q2['q'][$bid]['rm_tries']) ? $q2['q'][$bid]['rm_tries'] : 1) >= 3) ? 'failed' : 'pending'; $failed++; }
        }
        rvq_save($q2);
        rvq_close($lk2);
    }
    if ($sent > 0 || $failed > 0) rv_slack(':alarm_clock: 365 mail: reminders sent ' . $sent . ($failed ? (', FAILED ' . $failed . ' - check pcm-review') : ''));
    return array('mode' => 'live', 'due' => $due, 'sent' => $sent, 'failed' => $failed);
}

// ---- booking lifecycle emails (confirm / change / cancel), sent IMMEDIATELY from
// the webhook - a confirmation that arrives late is useless. Confirm + change carry
// a proper .ics calendar invite with a Europe/London VTIMEZONE (SimplyBook's own
// ICS has no timezone - ours is the upgrade that files the visit correctly).
function cf_pretty($ts) { return $ts ? date('l j F, g:ia', $ts) : ''; }
function cf_subject($kind, $sv, $ts) {
    $w = $ts ? date('D j M, g:ia', $ts) : '';
    if ($kind === 'cancel') return 'Cancelled: ' . $sv . ($w !== '' ? ' - ' . $w : '');
    if ($kind === 'change') return 'New time: ' . $sv . ($w !== '' ? ' - now ' . $w : '');
    return 'Booked: ' . $sv . ($w !== '' ? ' - ' . $w : '');
}
function cf_body($kind, $first, $sv, $ts, $code) {
    $when = cf_pretty($ts);
    $sig = "David & Steve\r\n365 Techies - family-run IT support in Bournemouth since 1995\r\n01202 775566 - https://365techies.co.uk\r\n";
    $manage = "Need to move or cancel it? Your portal handles both in a couple of\r\ntaps - https://365techies.co.uk/portal/ - or just ring 01202 775566.\r\n\r\n";
    if ($kind === 'cancel') {
        return 'Hi ' . $first . ",\r\n\r\n"
        . "Your booking is cancelled - this email is your confirmation:\r\n\r\n"
        . '  What:  ' . $sv . "\r\n" . ($when !== '' ? '  Was:   ' . $when . "\r\n" : '')
        . "\r\nNothing else is needed from you. If this wasn't you, or you'd like to\r\n"
        . "rebook, ring 01202 775566 or book online any time:\r\nhttps://365techies.co.uk/portal/\r\n\r\n"
        . "Thanks,\r\n" . $sig;
    }
    if ($kind === 'change') {
        return 'Hi ' . $first . ",\r\n\r\n"
        . "Your booking has a new time - here are the updated details:\r\n\r\n"
        . '  What:  ' . $sv . "\r\n" . ($when !== '' ? '  When:  ' . $when . "\r\n" : '')
        . ($code !== '' ? '  Booking reference: ' . $code . "\r\n" : '')
        . "\r\nThe attached calendar file replaces the old appointment - open it and\r\n"
        . "your calendar updates itself.\r\n\r\n" . $manage
        . "See you then,\r\n" . $sig;
    }
    return 'Hi ' . $first . ",\r\n\r\n"
    . "You're booked in - here's everything you need:\r\n\r\n"
    . '  What:  ' . $sv . "\r\n" . ($when !== '' ? '  When:  ' . $when . "\r\n" : '')
    . ($code !== '' ? '  Booking reference: ' . $code . "\r\n" : '')
    . "\r\nA calendar file is attached - open it and the appointment drops straight\r\n"
    . "into your phone or computer's calendar, reminder included.\r\n\r\n" . $manage
    . "See you then,\r\n" . $sig;
}
/* 27 Oct 2026 (owner: "the presentation of the emails"): the booking emails and the reminder in the house style.
   Each says exactly what its text twin says; the text stays the first part of the email for clients without HTML
   (Outlook strips line breaks from plain text, and most of our customers read in Outlook or Hotmail). */
function cf_h_links() {
    return array('<a href="https://365techies.co.uk/portal/" style="color:#1266a8;font-weight:600;text-decoration:none;">your 365 portal</a>',
                 '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a>');
}
function cf_body_html($kind, $first, $sv, $ts, $code) {
    list($portal, $tel) = cf_h_links();
    $when = cf_pretty($ts);
    $facts = array('What' => $sv);
    if ($when !== '') $facts[$kind === 'cancel' ? 'Was' : 'When'] = $when;
    if ($code !== '' && $kind !== 'cancel') $facts['Reference'] = $code;
    if ($kind === 'cancel') {
        $head = 'Your booking is cancelled'; $eye = 'Booking cancelled';
        $blocks = array(rv_h_p('Hi ' . rv_h($first) . ','), rv_h_p('Your booking is cancelled &ndash; this email is your confirmation:'),
            rv_h_facts($facts),
            rv_h_p('Nothing else is needed from you. If this wasn&rsquo;t you, or you&rsquo;d like to rebook, ring ' . $tel . ' or book online any time in ' . $portal . '.'));
    } else {
        $head = $kind === 'change' ? 'Your booking has a new time' : "You're booked in";
        $eye = $kind === 'change' ? 'New time' : 'Booking confirmed';
        $blocks = array(rv_h_p('Hi ' . rv_h($first) . ','),
            rv_h_p($kind === 'change' ? 'Here are the updated details:' : 'Here&rsquo;s everything you need:'),
            rv_h_facts($facts),
            rv_h_note($kind === 'change'
                ? '<strong style="color:#0b1226;">The attached calendar file replaces the old appointment.</strong> Open it and your calendar updates itself.'
                : '<strong style="color:#0b1226;">A calendar file is attached.</strong> Open it and the appointment drops straight into your phone or computer&rsquo;s calendar, reminder included.'),
            rv_h_p('Need to move or cancel it? Your portal handles both in a couple of taps &ndash; ' . $portal . ' &ndash; or just ring ' . $tel . '.'));
    }
    return rv_html_shell(array('title' => $head, 'eyebrow' => $eye, 'heading' => $head,
        'preview' => $sv . ($when !== '' ? ' - ' . $when : ''), 'blocks' => $blocks,
        'legal' => 'You are receiving this because you have a booking with 365 Techies.'));
}
function rm_body_html($first, $svc, $ts) {
    list($portal, $tel) = cf_h_links();
    $tip = function ($h) { return '<p style="margin:0 0 9px 0;font-size:16px;line-height:1.55;color:#3d4d6d !important;">&bull;&nbsp; ' . $h . '</p>'; };
    $blocks = array(rv_h_p('Hi ' . rv_h($first) . ','), rv_h_p('Just a quick reminder of your appointment with us:'),
        rv_h_facts(array('What' => $svc !== '' ? $svc : 'your 365 Techies visit', 'When' => date('l j F', $ts) . ' at ' . ltrim(date('g:ia', $ts), '0'))),
        rv_h_panel('A few things that help us get you sorted quickly',
            $tip('Leave the computer switched on and connected to the internet, and plug in your backup drive if you have one.')
          . $tip('Have any passwords you know to hand. We will only ever ask for them in person, or during the appointment you booked with us &ndash; never in an out-of-the-blue phone call, whoever the caller says they are.')
          . $tip('Jot down anything odd the machine has been doing, and roughly when it started. The little details often solve it fastest.')
          . $tip('If it is a laptop, leave it plugged in so the battery is not flat.')),
        rv_h_note('<strong style="color:#0b1226;">We will phone you before we arrive</strong> (or before we connect, for a remote session) &ndash; we never turn up or connect out of the blue.'),
        rv_h_p('Need to move or cancel it? Your portal does both in a couple of taps &ndash; ' . $portal . ' &ndash; or just ring ' . $tel . '.'));
    return rv_html_shell(array('title' => 'Your appointment reminder', 'eyebrow' => 'Appointment reminder', 'heading' => 'See you soon',
        'preview' => ($svc !== '' ? $svc : 'Your 365 Techies visit') . ' - ' . date('l j F', $ts) . ' at ' . ltrim(date('g:ia', $ts), '0'),
        'blocks' => $blocks, 'legal' => 'You are receiving this because you have a booking with 365 Techies.'));
}
function ics_build($summary, $st, $en, $uid, $seq) {
    return ics_build_many($summary, array(array($st, $en, $uid)), $seq);
}
/* One calendar file holding several visits (28 Oct 2026, a recurring series): one VEVENT each, every one with the
   same per-booking UID a later "New time" email uses (sb-<booking id>), so moving one visit updates that visit. */
function ics_build_many($summary, $events, $seq) {
    $esc = function($s){ return preg_replace('/([\\\\,;])/', '\\\\$1', preg_replace('/[\r\n]+/', ' ', (string)$s)); };
    $tz = "BEGIN:VTIMEZONE\r\nTZID:Europe/London\r\n"
        . "BEGIN:DAYLIGHT\r\nTZOFFSETFROM:+0000\r\nTZOFFSETTO:+0100\r\nTZNAME:BST\r\nDTSTART:19700329T010000\r\nRRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU\r\nEND:DAYLIGHT\r\n"
        . "BEGIN:STANDARD\r\nTZOFFSETFROM:+0100\r\nTZOFFSETTO:+0000\r\nTZNAME:GMT\r\nDTSTART:19701025T020000\r\nRRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU\r\nEND:STANDARD\r\nEND:VTIMEZONE";
    $ev = array();
    foreach ($events as $e) {
        list($st, $en, $uid) = $e;
        $ev[] = "BEGIN:VEVENT\r\nUID:" . $esc($uid) . "\r\nSEQUENCE:" . (int)$seq
            . "\r\nDTSTAMP:" . gmdate('Ymd\THis\Z')
            . "\r\nDTSTART;TZID=Europe/London:" . date('Ymd\THis', $st)
            . "\r\nDTEND;TZID=Europe/London:" . date('Ymd\THis', $en > $st ? $en : $st + 3600)
            . "\r\nSUMMARY:" . $esc($summary)
            . "\r\nDESCRIPTION:" . $esc('365 Techies - 01202 775566 - manage at https://365techies.co.uk/portal/')
            . "\r\nORGANIZER;CN=365 Techies:mailto:info@365techies.co.uk"
            . "\r\nSTATUS:CONFIRMED\r\nEND:VEVENT";
    }
    return "BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//365 Techies//Booking//EN\r\nCALSCALE:GREGORIAN\r\nMETHOD:PUBLISH\r\n" . $tz
        . "\r\n" . implode("\r\n", $ev) . "\r\nEND:VCALENDAR\r\n";
}

// Called by the webhook right after rv_record. Dedupes SimplyBook's webhook retries
// (mark-under-lock before sending; unmarked again + Slack alert if the send fails,
// so a retry can recover it). Change emails only fire when the START TIME actually
// moved - admins editing notes must not email the customer.
/**
 * What one booking webhook means for the customer's inbox, given what we already sent ($cf: 'cr' confirmed, 'ca'
 * cancelled, 'h' the start we last told them). Pure, so the rules are tested on their own. Returns array($act, $cf):
 *   'send'   - send $kind (confirm / change / cancel); $cf is already marked, to save BEFORE sending
 *   'silent' - record $cf, send nothing (a never-confirmed booking adopted, or a visit that has already started)
 *   'none'   - nothing to record or send (a webhook retry, or a "change" that did not move the time)
 */
function cf_decide($cf, $kind, $ts, $prevStart, $now) {
    $cf = is_array($cf) ? $cf : array();
    if ($kind === 'confirm' && isset($cf['cr'])) return array('none', $cf);           // webhook retry
    if ($kind === 'cancel' && isset($cf['ca'])) return array('none', $cf);            // webhook retry
    $silent = false;
    if ($kind === 'change') {
        if (!isset($cf['cr'])) {                                                      // a booking we never confirmed
            $cf['cr'] = $now;                                                         // ...is ours from now on
            if ($prevStart === null || (int)$prevStart === (int)$ts) $silent = true;  // unknown before, or not moved: adopt quietly
        }
        elseif ((isset($cf['h']) ? $cf['h'] : 0) === (int)$ts) return array('none', $cf);   // time didn't move
    }
    if ($ts && (int)$ts <= $now) $silent = true;   // the visit has started (or passed): too late for any booking email
    if ($kind === 'confirm') $cf['cr'] = $now;
    if ($kind === 'cancel') $cf['ca'] = $now;
    $cf['h'] = (int)$ts;
    return array($silent ? 'silent' : 'send', $cf);
}
// $prevStart (27 Oct 2026): the visit's start time as our queue held it BEFORE this webhook (null = we had never seen
// this booking). A "change" to a booking we never confirmed used to be sent as a brand-new "Booked:" - so a long-
// standing six-weekly booking edited in SimplyBook on the day got "You're booked in" at 10:44 for a 10:00 visit.
// Now: never-confirmed + unknown before = adopt it silently; never-confirmed + known before = email only if the time
// really moved, as a "New time". And no booking email at all once the visit's start has passed.
function cf_notify($bid, $type, $email, $name, $sv, $ts, $ets, $code, $prevStart = null) {
    global $CF_LIVE;
    $bid = preg_replace('/[^0-9]/', '', (string)$bid);
    $email = strtolower(trim((string)$email));
    if ($bid === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) return;
    $kind = ($type === 'cancel') ? 'cancel' : (($type === 'create') ? 'confirm' : 'change');
    // header-injection guard: the service name reaches the Subject header raw
    $sv = trim(preg_replace('/[\r\n\x00-\x1F]+/', ' ', (string)$sv)); if ($sv === '') $sv = 'your 365 Techies visit';

    list($lk, $q) = rvq_open();
    if (!$lk) return;
    // rv_record runs first and refusing the entry (stale/unknown booking) is the
    // authoritative "don't email" signal - and without an entry, no dedupe mark
    // could persist, so every webhook retry would re-send
    if (!isset($q['q'][$bid])) { rvq_close($lk); return; }
    $cf = (isset($q['q'][$bid]['cf']) && is_array($q['q'][$bid]['cf'])) ? $q['q'][$bid]['cf'] : array();
    $prevH = isset($cf['h']) ? $cf['h'] : null;
    if (isset($q['optout'][sha1($email)])) { rvq_close($lk); return; }
    list($act, $cf) = cf_decide($cf, $kind, $ts, $prevStart, time());
    if ($act === 'none') { rvq_close($lk); return; }                                  // a webhook retry, or the time didn't move
    $silent = ($act === 'silent');
    /* 28 Oct 2026: a cancellation is not sent from here. It waits a minute in the queue (cf 'cxq') and cx_process sends
       it, so a whole recurring series cancelled at once - one webhook per visit - is ONE email listing them, not twelve. */
    if ($kind === 'cancel' && !$silent && $CF_LIVE) $cf['cxq'] = 1;
    // mark BEFORE sending so a webhook retry seconds later can't double-send
    if (isset($q['q'][$bid])) { $q['q'][$bid]['cf'] = $cf; rvq_save($q); }
    rvq_close($lk);

    if (!$CF_LIVE || $silent || $kind === 'cancel') return;   // safe mode / nothing worth telling them / cx_process sends it

    $icsN = ''; $icsD = '';
    if ($kind !== 'cancel' && $ts) {
        $icsN = '365-techies-booking.ics';
        $icsD = ics_build($sv, $ts, $ets, 'sb-' . $bid . '@365techies.co.uk', time());
    }
    $ok = rv_send_raw($email, cf_subject($kind, $sv, $ts), cf_body($kind, rv_first($name), $sv, $ts, (string)$code), $icsN, $icsD,
                      cf_body_html($kind, rv_first($name), $sv, $ts, (string)$code));
    if (!$ok) {
        list($lk2, $q2) = rvq_open();
        if ($lk2) {
            if (isset($q2['q'][$bid]['cf'])) {
                if ($kind === 'confirm') unset($q2['q'][$bid]['cf']['cr']);
                if ($kind === 'cancel') unset($q2['q'][$bid]['cf']['ca']);
                // a failed CHANGE send must also restore the previous time-hash, or the
                // webhook retry would be suppressed as "time didn't move" and lost
                if ($kind === 'change') {
                    if ($prevH === null) unset($q2['q'][$bid]['cf']['h']);
                    else $q2['q'][$bid]['cf']['h'] = $prevH;
                }
                rvq_save($q2);
            }
            rvq_close($lk2);
        }
        rv_slack(':warning: 365 mail: ' . $kind . ' email FAILED for booking #' . $bid . ' - SimplyBook\'s own notification is the only copy the customer got');
    }
}

/* ---- RECURRING SERIES (28 Oct 2026, owner: "build the recurring series confirmations too") -----------------------
   A six-weekly plan is booked in SimplyBook as a recurring series: one action makes ten or twelve visits. SimplyBook
   then calls our webhook ONCE, for the first visit (seen 21 Sep: two series, one Slack line each), and sends the
   customer its own "Recurring ... has been booked" email listing every date. Ours used to answer with a "Booked:" for
   the first visit alone - so SimplyBook's confirmation could never be switched off without customers losing the rest
   of their dates.

   SimplyBook marks a series nowhere in the booking record (no series or batch field, checked against its own admin
   data), but every visit of one series has the same client, the same service and the SAME CREATION TIME to the
   second. pcm-sb-callback.php asks the admin API for that client's bookings of that service made that day, and
   cf_series_pick keeps the ones created with the webhook's booking. Two or more = one "Booked: 12 visits" email
   listing them all, with every visit in the calendar file, and every visit queued for its own reminder. */

// start and end of one SimplyBook booking row (the same keys pcm-bkpoll.php reads)
function cf_row_times($r) {
    $st = ''; foreach (array('start_date_time', 'start_datetime', 'date_start', 'start_date') as $k) if (!empty($r[$k]) && is_string($r[$k])) { $st = $r[$k]; break; }
    if ($st !== '' && strlen($st) <= 10 && !empty($r['start_time'])) $st .= ' ' . $r['start_time'];
    $en = ''; foreach (array('end_date_time', 'end_datetime', 'date_end', 'end_date') as $k) if (!empty($r[$k]) && is_string($r[$k])) { $en = $r[$k]; break; }
    if ($en !== '' && strlen($en) <= 10 && !empty($r['end_time'])) $en .= ' ' . $r['end_time'];
    $s = $st !== '' ? (int)strtotime($st) : 0; $e = $en !== '' ? (int)strtotime($en) : 0;
    if ($s > 0 && $e <= $s) $e = $s + 5400;
    return array($s, $e);
}
/* The visits SimplyBook made in the same action as the booking the webhook named. $trig: bid, start, end, and when
   known cid / eid / rec (its record_date). $rows: the admin getBookings answer. Pure. Always returns the trigger
   itself; anything else only on a creation time within two minutes of the trigger's - and with no creation time to
   match on, nothing else: a wrong "12 visits" would be worse than SimplyBook's email doing the job a while longer. */
function cf_series_pick($trig, $rows) {
    $tb = (int)$trig['bid'];
    $out = array($tb => array('bid' => $tb, 'start' => (int)$trig['start'], 'end' => (int)$trig['end']));
    $rows = is_array($rows) ? $rows : array();
    $rec = !empty($trig['rec']) ? (int)strtotime((string)$trig['rec']) : 0;
    foreach ($rows as $r) if (is_array($r) && (int)(isset($r['id']) ? $r['id'] : 0) === $tb && !empty($r['record_date'])) $rec = (int)strtotime((string)$r['record_date']);
    if ($rec <= 0) return array_values($out);
    $out[$tb]['rec'] = date('Y-m-d H:i:s', $rec);
    $cid = (int)(isset($trig['cid']) ? $trig['cid'] : 0); $eid = (int)(isset($trig['eid']) ? $trig['eid'] : 0);
    foreach ($rows as $r) {
        if (!is_array($r)) continue;
        $id = (int)(isset($r['id']) ? $r['id'] : 0);
        if ($id <= 0 || isset($out[$id])) continue;
        if (!empty($r['is_cancelled']) || !empty($r['is_canceled'])) continue;
        if ($cid && isset($r['client_id']) && (int)$r['client_id'] !== $cid) continue;
        if ($eid && isset($r['event_id']) && (int)$r['event_id'] !== $eid) continue;
        $rr = !empty($r['record_date']) ? (int)strtotime((string)$r['record_date']) : 0;
        if ($rr <= 0 || abs($rr - $rec) > 120) continue;
        list($s, $e) = cf_row_times($r);
        if ($s <= time()) continue;
        $out[$id] = array('bid' => $id, 'start' => $s, 'end' => $e, 'rec' => (string)$r['record_date']);
    }
    $v = array_values($out);
    usort($v, function ($a, $b) { return $a['start'] - $b['start']; });
    return $v;
}
// "every 6 weeks" when the visits are evenly spaced (counted in calendar days, so a clock change does not upset it)
function cf_series_every($visits) {
    if (count($visits) < 2) return '';
    $gap = null;
    for ($i = 1; $i < count($visits); $i++) {
        $d = (int)round((strtotime(date('Y-m-d', $visits[$i]['start']) . ' 12:00') - strtotime(date('Y-m-d', $visits[$i - 1]['start']) . ' 12:00')) / 86400);
        if ($d <= 0 || ($gap !== null && $d !== $gap)) return '';
        $gap = $d;
    }
    if ($gap % 7 === 0) return $gap === 7 ? 'every week' : 'every ' . ($gap / 7) . ' weeks';
    return $gap === 1 ? 'every day' : 'every ' . $gap . ' days';
}
function cf_series_line($ts) { return date('D j M Y', $ts) . ', ' . date('g:ia', $ts); }
function cf_series_subject($sv, $visits) {
    return 'Booked: ' . $sv . ' - ' . count($visits) . ' visits from ' . date('D j M', $visits[0]['start']);
}
function cf_series_body($first, $sv, $visits, $code) {
    $n = count($visits); $every = cf_series_every($visits);
    $list = ''; foreach ($visits as $v) $list .= '  ' . cf_series_line($v['start']) . "\r\n";
    return 'Hi ' . $first . ",\r\n\r\n"
    . 'Your regular visits are booked in - ' . $n . ' of them' . ($every !== '' ? ', ' . $every : '') . ":\r\n\r\n"
    . '  What:   ' . $sv . "\r\n"
    . '  First:  ' . cf_pretty($visits[0]['start']) . "\r\n"
    . '  Last:   ' . date('l j F Y, g:ia', $visits[$n - 1]['start']) . "\r\n"
    . ($code !== '' ? '  Booking reference: ' . $code . "\r\n" : '')
    . "\r\nEvery visit:\r\n\r\n" . $list
    . "\r\nA calendar file is attached with every visit in it - open it and they all\r\n"
    . "drop into your phone or computer's calendar.\r\n\r\n"
    . "You'll get a reminder the day before each one. Need to move or cancel a\r\n"
    . "visit? Your portal handles it in a couple of taps -\r\nhttps://365techies.co.uk/portal/ - or just ring 01202 775566.\r\n\r\n"
    . "See you then,\r\nDavid & Steve\r\n365 Techies - family-run IT support in Bournemouth since 1995\r\n01202 775566 - https://365techies.co.uk\r\n";
}
function cf_series_body_html($first, $sv, $visits, $code) {
    list($portal, $tel) = cf_h_links();
    $n = count($visits); $every = cf_series_every($visits);
    $facts = array('What' => $sv, 'Visits' => $n . ($every !== '' ? ', ' . $every : ''),
                   'First' => cf_pretty($visits[0]['start']), 'Last' => date('l j F Y, g:ia', $visits[$n - 1]['start']));
    if ($code !== '') $facts['Reference'] = $code;
    $lines = '';
    foreach ($visits as $v) $lines .= '<p style="margin:0 0 7px 0;font-size:16px;line-height:1.5;color:#3d4d6d !important;">' . rv_h(cf_series_line($v['start'])) . '</p>';
    $blocks = array(rv_h_p('Hi ' . rv_h($first) . ','),
        rv_h_p('Your regular visits are booked in &ndash; here they all are:'),
        rv_h_facts($facts),
        rv_h_panel('Every visit', $lines),
        rv_h_note('<strong style="color:#0b1226;">A calendar file is attached with every visit in it.</strong> Open it and they all drop into your phone or computer&rsquo;s calendar.'),
        rv_h_p('You&rsquo;ll get a reminder the day before each one. Need to move or cancel a visit? Your portal handles it in a couple of taps &ndash; ' . $portal . ' &ndash; or just ring ' . $tel . '.'));
    return rv_html_shell(array('title' => 'Your visits are booked', 'eyebrow' => 'Booking confirmed', 'heading' => "You're booked in",
        'preview' => $sv . ' - ' . $n . ' visits' . ($every !== '' ? ', ' . $every : '') . ', from ' . cf_pretty($visits[0]['start']),
        'blocks' => $blocks, 'legal' => 'You are receiving this because you have a booking with 365 Techies.'));
}
/* Add queue entries for visits we have never seen, for the reminder only (rv_seed explains the marks). Works on an
   open queue; returns array($q, $added, $dirty). */
function rv_seed_into($q, $rows, $now) {
    $n = 0; $dirty = false;
    foreach ($rows as $r) {
        $bid = preg_replace('/[^0-9]/', '', (string)(isset($r['bid']) ? $r['bid'] : ''));
        $em = strtolower(trim((string)(isset($r['em']) ? $r['em'] : '')));
        $bs = (int)(isset($r['start']) ? $r['start'] : 0);
        if ($bid === '' || $bs <= $now || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        $end = (int)(isset($r['end']) ? $r['end'] : 0);
        if ($end <= $bs) $end = $bs + 5400;
        $rec = isset($r['rec']) ? substr(preg_replace('/[^0-9 :\-]/', '', (string)$r['rec']), 0, 19) : '';
        if (isset($q['q'][$bid])) {
            $cur = $q['q'][$bid];
            if ($rec !== '' && empty($cur['rec'])) { $q['q'][$bid]['rec'] = $rec; $dirty = true; }
            if ((isset($cur['st']) ? $cur['st'] : '') === 'seeded' && (int)(isset($cur['bs']) ? $cur['bs'] : 0) !== $bs) {
                $q['q'][$bid]['bs'] = $bs; $q['q'][$bid]['end'] = $end; $q['q'][$bid]['rm'] = 'pending';
                $q['q'][$bid]['cf']['h'] = $bs; $dirty = true;
            }
            continue;
        }
        $q['q'][$bid] = array('em' => $em, 'nm' => rv_clean_name(isset($r['nm']) ? $r['nm'] : ''), 'end' => $end, 'bs' => $bs,
            'sv' => rv_clean_name(isset($r['sv']) ? $r['sv'] : ''), 'rm' => 'pending', 'ts' => $now - 86400, 'st' => 'seeded',
            'tries' => 0, 'cf' => array('cr' => $now, 'h' => $bs), 'seed' => $now);
        if ($rec !== '') $q['q'][$bid]['rec'] = $rec;
        $n++; $dirty = true;
    }
    return array($q, $n, $dirty);
}
/* The series confirmation. Same discipline as cf_notify: the webhook's own booking must be queued (rv_record ran),
   marked before sending so SimplyBook's retry cannot send it twice, unmarked again if the send fails. The other
   visits are queued in the same lock, already counted as confirmed. Returns true when it handled the webhook. */
function cf_notify_series($bid, $email, $name, $sv, $visits, $code) {
    global $CF_LIVE;
    $bid = preg_replace('/[^0-9]/', '', (string)$bid);
    $email = strtolower(trim((string)$email));
    if ($bid === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || count($visits) < 2) return false;
    $sv = trim(preg_replace('/[\r\n\x00-\x1F]+/', ' ', (string)$sv)); if ($sv === '') $sv = 'your 365 Techies visit';
    $ts = 0; foreach ($visits as $v) if ((string)$v['bid'] === $bid) $ts = (int)$v['start'];
    list($lk, $q) = rvq_open();
    if (!$lk) return false;
    if (!isset($q['q'][$bid])) { rvq_close($lk); return false; }
    $cf = (isset($q['q'][$bid]['cf']) && is_array($q['q'][$bid]['cf'])) ? $q['q'][$bid]['cf'] : array();
    $optout = isset($q['optout'][sha1($email)]);
    list($act, $cf) = cf_decide($cf, 'confirm', $ts, null, time());
    if ($act === 'none') { rvq_close($lk); return true; }   // SimplyBook's retry: already done
    $cf['ser'] = count($visits);
    $q['q'][$bid]['cf'] = $cf;
    $rows = array();
    foreach ($visits as $v) if ((string)$v['bid'] !== $bid)
        $rows[] = array('bid' => $v['bid'], 'em' => $email, 'nm' => $name, 'start' => $v['start'], 'end' => $v['end'], 'sv' => $sv,
                        'rec' => isset($v['rec']) ? $v['rec'] : '');
    foreach ($visits as $v) if ((string)$v['bid'] === $bid && !empty($v['rec'])) $q['q'][$bid]['rec'] = (string)$v['rec'];
    list($q, , ) = rv_seed_into($q, $rows, time());
    rvq_save($q);
    rvq_close($lk);
    if (!$CF_LIVE || $act === 'silent' || $optout) return true;
    $ev = array(); foreach ($visits as $v) $ev[] = array($v['start'], $v['end'], 'sb-' . $v['bid'] . '@365techies.co.uk');
    $ok = rv_send_raw($email, cf_series_subject($sv, $visits), cf_series_body(rv_first($name), $sv, $visits, (string)$code),
                      '365-techies-visits.ics', ics_build_many($sv, $ev, time()), cf_series_body_html(rv_first($name), $sv, $visits, (string)$code));
    if (!$ok) {
        list($lk2, $q2) = rvq_open();
        if ($lk2) { if (isset($q2['q'][$bid]['cf']['cr'])) { unset($q2['q'][$bid]['cf']['cr']); rvq_save($q2); } rvq_close($lk2); }
        rv_slack(':warning: 365 mail: the confirmation of a ' . count($visits) . '-visit series FAILED for booking #' . $bid . ' - SimplyBook\'s own email is the only copy the customer got');
    }
    return true;
}

/* EVERY BOOKED VISIT, HOWEVER FAR AHEAD (28 Oct 2026, owner: "fix the 30 day gap for old series too ... every 6 weeks").
   The 5-minute poll only sees 30 days ahead, so an old six-weekly series (some run to 2030) was on our list one visit at
   a time - a visit further out that staff moved or cancelled in SimplyBook was a stranger to us, and once SimplyBook's
   own emails are off the customer would hear nothing. pcm-bkpoll.php now hands over EVERY future booking every few
   hours. Missing ones are added (rv_seed_into), moved seeds follow, and a seed SimplyBook no longer has - deleted, or
   cancelled with the webhook lost - is dropped so it can never be reminded. Only 'seeded' entries are ever dropped,
   and only up to the last visit the list reached (a list cut short drops nothing past its end). Returns counts. */
function rv_seed_sync($rows, $from, $to) {
    $rows = is_array($rows) ? $rows : array();
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    list($q, $added, $dirty) = rv_seed_into($q, $rows, time());
    $have = array(); $hi = 0;
    foreach ($rows as $r) { $have[(string)$r['bid']] = true; $hi = max($hi, (int)$r['start']); }
    $hi = min((int)$to, $hi);
    $dropped = 0;
    if ($rows) foreach ($q['q'] as $bid => $e) {
        if ((isset($e['st']) ? $e['st'] : '') !== 'seeded' || isset($have[(string)$bid])) continue;
        $bs = (int)(isset($e['bs']) ? $e['bs'] : 0);
        if ($bs < (int)$from || $bs > $hi) continue;
        unset($q['q'][$bid]); $dropped++; $dirty = true;
    }
    if ($dirty) rvq_save($q);
    rvq_close($lk);
    return array('rows' => count($rows), 'added' => $added, 'dropped' => $dropped);
}

/* A SERIES CANCELLED (28 Oct 2026). Whether SimplyBook sends one webhook per cancelled visit or one for the lot, the
   customer must get ONE email naming every visit that went. The callback hands over the cancelled booking's series tag
   (its creation time) and the client's bookings SimplyBook still has. Every other queued future visit of that series -
   same email, same creation time - that SimplyBook no longer has is cancelled with it and joins the same email
   (cx_process). Returns how many were added to it. */
function rv_cancel_sweep($bid, $email, $rec, $liveIds) {
    global $CF_LIVE;
    $bid = (string)preg_replace('/[^0-9]/', '', (string)$bid);
    $email = strtolower(trim((string)$email));
    $rt = $rec !== '' ? (int)strtotime((string)$rec) : 0;
    if ($bid === '' || $rt <= 0 || !filter_var($email, FILTER_VALIDATE_EMAIL) || !is_array($liveIds)) return 0;
    $live = array(); foreach ($liveIds as $l) $live[(string)$l] = true;
    list($lk, $q) = rvq_open();
    if (!$lk) return 0;
    $optout = isset($q['optout'][sha1($email)]);
    $n = 0; $now = time(); $dirty = false;
    foreach ($q['q'] as $k => $e) {
        if ((string)$k === $bid || isset($live[(string)$k])) continue;
        if (strtolower((string)(isset($e['em']) ? $e['em'] : '')) !== $email) continue;
        if (!in_array((isset($e['st']) ? $e['st'] : ''), array('seeded', 'pending'), true)) continue;
        if ((int)(isset($e['bs']) ? $e['bs'] : 0) <= $now) continue;
        $er = !empty($e['rec']) ? (int)strtotime((string)$e['rec']) : 0;
        if ($er <= 0 || abs($er - $rt) > 120) continue;
        $q['q'][$k]['st'] = 'cancelled'; $dirty = true;
        if ((isset($e['rm']) ? $e['rm'] : 'pending') === 'pending') $q['q'][$k]['rm'] = 'skipped';
        $cf = (isset($e['cf']) && is_array($e['cf'])) ? $e['cf'] : array();
        if (!isset($cf['ca'])) {
            $cf['ca'] = $now;
            if ($CF_LIVE && !$optout && isset($cf['cr'])) $cf['cxq'] = 1;   // only visits the customer was told about
            $n++;
        }
        $q['q'][$k]['cf'] = $cf;
    }
    if ($dirty) rvq_save($q);
    rvq_close($lk);
    return $n;
}

/* The series emails stand on SimplyBook's creation time ('record_date'). pcm-bkpoll.php hands over its booking rows on
   every poll: if they ever arrive without it, say so in Slack (once a week at most) rather than let every series quietly
   fall back to a one-visit "Booked:". Returns 'ok', 'missing', or 'no_rows'. */
function cf_series_selfcheck($rows) {
    $have = null;
    foreach ((array)$rows as $r) if (is_array($r)) { $have = !empty($r['record_date']); break; }
    if ($have === null) return 'no_rows';
    if ($have) return 'ok';
    list($lk, $q) = rvq_open();
    if (!$lk) return 'missing';
    $due = ((isset($q['ser_warned']) ? (int)$q['ser_warned'] : 0) < time() - 604800);
    if ($due) { $q['ser_warned'] = time(); rvq_save($q); }
    rvq_close($lk);
    if ($due) rv_slack(':warning: SimplyBook\'s booking list has stopped including the time each booking was made. Recurring series '
        . 'can\'t be recognised without it, so a new series gets a "Booked:" for its first visit only - SimplyBook\'s own email still '
        . 'lists every date while its confirmation is switched on. (pcm-review.php, cf_series_pick)');
    return 'missing';
}

/* ---- CANCELLATIONS, ONE EMAIL PER CUSTOMER (28 Oct 2026) ---------------------------------------------------------
   cf_notify marks a cancellation (cf 'cxq') instead of sending it. Once a customer's cancellations have been quiet for a
   minute, this sends one email: the usual "Cancelled:" for one visit, or one listing them all when a series went at
   once. Runs on every webhook, every 5-minute poll and the 2-hourly cron; no quiet hours (it answers something staff
   just did). A booking reinstated in the meantime is dropped from the email. $send is for the tests. */
function cx_subject($sv, $list) {
    return 'Cancelled: ' . $sv . ' - ' . count($list) . ' visits';
}
function cx_body($first, $sv, $list) {
    $lines = ''; foreach ($list as $ts) $lines .= '  ' . cf_series_line($ts) . "\r\n";
    return 'Hi ' . $first . ",\r\n\r\n"
    . 'These ' . count($list) . " visits are cancelled - this email is your confirmation:\r\n\r\n"
    . '  What:  ' . $sv . "\r\n\r\n" . $lines
    . "\r\nNothing else is needed from you. If this wasn't you, or you'd like to\r\n"
    . "rebook, ring 01202 775566 or book online any time:\r\nhttps://365techies.co.uk/portal/\r\n\r\n"
    . "Thanks,\r\nDavid & Steve\r\n365 Techies - family-run IT support in Bournemouth since 1995\r\n01202 775566 - https://365techies.co.uk\r\n";
}
function cx_body_html($first, $sv, $list) {
    list($portal, $tel) = cf_h_links();
    $lines = '';
    foreach ($list as $ts) $lines .= '<p style="margin:0 0 7px 0;font-size:16px;line-height:1.5;color:#3d4d6d !important;">' . rv_h(cf_series_line($ts)) . '</p>';
    return rv_html_shell(array('title' => 'Your visits are cancelled', 'eyebrow' => 'Booking cancelled', 'heading' => 'Your visits are cancelled',
        'preview' => $sv . ' - ' . count($list) . ' visits cancelled',
        'blocks' => array(rv_h_p('Hi ' . rv_h($first) . ','),
            rv_h_p('These ' . count($list) . ' visits are cancelled &ndash; this email is your confirmation:'),
            rv_h_facts(array('What' => $sv)),
            rv_h_panel('Cancelled', $lines),
            rv_h_p('Nothing else is needed from you. If this wasn&rsquo;t you, or you&rsquo;d like to rebook, ring ' . $tel . ' or book online any time in ' . $portal . '.')),
        'legal' => 'You are receiving this because you have a booking with 365 Techies.'));
}
function cx_process($cap = 5, $send = null) {
    global $CF_LIVE;
    if ($send === null) $send = 'rv_send_raw';
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    $now = time(); $groups = array(); $settling = array(); $dirty = false;
    foreach ($q['q'] as $bid => $e) {
        $cf = (isset($e['cf']) && is_array($e['cf'])) ? $e['cf'] : array();
        if (empty($cf['cxq'])) continue;
        $em = strtolower(trim((string)(isset($e['em']) ? $e['em'] : '')));
        if (!$CF_LIVE || (isset($e['st']) ? $e['st'] : '') !== 'cancelled' || !filter_var($em, FILTER_VALIDATE_EMAIL) || isset($q['optout'][sha1($em)])) {
            unset($q['q'][$bid]['cf']['cxq'], $q['q'][$bid]['cf']['cxs']); $dirty = true; continue;   // reinstated, opted out, or safe mode
        }
        if ($cf['cxq'] === 'sending' && (isset($cf['cxs']) ? $cf['cxs'] : 0) > $now - 600) { $settling[$em] = true; continue; }   // in flight
        if ((int)(isset($cf['ca']) ? $cf['ca'] : 0) > $now - 60) $settling[$em] = true;
        $groups[$em][] = (string)$bid;
    }
    $picked = array();
    foreach ($groups as $em => $ids) {
        if (isset($settling[$em]) || count($picked) >= $cap) continue;
        foreach ($ids as $id) {
            $q['q'][$id]['cf']['cxq'] = 'sending'; $q['q'][$id]['cf']['cxs'] = $now;
            $q['q'][$id]['cf']['cxt'] = (int)(isset($q['q'][$id]['cf']['cxt']) ? $q['q'][$id]['cf']['cxt'] : 0) + 1;
        }
        $picked[$em] = $ids; $dirty = true;
    }
    if ($dirty) rvq_save($q);
    $snap = $q;
    rvq_close($lk);

    $sent = 0; $failed = 0;
    foreach ($picked as $em => $ids) {
        $ent = array(); foreach ($ids as $id) $ent[] = $snap['q'][$id];
        usort($ent, function ($a, $b) { return (int)(isset($a['bs']) ? $a['bs'] : 0) - (int)(isset($b['bs']) ? $b['bs'] : 0); });
        $first = rv_first(isset($ent[0]['nm']) ? $ent[0]['nm'] : '');
        $svs = array(); $list = array();
        foreach ($ent as $e) { $svs[(isset($e['sv']) && $e['sv'] !== '') ? $e['sv'] : 'your 365 Techies visit'] = true; $list[] = (int)(isset($e['bs']) ? $e['bs'] : 0); }
        $sv = count($svs) === 1 ? key($svs) : 'your 365 Techies visits';
        $ok = count($ent) === 1
            ? call_user_func($send, $em, cf_subject('cancel', $sv, $list[0]), cf_body('cancel', $first, $sv, $list[0], ''), '', '', cf_body_html('cancel', $first, $sv, $list[0], ''))
            : call_user_func($send, $em, cx_subject($sv, $list), cx_body($first, $sv, $list), '', '', cx_body_html($first, $sv, $list));
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        $gaveUp = false;
        foreach ($ids as $id) {
            if (!isset($q2['q'][$id]['cf']['cxq']) || $q2['q'][$id]['cf']['cxq'] !== 'sending') continue;
            if ($ok || (int)(isset($q2['q'][$id]['cf']['cxt']) ? $q2['q'][$id]['cf']['cxt'] : 0) >= 3) {
                if (!$ok) $gaveUp = true;
                unset($q2['q'][$id]['cf']['cxq'], $q2['q'][$id]['cf']['cxs']);
            } else $q2['q'][$id]['cf']['cxq'] = 1;
        }
        rvq_save($q2);
        rvq_close($lk2);
        if ($ok) $sent++; else $failed++;
        if ($gaveUp) rv_slack(':warning: 365 mail: a cancellation email FAILED three times (' . count($ids) . ' visit' . (count($ids) > 1 ? 's' : '') . ') - SimplyBook\'s own notification is the only copy the customer got');
    }
    return array('sent' => $sent, 'failed' => $failed, 'waiting' => count($groups) - count($picked));
}

// ---- best-effort Slack ping (send failures + daily summaries) - never blocks ----
/* " - Margaret Hall, Brian Webb and 3 more". Empty list -> empty string, so the
   caller's message reads exactly as before when there is nothing to name. */
function rv_name_list($names, $cap = 8) {
    $clean = array();
    foreach ((array)$names as $n) {
        $n = trim((string)$n);
        if ($n !== '') $clean[] = $n;
    }
    if (!$clean) return '';
    $extra = count($clean) - $cap;
    if ($extra > 0) $clean = array_slice($clean, 0, $cap);
    return ' - ' . implode(', ', $clean) . ($extra > 0 ? ' and ' . $extra . ' more' : '');
}

function rv_slack($text) {
    $f = __DIR__ . '/slack-webhook.php';
    if (!file_exists($f)) return;
    $SLACK_WEBHOOK = '';
    ob_start(); include $f; ob_end_clean();   // never echo the config file's contents
    if (empty($SLACK_WEBHOOK)) { $raw = (string)@file_get_contents($f); if (preg_match('#https://hooks\.slack\.com/\S+#', $raw, $m)) $SLACK_WEBHOOK = trim($m[0]); }
    if (empty($SLACK_WEBHOOK)) return;
    $ch = curl_init($SLACK_WEBHOOK);
    curl_setopt_array($ch, array(CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 6,
        CURLOPT_HTTPHEADER => array('Content-Type: application/json'),
        CURLOPT_POSTFIELDS => json_encode(array('text' => (string)$text))));
    @curl_exec($ch); curl_close($ch);
}
// Service-report lines go to the service reports channel beside the reports themselves (owner, 27 Sep 2026: one
// channel for service reports), through the Slack app - the same channel pcm_service_report_to_slack posts to. The
// webhook above (#365-job-tracker) only when the app is not set up or refuses, so a line is never lost.
function rv_slack_reports($text) {
    $lib = __DIR__ . '/pcm-slack-lib.php';
    if (!function_exists('slk_call') && file_exists($lib)) require_once $lib;   // functions only: safe inside a function
    if (function_exists('slk_ready') && slk_ready() && function_exists('slk_report_channel')) {
        $r = slk_call('chat.postMessage', array('channel' => slk_report_channel(), 'text' => (string)$text));
        if (!empty($r['ok'])) return;
    }
    rv_slack($text);
}

/* ==========================================================================
   BACKFILL - the customers the booking pipeline never reaches
   ========================================================================== */

function bf_subject() { return 'A small favour, if you have 30 seconds'; }

/* Deliberately DIFFERENT wording from the post-visit ask: these people may not
   have had a visit for months or years, so "thanks for booking us in recently"
   would be untrue. Unconditional ask, no incentive, no steering, no request for
   specific content and no mention of who attended (Google now bans both). */
function bf_body($first, $to = '', $salt = '') {
    global $RV_REVIEW_URL;
    return 'Hi ' . $first . ",\r\n\r\n"
    // NEVER call us a shop here: there is no walk-in premises, and a customer who
    // reads "shop" may turn up at a door that isn't there (see the premises truth).
    . "This is David and Steve at 365 Techies - the family-run team in\r\n"
    . "Bournemouth who've been looking after your computers.\r\n\r\n"
    . "We've never got round to asking, so here it is: would you leave us a\r\n"
    . "Google review? It takes about 30 seconds, we read every one, and it is\r\n"
    . "genuinely how other local people decide who to trust with their\r\n"
    . "computers:\r\n\r\n"
    . $RV_REVIEW_URL . "\r\n\r\n"
    . "Whatever you write is fine - honest is more useful to us than glowing.\r\n"
    . "And if something hasn't been right, please reply to this email or call\r\n"
    . "01202 775566 instead, and we'll put it straight.\r\n\r\n"
    . "Thanks for being a customer,\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n\r\n"
    . "(This is a one-off ask, not a newsletter. To hear nothing like this again,\r\n"
    . "reply \"no thanks\""
    . (($to !== '' && $salt !== '') ? " or click here:\r\n" . rv_unsub_url($to, $salt) . "\r\n" : ".\r\n")
    . ")\r\n";
}

/* Reads the customer database READ-ONLY and adds anyone eligible to the backfill
   ledger. Never writes to pcm-data.json. Field names are read defensively because
   this file must not assume the portal's exact schema; a customer we cannot read
   an email address for is simply skipped and counted. */
function bf_seed() {
    global $BF_EXCLUDE, $RV_ASK_COOLDOWN;
    $db_file = __DIR__ . '/pcm-data.json';
    $out = array('scanned' => 0, 'no_email' => 0, 'already' => 0, 'optout' => 0,
                 'reviewed' => 0, 'recent' => 0, 'excluded' => 0, 'added' => 0, 'by_segment' => array());
    if (!is_readable($db_file)) return array('error' => 'no_db') + $out;
    $raw = (string)@file_get_contents($db_file);
    if ($raw === '') return array('error' => 'db_empty') + $out;
    $db = json_decode($raw, true);
    // refuse-to-wipe's cousin: an unparseable DB must never look like "no customers"
    if (!is_array($db) || !isset($db['customers']) || !is_array($db['customers']))
        return array('error' => 'db_unreadable') + $out;

    list($lk, $q) = rvq_open();
    if (!$lk) return array('error' => 'locked') + $out;
    $excl = array();
    foreach ((array)$BF_EXCLUDE as $x) $excl[sha1(strtolower(trim($x)))] = true;

    foreach ($db['customers'] as $ckey => $c) {
        if (!is_array($c)) continue;
        $out['scanned']++;
        $em = '';
        foreach (array('email', 'em', 'contact_email', 'sb_email') as $f)
            if ($em === '' && !empty($c[$f]) && is_string($c[$f])) $em = strtolower(trim($c[$f]));
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) { $out['no_email']++; continue; }
        $eh = sha1($em);
        if (isset($excl[$eh]))                { $out['excluded']++; continue; }
        if (isset($q['optout'][$eh]))         { $out['optout']++;   continue; }
        if (isset($q['bf'][$ckey]))           { $out['already']++;  continue; }
        // already asked (by ANY route) inside the shared 14-day dedupe window
        if (isset($q['reviewed'][$eh]))       { $out['reviewed']++; continue; }
        if ((isset($q['last'][$eh]) ? $q['last'][$eh] : 0) > time() - $RV_ASK_COOLDOWN) { $out['recent']++; continue; }

        /* Segment. 'plan' means a current paying relationship - the group whose
           PECR "similar services" basis is unarguable. Read broadly rather than
           betting on one field name; anything else is 'catalogue'. */
        $seg = 'catalogue';
        $tier = isset($c['tier']) ? strtolower((string)$c['tier']) : '';
        if ($tier === 'pro' || !empty($c['plan']) || !empty($c['gc_subscription'])
            || !empty($c['subscription']) || !empty($c['dd_ref'])) $seg = 'plan';

        $nm = '';
        foreach (array('name', 'nm', 'customer', 'contact') as $f)
            if ($nm === '' && !empty($c[$f]) && is_string($c[$f])) $nm = $c[$f];

        $q['bf'][$ckey] = array('em' => $em, 'nm' => rv_clean_name($nm), 'seg' => $seg,
                                'st' => 'pending', 'ts' => time(), 'tries' => 0);
        $out['added']++;
        if (!isset($out['by_segment'][$seg])) $out['by_segment'][$seg] = 0;
        $out['by_segment'][$seg]++;
    }
    rvq_save($q);
    rvq_close($lk);
    return $out;
}

/* Sends the backfill, following rv_process()'s discipline exactly: pick under the
   lock, stamp a provisional dedupe, RELEASE the lock before SMTP, then transition.
   Returns what it did (or, while $BF_LIVE is false, what it would have done). */
function bf_process($cap = 0) {
    global $BF_LIVE, $BF_SEGMENTS, $BF_DAY_CAP, $BF_PLAN_MAX, $RV_LIVE, $RV_ASK_COOLDOWN;
    $h = (int)date('G');
    if (!defined('RV_ANY_HOUR') && ($h < 9 || $h >= 20)) return array('skip' => 'quiet_hours');   // RV_ANY_HOUR: defined by CLI tests only
    $cap = $cap > 0 ? $cap : 3;                       // per run; the day cap is the real brake
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['bf_ts']) ? $q['bf_ts'] : 0) > time() - 60) { rvq_close($lk); return array('skip' => 'ran_recently'); }
    $q['bf_ts'] = time();

    /* Segmentation plausibility rail (see $BF_PLAN_MAX). Counted from the ledger
       before anything is picked, so a wrong field-name guess stops here instead of
       in somebody's inbox. Warned at most twice a day - this runs 2-hourly. */
    $planN = 0;
    foreach ($q['bf'] as $e0) if ((isset($e0['seg']) ? $e0['seg'] : '') === 'plan') $planN++;
    if ($planN > (int)$BF_PLAN_MAX) {
        $warn = (isset($q['bf_warn_ts']) ? $q['bf_warn_ts'] : 0) < time() - 43200;
        if ($warn) $q['bf_warn_ts'] = time();
        rvq_save($q);
        rvq_close($lk);
        if ($warn) rv_slack('Review backfill HELD: ' . $planN . ' customers classified as "plan" but the'
            . ' expected figure is about 93. The segmentation field guess in bf_seed() is probably wrong,'
            . ' so nothing has been sent. Check pcm-data.json field names before raising $BF_PLAN_MAX.');
        return array('skip' => 'segment_implausible', 'plan_in_ledger' => $planN, 'max' => (int)$BF_PLAN_MAX);
    }

    $today = date('Y-m-d');
    foreach ($q['bf_day'] as $d => $n) if ($d < date('Y-m-d', time() - 2592000)) unset($q['bf_day'][$d]);
    $sentToday = isset($q['bf_day'][$today]) ? (int)$q['bf_day'][$today] : 0;
    $room = max(0, (int)$BF_DAY_CAP - $sentToday);

    $picked = array(); $batchEm = array(); $due = 0; $counts = array();
    foreach ($q['bf'] as $ckey => $e) {
        $st = isset($e['st']) ? $e['st'] : '';
        $retryable = ($st === 'sending' && (isset($e['snd_ts']) ? $e['snd_ts'] : 0) < time() - 600
                      && (isset($e['tries']) ? $e['tries'] : 0) < 3);
        if ($st !== 'pending' && !$retryable) continue;
        if ((isset($e['tries']) ? $e['tries'] : 0) >= 3) continue;
        $seg = isset($e['seg']) ? $e['seg'] : 'catalogue';
        if (!in_array($seg, (array)$BF_SEGMENTS, true)) continue;      // segment not enabled
        $em = isset($e['em']) ? $e['em'] : '';
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        $eh = sha1($em);
        if (isset($q['optout'][$eh])) continue;
        if (isset($q['reviewed'][$eh])) continue;                       // already left one
        if ((isset($q['last'][$eh]) ? $q['last'][$eh] : 0) > time() - $RV_ASK_COOLDOWN) continue;
        if (isset($batchEm[$eh])) continue;
        $due++;
        if (!isset($counts[$seg])) $counts[$seg] = 0;
        $counts[$seg]++;
        if ($BF_LIVE && $RV_LIVE && count($picked) < min($cap, $room)) {
            $q['bf'][$ckey]['st'] = 'sending';
            $q['bf'][$ckey]['snd_ts'] = time();
            $q['bf'][$ckey]['tries'] = (isset($e['tries']) ? $e['tries'] : 0) + 1;
            $prov = time();
            $q['last'][$eh] = $prov;
            $picked[$ckey] = array('em' => $em, 'nm' => isset($e['nm']) ? $e['nm'] : '', 'eh' => $eh, 'prov' => $prov);
            $batchEm[$eh] = true;
        }
    }
    rvq_save($q);
    rvq_close($lk);

    if (!$BF_LIVE || !$RV_LIVE) {
        // A census, not a send: this is what the backfill WOULD do today.
        return array('mode' => 'census', 'live' => false, 'eligible_now' => $due,
                     'by_segment' => $counts, 'segments_enabled' => (array)$BF_SEGMENTS,
                     'day_cap' => (int)$BF_DAY_CAP, 'sent_today' => $sentToday);
    }

    $sent = 0; $failed = 0; $who = array();
    foreach ($picked as $ckey => $p) {
        $ok = rv_send($p['em'], $p['nm'], 'backfill');
        if ($ok) $who[] = ($p['nm'] !== '' ? $p['nm'] : $p['em']);
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        if (isset($q2['bf'][$ckey]) && (isset($q2['bf'][$ckey]['st']) ? $q2['bf'][$ckey]['st'] : '') === 'sending') {
            if ($ok) {
                $q2['bf'][$ckey]['st'] = 'sent';
                $q2['bf'][$ckey]['sent_ts'] = time();
                $q2['last'][$p['eh']] = time();
                $d2 = date('Y-m-d');
                $q2['bf_day'][$d2] = (isset($q2['bf_day'][$d2]) ? (int)$q2['bf_day'][$d2] : 0) + 1;
                $sent++;
            } else {
                $q2['bf'][$ckey]['st'] = ((isset($q2['bf'][$ckey]['tries']) ? $q2['bf'][$ckey]['tries'] : 1) >= 3) ? 'failed' : 'pending';
                if ((isset($q2['last'][$p['eh']]) ? $q2['last'][$p['eh']] : 0) === $p['prov']) unset($q2['last'][$p['eh']]);
                $failed++;
            }
        }
        rvq_save($q2);
        rvq_close($lk2);
    }
    if ($sent > 0 || $failed > 0)
        rv_slack('Review backfill: ' . $sent . ' sent' . rv_name_list($who) . ', '
            . $failed . ' failed, ' . $due . ' still eligible.');
    return array('mode' => 'live', 'sent' => $sent, 'failed' => $failed, 'eligible_now' => $due,
                 'by_segment' => $counts, 'day_cap' => (int)$BF_DAY_CAP);
}

/* ==========================================================================
   "WE'RE NOW ON LINKEDIN" (see $LA_LIVE). Words owner-approved 25 Oct 2026
   (D:/claude/linkedin-2026-10-25/customer-email/LINKEDIN-EMAIL.md, home version;
   the handful of business customers get the recommendation ask from the owner
   personally). The referral lines are the service report's own panel, word for word.
   ========================================================================== */

function la_subject() { return "We're now on LinkedIn"; }
function la_body($first, $to = '', $salt = '') {
    return 'Hi ' . $first . ",\r\n\r\n"
    . "A quick one from David and Steve at 365 Techies.\r\n\r\n"
    . "We've started sharing short videos and tips on LinkedIn. First up: how to\r\n"
    . "check a computer in about 20 seconds with our free 365 PC Manager app, and\r\n"
    . "what our six-weekly service actually looks at.\r\n\r\n"
    . "If you use LinkedIn, we'd love you to follow us:\r\n"
    . rv_linkedin_url() . "\r\n\r\n"
    . "Not on LinkedIn? There's nothing you need to do. Everything that matters\r\n"
    . "about your computer still comes straight from us, as it always has.\r\n\r\n"
    . "And if you know someone who is battling their computer, we would love an\r\n"
    . "introduction: they get their first Computer Service & Health Check free, and\r\n"
    . "you get a month free on your support plan. Just pass on our number and ask\r\n"
    . "them to mention your name.\r\n\r\n"
    . "Thank you, as ever, for being with us.\r\n\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n\r\n"
    . "(You're getting this because you're a 365 Techies customer. To hear nothing\r\n"
    . "like this again, reply \"no thanks\""
    . (($to !== '' && $salt !== '') ? " or click here:\r\n" . rv_unsub_url($to, $salt) . "\r\n" : ".\r\n")
    . "It never affects your support.)\r\n";
}
/** HTML twin on the house shell. One button (the LinkedIn follow); the legal line is
    overridden because the default ("it is about the service you pay for") is untrue here. */
function la_body_html($first, $to = '', $salt = '') {
    $unsub = ($to !== '' && $salt !== '') ? rv_unsub_url($to, $salt) : '';
    return rv_html_shell(array(
        'title' => "We're now on LinkedIn",
        'eyebrow' => 'News from us',
        'heading' => "We're now on LinkedIn",
        'preview' => "Short tips and news from us - and nothing you need to do if you're not on it.",
        'blocks' => array(
            rv_h_p('Hi ' . rv_h($first) . ','),
            rv_h_p('A quick one from David and Steve at 365 Techies.'),
            rv_h_p('We&rsquo;ve started sharing short videos and tips on LinkedIn. First up: how to check a computer in about 20 seconds with our free <strong style="color:#0b1226;">365 PC Manager</strong> app, and what our six-weekly service actually looks at.'),
            rv_h_p('If you use LinkedIn, we&rsquo;d love you to follow us:'),
            rv_h_cta('Follow 365 Techies on LinkedIn', rv_linkedin_url()),
            '<div style="height:14px;line-height:14px;font-size:0;">&nbsp;</div>',
            rv_h_note('<strong style="color:#0b1226;">Not on LinkedIn?</strong> There&rsquo;s nothing you need to do. Everything that matters about your computer still comes straight from us, as it always has.'),
            rv_h_p('Thank you, as ever, for being with us.'),
        ),
        'after' => rv_h_referral(),
        'legal' => 'You are receiving this because you are a 365 Techies customer.',
        'footnote' => 'Don&rsquo;t want emails like this? '
            . ($unsub !== '' ? '<a href="' . rv_h($unsub) . '" style="color:#7c8aa5;">Unsubscribe</a>' : 'Reply &ldquo;no thanks&rdquo;')
            . ' &ndash; it never affects your support.',
    ));
}
function la_send($to, $nm) {
    // the test suite's stub, so its live-path checks never reach a real mail server
    if (isset($GLOBALS['LA_TEST_SEND']) && is_callable($GLOBALS['LA_TEST_SEND'])) return (bool)call_user_func($GLOBALS['LA_TEST_SEND'], $to, $nm);
    $sl = rv_salt();
    $f = rv_first($nm);
    return rv_send_raw($to, la_subject(), la_body($f, $to, $sl), '', '', la_body_html($f, $to, $sl));
}

/* Adds plan customers to the LinkedIn ledger, reading the customer database READ-ONLY,
   with bf_seed()'s defensive field reading and its 'plan' rule. Catalogue (no current
   plan) customers are counted and left out: this goes to the paying relationship only. */
function la_seed($dbFile = null) {
    global $LA_EXCLUDE, $LA_UNTIL;
    $out = array('scanned' => 0, 'no_email' => 0, 'already' => 0, 'optout' => 0,
                 'excluded' => 0, 'not_plan' => 0, 'added' => 0);
    if (time() >= (int)$LA_UNTIL) return array('skip' => 'campaign_over') + $out;
    $db_file = $dbFile !== null ? $dbFile : __DIR__ . '/pcm-data.json';
    if (!is_readable($db_file)) return array('error' => 'no_db') + $out;
    $raw = (string)@file_get_contents($db_file);
    if ($raw === '') return array('error' => 'db_empty') + $out;
    $db = json_decode($raw, true);
    if (!is_array($db) || !isset($db['customers']) || !is_array($db['customers']))
        return array('error' => 'db_unreadable') + $out;

    list($lk, $q) = rvq_open();
    if (!$lk) return array('error' => 'locked') + $out;
    $excl = array();
    foreach ((array)$LA_EXCLUDE as $x) $excl[sha1(strtolower(trim($x)))] = true;
    foreach ($db['customers'] as $ckey => $c) {
        if (!is_array($c)) continue;
        $out['scanned']++;
        $em = '';
        foreach (array('email', 'em', 'contact_email', 'sb_email') as $f)
            if ($em === '' && !empty($c[$f]) && is_string($c[$f])) $em = strtolower(trim($c[$f]));
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) { $out['no_email']++; continue; }
        $eh = sha1($em);
        if (isset($excl[$eh]))           { $out['excluded']++; continue; }
        if (isset($q['optout'][$eh]))    { $out['optout']++;   continue; }
        if (isset($q['la'][$ckey]))      { $out['already']++;  continue; }
        $tier = isset($c['tier']) ? strtolower((string)$c['tier']) : '';
        if (!($tier === 'pro' || !empty($c['plan']) || !empty($c['gc_subscription'])
              || !empty($c['subscription']) || !empty($c['dd_ref']))) { $out['not_plan']++; continue; }
        $nm = '';
        foreach (array('name', 'nm', 'customer', 'contact') as $f)
            if ($nm === '' && !empty($c[$f]) && is_string($c[$f])) $nm = $c[$f];
        $q['la'][$ckey] = array('em' => $em, 'nm' => rv_clean_name($nm), 'st' => 'pending', 'ts' => time(), 'tries' => 0);
        $out['added']++;
    }
    rvq_save($q);
    rvq_close($lk);
    return $out;
}

/* Sends the LinkedIn email with bf_process()'s discipline: pick under the lock, RELEASE
   it before SMTP, then transition. One email per ADDRESS, ever (two customer records can
   share one inbox). While $LA_LIVE is false it only reports what it would do. */
function la_process($cap = 0) {
    global $LA_LIVE, $LA_DAY_CAP, $LA_PLAN_MAX, $LA_UNTIL, $RV_LIVE;
    $h = (int)date('G');
    if ($h < 9 || $h >= 20) return array('skip' => 'quiet_hours');
    if (time() >= (int)$LA_UNTIL) return array('skip' => 'campaign_over');
    $cap = $cap > 0 ? $cap : 3;
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['la_ts']) ? $q['la_ts'] : 0) > time() - 60) { rvq_close($lk); return array('skip' => 'ran_recently'); }
    $q['la_ts'] = time();

    // the backfill's plausibility rail: far more "plan" customers than we have means the field guess is wrong
    if (count($q['la']) > (int)$LA_PLAN_MAX) {
        $warn = (isset($q['la_warn_ts']) ? $q['la_warn_ts'] : 0) < time() - 43200;
        if ($warn) $q['la_warn_ts'] = time();
        rvq_save($q);
        rvq_close($lk);
        if ($warn) rv_slack('LinkedIn email HELD: ' . count($q['la']) . ' customers classified as "plan" but the expected'
            . ' figure is about 85-93. The plan guess in la_seed() is probably wrong, so nothing has been sent.');
        return array('skip' => 'segment_implausible', 'in_ledger' => count($q['la']), 'max' => (int)$LA_PLAN_MAX);
    }

    $today = date('Y-m-d');
    foreach ($q['la_day'] as $d => $n) if ($d < date('Y-m-d', time() - 2592000)) unset($q['la_day'][$d]);
    $sentToday = isset($q['la_day'][$today]) ? (int)$q['la_day'][$today] : 0;
    $room = max(0, (int)$LA_DAY_CAP - $sentToday);
    $sentEh = array();
    foreach ($q['la'] as $e0) if ((isset($e0['st']) ? $e0['st'] : '') === 'sent' && !empty($e0['em'])) $sentEh[sha1($e0['em'])] = true;

    $picked = array(); $batchEm = array(); $due = 0;
    foreach ($q['la'] as $ckey => $e) {
        $st = isset($e['st']) ? $e['st'] : '';
        $retryable = ($st === 'sending' && (isset($e['snd_ts']) ? $e['snd_ts'] : 0) < time() - 600
                      && (isset($e['tries']) ? $e['tries'] : 0) < 3);
        if ($st !== 'pending' && !$retryable) continue;
        if ((isset($e['tries']) ? $e['tries'] : 0) >= 3) continue;
        $em = isset($e['em']) ? $e['em'] : '';
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        $eh = sha1($em);
        if (isset($q['optout'][$eh]) || isset($sentEh[$eh]) || isset($batchEm[$eh])) continue;
        $batchEm[$eh] = true;   // counted once per INBOX, picked or not, so the census matches what would really be sent
        $due++;
        if ($LA_LIVE && $RV_LIVE && count($picked) < min($cap, $room)) {
            $q['la'][$ckey]['st'] = 'sending';
            $q['la'][$ckey]['snd_ts'] = time();
            $q['la'][$ckey]['tries'] = (isset($e['tries']) ? $e['tries'] : 0) + 1;
            $picked[$ckey] = array('em' => $em, 'nm' => isset($e['nm']) ? $e['nm'] : '');
        }
    }
    rvq_save($q);
    rvq_close($lk);
    if (!$LA_LIVE || !$RV_LIVE)
        return array('mode' => 'census', 'live' => false, 'eligible_now' => $due, 'day_cap' => (int)$LA_DAY_CAP, 'sent_today' => $sentToday);

    $sent = 0; $failed = 0; $who = array();
    foreach ($picked as $ckey => $p) {
        $ok = la_send($p['em'], $p['nm']);
        if ($ok) $who[] = ($p['nm'] !== '' ? $p['nm'] : $p['em']);
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        if (isset($q2['la'][$ckey]) && (isset($q2['la'][$ckey]['st']) ? $q2['la'][$ckey]['st'] : '') === 'sending') {
            if ($ok) {
                $q2['la'][$ckey]['st'] = 'sent';
                $q2['la'][$ckey]['sent_ts'] = time();
                $d2 = date('Y-m-d');
                $q2['la_day'][$d2] = (isset($q2['la_day'][$d2]) ? (int)$q2['la_day'][$d2] : 0) + 1;
                $sent++;
            } else {
                $q2['la'][$ckey]['st'] = ((isset($q2['la'][$ckey]['tries']) ? $q2['la'][$ckey]['tries'] : 1) >= 3) ? 'failed' : 'pending';
                $failed++;
            }
        }
        rvq_save($q2);
        rvq_close($lk2);
    }
    if ($sent > 0 || $failed > 0)
        rv_slack('LinkedIn email: ' . $sent . ' sent' . rv_name_list($who) . ', ' . $failed . ' failed, ' . max(0, $due - $sent) . ' still to go.');
    return array('mode' => 'live', 'sent' => $sent, 'failed' => $failed, 'eligible_now' => $due, 'day_cap' => (int)$LA_DAY_CAP);
}

/* ==========================================================================
   "WOULD YOU RATE 365 PC MANAGER?" (see $MSR_LIVE). Words from the draft the owner
   approved on 1 Nov 2026, with "A small favour" dropped from the subject (we never
   use "small"). One button, to our own ?rate page: email programs strip the Store's
   ms-windows-store: links, and that page also tells a phone or iPad reader to open it
   on their PC. No referral panel: one ask per email.
   ========================================================================== */

function msr_rate_url() { return 'https://365techies.co.uk/api/pcm-review.php?rate=1'; }
function msr_store_uri() { return 'ms-windows-store://review/?ProductId=' . $GLOBALS['MSR_STORE_ID']; }
function msr_web_url() { return 'https://apps.microsoft.com/detail/' . $GLOBALS['MSR_STORE_ID']; }
function msr_subject() { return 'Would you rate 365 PC Manager?'; }
function msr_body($first, $to = '', $salt = '') {
    return 'Hi ' . $first . ",\r\n\r\n"
    . "A quick one from David and Steve at 365 Techies.\r\n\r\n"
    . "Your computer runs our free 365 PC Manager. It's what sends us your PC's\r\n"
    . "health reports, so we can spot problems before they bite. It's now on the\r\n"
    . "Microsoft Store, and honest reviews help other people find it.\r\n\r\n"
    . "If you have a minute, open this on your Windows computer:\r\n"
    . msr_rate_url() . "\r\n\r\n"
    . "The Store may ask you to sign in with your Microsoft account. If you're not\r\n"
    . "sure of yours, don't worry, just skip it. Whatever you think of it, good or\r\n"
    . "bad, we'd like to hear, and you can simply reply to this email.\r\n\r\n"
    . "Thank you, as ever, for being with us.\r\n\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n\r\n"
    . "(You're getting this because you're a 365 Techies customer. To hear nothing\r\n"
    . "like this again, reply \"no thanks\""
    . (($to !== '' && $salt !== '') ? " or click here:\r\n" . rv_unsub_url($to, $salt) . "\r\n" : ".\r\n")
    . "It never affects your support.)\r\n";
}
/** HTML twin on the house shell: one button (to our ?rate page) and the marketing legal line. */
function msr_body_html($first, $to = '', $salt = '') {
    $unsub = ($to !== '' && $salt !== '') ? rv_unsub_url($to, $salt) : '';
    return rv_html_shell(array(
        'title' => 'Would you rate 365 PC Manager?',
        'eyebrow' => 'A favour to ask',
        'heading' => 'Would you rate 365 PC Manager?',
        'preview' => "Honest reviews on the Microsoft Store help other people find it. Good or bad, we'd like to hear.",
        'blocks' => array(
            rv_h_p('Hi ' . rv_h($first) . ','),
            rv_h_p('A quick one from David and Steve at 365 Techies.'),
            rv_h_p('Your computer runs our free <strong style="color:#0b1226;">365 PC Manager</strong>. It&rsquo;s what sends us your PC&rsquo;s health reports, so we can spot problems before they bite. It&rsquo;s now on the Microsoft Store, and honest reviews help other people find it.'),
            rv_h_p('If you have a minute, open this on your Windows computer:'),
            rv_h_cta('Rate 365 PC Manager', msr_rate_url()),
            '<div style="height:14px;line-height:14px;font-size:0;">&nbsp;</div>',
            rv_h_note('The Store may ask you to sign in with your Microsoft account. <strong style="color:#0b1226;">If you&rsquo;re not sure of yours, don&rsquo;t worry, just skip it.</strong>'),
            rv_h_p('Whatever you think of it, good or bad, we&rsquo;d like to hear, and you can simply reply to this email.'),
            rv_h_p('Thank you, as ever, for being with us.'),
        ),
        'legal' => 'You are receiving this because you are a 365 Techies customer.',
        'footnote' => 'Don&rsquo;t want emails like this? '
            . ($unsub !== '' ? '<a href="' . rv_h($unsub) . '" style="color:#7c8aa5;">Unsubscribe</a>' : 'Reply &ldquo;no thanks&rdquo;')
            . ' &ndash; it never affects your support.',
    ));
}
function msr_send($to, $nm) {
    // the test suite's stub, so its live-path checks never reach a real mail server
    if (isset($GLOBALS['MSR_TEST_SEND']) && is_callable($GLOBALS['MSR_TEST_SEND'])) return (bool)call_user_func($GLOBALS['MSR_TEST_SEND'], $to, $nm);
    $sl = rv_salt();
    $f = rv_first($nm);
    return rv_send_raw($to, msr_subject(), msr_body($f, $to, $sl), '', '', msr_body_html($f, $to, $sl));
}

/** The ?rate page the email's button opens. Fixed words, no script, writes nothing. */
function msr_landing_html() {
    return '<!doctype html><html lang="en"><head><meta charset="utf-8">'
       . '<meta name="viewport" content="width=device-width,initial-scale=1">'
       . '<meta name="robots" content="noindex,nofollow"><title>Rate 365 PC Manager - 365 Techies</title>'
       . '<style>body{font:17px/1.6 system-ui,-apple-system,"Segoe UI",Arial,sans-serif;'
       . 'background:#070d22;color:#eaf4ff;max-width:34rem;margin:0 auto;padding:2.5rem 1.2rem}'
       . 'a{color:#6cc4f5}.btn{display:inline-block;font-weight:700;background:#1d97e3;color:#fff;text-decoration:none;'
       . 'border-radius:9px;padding:.85rem 1.5rem;margin:.2rem 0 .6rem}'
       . '.note{background:#10204a;border-left:4px solid #1d97e3;border-radius:0 8px 8px 0;padding:.8rem 1rem}</style></head><body>'
       . '<h1>Rate 365 PC Manager</h1>'
       . '<p>Thank you for taking a minute. Press the button and the Microsoft Store opens at the review form for 365 PC Manager.</p>'
       . '<p><a class="btn" href="' . rv_h(msr_store_uri()) . '">Open the review form</a></p>'
       . '<p>If your browser asks whether to open the Microsoft Store, choose <strong>Open</strong>. Then pick the stars, write a line if you like, '
       . 'and press Submit. Good or bad, an honest review is what helps.</p>'
       . '<p class="note"><strong>On a phone, iPad or Mac?</strong> This needs your Windows computer. Open the email again on the PC that has '
       . '365 PC Manager, and press the button there.</p>'
       . '<p class="note">The Store may ask you to sign in with your Microsoft account. If you&rsquo;re not sure of yours, don&rsquo;t worry: '
       . 'just close it. There&rsquo;s nothing else you need to do.</p>'
       . '<p>Button not working? Open the Microsoft Store from the Start menu, search for <strong>365 PC Manager</strong>, and scroll down to '
       . 'Ratings and reviews. Or see it on the web: <a href="' . rv_h(msr_web_url()) . '">365 PC Manager on the Microsoft Store</a>.</p>'
       . '<p style="margin-top:2rem"><a href="https://365techies.co.uk/">365techies.co.uk</a> &middot; 01202 775566</p>'
       . '</body></html>';
}

/** Does this customer use PC Manager? One of their linked computers checked in within $MSR_SEEN_DAYS.
    Stricter than sr_active_pcs(): a computer with no check-in date does not count here. */
function msr_uses_pcm($cust) {
    $since = time() - 86400 * (int)$GLOBALS['MSR_SEEN_DAYS'];
    foreach ((is_array($cust) && isset($cust['machines']) && is_array($cust['machines']) ? $cust['machines'] : array()) as $m) {
        if (!is_array($m) || empty($m['seen'])) continue;
        $seen = strtotime((string)$m['seen'] . ' UTC');
        if ($seen !== false && $seen > $since) return true;
    }
    return false;
}

/* Adds every customer who uses PC Manager to the Store review ledger, reading the customer
   database READ-ONLY with la_seed()'s field reading. On a plan or not makes no difference:
   the ask is about the app, so it goes to everyone who runs it. */
function msr_seed($dbFile = null) {
    global $MSR_EXCLUDE, $MSR_UNTIL;
    $out = array('scanned' => 0, 'no_email' => 0, 'already' => 0, 'optout' => 0,
                 'excluded' => 0, 'no_pcm' => 0, 'added' => 0);
    if (time() >= (int)$MSR_UNTIL) return array('skip' => 'campaign_over') + $out;
    $db_file = $dbFile !== null ? $dbFile : __DIR__ . '/pcm-data.json';
    if (!is_readable($db_file)) return array('error' => 'no_db') + $out;
    $raw = (string)@file_get_contents($db_file);
    if ($raw === '') return array('error' => 'db_empty') + $out;
    $db = json_decode($raw, true);
    if (!is_array($db) || !isset($db['customers']) || !is_array($db['customers']))
        return array('error' => 'db_unreadable') + $out;

    list($lk, $q) = rvq_open();
    if (!$lk) return array('error' => 'locked') + $out;
    $excl = array();
    foreach ((array)$MSR_EXCLUDE as $x) $excl[sha1(strtolower(trim($x)))] = true;
    foreach ($db['customers'] as $ckey => $c) {
        if (!is_array($c)) continue;
        $out['scanned']++;
        $em = '';
        foreach (array('email', 'em', 'contact_email', 'sb_email') as $f)
            if ($em === '' && !empty($c[$f]) && is_string($c[$f])) $em = strtolower(trim($c[$f]));
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) { $out['no_email']++; continue; }
        $eh = sha1($em);
        if (isset($excl[$eh]))           { $out['excluded']++; continue; }
        if (isset($q['optout'][$eh]))    { $out['optout']++;   continue; }
        if (isset($q['msr'][$ckey]))     { $out['already']++;  continue; }
        if (!msr_uses_pcm($c))           { $out['no_pcm']++;   continue; }
        $nm = '';
        foreach (array('name', 'nm', 'customer', 'contact') as $f)
            if ($nm === '' && !empty($c[$f]) && is_string($c[$f])) $nm = $c[$f];
        $q['msr'][$ckey] = array('em' => $em, 'nm' => rv_clean_name($nm), 'st' => 'pending', 'ts' => time(), 'tries' => 0);
        $out['added']++;
    }
    rvq_save($q);
    rvq_close($lk);
    return $out;
}

/* Sends the Store review ask with la_process()'s discipline (pick under the lock, release it
   before SMTP, then transition; one email per ADDRESS, ever), plus its two rails: nothing
   before $MSR_FROM, and never within $MSR_GAP of the LinkedIn email reaching the same inbox
   (an inbox still waiting for its LinkedIn email waits for that first). A census while off. */
function msr_process($cap = 0) {
    global $MSR_LIVE, $MSR_DAY_CAP, $MSR_MAX, $MSR_FROM, $MSR_UNTIL, $MSR_GAP, $RV_LIVE, $LA_LIVE, $LA_UNTIL;
    $h = (int)date('G');
    if ($h < 9 || $h >= 20) return array('skip' => 'quiet_hours');
    if (time() >= (int)$MSR_UNTIL) return array('skip' => 'campaign_over');
    $cap = $cap > 0 ? $cap : 3;
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['msr_ts']) ? $q['msr_ts'] : 0) > time() - 60) { rvq_close($lk); return array('skip' => 'ran_recently'); }
    $q['msr_ts'] = time();

    // la_process()'s plausibility rail: far more PC Manager users than we have means the field guess is wrong
    if (count($q['msr']) > (int)$MSR_MAX) {
        $warn = (isset($q['msr_warn_ts']) ? $q['msr_warn_ts'] : 0) < time() - 43200;
        if ($warn) $q['msr_warn_ts'] = time();
        rvq_save($q);
        rvq_close($lk);
        if ($warn) rv_slack('Store review email HELD: ' . count($q['msr']) . ' customers counted as using PC Manager, more than the '
            . (int)$MSR_MAX . ' that is plausible. msr_uses_pcm() is probably reading the wrong field, so nothing has been sent.');
        return array('skip' => 'segment_implausible', 'in_ledger' => count($q['msr']), 'max' => (int)$MSR_MAX);
    }

    // the LinkedIn email, per INBOX: when it went, or that it is still to come while that campaign runs
    $laSent = array(); $laWaiting = array();
    $laRunning = !empty($LA_LIVE) && time() < (int)$LA_UNTIL;
    foreach ($q['la'] as $e0) {
        if (!is_array($e0) || empty($e0['em'])) continue;
        $eh0 = sha1($e0['em']);
        $st0 = isset($e0['st']) ? $e0['st'] : '';
        if ($st0 === 'sent') $laSent[$eh0] = max(isset($laSent[$eh0]) ? $laSent[$eh0] : 0, (int)(isset($e0['sent_ts']) ? $e0['sent_ts'] : 0));
        elseif ($laRunning && ($st0 === 'pending' || $st0 === 'sending')) $laWaiting[$eh0] = true;
    }
    // a second record sharing an inbox that already had it stays 'pending' for ever (la_process skips it), so it never holds anyone
    foreach ($laWaiting as $eh0 => $x) if (isset($laSent[$eh0])) unset($laWaiting[$eh0]);

    $today = date('Y-m-d');
    foreach ($q['msr_day'] as $d => $n) if ($d < date('Y-m-d', time() - 2592000)) unset($q['msr_day'][$d]);
    $sentToday = isset($q['msr_day'][$today]) ? (int)$q['msr_day'][$today] : 0;
    $room = max(0, (int)$MSR_DAY_CAP - $sentToday);
    $started = time() >= (int)$MSR_FROM;
    $sentEh = array();
    foreach ($q['msr'] as $e0) if ((isset($e0['st']) ? $e0['st'] : '') === 'sent' && !empty($e0['em'])) $sentEh[sha1($e0['em'])] = true;

    $picked = array(); $batchEm = array(); $due = 0; $held = 0;
    foreach ($q['msr'] as $ckey => $e) {
        $st = isset($e['st']) ? $e['st'] : '';
        $retryable = ($st === 'sending' && (isset($e['snd_ts']) ? $e['snd_ts'] : 0) < time() - 600
                      && (isset($e['tries']) ? $e['tries'] : 0) < 3);
        if ($st !== 'pending' && !$retryable) continue;
        if ((isset($e['tries']) ? $e['tries'] : 0) >= 3) continue;
        $em = isset($e['em']) ? $e['em'] : '';
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        $eh = sha1($em);
        if (isset($q['optout'][$eh]) || isset($sentEh[$eh]) || isset($batchEm[$eh])) continue;
        $batchEm[$eh] = true;   // counted once per INBOX, picked or not, so the census matches what would really be sent
        if (isset($laWaiting[$eh]) || (isset($laSent[$eh]) && $laSent[$eh] > time() - (int)$MSR_GAP)) { $held++; continue; }
        $due++;
        if ($MSR_LIVE && $RV_LIVE && $started && count($picked) < min($cap, $room)) {
            $q['msr'][$ckey]['st'] = 'sending';
            $q['msr'][$ckey]['snd_ts'] = time();
            $q['msr'][$ckey]['tries'] = (isset($e['tries']) ? $e['tries'] : 0) + 1;
            $picked[$ckey] = array('em' => $em, 'nm' => isset($e['nm']) ? $e['nm'] : '');
        }
    }
    rvq_save($q);
    rvq_close($lk);
    if (!$MSR_LIVE || !$RV_LIVE || !$started)
        return array('mode' => 'census', 'live' => (bool)($MSR_LIVE && $RV_LIVE), 'starts' => gmdate('Y-m-d', (int)$MSR_FROM),
                     'eligible_now' => $due, 'held_for_linkedin' => $held, 'day_cap' => (int)$MSR_DAY_CAP, 'sent_today' => $sentToday);

    $sent = 0; $failed = 0; $who = array();
    foreach ($picked as $ckey => $p) {
        $ok = msr_send($p['em'], $p['nm']);
        if ($ok) $who[] = ($p['nm'] !== '' ? $p['nm'] : $p['em']);
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        if (isset($q2['msr'][$ckey]) && (isset($q2['msr'][$ckey]['st']) ? $q2['msr'][$ckey]['st'] : '') === 'sending') {
            if ($ok) {
                $q2['msr'][$ckey]['st'] = 'sent';
                $q2['msr'][$ckey]['sent_ts'] = time();
                $d2 = date('Y-m-d');
                $q2['msr_day'][$d2] = (isset($q2['msr_day'][$d2]) ? (int)$q2['msr_day'][$d2] : 0) + 1;
                $sent++;
            } else {
                $q2['msr'][$ckey]['st'] = ((isset($q2['msr'][$ckey]['tries']) ? $q2['msr'][$ckey]['tries'] : 1) >= 3) ? 'failed' : 'pending';
                $failed++;
            }
        }
        rvq_save($q2);
        rvq_close($lk2);
    }
    if ($sent > 0 || $failed > 0)
        rv_slack('Store review email: ' . $sent . ' sent' . rv_name_list($who) . ', ' . $failed . ' failed, ' . max(0, $due - $sent) . ' still to go'
            . ($held > 0 ? ' (and ' . $held . ' waiting a fortnight after their LinkedIn email)' : '') . '.');
    return array('mode' => 'live', 'sent' => $sent, 'failed' => $failed, 'eligible_now' => $due, 'held_for_linkedin' => $held,
                 'day_cap' => (int)$MSR_DAY_CAP);
}

// ---- transport: authenticated SMTP if api/pcm-smtp.php is configured, else mail().
// Same minimal implicit-TLS client as the portal sign-in codes (port 465 only).
/* $meta carries the facts about the visit itself (sv = service, bs = start) for
   the 'done' record. Optional and trailing, so every existing caller is
   unchanged; an email with no facts simply omits that block. */
function rv_send($to, $first, $kind = 'review', $meta = array()) {
    $subject = ($kind === 'done') ? dn_subject() : rv_subject();
    if ($kind === 'backfill') {
        $sl = rv_salt();
        return rv_send_raw($to, bf_subject(), bf_body(rv_first($first), $to, $sl));
    }
    $f = rv_first($first);
    if ($kind === 'done') {
        $sv = isset($meta['sv']) ? (string)$meta['sv'] : '';
        $ts = isset($meta['bs']) ? (int)$meta['bs'] : 0;
        return rv_send_raw($to, $subject, dn_body($f, $sv, $ts), '', '', dn_body_html($f, $sv, $ts));
    }
    $salt = rv_salt();
    return rv_send_raw($to, $subject, rv_body($f, $to, $salt), '', '', rv_body_html($f, $to, $salt));
}
// generic transport; optional .ics calendar attachment via multipart/mixed
// $html is OPTIONAL and trailing, so every existing caller is byte-identical: they pass
// no $html, fall through to the plain-text branch below, and nothing about their send
// changes. Only the welcome email uses it. The HTML part is base64'd because SMTP caps
// a line at 998 chars (RFC 5321) and hand-written HTML blows straight through that.
/** The message body and its Content-Type: the text, the HTML and a calendar file in the right nesting. Pure, so the
 *  structure is tested without sending anything. */
function rv_mime($body, $icsName = '', $icsData = '', $html = '', $attType = '') {
    if ($icsData !== '' && $attType !== '') {
        /* 3 Nov 2026: any other file (the payment thank-you's PDF receipt), base64'd under its own type:
           mixed { alternative { text, HTML } (or the text alone), file }. */
        $bnd = 'b365' . bin2hex(random_bytes(8)); $alt = 'a365' . bin2hex(random_bytes(8));
        $ctype = 'Content-Type: multipart/mixed; boundary="' . $bnd . '"';
        $fn = preg_replace('/[^A-Za-z0-9._-]/', '', (string)$icsName);
        $payload = '--' . $bnd . "\r\n"
                 . ($html !== ''
                    ? 'Content-Type: multipart/alternative; boundary="' . $alt . "\"\r\n\r\n"
                      . '--' . $alt . "\r\nContent-Type: text/plain; charset=UTF-8\r\n\r\n" . $body
                      . "\r\n--" . $alt . "\r\nContent-Type: text/html; charset=UTF-8\r\n"
                      . "Content-Transfer-Encoding: base64\r\n\r\n"
                      . chunk_split(base64_encode($html), 76, "\r\n")
                      . '--' . $alt . "--\r\n"
                    : "Content-Type: text/plain; charset=UTF-8\r\n\r\n" . $body . "\r\n")
                 . '--' . $bnd . "\r\nContent-Type: " . $attType . '; name="' . $fn . '"' . "\r\n"
                 . "Content-Transfer-Encoding: base64\r\n"
                 . 'Content-Disposition: attachment; filename="' . $fn . '"' . "\r\n\r\n"
                 . chunk_split(base64_encode($icsData), 76, "\r\n")
                 . '--' . $bnd . "--\r\n";
    } elseif ($icsData !== '' && $html !== '') {
        /* 27 Oct 2026: the booking emails carry a calendar file AND the house HTML, so: mixed { alternative
           { text, HTML }, calendar }. The branch below used to drop the HTML whenever a calendar was attached,
           which is why our confirmations were plain text while every other email was designed. */
        $bnd = 'b365' . bin2hex(random_bytes(8)); $alt = 'a365' . bin2hex(random_bytes(8));
        $ctype = 'Content-Type: multipart/mixed; boundary="' . $bnd . '"';
        $payload = '--' . $bnd . "\r\nContent-Type: multipart/alternative; boundary=\"" . $alt . "\"\r\n\r\n"
                 . '--' . $alt . "\r\nContent-Type: text/plain; charset=UTF-8\r\n\r\n" . $body
                 . "\r\n--" . $alt . "\r\nContent-Type: text/html; charset=UTF-8\r\n"
                 . "Content-Transfer-Encoding: base64\r\n\r\n"
                 . chunk_split(base64_encode($html), 76, "\r\n")
                 . '--' . $alt . "--\r\n"
                 . '--' . $bnd . "\r\nContent-Type: text/calendar; charset=UTF-8; method=PUBLISH\r\n"
                 . 'Content-Disposition: attachment; filename="' . $icsName . '"' . "\r\n\r\n" . $icsData
                 . "\r\n--" . $bnd . "--\r\n";
    } elseif ($icsData !== '') {
        $bnd = 'b365' . bin2hex(random_bytes(8));
        $ctype = 'Content-Type: multipart/mixed; boundary="' . $bnd . '"';
        $payload = '--' . $bnd . "\r\nContent-Type: text/plain; charset=UTF-8\r\n\r\n" . $body
                 . "\r\n--" . $bnd . "\r\nContent-Type: text/calendar; charset=UTF-8; method=PUBLISH\r\n"
                 . 'Content-Disposition: attachment; filename="' . $icsName . '"' . "\r\n\r\n" . $icsData
                 . "\r\n--" . $bnd . "--\r\n";
    } elseif ($html !== '') {
        // multipart/alternative: text first, HTML second. Order matters - a client shows
        // the LAST part it understands, so text-only clients keep the readable version.
        $bnd = 'a365' . bin2hex(random_bytes(8));
        $ctype = 'Content-Type: multipart/alternative; boundary="' . $bnd . '"';
        $payload = '--' . $bnd . "\r\nContent-Type: text/plain; charset=UTF-8\r\n\r\n" . $body
                 . "\r\n--" . $bnd . "\r\nContent-Type: text/html; charset=UTF-8\r\n"
                 . "Content-Transfer-Encoding: base64\r\n\r\n"
                 . chunk_split(base64_encode($html), 76, "\r\n")   // already ends in CRLF
                 . '--' . $bnd . "--\r\n";
    } else { $ctype = 'Content-Type: text/plain; charset=UTF-8'; $payload = $body; }
    return array($ctype, $payload);
}
function rv_send_raw($to, $subject, $body, $icsName = '', $icsData = '', $html = '', $attType = '') {
    $to = strtolower(trim((string)$to));
    if (!filter_var($to, FILTER_VALIDATE_EMAIL)) return false;
    list($ctype, $payload) = rv_mime($body, $icsName, $icsData, $html, $attType);
    $cfg = __DIR__ . '/pcm-smtp.php';
    if (is_readable($cfg)) {
        include $cfg;
        if (!empty($SMTP_HOST) && !empty($SMTP_USER) && !empty($SMTP_PASS)) {
            $env = !empty($SMTP_FROM) ? $SMTP_FROM : $SMTP_USER;   // envelope sender
            $port = !empty($SMTP_PORT) ? intval($SMTP_PORT) : 465;
            $fp = @stream_socket_client('ssl://' . $SMTP_HOST . ':' . $port, $en, $es, 8);
            if ($fp) {
                stream_set_timeout($fp, 10);
                $dead = false;
                $say = function($cmd) use ($fp, &$dead) {
                    if ($dead) return '';
                    if ($cmd !== null) fwrite($fp, $cmd . "\r\n");
                    $line = ''; $n = 0;
                    while (($l = fgets($fp, 512)) !== false) {
                        $md = stream_get_meta_data($fp);
                        if (!empty($md['timed_out'])) { $dead = true; return ''; }
                        $line = $l;
                        if (strlen($l) < 4 || $l[3] !== '-') break;
                        if (++$n > 50) break;
                    }
                    $md = stream_get_meta_data($fp);
                    if (!empty($md['timed_out'])) { $dead = true; return ''; }
                    return $line;
                };
                $ok = true;
                $say(null);
                $ok = $ok && strpos($say('EHLO 365techies.co.uk'), '250') === 0;
                $ok = $ok && strpos($say('AUTH LOGIN'), '334') === 0;
                $ok = $ok && strpos($say(base64_encode($SMTP_USER)), '334') === 0;
                $ok = $ok && strpos($say(base64_encode($SMTP_PASS)), '235') === 0;
                $ok = $ok && strpos($say('MAIL FROM:<' . $env . '>'), '250') === 0;
                $ok = $ok && strpos($say('RCPT TO:<' . $to . '>'), '250') === 0;
                $ok = $ok && strpos($say('DATA'), '354') === 0;
                if ($ok) {
                    $msg = 'Date: ' . date('r') . "\r\n"
                         . 'Message-ID: <' . bin2hex(random_bytes(8)) . '.' . time() . "@365techies.co.uk>\r\n"
                         . 'From: 365 Techies <info@365techies.co.uk>' . "\r\n"
                         . 'Reply-To: 365 Techies <info@365techies.co.uk>' . "\r\n"
                         . 'To: <' . $to . ">\r\n"
                         . 'Subject: ' . $subject . "\r\n"
                         . "MIME-Version: 1.0\r\n" . $ctype . "\r\n\r\n"
                         . preg_replace('/^\./m', '..', $payload) . "\r\n.";   // dot-stuffing per RFC 5321
                    $ok = strpos($say($msg), '250') === 0;
                }
                if (!$dead) @fwrite($fp, "QUIT\r\n");
                fclose($fp);
                if ($ok) {   // 7 Oct 2026: the portal's Sent emails (pcm-sentlog-lib.php), after the send
                    try { if (is_readable(__DIR__ . '/pcm-sentlog-lib.php')) { require_once __DIR__ . '/pcm-sentlog-lib.php'; sentlog_add($to, $subject, $body, 'website'); } } catch (Throwable $e) { }
                    return true;
                }
            }
        }
    }
    // -f pins the ENVELOPE sender to our domain: without it Return-Path defaults to
    // the hosting account, SPF authenticates the wrong domain, and DMARC alignment
    // then hangs entirely on DKIM.
    $hdr = "From: 365 Techies <info@365techies.co.uk>\r\nReply-To: info@365techies.co.uk\r\nMIME-Version: 1.0\r\n" . $ctype;
    $sent = @mail($to, $subject, $payload, $hdr, '-finfo@365techies.co.uk');
    if ($sent) { try { if (is_readable(__DIR__ . '/pcm-sentlog-lib.php')) { require_once __DIR__ . '/pcm-sentlog-lib.php'; sentlog_add($to, $subject, $body, 'website'); } } catch (Throwable $e) { } }
    return $sent;
}

/* =====================================================================
   PORTAL WELCOME EMAIL
   ---------------------------------------------------------------------
   Fires ONCE, the first time a customer is signed in to their portal -
   which in practice is Steve or David sitting with them, setting it up
   and dropping a bookmark in their browser. The email is the thing they
   still have next week when they have forgotten where it lives.

   Why triggered rather than a mass send: it drips instead of bursting
   (kind to sending reputation), it lands at the one moment the customer
   actually cares, and every send is genuinely transactional - it is
   about an account they just watched being set up. No marketing consent
   question to answer, provided it carries no offer. Keep it that way.

   Deliberately NOT wired to the staff "view as customer" session
   (pcm-booking.php action=viewas), which mints a websession for OUR
   convenience. Welcoming a customer because a technician looked at
   their account would be both wrong and confusing.

   Once-only is guaranteed twice over:
     1. $c['welcomed'] on the customer record (pcm-booking.php) - durable,
        survives anything that happens to this queue.
     2. isset($q['wc'][$key]) here - catches a double-fire inside one
        request before the record is saved.
   ===================================================================== */

$WC_LIVE  = true;   // LIVE 2026-07-28. Held in safe mode until an external-mailbox test
                    // proved the authentication actually aligns - a copy to our own
                    // domain cannot show this. Gmail, 28 Jul 2026, 14s delivery:
                    // SPF PASS (185.56.87.2), DKIM PASS *signed as 365techies.co.uk*
                    // (so DMARC aligns rather than merely passing), DMARC PASS.
                    // To pause it again, set this back to false: queued welcomes then
                    // sit until $WC_MAX_AGE expires them rather than piling up.
                    // Test send (ignores this flag; the kind is the VALUE of ?test,
                    // and an unknown kind silently falls back to the review email):
                    //   /api/pcm-review.php?test=welcome                 -> info@365techies.co.uk
                    //   /api/pcm-review.php?test=welcome&to=x@y.com&s=<admin pass>
$WC_DELAY = 0;      // seconds to hold before sending. 0 = next cron tick (<=5 min), so
                    // it arrives while you are still sitting with them and you can say
                    // "that's just landed in your inbox - that's your link, keep it".
                    // Prefer it as a next-day nudge instead? Try 68400 (19 hours).
$WC_MAX_AGE = 604800;   // 7 days. The email opens "lovely to get you set up just now",
                        // so an entry that has sat in the queue longer than this has
                        // stopped being true - it expires quietly instead of arriving
                        // weeks late and sounding wrong. This matters most while safe
                        // mode is off: sign-ins keep queueing, and without this guard
                        // flipping $WC_LIVE would post-date a month of stale welcomes.

// Queue a welcome. Returns true only if this is genuinely the first time.
// $kind: 'welcome' (their portal session was just created) or 'launch' (they were
// already signed in before any of this existed - see wl_body). One entry per
// customer either way, so nobody can receive both.
function wc_record($ckey, $email, $name, $kind = 'welcome') {
    $ckey  = substr(preg_replace('/[^A-Za-z0-9_.@+-]/', '', (string)$ckey), 0, 80);
    $email = strtolower(trim((string)$email));
    if ($ckey === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) return false;
    // Reads no $WC_* config on purpose. pcm-booking.php calls this from INSIDE a
    // function, so its @include_once of this file binds our top-level $WC_DELAY to
    // that function's locals, not to the globals - a global read here would silently
    // see nothing. wc_process applies the delay instead; it only ever runs at global
    // scope from the ?run entry below, where the config genuinely is global.
    // Return values are deliberately distinguishable, because the caller must be able to
    // tell "already handled" from "failed". Conflating them is what let a customer be
    // stamped as emailed while no queue entry existed:
    //     true     - newly queued
    //     'exists' - already in the queue, nothing to do, and that is fine
    //     false    - FAILED. The caller must not record this as done.
    list($lk, $q) = rvq_open();
    if (!$lk) return false;
    if (!isset($q['wc'])) $q['wc'] = array();
    if (isset($q['wc'][$ckey])) { rvq_close($lk); return 'exists'; }   // already welcomed, ever
    $q['wc'][$ckey] = array('em' => $email, 'nm' => rv_clean_name($name), 'ts' => time(),
                            'k' => ($kind === 'launch' ? 'launch' : 'welcome'),
                            'st' => 'pending', 'tries' => 0);
    rvq_save($q);
    rvq_close($lk);
    return true;
}

function wc_subject() { return 'Your 365 portal - here is your link'; }

function wc_body($first) {
    return 'Hi ' . $first . ",\r\n\r\n"
    . "Lovely to get you set up on your customer portal just now. This email is\r\n"
    . "so you always have the link, even if the bookmark ever disappears:\r\n\r\n"
    . "  https://365techies.co.uk/portal/\r\n\r\n"
    . "You are already signed in on that computer, so it opens straight up - no\r\n"
    . "password to remember, nothing to install.\r\n\r\n"
    . "WHAT YOU CAN DO IN THERE\r\n\r\n"
    . "  * Book, move or cancel a visit yourself, at any hour\r\n"
    . "  * See your next service date, and what your Direct Debit is\r\n"
    . "  * Get us connected for remote help, one big step at a time\r\n"
    . "  * Work through our free courses at your own pace\r\n\r\n"
    . "And nothing changes unless you want it to. Your plan, your price and your\r\n"
    . "visits carry on exactly as they are. The phone still works and always\r\n"
    . "will - if you would rather ring us, ring us, and you will get the same\r\n"
    . "two people you always get.\r\n\r\n"
    . "If anything in there puzzles you, just reply to this email or ring us.\r\n"
    . "There is no such thing as a daft question.\r\n\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n";
}

// The HTML half. Kept deliberately simple - one column, big type, no images
// beyond the logo, so it survives Outlook and reads fine with images blocked.
function wc_body_html($first) {
    $tpl = <<<'WCHTML'
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="color-scheme" content="light" /><title>Your 365 portal</title>
</head>
<body style="margin:0;padding:0;background-color:#eef3f9;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#eef3f9;">
<tr><td align="center" style="padding:22px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background-color:#ffffff;border-radius:14px;overflow:hidden;">

<tr><td bgcolor="#0b1226" style="background-color:#0b1226;padding:24px 32px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
<td valign="middle" style="padding-right:13px;">
<!-- Drawn, not loaded. Outlook blocks remote images by default for any sender not
     on the safe list, and a broken-image X in the header of the first email a
     scam-wary customer gets from us is the worst possible first impression. -->
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
<td align="center" valign="middle" width="44" height="44" bgcolor="#1d97e3" style="width:44px;height:44px;background-color:#1d97e3;border-radius:9px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:16px;font-weight:700;color:#ffffff;text-align:center;line-height:44px;mso-line-height-rule:exactly;">365</td>
</tr></table>
</td>
<td valign="middle">
<div style="font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:18px;font-weight:700;color:#ffffff;line-height:1.2;">365&nbsp;Techies</div>
<div style="font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:11px;font-weight:600;color:#7fb6e4;letter-spacing:1.6px;text-transform:uppercase;padding-top:3px;">Your customer portal</div>
</td></tr></table>
</td></tr>
<tr><td style="height:4px;background-color:#1d97e3;font-size:0;line-height:0;">&nbsp;</td></tr>

<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:32px 32px 8px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<h1 style="margin:0 0 18px 0;font-size:27px;line-height:1.25;font-weight:700;color:#0b1226 !important;letter-spacing:-.3px;">You are all set up</h1>
<p style="margin:0 0 16px 0;font-size:17px;line-height:1.62;color:#243352 !important;">Hi {FIRST},</p>
<p style="margin:0 0 16px 0;font-size:17px;line-height:1.62;color:#243352 !important;">Lovely to get you set up on your customer portal just now. This email is so you always have the link, even if that bookmark ever disappears.</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0;"><tr>
<td bgcolor="#f2f8fd" style="background-color:#f2f8fd;border-left:4px solid #1d97e3;border-radius:0 8px 8px 0;padding:17px 21px;">
<p style="margin:0;font-size:17px;line-height:1.55;color:#0b1226 !important;">You are already signed in on that computer, so it opens straight up. No password to remember, nothing to install.</p>
</td></tr></table>
</td></tr>

<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:26px 32px 4px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<p style="margin:0 0 14px 0;font-size:12px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#1d97e3 !important;">What you can do in there</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#128197;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Book, move or cancel a visit</strong> yourself, at any hour, without waiting for us to open.</td></tr>
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#128179;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Your next service date</strong> and, if you pay by Direct Debit, exactly what leaves your account and when.</td></tr>
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#128736;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Get us connected for remote help</strong> &mdash; it walks you through it one big step at a time.</td></tr>
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#127891;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Free courses</strong> in plain English, at your own pace.</td></tr>
</table>
</td></tr>

<tr><td bgcolor="#ffffff" align="center" style="background-color:#ffffff;padding:14px 32px 6px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
<td align="center" bgcolor="#1d97e3" style="background-color:#1d97e3;border-radius:9px;mso-padding-alt:17px 38px;">
<a href="https://365techies.co.uk/portal/" style="display:inline-block;padding:17px 38px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:18px;font-weight:700;color:#ffffff !important;text-decoration:none;border-radius:9px;"><span style="color:#ffffff;">Open my 365&nbsp;portal</span></a>
</td></tr></table>
<p style="margin:16px 0 0 0;font-size:15px;line-height:1.6;color:#5b6b8a !important;">On your phone or tablet? Tap it anyway &mdash; we will email you a six&#8209;digit code to let you in, and that device stays signed in too.</p>
</td></tr>

<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:26px 32px 30px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #e3eaf4;font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>
<p style="margin:22px 0 16px 0;font-size:16px;line-height:1.62;color:#3d4d6d !important;"><strong style="color:#0b1226;">Nothing changes unless you want it to.</strong> Your plan, your price and your visits carry on exactly as they are. The phone still works and always will &mdash; if you would rather ring us, ring us, and you will get the same two people you always get.</p>
<p style="margin:0 0 20px 0;font-size:16px;line-height:1.62;color:#3d4d6d !important;">If anything in there puzzles you, just reply to this email or give us a ring. There is no such thing as a daft question.</p>
<p style="margin:0 0 3px 0;font-size:17px;color:#0b1226 !important;"><strong>David and Steve</strong></p>
<p style="margin:0;font-size:15px;line-height:1.6;color:#5b6b8a !important;">365 Techies &middot; family-run IT support in Bournemouth since 1995<br /><a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202 775566</a> &middot; <a href="mailto:info@365techies.co.uk" style="color:#1266a8;text-decoration:none;">info@365techies.co.uk</a></p>
</td></tr>

<tr><td bgcolor="#f4f7fb" style="background-color:#f4f7fb;padding:18px 32px;border-top:1px solid #e3eaf4;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<p style="margin:0;font-size:13px;line-height:1.6;color:#7c8aa5 !important;">You are getting this because your 365 customer portal was just set up. 365 Techies Ltd, Bournemouth, Dorset &middot; <a href="https://365techies.co.uk/privacy-policy/" style="color:#7c8aa5;">Privacy</a></p>
</td></tr>

</table></td></tr></table></body></html>
WCHTML;
    // strtr, not sprintf - the CSS is full of % signs that sprintf would choke on.
    return strtr($tpl, array('{FIRST}' => htmlspecialchars($first, ENT_QUOTES, 'UTF-8')));
}

/* ---------------------------------------------------------------------------
   THE BACKFILL COPY - for customers who were ALREADY signed in before any of
   this existed. They cannot be reached by the automatic welcome: it fires when
   a portal session is created, and theirs already exists and slides for a year.

   Different copy, and it has to be. The welcome opens "lovely to get you set up
   just now", which to someone set up in June is simply untrue. This one starts
   from where they actually are: they already have the bookmark, and what has
   changed is what sits behind it.

   Same rule as the welcome: no offer, no upsell. That is what keeps it a
   service email about an account they already hold rather than marketing.
   --------------------------------------------------------------------------- */
function wl_subject() { return 'The bookmark in your browser just got a lot more useful'; }

function wl_body($first) {
    return 'Hi ' . $first . ",\r\n\r\n"
    . "You already have a link to your 365 portal saved in your browser. We have\r\n"
    . "spent the past few months rebuilding what sits behind it, and it is now\r\n"
    . "properly live.\r\n\r\n"
    . "It exists for one reason: the small jobs you would normally have to ring us\r\n"
    . "about, you can now just do yourself, in seconds, at whatever hour suits you.\r\n\r\n"
    . "You are already signed in on your computer. Nothing to set up, no app to\r\n"
    . "install, no password to invent. Click your bookmark and you are straight in.\r\n\r\n"
    . "  https://365techies.co.uk/portal/\r\n\r\n"
    . "WHAT IS WAITING FOR YOU\r\n\r\n"
    . "  * Book, move or cancel a visit yourself, at any hour\r\n"
    . "  * Your next service date, and what your Direct Debit is\r\n"
    . "  * Get us connected for remote help, one big step at a time\r\n"
    . "  * Free courses in plain English, at your own pace\r\n\r\n"
    . "NOTHING CHANGES UNLESS YOU WANT IT TO\r\n\r\n"
    . "Your plan, your price and your visits carry on exactly as they are. The\r\n"
    . "phone still works and always will - if you would rather ring us, ring us,\r\n"
    . "and you will get the same two people you always get. The portal is simply\r\n"
    . "another way to reach us, and it happens to be open at eleven on a Sunday\r\n"
    . "night when we are not.\r\n\r\n"
    . "Reading this on your phone? Tap the link anyway. We will email you a\r\n"
    . "six-digit code to let you in, and that device stays signed in too.\r\n\r\n"
    . "Thank you, genuinely, for being with us. We are a family firm and\r\n"
    . "everything we build gets built because people like you stayed with us.\r\n\r\n"
    . "David & Steve\r\n"
    . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
    . "01202 775566 - https://365techies.co.uk\r\n\r\n"
    . "P.S. There is more coming. We are finishing an app called 365 PC Manager\r\n"
    . "that keeps a quiet eye on your computer's health and reports it straight\r\n"
    . "into your portal. You will hear from us the moment it is ready.\r\n";
}

/* ---------------------------------------------------------------------------
   THE SHARED HTML SHELL

   Every customer email should look like it came from the same firm. Before this
   existed, two of the seven had a hand-built HTML version and the rest went out
   as raw typed text - which Outlook then mangles, because it strips what it
   decides are surplus line breaks from a plain-text message and our text bodies
   are hard-wrapped. Hence "All wrapped up" arriving looking like a telegram.

   So: ONE shell (header bar, body, sign-off, footer) and a handful of block
   helpers. An email supplies its words; the chrome is not its business. Change
   a colour here and every email changes.

   ⚠ EMAIL HTML IS NOT WEB HTML. Tables for layout, inline styles only (no
   stylesheet, no class), bgcolor AND background-color together for Outlook, and
   !important on text colours or a dark-mode client repaints them into
   invisibility. Keep it that way, however wrong it looks.

   ⚠ The plain-text body is NOT decoration and must never be dropped: it is the
   first part of the multipart message, it is what text-only clients and some
   screen readers read, and it is what lands if the HTML is stripped in transit.
   Every email keeps both, saying the same thing.
   ------------------------------------------------------------------------- */

/** Escape a dynamic value for HTML. Prose in these emails is our own literal. */
function rv_h($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }

/** A body paragraph. $html is our own copy, so inline <strong>/<a> are allowed. */
function rv_h_p($html) {
    return '<p style="margin:0 0 16px 0;font-size:17px;line-height:1.62;color:#243352 !important;">' . $html . '</p>';
}
/** The blue-edged callout, for the one line that matters most. */
function rv_h_note($html) {
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 18px 0;"><tr>'
         . '<td bgcolor="#f2f8fd" style="background-color:#f2f8fd;border-left:4px solid #1d97e3;border-radius:0 8px 8px 0;padding:17px 21px;">'
         . '<p style="margin:0;font-size:17px;line-height:1.55;color:#0b1226 !important;">' . $html . '</p>'
         . '</td></tr></table>';
}
/** A soft grey panel, for an aside such as the referral offer. */
function rv_h_panel($title, $html) {
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 18px 0;"><tr>'
         . '<td bgcolor="#f7f9fc" style="background-color:#f7f9fc;border:1px solid #e3eaf4;border-radius:10px;padding:19px 22px;">'
         . ($title !== '' ? '<div style="font-size:17px;font-weight:700;color:#0b1226 !important;margin-bottom:7px;">' . $title . '</div>' : '')
         . '<div style="font-size:16px;line-height:1.62;color:#3d4d6d !important;">' . $html . '</div>'
         . '</td></tr></table>';
}
/** Label/value rows - what turns "your visit record" into an actual record. */
function rv_h_facts($rows) {
    if (!is_array($rows) || !$rows) return '';
    $h = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 20px 0;">'
       . '<tr><td bgcolor="#f7f9fc" style="background-color:#f7f9fc;border:1px solid #e3eaf4;border-radius:10px;padding:6px 22px 8px 22px;">'
       . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">';
    foreach ($rows as $label => $value) {
        $h .= '<tr><td valign="top" style="padding:10px 14px 10px 0;font-size:13px;font-weight:700;letter-spacing:1.2px;'
            . 'text-transform:uppercase;color:#7c8aa5 !important;white-space:nowrap;">' . rv_h($label) . '</td>'
            . '<td valign="top" style="padding:10px 0;font-size:17px;line-height:1.5;color:#0b1226 !important;">' . rv_h($value) . '</td></tr>';
    }
    return $h . '</table></td></tr></table>';
}
/** The one big button. Never more than one per email.
 *  Outlook for Windows ignores padding on a link and paints a link it has seen in its own purple, so it
 *  drew this as a thin blue strip with purple words (owner's service-report email, 26 Sep 2026). The
 *  cell carries the padding for Outlook alone (mso-padding-alt; every other client reads the link's own
 *  padding), and the words sit in a span whose colour Outlook's link styles do not override. */
function rv_h_cta($label, $url) {
    return '<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:6px auto 4px auto;"><tr>'
         . '<td align="center" bgcolor="#1d97e3" style="background-color:#1d97e3;border-radius:9px;mso-padding-alt:17px 38px;">'
         . '<a href="' . rv_h($url) . '" style="display:inline-block;padding:17px 38px;font-family:\'Segoe UI\',-apple-system,Helvetica,Arial,sans-serif;'
         . 'font-size:18px;font-weight:700;color:#ffffff !important;text-decoration:none;border-radius:9px;"><span style="color:#ffffff;">' . rv_h($label) . '</span></a>'
         . '</td></tr></table>';
}

/**
 * Wrap blocks in the 365 Techies chrome.
 *   eyebrow  - the small caps line under the logo, naming what this email is
 *   heading  - the h1
 *   blocks   - array of HTML from the helpers above, in order
 *   after    - optional HTML placed below the sign-off (the referral offer)
 *   footnote - optional small print above the legal footer (the unsubscribe)
 */
function rv_html_shell($opts) {
    $g = function ($k, $d = '') use ($opts) { return isset($opts[$k]) ? $opts[$k] : $d; };
    $F = "'Segoe UI',-apple-system,Helvetica,Arial,sans-serif";
    $body = '';
    foreach ((array)$g('blocks', array()) as $b) $body .= $b;
    $after = (string)$g('after', '');
    $foot  = (string)$g('footnote', '');
    return '<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">' . "\n"
    . '<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head>'
    . '<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />'
    . '<meta name="viewport" content="width=device-width, initial-scale=1" />'
    . '<meta name="color-scheme" content="light" /><title>' . rv_h($g('title', '365 Techies')) . '</title></head>'
    . '<body style="margin:0;padding:0;background-color:#eef3f9;">'
    // Hidden preview line: without one, a phone shows the first words of the
    // header markup instead of anything useful.
    . '<div style="display:none;font-size:1px;color:#eef3f9;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;">'
    . rv_h($g('preview', '')) . '</div>'
    . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#eef3f9;">'
    . '<tr><td align="center" style="padding:22px 12px;">'
    . '<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background-color:#ffffff;border-radius:14px;overflow:hidden;">'
    . '<tr><td bgcolor="#0b1226" style="background-color:#0b1226;padding:24px 32px;">'
    . '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
    . '<td valign="middle" style="padding-right:13px;">'
    . '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
    . '<td align="center" valign="middle" width="44" height="44" bgcolor="#1d97e3" style="width:44px;height:44px;background-color:#1d97e3;'
    . 'border-radius:9px;font-family:' . $F . ';font-size:16px;font-weight:700;color:#ffffff;text-align:center;line-height:44px;mso-line-height-rule:exactly;">365</td>'
    . '</tr></table></td>'
    . '<td valign="middle">'
    . '<div style="font-family:' . $F . ';font-size:18px;font-weight:700;color:#ffffff;line-height:1.2;">365&nbsp;Techies</div>'
    . '<div style="font-family:' . $F . ';font-size:11px;font-weight:600;color:#7fb6e4;letter-spacing:1.6px;text-transform:uppercase;padding-top:3px;">'
    . rv_h($g('eyebrow', 'Bournemouth')) . '</div>'
    . '</td></tr></table></td></tr>'
    . '<tr><td style="height:4px;background-color:#1d97e3;font-size:0;line-height:0;">&nbsp;</td></tr>'
    . '<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:32px 32px 4px 32px;font-family:' . $F . ';">'
    . '<h1 style="margin:0 0 18px 0;font-size:27px;line-height:1.25;font-weight:700;color:#0b1226 !important;letter-spacing:-.3px;">'
    . rv_h($g('heading', '')) . '</h1>'
    . $body
    . '</td></tr>'
    . '<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:8px 32px 30px 32px;font-family:' . $F . ';">'
    . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #e3eaf4;font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>'
    . '<p style="margin:22px 0 3px 0;font-size:17px;color:#0b1226 !important;"><strong>David and Steve</strong></p>'
    . '<p style="margin:0 0 ' . ($after !== '' ? '20px' : '0') . ' 0;font-size:15px;line-height:1.6;color:#5b6b8a !important;">'
    . '365 Techies &middot; family-run IT support in Bournemouth since 1995<br />'
    . '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202 775566</a> &middot; '
    . '<a href="mailto:info@365techies.co.uk" style="color:#1266a8;text-decoration:none;">info@365techies.co.uk</a></p>'
    . $after
    . '</td></tr>'
    . '<tr><td bgcolor="#f4f7fb" style="background-color:#f4f7fb;padding:18px 32px;border-top:1px solid #e3eaf4;font-family:' . $F . ';">'
    . ($foot !== '' ? '<p style="margin:0 0 10px 0;font-size:13px;line-height:1.6;color:#7c8aa5 !important;">' . $foot . '</p>' : '')
    . '<p style="margin:0;font-size:13px;line-height:1.6;color:#7c8aa5 !important;">'
    . rv_h($g('legal', 'You are receiving this because you are a 365 Techies customer - it is about the service you pay for.'))
    . ' 365 Techies Ltd, Bournemouth, Dorset &middot; '
    . '<a href="https://365techies.co.uk/privacy-policy/" style="color:#7c8aa5;">Privacy</a></p>'
    . '</td></tr></table></td></tr></table></body></html>';
}

/** The referral offer, in the same words as the plain-text version. */
function rv_h_referral() {
    return rv_h_panel('If someone you know is battling their computer',
        'We would love an introduction, and there is something in it for both of you: '
      . '<strong style="color:#0b1226;">they get their first Computer Service &amp; Health Check free</strong>, and '
      . '<strong style="color:#0b1226;">you get a month free on your support plan</strong>. '
      . 'Just pass on our number and ask them to mention your name, so we know who to thank. '
      . '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a>.');
}

/** The LinkedIn follow line (owner, 25 Oct 2026: "the LinkedIn link in the reports"). A plain text link, never a
 *  second button - one big button per email. The same words in the text and the HTML body. */
function rv_linkedin_url() { return 'https://www.linkedin.com/company/365techies/'; }
function rv_t_linkedin() { return "On LinkedIn? Follow 365 Techies for PC tips and news from us:\r\n" . rv_linkedin_url() . "\r\n\r\n"; }
function rv_h_linkedin() {
    return '<p style="margin:4px 0 18px 0;font-size:15px;line-height:1.6;color:#5b6b8a !important;">On LinkedIn? '
         . '<a href="' . rv_linkedin_url() . '" style="color:#1266a8;font-weight:600;text-decoration:none;">Follow 365 Techies</a> for PC tips and news from us.</p>';
}

/** "l j F" for a timestamp, or '' - the visit record needs a real date in it. */
function rv_h_when($ts) { $ts = (int)$ts; return $ts > 0 ? date('l j F Y', $ts) : ''; }

function wl_body_html($first) {
    $tpl = <<<'WLHTML'
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head>
<meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="color-scheme" content="light" /><title>Your 365 portal</title>
</head>
<body style="margin:0;padding:0;background-color:#eef3f9;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#eef3f9;">
<tr><td align="center" style="padding:22px 12px;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background-color:#ffffff;border-radius:14px;overflow:hidden;">

<tr><td bgcolor="#0b1226" style="background-color:#0b1226;padding:24px 32px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
<td valign="middle" style="padding-right:13px;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
<td align="center" valign="middle" width="44" height="44" bgcolor="#1d97e3" style="width:44px;height:44px;background-color:#1d97e3;border-radius:9px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:16px;font-weight:700;color:#ffffff;text-align:center;line-height:44px;mso-line-height-rule:exactly;">365</td>
</tr></table>
</td>
<td valign="middle">
<div style="font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:18px;font-weight:700;color:#ffffff;line-height:1.2;">365&nbsp;Techies</div>
<div style="font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:11px;font-weight:600;color:#7fb6e4;letter-spacing:1.6px;text-transform:uppercase;padding-top:3px;">Your customer portal</div>
</td></tr></table>
</td></tr>
<tr><td style="height:4px;background-color:#1d97e3;font-size:0;line-height:0;">&nbsp;</td></tr>

<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:32px 32px 8px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<h1 style="margin:0 0 18px 0;font-size:27px;line-height:1.25;font-weight:700;color:#0b1226 !important;letter-spacing:-.3px;">The bookmark in your browser just became a great deal more useful</h1>
<p style="margin:0 0 16px 0;font-size:17px;line-height:1.62;color:#243352 !important;">Hi {FIRST},</p>
<p style="margin:0 0 16px 0;font-size:17px;line-height:1.62;color:#243352 !important;">You already have a link to your <strong style="color:#0b1226;">365 portal</strong> saved in your browser. We have spent the past few months rebuilding what sits behind it, and it is now properly live.</p>
<p style="margin:0 0 16px 0;font-size:17px;line-height:1.62;color:#243352 !important;">It exists for one reason: the small jobs you would normally have to ring us about, you can now just do yourself &mdash; in seconds, at whatever hour suits you.</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0;"><tr>
<td bgcolor="#f2f8fd" style="background-color:#f2f8fd;border-left:4px solid #1d97e3;border-radius:0 8px 8px 0;padding:17px 21px;">
<p style="margin:0;font-size:17px;line-height:1.55;color:#0b1226 !important;"><strong>You are already signed in on your computer.</strong> Nothing to set up, no app to install, no password to invent. Click your bookmark and you are straight in.</p>
</td></tr></table>
</td></tr>

<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:26px 32px 4px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<p style="margin:0 0 14px 0;font-size:12px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#1d97e3 !important;">What is waiting for you</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#128197;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Book, move or cancel a visit</strong> yourself. Changed your mind at nine on a Sunday evening? Move it in two taps &mdash; no waiting for us to open.</td></tr>
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#128179;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Your plan, in plain sight.</strong> Your next service date and, if you pay by Direct Debit, exactly what leaves your account and when.</td></tr>
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#128736;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Remote support, made simple.</strong> When you need one of us to connect, it walks you through it one large step at a time.</td></tr>
<tr><td width="34" valign="top" style="width:34px;padding:0 12px 16px 0;font-size:20px;line-height:1.3;">&#127891;</td><td valign="top" style="padding:0 0 16px 0;font-size:16px;line-height:1.6;color:#3d4d6d !important;"><strong style="color:#0b1226;">Free courses</strong> in plain English, at your own pace.</td></tr>
</table>
</td></tr>

<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:8px 32px 0 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td bgcolor="#f7f9fc" style="background-color:#f7f9fc;border:1px solid #e3eaf4;border-radius:10px;padding:19px 22px;">
<div style="font-size:17px;font-weight:700;color:#0b1226 !important;margin-bottom:7px;">Nothing changes unless you want it to</div>
<div style="font-size:16px;line-height:1.62;color:#3d4d6d !important;">Your plan, your price and your visits all carry on exactly as they are. The phone still works and always will &mdash; if you would rather ring us, ring us, and you will get the same two people you always get. The portal is simply another way to reach us, and it happens to be open at eleven on a Sunday night when we are not.</div>
</td></tr></table>
</td></tr>

<tr><td bgcolor="#ffffff" align="center" style="background-color:#ffffff;padding:28px 32px 6px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
<td align="center" bgcolor="#1d97e3" style="background-color:#1d97e3;border-radius:9px;mso-padding-alt:17px 38px;">
<a href="https://365techies.co.uk/portal/" style="display:inline-block;padding:17px 38px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;font-size:18px;font-weight:700;color:#ffffff !important;text-decoration:none;border-radius:9px;"><span style="color:#ffffff;">Open my 365&nbsp;portal</span></a>
</td></tr></table>
<p style="margin:16px 0 0 0;font-size:15px;line-height:1.6;color:#5b6b8a !important;">Reading this on your phone or tablet? Tap it anyway &mdash; we will email you a six&#8209;digit code to let you in, and that device stays signed in afterwards too.</p>
</td></tr>

<tr><td bgcolor="#ffffff" style="background-color:#ffffff;padding:26px 32px 30px 32px;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #e3eaf4;font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>
<p style="margin:22px 0 18px 0;font-size:17px;line-height:1.62;color:#243352 !important;">Thank you, genuinely, for being with us. We are a family firm and everything we build gets built because people like you stayed with us.</p>
<p style="margin:0 0 3px 0;font-size:17px;color:#0b1226 !important;"><strong>David and Steve</strong></p>
<p style="margin:0 0 20px 0;font-size:15px;line-height:1.6;color:#5b6b8a !important;">365 Techies &middot; family-run IT support in Bournemouth since 1995<br /><a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202 775566</a> &middot; <a href="mailto:info@365techies.co.uk" style="color:#1266a8;text-decoration:none;">info@365techies.co.uk</a></p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td bgcolor="#fbfcfe" style="background-color:#fbfcfe;border:1px dashed #dbe5f2;border-radius:10px;padding:16px 20px;">
<div style="font-size:15px;line-height:1.6;color:#5b6b8a !important;"><strong style="color:#0b1226;">One more thing.</strong> We are finishing an app called 365&nbsp;PC&nbsp;Manager that keeps a quiet eye on your computer&rsquo;s health and reports it straight into your portal. It is not quite ready, and we would rather it were right than early. You will hear from us the moment it is.</div>
</td></tr></table>
</td></tr>

<tr><td bgcolor="#f4f7fb" style="background-color:#f4f7fb;padding:18px 32px;border-top:1px solid #e3eaf4;font-family:'Segoe UI',-apple-system,Helvetica,Arial,sans-serif;">
<p style="margin:0;font-size:13px;line-height:1.6;color:#7c8aa5 !important;">You are receiving this because you are a 365 Techies support customer &mdash; it is about the service you pay for. 365 Techies Ltd, Bournemouth, Dorset &middot; <a href="https://365techies.co.uk/privacy-policy/" style="color:#7c8aa5;">Privacy</a></p>
</td></tr>

</table></td></tr></table></body></html>
WLHTML;
    return strtr($tpl, array('{FIRST}' => htmlspecialchars($first, ENT_QUOTES, 'UTF-8')));
}

/* THE DRIP CAMPAIGNS ON THE 5-MINUTE POLL (2 Nov 2026). The backfill, LinkedIn and Store review emails rode ONLY the
   GitHub cron (?run=1 below), and GitHub runs schedules when it can: about twice a day here, and not once on 2 Nov
   (nine slots missed by 12:30). pcm-bkpoll.php now calls this every poll; it goes ahead at most once every $every
   seconds, so a day's sends spread through 09:00-20:00. Each _process keeps its own guards (quiet hours, queue lock,
   60 s ran-recently, day cap, its _LIVE switch), so the GitHub run landing in between can never double a day. */
function camp_tick($every = 1800, $dbFile = null) {
    $h = (int)date('G');
    if (!defined('RV_ANY_HOUR') && ($h < 9 || $h >= 20)) return array('skip' => 'quiet_hours');   // RV_ANY_HOUR: defined by CLI tests only
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['camp_ts']) ? $q['camp_ts'] : 0) > time() - (int)$every) { rvq_close($lk); return array('skip' => 'not_yet'); }
    $q['camp_ts'] = time();
    rvq_save($q);
    rvq_close($lk);
    return array(
        'backfill' => array('seed' => bf_seed(), 'result' => bf_process(3)),
        'linkedin' => array('seed' => la_seed($dbFile), 'result' => la_process(3)),
        'storereview' => array('seed' => msr_seed($dbFile), 'result' => msr_process(3)),
    );
}

/* ---------------------------------------------------------------------------
   DEAD-MAN'S SWITCH FOR THE MAIL CRON

   The whole case against taking booking confirmations and reminders off
   SimplyBook is that our pipeline can die without anyone noticing. On 28 Jul
   2026 it did exactly that: cron output goes to /dev/null, an early exit looks
   identical to a quiet run, and the first sign of trouble was a customer
   asking where his email was. Reminders are a far worse thing to lose that
   way - a missed reminder is a missed appointment.

   So: the 5-minute SiteGround cron stamps a heartbeat, and the 2-hourly GitHub
   cron checks it. Two independent machines watching each other, so a fault in
   either one is visible from the other. A SiteGround outage cannot silence the
   alarm, because the alarm does not live on SiteGround.

   Silence is the failure mode we are engineering against. This makes it noisy.
   --------------------------------------------------------------------------- */
function wc_beat($src) {
    $src = preg_replace('/[^a-z0-9_]/', '', strtolower((string)$src));
    if ($src === '') return;
    list($lk, $q) = rvq_open();
    if (!$lk) return;
    if (!isset($q['hb'])) $q['hb'] = array();
    $q['hb'][$src] = time();
    rvq_save($q);
    rvq_close($lk);
}

// Returns the age in seconds of a heartbeat, or null if it has never beaten.
function wc_beat_age($src) {
    list($lk, $q) = rvq_open();
    if (!$lk) return null;
    $t = isset($q['hb'][$src]) ? (int)$q['hb'][$src] : 0;
    rvq_close($lk);
    return $t > 0 ? (time() - $t) : null;
}

// Called from the 2-hourly GitHub cron. Shouts once every 6h at most, so a long
// outage nags without becoming wallpaper that everyone learns to ignore.
function mail_watchdog($stale = 1800) {
    $age = wc_beat_age('bkpoll');
    if ($age !== null && $age <= $stale) return array('ok' => true, 'age_s' => $age);
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    $last = isset($q['hb']['warned']) ? (int)$q['hb']['warned'] : 0;
    $due = ($last < time() - 21600);
    if ($due) { $q['hb']['warned'] = time(); rvq_save($q); }
    rvq_close($lk);
    if ($due) {
        rv_slack(':rotating_light: *Customer email cron has stopped.* The 5-minute job on SiteGround '
            . ($age === null ? 'has never checked in' : 'last ran ' . round($age / 60) . ' minutes ago') . '. '
            . 'Portal welcomes, job-done emails and review asks are NOT going out. '
            . 'Check Site Tools -> Devs -> Cron Jobs, and that api/pcm-simplybook.php is still valid.');
    }
    return array('ok' => false, 'age_s' => $age, 'warned' => $due);
}

/* Record that a welcome went out by some route OTHER than the queue.
   ------------------------------------------------------------------
   The admin console's "send it to them now" button calls rv_send_raw directly -
   no queue involved - and used to record the send only as a 'welcomed' stamp on
   the customer. That was fine while a bare stamp was trusted. It stopped being
   fine the moment pcm_welcome_maybe started verifying stamps against the queue:
   a stamp with no entry behind it is exactly the signature of the July 2026 bug,
   so the next sign-in would have decided the stamp was a lie and sent a SECOND
   welcome. Margriet, Reg and Dean were all in that state.

   So a direct send now leaves the same evidence a queued one does - the identical
   'sent' stub wc_process writes, with no PII kept. Any route that emails someone
   must record it where the once-only check actually looks. */
function wc_mark_sent($ckey) {
    $ckey = substr(preg_replace('/[^A-Za-z0-9_.@+-]/', '', (string)$ckey), 0, 80);
    if ($ckey === '') return false;
    list($lk, $q) = rvq_open();
    if (!$lk) return false;
    if (!isset($q['wc'])) $q['wc'] = array();
    // never downgrade a real queue entry that is mid-flight; only fill a gap
    if (!isset($q['wc'][$ckey]) || (isset($q['wc'][$ckey]['st']) && $q['wc'][$ckey]['st'] === 'pending')) {
        $q['wc'][$ckey] = array('st' => 'sent', 'ts' => time());
        rvq_save($q);
    }
    rvq_close($lk);
    return true;
}

// ---- welcome queue processor. Mirrors rv_process: locked, capped, retried. ----
function wc_process($cap = 5) {
    global $WC_LIVE, $WC_MAX_AGE, $WC_DELAY;
    $h = (int)date('G');
    if (!defined('RV_ANY_HOUR') && ($h < 9 || $h >= 20)) return array('skip' => 'quiet_hours');   // RV_ANY_HOUR: defined by CLI tests only
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if (!isset($q['wc'])) { rvq_close($lk); return array('due' => 0, 'sent' => 0); }

    $picked = array(); $due = 0; $stale = 0;
    foreach ($q['wc'] as $ck => $e) {
        $st = isset($e['st']) ? $e['st'] : '';
        $retryable = ($st === 'sending' && (isset($e['snd_ts']) ? $e['snd_ts'] : 0) < time() - 600
                      && (isset($e['tries']) ? $e['tries'] : 0) < 3);
        if ($st !== 'pending' && !$retryable) continue;
        // Too old to still say "just now". Expire it rather than send something untrue.
        if ((isset($e['ts']) ? (int)$e['ts'] : 0) < time() - $WC_MAX_AGE) {
            $q['wc'][$ck] = array('st' => 'stale', 'ts' => time());   // keeps the once-only stub
            $stale++;
            continue;
        }
        // the hold-back, applied here rather than at record time - see wc_record
        if ((isset($e['ts']) ? (int)$e['ts'] : 0) + max(0, (int)$WC_DELAY) > time()) continue;
        if ((isset($e['tries']) ? $e['tries'] : 0) >= 3) continue;
        $em = isset($e['em']) ? $e['em'] : '';
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        if (isset($q['optout'][sha1($em)])) continue;          // shares the review opt-out list
        $due++;
        if ($WC_LIVE && count($picked) < $cap) {
            $q['wc'][$ck]['st'] = 'sending';
            $q['wc'][$ck]['snd_ts'] = time();
            $q['wc'][$ck]['tries'] = (isset($e['tries']) ? $e['tries'] : 0) + 1;
            $picked[$ck] = array('em' => $em, 'nm' => isset($e['nm']) ? $e['nm'] : '',
                                 'k' => (isset($e['k']) && $e['k'] === 'launch') ? 'launch' : 'welcome');
        }
    }
    rvq_save($q);
    rvq_close($lk);                                            // send OUTSIDE the lock
    if (!count($picked)) return array('due' => $due, 'sent' => 0, 'stale' => $stale, 'live' => (bool)$WC_LIVE);

    $sent = 0; $failed = array();
    foreach ($picked as $ck => $p) {
        $first = rv_first($p['nm']);
        if ($p['k'] === 'launch') {
            $ok = rv_send_raw($p['em'], wl_subject(), wl_body($first), '', '', wl_body_html($first));
            $say = ':mailbox_with_mail: *Portal launch email sent* to ' . $p['em']
                 . ' - an existing customer who was already signed in.';
        } else {
            $ok = rv_send_raw($p['em'], wc_subject(), wc_body($first), '', '', wc_body_html($first));
            $say = ':wave: *Portal welcome sent* to ' . $p['em']
                 . ' - they were signed in to their portal for the first time.';
        }
        if ($ok) { $sent++; rv_slack($say); }
        else $failed[] = $ck;
    }

    list($lk2, $q2) = rvq_open();                              // re-open to record outcomes
    if ($lk2) {
        foreach ($picked as $ck => $p) {
            if (!isset($q2['wc'][$ck])) continue;
            if (in_array($ck, $failed, true)) { $q2['wc'][$ck]['st'] = 'pending'; continue; }
            // Sent. Drop the address and name - no need to keep PII in a queue file
            // for the rest of time; the stub is all the once-only check needs.
            $q2['wc'][$ck] = array('st' => 'sent', 'ts' => time());
        }
        rvq_save($q2);
        rvq_close($lk2);
    }
    return array('due' => $due, 'sent' => $sent, 'failed' => count($failed), 'stale' => $stale, 'live' => true);
}

// ---- queue processor. Sends entries whose appointment ended >24h ago. ----
// Returns a small stats array. Never throws; safe to call from the callback.
function rv_process($cap = 5) {
    global $RV_LIVE, $RV_ASK_WINDOW, $RV_ASK_DELAY, $RV_ASK_COOLDOWN;
    $h = (int)date('G');
    if (!defined('RV_ANY_HOUR') && ($h < 9 || $h >= 20)) return array('skip' => 'quiet_hours');   // RV_ANY_HOUR: defined by CLI tests only   // no 3am review asks
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['run_ts']) ? $q['run_ts'] : 0) > time() - 60) { rvq_close($lk); return array('skip' => 'ran_recently'); }
    $q['run_ts'] = time();

    $picked = array(); $batchEm = array(); $due = 0;
    foreach ($q['q'] as $bid => $e) {
        $st = isset($e['st']) ? $e['st'] : '';
        $retryable = ($st === 'sending' && (isset($e['snd_ts']) ? $e['snd_ts'] : 0) < time() - 600
                      && (isset($e['tries']) ? $e['tries'] : 0) < 3);   // a crashed send, not a live one
        if ($st !== 'pending' && !$retryable) continue;
        $end = isset($e['end']) ? (int)$e['end'] : 0;
        if ($end <= 0 || time() < $end + max(60, (int)$RV_ASK_DELAY)) continue;   // not due yet
        if ($end < time() - $RV_ASK_WINDOW) continue;                  // visit ended >14 days ago: too late to ask
        if ((isset($e['tries']) ? $e['tries'] : 0) >= 3) continue;
        $em = isset($e['em']) ? $e['em'] : '';
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        $eh = sha1($em);
        if (isset($q['optout'][$eh])) continue;                        // they said no thanks
        if (isset($q['reviewed'][$eh])) continue;                      // already left one; Google allows only one
        if ((isset($q['last'][$eh]) ? $q['last'][$eh] : 0) > time() - $RV_ASK_COOLDOWN) continue;   // asked too recently
        if (isset($batchEm[$eh])) continue;                            // two bookings, one email
        $due++;
        if ($RV_LIVE && count($picked) < $cap) {
            $q['q'][$bid]['st'] = 'sending';
            $q['q'][$bid]['snd_ts'] = time();
            $q['q'][$bid]['tries'] = (isset($e['tries']) ? $e['tries'] : 0) + 1;
            // provisional dedupe stamp UNDER THE LOCK: a second overlapping run must not
            // pick this email again while our send is in flight (removed again on failure)
            $prov = time();
            $q['last'][$eh] = $prov;
            $picked[$bid] = array('em' => $em, 'nm' => isset($e['nm']) ? $e['nm'] : '', 'eh' => $eh, 'prov' => $prov);
            $batchEm[$eh] = true;
        }
    }
    rvq_save($q);
    rvq_close($lk);   // NEVER hold the lock across slow SMTP

    if (!$RV_LIVE) return array('mode' => 'safe', 'due_waiting' => $due, 'sent' => 0);

    $sent = 0; $failed = 0; $who = array();
    foreach ($picked as $bid => $p) {
        $ok = rv_send($p['em'], $p['nm']);
        if ($ok) $who[] = ($p['nm'] !== '' ? $p['nm'] : $p['em']);
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        // only transition if still 'sending': a cancel webhook that landed during the
        // unlocked SMTP window must WIN on the failure path (never resurrect to pending)
        if (isset($q2['q'][$bid]) && (isset($q2['q'][$bid]['st']) ? $q2['q'][$bid]['st'] : '') === 'sending') {
            if ($ok) {
                $q2['q'][$bid]['st'] = 'sent'; $q2['q'][$bid]['sent_ts'] = time(); $q2['last'][$p['eh']] = time(); $sent++;
                // supersede this customer's OTHER already-ended entries (two visits in one
                // week = one ask; without this the second fires again when the dedupe lapses)
                foreach ($q2['q'] as $bid2 => $e2) {
                    if ($bid2 === $bid) continue;
                    if ((isset($e2['em']) ? $e2['em'] : '') !== $p['em']) continue;
                    $st2 = isset($e2['st']) ? $e2['st'] : '';
                    if (($st2 === 'pending' || $st2 === 'sending') && (isset($e2['end']) ? (int)$e2['end'] : 0) <= time())
                        $q2['q'][$bid2]['st'] = 'skipped';
                }
            } else {
                $q2['q'][$bid]['st'] = ((isset($q2['q'][$bid]['tries']) ? $q2['q'][$bid]['tries'] : 1) >= 3) ? 'failed' : 'pending';
                // release OUR provisional dedupe stamp so the retry isn't blocked for 14
                // days (only if it's still ours - a real send may have stamped since)
                if ((isset($q2['last'][$p['eh']]) ? $q2['last'][$p['eh']] : 0) === $p['prov']) unset($q2['last'][$p['eh']]);
                $failed++;
            }
        } elseif ($ok && isset($q2['q'][$bid])) {
            // sent but state changed underneath us (e.g. cancelled mid-send): the mail
            // already went, so record that truthfully and stamp the dedupe anyway
            $q2['q'][$bid]['st'] = 'sent'; $q2['q'][$bid]['sent_ts'] = time(); $q2['last'][$p['eh']] = time(); $sent++;
        }
        rvq_save($q2);
        rvq_close($lk2);
    }
    if ($sent > 0 || $failed > 0) rv_slack(':love_letter: 365 mail: review asks sent ' . $sent
        . rv_name_list($who) . ($failed ? (', FAILED ' . $failed . ' - check pcm-review') : ''));
    return array('mode' => 'live', 'due' => $due, 'sent' => $sent, 'failed' => $failed);
}

// ---- "job done" processor. Due when the booking is marked Completed (bkmeta,
// written by the portal staff action or mirrored from SimplyBook by pcm-bkpoll.php)
// or 3h after the visit ends as the fallback for jobs nobody marks. One per
// booking - a customer with two visits rightly gets two visit records.
function dn_process($cap = 5) {
    global $DN_LIVE;
    $h = (int)date('G');
    if (!defined('RV_ANY_HOUR') && ($h < 9 || $h >= 20)) return array('skip' => 'quiet_hours');   // RV_ANY_HOUR: defined by CLI tests only

    // read the completed-status map BEFORE taking the queue lock (lock-order rule:
    // nothing in this file may ever hold the data lock and the queue lock together)
    $done = array();
    $DF = __DIR__ . '/pcm-data.json';
    $dlk = @fopen($DF . '.lock', 'c');
    if ($dlk && @flock($dlk, LOCK_EX)) {
        $db = json_decode((string)@file_get_contents($DF), true);
        if (is_array($db) && isset($db['bkmeta']) && is_array($db['bkmeta']))
            foreach ($db['bkmeta'] as $k => $v) if ((isset($v['st']) ? $v['st'] : '') === 'completed') $done[(string)$k] = true;
        @flock($dlk, LOCK_UN);
    }
    if ($dlk) @fclose($dlk);

    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['dnrun_ts']) ? $q['dnrun_ts'] : 0) > time() - 60) { rvq_close($lk); return array('skip' => 'ran_recently'); }
    $q['dnrun_ts'] = time();

    $picked = array(); $batchEm = array(); $due = 0;
    foreach ($q['q'] as $bid => $e) {
        $dn = isset($e['dn']) ? $e['dn'] : 'pending';
        if ((isset($e['st']) ? $e['st'] : '') === 'cancelled') {   // cancelled visit: no record email
            if ($dn === 'pending') $q['q'][$bid]['dn'] = 'skipped';
            continue;
        }
        if ((isset($e['st']) ? $e['st'] : '') === 'seeded') continue;   // there for the reminder only (rv_seed)
        $retryable = ($dn === 'sending' && (isset($e['dn_snd']) ? $e['dn_snd'] : 0) < time() - 600
                      && (isset($e['dn_tries']) ? $e['dn_tries'] : 0) < 3);
        if ($dn !== 'pending' && !$retryable) continue;
        $end = isset($e['end']) ? (int)$e['end'] : 0;
        if ($end <= 0) continue;
        if ($end < time() - 604800) { $q['q'][$bid]['dn'] = 'skipped'; continue; }   // >7 days: too stale for a visit record
        $isDone = isset($done[(string)$bid]);
        if ($isDone && time() < $end) continue;                    // marked done early: wait for the visit to actually end
        if (!$isDone && time() < $end + 10800) continue;           // unmarked: fallback fires 3h after the end
        if ((isset($e['dn_tries']) ? $e['dn_tries'] : 0) >= 3) continue;
        $em = isset($e['em']) ? $e['em'] : '';
        if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) continue;
        $eh = sha1($em);
        if (isset($q['optout'][$eh])) { $q['q'][$bid]['dn'] = 'skipped'; continue; }
        if (isset($batchEm[$eh])) continue;                        // two visits: space the records across runs
        $due++;
        if ($DN_LIVE && count($picked) < $cap) {
            $q['q'][$bid]['dn'] = 'sending';
            $q['q'][$bid]['dn_snd'] = time();
            $q['q'][$bid]['dn_tries'] = (isset($e['dn_tries']) ? $e['dn_tries'] : 0) + 1;
            // carry the visit facts so the record can name the job and the day
            $picked[$bid] = array('em' => $em, 'nm' => isset($e['nm']) ? $e['nm'] : '',
                                  'sv' => isset($e['sv']) ? (string)$e['sv'] : '',
                                  'bs' => (int)(isset($e['bs']) && $e['bs'] ? $e['bs'] : (isset($e['end']) ? $e['end'] : 0)));
            $batchEm[$eh] = true;
        }
    }
    rvq_save($q);
    rvq_close($lk);   // NEVER hold the lock across slow SMTP

    if (!$DN_LIVE) return array('mode' => 'safe', 'due_waiting' => $due, 'sent' => 0);

    $sent = 0; $failed = 0;
    foreach ($picked as $bid => $p) {
        $ok = rv_send($p['em'], $p['nm'], 'done', $p);
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        if (isset($q2['q'][$bid]) && (isset($q2['q'][$bid]['dn']) ? $q2['q'][$bid]['dn'] : '') === 'sending') {
            if ($ok) { $q2['q'][$bid]['dn'] = 'sent'; $q2['q'][$bid]['dn_ts'] = time(); $sent++; }
            else { $q2['q'][$bid]['dn'] = ((isset($q2['q'][$bid]['dn_tries']) ? $q2['q'][$bid]['dn_tries'] : 1) >= 3) ? 'failed' : 'pending'; $failed++; }
        }
        rvq_save($q2);
        rvq_close($lk2);
    }
    if ($sent > 0 || $failed > 0) rv_slack(':love_letter: 365 mail: job-done emails sent ' . $sent . ($failed ? (', FAILED ' . $failed . ' - check pcm-review') : ''));
    return array('mode' => 'live', 'due' => $due, 'sent' => $sent, 'failed' => $failed);
}

/* ==========================================================================
   SIX-WEEKLY SERVICE REPORT EMAIL
   Queued by pcm.php the moment PC Service Professional uploads a service report
   (reportup kind=service); sent by the next cron tick inside 09:00-20:00, governed
   by $SR_LIVE. TRANSACTIONAL - it is about the service the customer pays for - so
   the marketing opt-out list does NOT suppress it (the same rule as reminders).
   ONE email per service: a pending "All wrapped up" visit record for the same
   person around the same time is superseded, never sent as well.
   Everything the uploader sends is treated as untrusted text: stripped, capped,
   escaped. Nothing in the email is invented - if a field is missing, its line is
   left out rather than guessed.
   ========================================================================== */

/** Strip tags and control bytes from an uploader-supplied string, and cap it. */
function sr_clean($s, $max = 120) {
    $s = html_entity_decode(strip_tags((string)$s), ENT_QUOTES, 'UTF-8');
    $s = trim(preg_replace('/[\x00-\x1F\x7F]+|\s+/', ' ', $s));
    if (function_exists('mb_substr')) return mb_substr($s, 0, $max, 'UTF-8');
    return strlen($s) <= $max ? $s : preg_replace('/[\x80-\xBF]+$/', '', substr($s, 0, $max));
}

/** The asset register block from pcm-asset-lib, reduced to what the email prints and checked. */
function sr_asset_clean($a) {
    if (!is_array($a)) return null;
    $ok = function ($x) { return is_array($x) && isset($x['date']) && preg_match('/^\d{4}-\d{2}-\d{2}$/', (string)$x['date']) && strtotime((string)$x['date']) !== false; };
    $out = array('pc' => null, 'drives' => array(), 'terms' => array());
    if ($ok(isset($a['pc']) ? $a['pc'] : null)) {
        $out['pc'] = array('date' => (string)$a['pc']['date'], 'num' => sr_clean(isset($a['pc']['num']) ? $a['pc']['num'] : '', 20), 'age' => sr_clean(isset($a['pc']['age']) ? $a['pc']['age'] : '', 40),
                           'guarantee' => (isset($a['pc']['guarantee']['text']) ? sr_clean($a['pc']['guarantee']['text'], 160) : ''));
    }
    foreach ((array)(isset($a['drives']) ? $a['drives'] : array()) as $d) {
        if (!$ok($d)) continue;
        $out['drives'][] = array('model' => sr_clean(isset($d['model']) ? $d['model'] : '', 60), 'date' => (string)$d['date'],
                                 'num' => sr_clean(isset($d['num']) ? $d['num'] : '', 20), 'age' => sr_clean(isset($d['age']) ? $d['age'] : '', 40));
        if (count($out['drives']) >= 2) break;
    }
    // the maker's terms per drive (worded by pcm-asset-lib), matched to an invoice or not
    foreach ((array)(isset($a['terms']) ? $a['terms'] : array()) as $t) {
        if (!is_array($t) || empty($t['text'])) continue;
        $out['terms'][] = array('model' => sr_clean(isset($t['model']) ? $t['model'] : '', 60), 'text' => sr_clean($t['text'], 200));
        if (count($out['terms']) >= 2) break;
    }
    return ($out['pc'] || $out['drives'] || $out['terms']) ? $out : null;
}
/** One line per drive: purchase (when matched) and the maker's terms (when verified), merged by model. */
function sr_drive_lines($asset) {
    $lines = array(); $byModel = array();
    foreach ((array)(isset($asset['drives']) ? $asset['drives'] : array()) as $ad) {
        $k = (string)$ad['model'];
        $byModel[$k] = ($k !== '' ? $k . ' - ' : '') . sr_bought($ad);
    }
    foreach ((array)(isset($asset['terms']) ? $asset['terms'] : array()) as $tm) {
        $k = (string)$tm['model'];
        $byModel[$k] = (isset($byModel[$k]) ? $byModel[$k] . '. ' : ($k !== '' ? $k . ' - ' : '')) . $tm['text'];
    }
    foreach ($byModel as $l) { $lines[] = $l; if (count($lines) >= 2) break; }
    return $lines;
}

/** "bought from us 14 March 2024 - 2 years 5 months ago (invoice 1187)" */
function sr_bought($x) {
    $t = 'bought from us ' . date('j F Y', strtotime($x['date'] . ' 12:00:00'));
    if ($x['age'] !== '' && $x['age'] !== 'days') $t .= ' - ' . $x['age'] . ' ago';
    if ($x['num'] !== '') $t .= ' (invoice ' . $x['num'] . ')';
    return $t;
}

/** Verdict bands, in the report's own words (Get-HealthScore in PC Service Professional). */
function sr_verdict($score) {
    $s = (int)$score;
    return $s >= 88 ? 'Excellent' : ($s >= 78 ? 'Very good' : ($s >= 68 ? 'Good' : ($s >= 55 ? 'Fair' : 'Needs attention')));
}

/** "Up 3 since your last service on 24 July." - the line that makes six-weekly feel earned. */
function sr_delta($score, $prev, $prevTs) {
    if ($prev === null || $prev === '' || (int)$prevTs <= 0) return 'Your first scored service - this is the baseline.';
    $d = (int)$score - (int)$prev;
    $when = date('j F', (int)$prevTs);
    if ($d === 0) return 'Same as your last service on ' . $when . '.';
    return ($d > 0 ? 'Up ' . $d : 'Down ' . abs($d)) . ' since your last service on ' . $when . '.';
}

/** 'YYYY-MM-DD' from the uploader (the report's own next-service date), else six weeks on. */
function sr_next_ts($s, $ts) {
    if (preg_match('/^(\d{4})-(\d{2})-(\d{2})$/', trim((string)$s), $m)) {
        $t = mktime(9, 0, 0, (int)$m[2], (int)$m[3], (int)$m[1]);
        if ($t > 0) return $t;
    }
    return (int)$ts + 42 * 86400;
}

/* ---- the "View the full report" link: signed, expiring, no sign-in ------------
   Carries only the report's coordinates (customer-key hash, machine id, stamp) and an
   expiry, HMAC'd with the queue's own salt - the same secret the unsubscribe links
   use, so no new secret file. pcm-report.php verifies it and serves the stored HTML. */
function sr_link($kh, $machine, $ts, $exp, $salt) {
    $p = rtrim(strtr(base64_encode(json_encode(array('k' => $kh, 'm' => $machine, 't' => (int)$ts, 'e' => (int)$exp))), '+/', '-_'), '=');
    return 'https://365techies.co.uk/api/pcm-report.php?t=' . $p . '.' . substr(hash_hmac('sha256', 'report|' . $p, (string)$salt), 0, 32);
}
/** The coordinates a valid, unexpired token names, or null. */
function sr_token_verify($t, $salt) {
    if ((string)$salt === '') return null;
    if (!preg_match('/^([A-Za-z0-9_-]{16,400})\.([a-f0-9]{32})$/', (string)$t, $m)) return null;
    if (!hash_equals(substr(hash_hmac('sha256', 'report|' . $m[1], (string)$salt), 0, 32), $m[2])) return null;
    $b64 = strtr($m[1], '-_', '+/');
    $j = json_decode((string)base64_decode($b64 . str_repeat('=', (4 - strlen($b64) % 4) % 4)), true);
    if (!is_array($j)) return null;
    foreach (array('k', 'm') as $f) if (!isset($j[$f]) || !preg_match('/^[a-f0-9]{8,32}$/', (string)$j[$f])) return null;
    if (!isset($j['t'], $j['e']) || (int)$j['t'] <= 0 || (int)$j['e'] < time()) return null;
    return array('kh' => (string)$j['k'], 'machine' => (string)$j['m'], 'ts' => (int)$j['t'], 'exp' => (int)$j['e']);
}

/* ---- the email itself ------------------------------------------------------ */
function sr_subject($sr) {
    $pc = isset($sr['pc']) ? (string)$sr['pc'] : '';
    return (!empty($sr['selfrun']) ? 'Your self-run service report - ' : 'Your service report - ') . ($pc !== '' ? $pc . ', ' : '') . date('j F', (int)$sr['ts']);
}

/**
 * The score panel - the one dark block in the email, so it reads as the report's
 * own header. The number's colour is semantic (blue from Good upwards, amber
 * below) and separate from the brand blue, so a poor score reads as a state.
 */
function rv_h_score($score, $verdict, $delta) {
    $s = (int)$score;
    $col = $s >= 68 ? '#4fb6f0' : '#f0b04f';
    $F = "'Segoe UI',-apple-system,Helvetica,Arial,sans-serif";
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:2px 0 22px 0;"><tr>'
         . '<td bgcolor="#0b1226" style="background-color:#0b1226;border-radius:12px;padding:22px 26px;">'
         . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
         . '<td valign="middle" width="150" style="width:150px;padding-right:22px;border-right:1px solid #22304f;">'
         . '<div style="font-family:' . $F . ';font-size:11px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;color:#7fb6e4 !important;padding-bottom:4px;">365 health score</div>'
         . '<div style="font-family:' . $F . ';font-size:56px;line-height:1;font-weight:800;color:' . $col . ' !important;letter-spacing:-1px;">' . $s . '<span style="font-size:26px;font-weight:700;">%</span></div>'
         . '</td>'
         . '<td valign="middle" style="padding-left:24px;">'
         . '<div style="font-family:' . $F . ';font-size:24px;font-weight:700;line-height:1.2;color:#ffffff !important;padding-bottom:6px;">' . rv_h($verdict) . '</div>'
         . '<div style="font-family:' . $F . ';font-size:15px;line-height:1.5;color:#b7c6e0 !important;">' . rv_h($delta) . '</div>'
         . '<div style="font-family:' . $F . ';font-size:13px;line-height:1.5;color:#7c8aa5 !important;padding-top:6px;">'
         . 'Measured, not modelled. Same scoring every service, so you can see exactly what changed.</div>'
         . '</td></tr></table></td></tr></table>';
}

/**
 * Security at a glance - the block customers worry about most, so it sits right
 * under the score. One row per fact the service actually READ, each with a state
 * dot: green ok, amber warn, grey info/unknown. A fact that could not be read says
 * so in grey; nothing is ever shown green by default.
 */
function rv_h_security($rows) {
    if (!is_array($rows) || !$rows) return '';
    $dots = array('ok' => '#1f9d55', 'warn' => '#e0961a', 'info' => '#9aa7bd', 'unknown' => '#9aa7bd');
    $h = '<div style="font-size:13px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:#7c8aa5 !important;margin:0 0 10px 0;">Security</div>'
       . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 22px 0;"><tr>'
       . '<td bgcolor="#f7f9fc" style="background-color:#f7f9fc;border:1px solid #e3eaf4;border-radius:10px;padding:4px 20px 6px 20px;">'
       . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">';
    $n = count($rows); $i = 0;
    foreach ($rows as $r) {
        $i++;
        $state = (isset($r[1]) && isset($dots[$r[1]])) ? $r[1] : 'unknown';
        $border = $i < $n ? 'border-bottom:1px solid #e9eef5;' : '';
        $h .= '<tr><td valign="top" width="22" style="width:22px;padding:14px 0 10px 0;' . $border . '">'
            . '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            . '<td width="12" height="12" bgcolor="' . $dots[$state] . '" style="width:12px;height:12px;background-color:' . $dots[$state] . ';border-radius:6px;font-size:0;line-height:0;">&nbsp;</td>'
            . '</tr></table></td>'
            . '<td valign="top" width="148" style="width:148px;padding:10px 12px 10px 6px;font-size:15px;font-weight:700;line-height:1.5;color:#0b1226 !important;' . $border . '">' . rv_h(isset($r[0]) ? $r[0] : '') . '</td>'
            . '<td valign="top" style="padding:10px 0;font-size:15px;line-height:1.5;color:' . ($state === 'warn' ? '#8a5200' : '#3d4d6d') . ' !important;' . $border . '">' . rv_h(isset($r[2]) ? $r[2] : '') . '</td></tr>';
    }
    return $h . '</table></td></tr></table>';
}

/** Programs check: programs the PC doesn't need, each with the factual reason from our list.
 *  Each row = array(shown name, reason, 'remove'|'not_needed'). */
function rv_h_progs($rows, $more = 0) {
    if (!is_array($rows) || !$rows) return '';
    $h = '<div style="font-size:13px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:#7c8aa5 !important;margin:0 0 10px 0;">Programs worth a look</div>'
       . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 8px 0;">';
    $n = count($rows); $i = 0;
    foreach ($rows as $r) {
        $i++;
        $label = rv_h(isset($r[0]) ? $r[0] : ''); $why = rv_h(isset($r[1]) ? $r[1] : '');
        if ($label === '') continue;
        $rm = isset($r[2]) && $r[2] === 'remove';
        $border = $i < $n ? 'border-bottom:1px solid #edf1f7;' : '';
        $h .= '<tr><td valign="top" width="30" style="width:30px;padding:9px 0;' . $border . '">'
            . '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            . '<td align="center" valign="middle" width="22" height="22" bgcolor="' . ($rm ? '#fdf0dc' : '#eef1f6') . '" style="width:22px;height:22px;background-color:' . ($rm ? '#fdf0dc' : '#eef1f6') . ';border-radius:11px;'
            . 'font-size:13px;font-weight:700;line-height:22px;color:' . ($rm ? '#9a5b00' : '#5b6b8a') . ' !important;mso-line-height-rule:exactly;">' . ($rm ? '!' : '&ndash;') . '</td>'
            . '</tr></table></td>'
            . '<td valign="top" style="padding:9px 0 9px 8px;font-size:16px;line-height:1.5;color:#0b1226 !important;' . $border . '">'
            . '<strong>' . $label . '</strong>' . ($why !== '' ? '<br><span style="font-size:14px;color:#5b6b8a !important;">' . $why . '</span>' : '')
            . '</td></tr>';
    }
    $h .= '</table>';
    return $h . rv_h_p(($more > 0 ? '&hellip;and ' . (int)$more . ' more in the full report. ' : '')
        . '<span style="color:#3d4d6d;">None of these is needed. Want them gone? Just reply and we will remove them for you.</span>');
}

/** The "what we did" checklist. Each row = array(label, detail). */
function rv_h_checks($title, $rows) {
    if (!is_array($rows) || !$rows) return '';
    $h = '<div style="font-size:13px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:#7c8aa5 !important;margin:0 0 10px 0;">' . rv_h($title) . '</div>'
       . '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 22px 0;">';
    $n = count($rows); $i = 0;
    foreach ($rows as $r) {
        $i++;
        $label = rv_h(isset($r[0]) ? $r[0] : ''); $detail = rv_h(isset($r[1]) ? $r[1] : '');
        if ($label === '') continue;
        $border = $i < $n ? 'border-bottom:1px solid #edf1f7;' : '';
        $h .= '<tr><td valign="top" width="30" style="width:30px;padding:9px 0;' . $border . '">'
            . '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            . '<td align="center" valign="middle" width="22" height="22" bgcolor="#e3f2fc" style="width:22px;height:22px;background-color:#e3f2fc;border-radius:11px;'
            . 'font-size:13px;font-weight:700;line-height:22px;color:#1266a8 !important;mso-line-height-rule:exactly;">&#10003;</td>'
            . '</tr></table></td>'
            . '<td valign="top" style="padding:9px 0 9px 8px;font-size:16px;line-height:1.5;color:#0b1226 !important;' . $border . '">'
            . '<strong>' . $label . '</strong>' . ($detail !== '' ? ' <span style="color:#5b6b8a !important;">&ndash; ' . $detail . '</span>' : '')
            . '</td></tr>';
    }
    return $h . '</table>';
}

/** Plain text - the first multipart part, and what text-only clients read. */
/** Did the service's "Update applications" step run? (a done row by that name). Owner, 14 Sep 2026:
 *  customers should know the service updates ALL their programs, not just Windows and Office - an
 *  out-of-date program is the back door attackers, now with AI doing the looking, hunt for. */
function sr_apps_updated($sr) {
    foreach ((array)(isset($sr['done']) ? $sr['done'] : array()) as $r) {
        if (is_array($r) && isset($r[0]) && preg_match('/^Update applications/i', (string)$r[0])) return true;
    }
    return false;
}
function sr_body($first, $sr) {
    $t = 'Hi ' . $first . ",\r\n\r\n"
       . (!empty($sr['selfrun'])
            ? "You ran your full 365 service on your " . ($sr['pc'] !== '' ? $sr['pc'] : 'computer') . " yourself. Here is the\r\n"
            : "Today's six-weekly service on your " . ($sr['pc'] !== '' ? $sr['pc'] : 'computer') . " is done. Here is the\r\n")
       . "short version - the full written report is one link away below, and it\r\n"
       . "is in your portal for good.\r\n\r\n";
    return $t . sr_pc_text($sr) . "\r\n"
        . 'Full report: ' . $sr['url'] . "\r\n"
        . "Your portal:  https://365techies.co.uk/portal/\r\n\r\n"
        . sr_text_tail($sr);
}
/** One computer's part of the report email, the score down to the facts. Shared by the one-computer email and the
 *  household email that carries several (27 Oct 2026, owner: "combine service reports for households with two or
 *  more computers"). */
function sr_pc_text($sr) {
    $score = isset($sr['score']) && $sr['score'] !== null ? (int)$sr['score'] : null;
    $t = '';
    if ($score !== null) {
        $t .= '  365 HEALTH SCORE   ' . $score . '%  ' . sr_verdict($score) . "\r\n"
            . '  ' . sr_delta($score, $sr['prev'], $sr['prev_ts']) . "\r\n\r\n";
    }
    if (!empty($sr['sec'])) {
        $t .= "Security\r\n";
        $mk = array('ok' => '[OK]', 'warn' => '[!!]', 'info' => '[--]', 'unknown' => '[??]');
        foreach ((array)$sr['sec'] as $r) {
            if (!isset($r[0]) || $r[0] === '') continue;
            $t .= '  ' . (isset($r[1], $mk[$r[1]]) ? $mk[$r[1]] : '[--]') . '  ' . $r[0] . (isset($r[2]) && $r[2] !== '' ? ' - ' . $r[2] : '') . "\r\n";
        }
        $t .= "\r\n";
    }
    // isset: entries queued before the programs check have no 'progs' at all
    if (!empty($sr['progs'])) {
        $t .= "Programs worth a look\r\n";
        foreach ((array)$sr['progs'] as $r) if (isset($r[0]) && $r[0] !== '') $t .= '  ' . ((isset($r[2]) && $r[2] === 'remove') ? '[!!]' : '[--]') . '  ' . $r[0] . (isset($r[1]) && $r[1] !== '' ? ' - ' . $r[1] : '') . "\r\n";
        if (!empty($sr['progs_more'])) $t .= '  ...and ' . (int)$sr['progs_more'] . " more in the full report\r\n";
        $t .= "  None of these is needed. Want them gone? Reply and we will remove them for you.\r\n\r\n";
    }
    if (!empty($sr['done'])) {
        $t .= (!empty($sr['selfrun']) ? "What the service did today\r\n" : "What we did today\r\n");
        foreach ((array)$sr['done'] as $r) if (isset($r[0]) && $r[0] !== '') $t .= '  - ' . $r[0] . (isset($r[1]) && $r[1] !== '' ? ' - ' . $r[1] : '') . "\r\n";
        $t .= "\r\n";
    }
    if (sr_apps_updated($sr)) {
        $t .= "Every program updated, not just Windows\r\n"
            . "  Criminals now use AI to hunt for a single out-of-date program to use as a\r\n"
            . "  back door, so the service updates all the programs on your computer - not\r\n"
            . "  only Windows and Microsoft 365. Keeping everything current is one of the\r\n"
            . "  most important things it does.\r\n\r\n";
    }
    if (!empty($sr['recs'])) {
        $t .= "One thing worth knowing\r\n";
        foreach ((array)$sr['recs'] as $rec) $t .= '  ' . $rec . "\r\n";
        $t .= "  No action needed unless you want it - just reply and we will quote.\r\n\r\n";
    } else {
        $t .= "Nothing for you to do - everything we checked came back fine.\r\n\r\n";
    }
    $asset = isset($sr['asset']) && is_array($sr['asset']) ? $sr['asset'] : array();
    $pcLine = $sr['pc'] . (!empty($asset['pc']) ? ($sr['pc'] !== '' ? ' - ' : '') . sr_bought($asset['pc']) : '');
    if ($pcLine !== '') $t .= '  Computer:      ' . $pcLine . "\r\n";
    $gtxt = isset($asset['pc']['guarantee']) ? (is_array($asset['pc']['guarantee']) ? (string)(isset($asset['pc']['guarantee']['text']) ? $asset['pc']['guarantee']['text'] : '') : (string)$asset['pc']['guarantee']) : '';
    if ($gtxt !== '') $t .= '  Guarantee:     ' . $gtxt . "\r\n";
    foreach (sr_drive_lines($asset) as $dl) $t .= '  Drive:         ' . $dl . "\r\n";
    if ($sr['os'] !== '') $t .= '  Windows:       ' . $sr['os'] . "\r\n";
    if ($sr['backup'] !== '') $t .= '  Backup:        ' . $sr['backup'] . "\r\n";
    // isset: entries queued before the field existed have no 'cost' at all
    if (isset($sr['cost']) && $sr['cost'] !== '') $t .= '  Running cost:  ' . $sr['cost'] . "\r\n";
    // Only a customer on a support plan is told when the next service is: to anyone else it
    // would promise a visit they do not pay for. A missing flag means NOT on a plan, so an
    // entry queued before this rule simply loses the line - the safe direction.
    if (!empty($sr['pro'])) $t .= '  Next service:  around ' . date('j F', (int)$sr['next_ts']) . " - we will be in touch, or move it in your portal\r\n";
    return $t;
}
/** The end of every report email (text): who has a copy, how to reach us, who we are, the sign-off. */
function sr_text_tail($sr) {
    return (!empty($sr['cc_to']) ? 'A copy of this report has gone to ' . $sr['cc_to'] . ", as you asked. Want that\r\nstopped? Reply to this email or ring 01202 775566.\r\n\r\n" : '')
        . "Anything not behaving the way it should? Reply to this email or ring\r\n"
        . "01202 775566 and we will make it right.\r\n\r\n"
        . "You know who we are: 365 Techies is a local family business - David and\r\n"
        . "Steve, Bournemouth, since 1995. We will never ask for passwords or payment\r\n"
        . "in an out-of-the-blue phone call or pop-up, and nobody rings on our behalf.\r\n"
        . "If anyone does, however official they sound, hang up and ring us on\r\n"
        . "01202 775566.\r\n\r\n"
        . rv_t_linkedin()
        . "David & Steve\r\n"
        . "365 Techies - family-run IT support in Bournemouth since 1995\r\n"
        . "01202 775566 - https://365techies.co.uk\r\n";
}

/** HTML twin, on the house shell. Says exactly what the text says. */
function sr_body_html($first, $sr, $famIntro = '', $famFoot = '') {
    $score = isset($sr['score']) && $sr['score'] !== null ? (int)$sr['score'] : null;
    $verdict = $score !== null ? sr_verdict($score) : '';
    $blocks = array(
        rv_h_p('Hi ' . rv_h($first) . ','),
        rv_h_p((!empty($sr['selfrun'])
                 ? 'You ran your full 365 service on your <strong style="color:#0b1226;">' . rv_h($sr['pc'] !== '' ? $sr['pc'] : 'computer') . '</strong> yourself. '
                 : 'Today&rsquo;s six-weekly service on your <strong style="color:#0b1226;">' . rv_h($sr['pc'] !== '' ? $sr['pc'] : 'computer') . '</strong> is done. ')
             . 'Here is the short version &ndash; the full written report is one tap away below, and it is in your portal for good.'),
    );
    return sr_html_wrap($sr, array_merge($blocks, sr_pc_html($sr), sr_html_tail($sr)), $famIntro, $famFoot);
}
/** One computer's part of the report email (HTML), the score down to the facts, then the button - or, in the
 *  household email ($multi), a plain link: one big button per email, never three. */
function sr_pc_html($sr, $multi = false) {
    $score = isset($sr['score']) && $sr['score'] !== null ? (int)$sr['score'] : null;
    $verdict = $score !== null ? sr_verdict($score) : '';
    $blocks = array();
    if ($score !== null) $blocks[] = rv_h_score($score, $verdict, sr_delta($score, $sr['prev'], $sr['prev_ts']));
    if (!empty($sr['sec'])) $blocks[] = rv_h_security($sr['sec']);
    if (!empty($sr['progs'])) $blocks[] = rv_h_progs($sr['progs'], isset($sr['progs_more']) ? (int)$sr['progs_more'] : 0);
    $blocks[] = rv_h_checks(!empty($sr['selfrun']) ? 'What the service did today' : 'What we did today', (array)$sr['done']);
    if (sr_apps_updated($sr)) $blocks[] = rv_h_p('<strong style="color:#0b1226;">Every program updated, not just Windows.</strong> Criminals now use AI to hunt for a single out-of-date program to use as a back door, so the service updates all the programs on your computer &ndash; not only Windows and Microsoft 365. Keeping everything current is one of the most important things it does.');
    if (!empty($sr['recs'])) {
        $rec = '<strong style="color:#0b1226;">One thing worth knowing.</strong> ' . rv_h($sr['recs'][0]);
        if (count($sr['recs']) > 1) $rec .= ' ' . rv_h($sr['recs'][1]);
        $rec .= ' <span style="color:#3d4d6d;">No action needed unless you want it &ndash; just reply and we will quote.</span>';
        $blocks[] = rv_h_note($rec);
    } else {
        $blocks[] = rv_h_note('<strong style="color:#0b1226;">Nothing for you to do.</strong> Everything we checked came back fine.');
    }
    $facts = array();
    $asset = isset($sr['asset']) && is_array($sr['asset']) ? $sr['asset'] : array();
    $pcLine = $sr['pc'] . (!empty($asset['pc']) ? ($sr['pc'] !== '' ? ' - ' : '') . sr_bought($asset['pc']) : '');
    if ($pcLine !== '') $facts['Computer'] = $pcLine;
    $gtxt = isset($asset['pc']['guarantee']) ? (is_array($asset['pc']['guarantee']) ? (string)(isset($asset['pc']['guarantee']['text']) ? $asset['pc']['guarantee']['text'] : '') : (string)$asset['pc']['guarantee']) : '';
    if ($gtxt !== '') $facts['Guarantee'] = $gtxt;
    $di = 0;
    foreach (sr_drive_lines($asset) as $dl) { $di++; $facts[$di === 1 ? 'Drive' : 'Drive ' . $di] = $dl; }
    if ($sr['os'] !== '') $facts['Windows'] = $sr['os'];
    if ($sr['backup'] !== '') $facts['Backup'] = $sr['backup'];
    if (isset($sr['cost']) && $sr['cost'] !== '') $facts['Running cost'] = $sr['cost'];
    // support-plan customers only - see the note in sr_body()
    if (!empty($sr['pro'])) $facts['Next service'] = 'Around ' . date('j F', (int)$sr['next_ts']) . ' - we will be in touch, or move it in your portal';
    $blocks[] = rv_h_facts($facts);
    if ($multi) {
        $blocks[] = '<p style="margin:2px 0 6px 0;font-size:16px;line-height:1.6;">'
                  . '<a href="' . rv_h($sr['url']) . '" style="color:#1266a8;font-weight:700;text-decoration:none;">View the full report for '
                  . rv_h($sr['pc'] !== '' ? $sr['pc'] : 'this computer') . ' &rarr;</a></p>';
        return $blocks;
    }
    $blocks[] = rv_h_cta('View the full report', $sr['url']);
    $blocks[] = '<p style="margin:14px 0 18px 0;font-size:14px;line-height:1.6;color:#7c8aa5 !important;text-align:center;">'
              . 'Also filed under Service reports in <a href="https://365techies.co.uk/portal/" style="color:#1266a8;font-weight:600;text-decoration:none;">your 365 portal</a>.</p>';
    return $blocks;
}
/** The end of every report email (HTML): who has a copy, how to reach us, who we are, LinkedIn. */
function sr_html_tail($sr) {
    $blocks = array();
    if (!empty($sr['cc_to'])) $blocks[] = rv_h_p('A copy of this report has gone to <strong style="color:#0b1226;">' . rv_h($sr['cc_to']) . '</strong>, as you asked. Want that stopped? Reply to this email or ring '
              . '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a>.');
    $blocks[] = rv_h_p('Anything not behaving the way it should? Reply to this email or ring '
              . '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a> '
              . 'and we will make it right. That is the point of using a family firm.');
    // the security line that matters most in a scam-heavy year: who we are, and that nobody
    // else ever rings on our behalf. A local family firm is the thing a cold caller cannot fake.
    $blocks[] = rv_h_panel('You know who we are',
                '365 Techies is a <strong style="color:#0b1226;">local family business</strong> &ndash; David and Steve, Bournemouth, since 1995. '
              . 'We will never ask for passwords or payment in an out-of-the-blue phone call or pop-up, and <strong style="color:#0b1226;">nobody rings on our behalf</strong>. '
              . 'If anyone does, however official they sound, hang up and ring us on '
              . '<a href="tel:+441202775566" style="color:#1266a8;font-weight:600;text-decoration:none;">01202&nbsp;775566</a>.');
    $blocks[] = rv_h_linkedin();
    return $blocks;
}
/** The one-computer report email's shell: a relative's intro and stop line when it is their copy. */
function sr_html_wrap($sr, $blocks, $famIntro = '', $famFoot = '') {
    $score = isset($sr['score']) && $sr['score'] !== null ? (int)$sr['score'] : null;
    $verdict = $score !== null ? sr_verdict($score) : '';
    // a relative's copy: the same report, with who asked for it on top and how to stop it underneath
    if ($famIntro !== '') array_unshift($blocks, rv_h_note($famIntro));
    if ($famFoot !== '') $blocks[] = '<p style="margin:14px 0 4px 0;font-size:13px;line-height:1.6;color:#7c8aa5 !important;">' . $famFoot . '</p>';
    $whoFor = !empty($sr['fam']) ? rv_first(isset($sr['fam']['for']) ? $sr['fam']['for'] : '') : '';
    if ($whoFor === 'there') $whoFor = '';
    return rv_html_shell(array(
        'title' => $famIntro !== '' ? ($whoFor !== '' ? 'A copy of ' . $whoFor . "'s service report" : 'A copy of a service report') : 'Your service report',
        'eyebrow' => 'Service report · ' . date('j F Y', (int)$sr['ts']),   // the shell escapes this: a literal dot, never an entity
        'heading' => $famIntro !== ''
            ? (($whoFor !== '' ? $whoFor . "'s " : 'The ') . (!empty($sr['selfrun']) ? 'self-run service is done' : 'six-weekly service is done'))
            : (!empty($sr['selfrun']) ? 'Your self-run service is done' : 'Your six-weekly service is done'),
        'preview' => ($score !== null ? $score . '% ' . $verdict . ' - ' : '') . (!empty($sr['selfrun']) ? 'what your self-run service did on your ' : 'what we did on your ') . ($sr['pc'] !== '' ? $sr['pc'] : 'computer') . ' today, and the one thing worth knowing.',
        'blocks' => $blocks,
        'after' => rv_h_referral(),
    ));
}

/** The sample the ?test=report send and the tests use. Fixed content, real shape. */
function sr_sample() {
    return array(
        'em' => 'info@365techies.co.uk', 'nm' => 'Steve',
        'pc' => 'Dell Latitude 3520', 'os' => 'Windows 11, version 24H2',
        'score' => 81, 'prev' => 78, 'prev_ts' => mktime(10, 0, 0, 7, 24, 2026),
        'ts' => mktime(11, 40, 0, 9, 4, 2026), 'next_ts' => mktime(9, 0, 0, 10, 16, 2026), 'pro' => true,
        'done' => array(
            array('Windows updates installed', '3, including one driver'),
            array('Applications updated', 'Chrome, Zoom, Adobe Reader'),
            array('System files verified', 'no problems found'),
            array('Security scan', 'clean'),
            array('Backup checked', 'Windows Backup ran successfully on 2 September'),
            array('Temporary files cleared', '1.2 GB'),
            array('Drives optimised', 'SSD trim'),
        ),
        'recs' => array('The battery now holds 59% of its original capacity - fine on the mains, but a replacement battery would restore proper portability.'),
        'sec' => array(
            array('Antivirus', 'ok', 'Real-time protection on - Microsoft Defender, definitions up to date'),
            array('Malwarebytes', 'info', 'Installed for manual scans (the free edition); Microsoft Defender is protecting in real time'),
            array('Firewall', 'ok', 'On for every network type'),
            array('Security scan', 'ok', 'Microsoft Defender quick scan today - nothing found'),
            array('Windows updates', 'ok', '3 installed, including one driver'),
            array('Windows version', 'ok', 'Windows 11 - fully supported'),
            array('Drive encryption', 'warn', 'BitLocker is on but no recovery key was found - worth saving one together'),
        ),
        // programs check sample: the FTC finding on Restoro (March 2024) and the lapsed-trial wording from the list
        'progs' => array(
            array('Restoro', 'Restoro is a \'PC repair\' program. In 2024 its maker and Reimage\'s paid US$26m to settle US Federal Trade Commission charges over fake Windows pop-ups and misleading scans; older people were particularly affected.', 'remove'),
            array('McAfee LiveSafe', "Installed, but it isn't the program protecting this PC - usually a trial that has ended. Removing it stops its reminders and any clash with the one that is.", 'not_needed'),
        ),
        'progs_more' => 0,
        'backup' => 'Windows Backup - last completed 2 September',
        'cost' => 'About £9.53–£29 a year at a typical 30p a unit, on about 8.7 hours a day (estimated for this kind of PC)',
        'asset' => array(
            // the sample is already in the CLEANED shape sr_record stores (guarantee = text)
            'pc' => array('date' => '2024-03-14', 'num' => '1187', 'age' => '2 years 5 months',
                          'guarantee' => '365 Techies 5-year guarantee to 14 March 2029 - 2 years 6 months left, while you are on a support plan'),
            'drives' => array(array('model' => 'CT1000P3PSSD8', 'date' => '2024-03-14', 'num' => '1187', 'age' => '2 years 5 months')),
            'terms' => array(array('model' => 'CT1000P3PSSD8', 'text' => "Maker's guarantee: 5 years or the drive's rated bytes written, whichever first - 12.6 TB written so far - to 14 March 2029")),
        ),
        'url' => 'https://365techies.co.uk/portal/',
        'st' => 'sample',
    );
}

/* ---- queue it: called by pcm.php reportup (kind=service) --------------------
   $summary is the uploader's structured twin (scoren/score, model/pc, os, notes,
   done, backup, next); $cust the customer record (email, name); $prev the previous
   scored service {ts, score} or empty. Returns what happened, for the upload reply. */
/** Is a technician's visit booked for this person within 36 hours of a report? Then the app's
 *  "Run my full 365 service" button was pressed during that visit - the team runs the service
 *  over Splashtop from the customer's own app - and the report is the visit's report, not a
 *  self-run. Same window and same queue the superseding rule below uses (rv_record queues every
 *  booking with its visit end when it is made, so the entry exists before the service runs).
 *  14 Sep 2026: the owner ran two booked services from the app and both came out "self-run". */
function sr_visit_booked($email, $ts, $name = '', $sbv = null) {
    $email = strtolower(trim((string)$email));
    if ($email === '' && sr_name_key($name) === '') return false;
    if (is_array($sbv) && sr_visit_in_list($sbv, $email, $ts, $name)) return true;   // SimplyBook's list, via the poller
    list($lk, $q) = rvq_open();
    if (!$lk) return false;
    $hit = sr_visit_booked_in($q, $email, $ts, $name);
    rvq_close($lk);
    return $hit;
}
/** SimplyBook's booking list as the poller last stamped it ($db['sbv']: bid, em, nm, start, end): does
 *  this person have a visit ending within 36 h of $ts? Same email or same first + last name. This is the
 *  source that actually knows about the 6-weekly plan visits; the review queue does not (see bkpoll). */
function sr_visit_in_list($rows, $email, $ts, $name = '') {
    $email = strtolower(trim((string)$email)); $nk = sr_name_key($name);
    if (($email === '' && $nk === '') || !is_array($rows)) return false;
    foreach ($rows as $v) {
        if (!is_array($v)) continue;
        $end = isset($v['end']) ? (int)$v['end'] : 0;
        if ($end <= 0 || abs($end - (int)$ts) > 129600) continue;
        if ($email !== '' && (isset($v['em']) ? strtolower((string)$v['em']) : '') === $email) return true;
        if ($nk !== '' && sr_name_key(isset($v['nm']) ? $v['nm'] : '') === $nk) return true;
    }
    return false;
}
/** "Mr John Ridd" / "john  ridd " -> "john ridd": first + last name, lower-case, titles dropped.
 *  '' for a single name, which is too loose to match a visit on. */
function sr_name_key($n) {
    $n = strtolower(trim((string)$n));
    $n = preg_replace('/[^a-z ]+/', ' ', $n);
    $t = array_values(array_filter(explode(' ', $n), function ($w) {
        return $w !== '' && !in_array($w, array('mr', 'mrs', 'ms', 'miss', 'dr', 'prof', 'rev', 'sir', 'and'), true);
    }));
    if (count($t) < 2) return '';
    return $t[0] . ' ' . $t[count($t) - 1];
}
/** The same question over a queue the caller already holds open (the lock is not re-entrant).
 *  A row is that person's visit when it ends within 36 h of the report AND carries either the same
 *  email or the same first + last name. The name fallback exists because the team's booking often
 *  carries a different address from the portal record (SimplyBook's client entry, a spouse, an old
 *  one): on 14 Sep 2026 three booked visits matched on nothing by email alone. */
function sr_visit_booked_in($q, $email, $ts, $name = '') {
    $email = strtolower(trim((string)$email));
    $nk = sr_name_key($name);
    if ($email === '' && $nk === '') return false;
    foreach ((array)(isset($q['q']) ? $q['q'] : array()) as $e) {
        if ((isset($e['st']) ? $e['st'] : '') === 'cancelled') continue;
        $end = isset($e['end']) ? (int)$e['end'] : 0;
        if ($end <= 0 || abs($end - (int)$ts) > 129600) continue;
        if ($email !== '' && (isset($e['em']) ? strtolower((string)$e['em']) : '') === $email) return true;
        if ($nk !== '' && sr_name_key(isset($e['nm']) ? $e['nm'] : '') === $nk) return true;
    }
    return false;
}

/** One shot, 14 Sep 2026. Two booked six-weekly services were run from the customer's app over
 *  Splashtop and emailed as "Your self-run service report" before the booked-visit rule above
 *  existed (c8741559). Owner: "send today's service reports again ... it doesn't look good saying
 *  self service when we have done the service as the customer's 6 weekly service". For every SENT
 *  self-run report in the window whose person had a booked visit within 36 h: queue the same report
 *  again as the visit's (six-weekly wording, same content and link), flip the portal's report tag in
 *  pcm-data.json from self-run to service, supersede the visit's own job-done email as a visit
 *  report does, and say so in Slack. Guarded by a flag in the queue AND a window that closed at
 *  10:45 UTC on 14 Sep 2026, so it can never touch a later report. Called by pcm-bkpoll.php ahead
 *  of sr_process, so the copies go out on the same five-minute run. */
function sr_resend_as_visit_once($dataFile = null, $from = 1789344000, $to = 1789382700) {
    global $SR_LIVE;
    $sbv = array();
    if (is_string($dataFile) && $dataFile !== '' && file_exists($dataFile)) {
        $dlk0 = @fopen($dataFile . '.lock', 'c'); if ($dlk0) @flock($dlk0, LOCK_EX);
        $db0 = @json_decode((string)@file_get_contents($dataFile), true);
        if ($dlk0) { @flock($dlk0, LOCK_UN); @fclose($dlk0); }
        if (is_array($db0) && isset($db0['sbv']) && is_array($db0['sbv'])) $sbv = $db0['sbv'];
    }
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if (!empty($q['sr_resend_visit_1'])) { rvq_close($lk); return array('skip' => 'done'); }
    $names = array(); $refs = array(); $sup = 0;
    $diag = array('entries' => count($q['sr']), 'selfrun_sent' => 0, 'in_window' => 0, 'booked' => 0, 'bookings' => count($q['q']), 'sbv' => count($sbv));   // counts only, for the one-time Slack line
    foreach ($q['sr'] as $id => $e) {
        if (empty($e['selfrun']) || (isset($e['st']) ? $e['st'] : '') !== 'sent' || !empty($e['resent_as'])) continue;
        $diag['selfrun_sent']++;
        $ts = isset($e['ts']) ? (int)$e['ts'] : 0;
        if ($ts < (int)$from || $ts > (int)$to) continue;
        $diag['in_window']++;
        $em = strtolower(trim((string)(isset($e['em']) ? $e['em'] : '')));
        $enm = isset($e['nm']) ? (string)$e['nm'] : '';
        if (!sr_visit_booked_in($q, $em, $ts, $enm) && !sr_visit_in_list($sbv, $em, $ts, $enm)) {
            // counts only: how close the nearest same-email row is, and what sits in the window under other addresses
            $same = 0; $near = null; $win = 0; $nmw = 0; $nk = sr_name_key($enm);
            foreach ($q['q'] as $b) {
                $bend = isset($b['end']) ? (int)$b['end'] : 0; $d = $bend > 0 ? abs($bend - $ts) : null;
                if ($em !== '' && (isset($b['em']) ? strtolower((string)$b['em']) : '') === $em) { $same++; if ($d !== null && ($near === null || $d < $near)) $near = $d; }
                if ($d !== null && $d <= 129600) { $win++; if ($nk !== '' && sr_name_key(isset($b['nm']) ? $b['nm'] : '') === $nk) $nmw++; }
            }
            $sw = 0; foreach ($sbv as $v) { $vend = is_array($v) && isset($v['end']) ? (int)$v['end'] : 0; if ($vend > 0 && abs($vend - $ts) <= 129600) $sw++; }
            $diag['rows'][] = array('same_email' => $same, 'nearest_h' => ($near === null ? null : round($near / 3600, 1)), 'in_window_any' => $win, 'name_hits' => $nmw, 'has_name' => ($nk !== ''), 'sbv_in_window' => $sw);
            continue;
        }
        $diag['booked']++;
        $nid = $id . '-visit';
        if (isset($q['sr'][$nid])) continue;
        $n = $e;
        unset($n['snd'], $n['sent_ts'], $n['why'], $n['resent_as']);
        $n['selfrun'] = false; $n['st'] = 'pending'; $n['tries'] = 0; $n['made'] = time(); $n['resend_of'] = $id;
        $q['sr'][$nid] = $n;
        $q['sr'][$id]['resent_as'] = $nid;
        // one email per service: the visit's own job-done email is carried by the report, as in sr_record
        foreach ($q['q'] as $bid => $b) {
            if ((isset($b['em']) ? strtolower((string)$b['em']) : '') !== $em) continue;
            if ((isset($b['dn']) ? $b['dn'] : 'pending') !== 'pending') continue;
            $end = isset($b['end']) ? (int)$b['end'] : 0;
            if ($end > 0 && abs($end - $ts) <= 129600) { $q['q'][$bid]['dn'] = 'superseded'; $q['q'][$bid]['dn_by'] = $nid; $sup++; }
        }
        $names[] = isset($e['nm']) ? $e['nm'] : '';
        $refs[] = $id;
    }
    // latch only once something was re-queued (a missing booking row must not burn the one chance),
    // or a day after the window, when there is nothing left to find
    if ($names || time() > (int)$to + 86400) $q['sr_resend_visit_1'] = time();
    // nothing matched: say so ONCE (counts only, no names) so the reason is visible without server access
    $sayDiag = (!$names && empty($q['sr_resend_visit_1_diag3']));
    if ($sayDiag) $q['sr_resend_visit_1_diag3'] = time();
    rvq_save($q);
    rvq_close($lk);
    if ($sayDiag && $SR_LIVE) rv_slack(':mag: 365 mail: re-send check found nothing to re-queue - ' . json_encode($diag));
    // the portal's report list: 'selfrun' -> 'service' on the machine record, under the lock the app uses.
    // A file that will not parse is left alone (refuse-to-wipe), exactly as the poller treats it.
    $flipped = 0;
    if ($refs && is_string($dataFile) && $dataFile !== '' && file_exists($dataFile)) {
        $dlk = @fopen($dataFile . '.lock', 'c'); if ($dlk) @flock($dlk, LOCK_EX);
        $db = @json_decode((string)@file_get_contents($dataFile), true);
        if (is_array($db) && isset($db['customers']) && is_array($db['customers'])) {
            foreach ($refs as $id) {
                $p = explode('-', $id);            // kh-machine-ts: none of the three holds a dash
                if (count($p) !== 3) continue;
                list($kh, $machine, $ts) = $p;
                foreach ($db['customers'] as $key => $c) {
                    if (substr(hash('sha256', (string)$key), 0, 12) !== $kh) continue;
                    if (isset($c['machines'][$machine]['repk'][(string)$ts]) && $c['machines'][$machine]['repk'][(string)$ts] === 'selfrun') {
                        $db['customers'][$key]['machines'][$machine]['repk'][(string)$ts] = 'service'; $flipped++;
                    }
                    break;
                }
            }
            if ($flipped > 0) {
                $tmp = $dataFile . '.' . getmypid() . '.tmp';
                { require_once __DIR__ . '/pcm-dbsafe-lib.php'; pcm_db_put($tmp, $db, $dataFile); }   // 8 Oct 2026: never an empty file over the customers
            }
        }
        if ($dlk) { @flock($dlk, LOCK_UN); @fclose($dlk); }
    }
    if ($names && $SR_LIVE) rv_slack(':repeat: 365 mail: re-sending ' . count($names) . ' service report(s) as the 6-weekly report' . rv_name_list($names) . ' - they went out tagged self-run before the booked-visit rule (portal tag corrected on ' . $flipped . ')');
    return array('requeued' => count($names), 'superseded' => $sup, 'portal_flipped' => $flipped, 'diag' => $diag);
}

function sr_record($key, $machine, $ts, $summary, $cust, $prev = array()) {
    global $SR_LINK_DAYS;
    $email = strtolower(trim((string)(isset($cust['email']) ? $cust['email'] : '')));
    if ($email === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) return array('queued' => false, 'why' => 'no_email');
    $kh = substr(hash('sha256', (string)$key), 0, 12);
    $machine = preg_replace('/[^a-f0-9]/', '', (string)$machine);
    $ts = (int)$ts;
    if ($machine === '' || $ts <= 0) return array('queued' => false, 'why' => 'bad_ref');
    $id = $kh . '-' . $machine . '-' . $ts;
    $summary = is_array($summary) ? $summary : array();
    list($lk, $q) = rvq_open();
    if (!$lk) return array('queued' => false, 'why' => 'locked');
    foreach ($q['sr'] as $k => $v) if ((isset($v['ts']) ? (int)$v['ts'] : 0) < time() - 5184000) unset($q['sr'][$k]);   // 60 days
    if (isset($q['sr'][$id])) { rvq_close($lk); return array('queued' => false, 'why' => 'duplicate'); }
    $done = array();
    foreach ((array)(isset($summary['done']) ? $summary['done'] : array()) as $d) {
        if (!is_array($d)) continue;
        $lab = sr_clean(isset($d[0]) ? $d[0] : '', 60);
        if ($lab === '') continue;
        $done[] = array($lab, sr_clean(isset($d[1]) ? $d[1] : '', 110));
        if (count($done) >= 12) break;
    }
    $recs = array();
    foreach ((array)(isset($summary['notes']) ? $summary['notes'] : array()) as $r) {
        $r = sr_clean($r, 240);
        if ($r !== '') $recs[] = $r;
        if (count($recs) >= 2) break;
    }
    // security at a glance: [label, state, detail] per fact the service actually read.
    // The state is a closed vocabulary; anything else is dropped rather than guessed.
    $sec = array();
    foreach ((array)(isset($summary['security']) ? $summary['security'] : array()) as $row) {
        if (!is_array($row)) continue;
        $lab = sr_clean(isset($row[0]) ? $row[0] : '', 40);
        $state = isset($row[1]) ? strtolower(trim((string)$row[1])) : '';
        if ($lab === '' || !in_array($state, array('ok', 'warn', 'info', 'unknown'), true)) continue;
        $sec[] = array($lab, $state, sr_clean(isset($row[2]) ? $row[2] : '', 140));
        if (count($sec) >= 10) break;   // v4.12 adds a Network row: 8 would drop Drive encryption on a PC with Malwarebytes
    }
    // programs check (evaluated by reportup against OUR list - see pcm-programs-lib.php): programs the PC doesn't need,
    // as [shown name, reason, verdict]. Remote-access tools are never put in the customer's email (staff only).
    $progs = array(); $progsMore = 0;
    $pin = isset($summary['progs']['unneeded']) && is_array($summary['progs']['unneeded']) ? $summary['progs']['unneeded'] : array();
    foreach ($pin as $u) {
        if (!is_array($u)) continue;
        $pn = sr_clean(isset($u['dn']) && (string)$u['dn'] !== '' ? $u['dn'] : (isset($u['name']) ? $u['name'] : ''), 60);
        if ($pn === '') continue;
        if (count($progs) >= 6) { $progsMore++; continue; }
        $progs[] = array($pn, sr_clean(isset($u['reason']) ? $u['reason'] : '', 240), (isset($u['verdict']) && $u['verdict'] === 'remove') ? 'remove' : 'not_needed');
    }
    $score = null;
    if (isset($summary['scoren']) && is_numeric($summary['scoren'])) $score = max(0, min(100, (int)$summary['scoren']));
    elseif (preg_match('/(\d{1,3})\s*%/', (string)(isset($summary['score']) ? $summary['score'] : ''), $sm)) $score = max(0, min(100, (int)$sm[1]));
    $pc = sr_clean(isset($summary['model']) && (string)$summary['model'] !== '' ? $summary['model'] : (isset($summary['pc']) ? $summary['pc'] : ''), 80);
    $exp = time() + 86400 * max(1, (int)$SR_LINK_DAYS);
    $q['sr'][$id] = array(
        'em' => $email, 'nm' => rv_clean_name(isset($cust['name']) ? $cust['name'] : ''),
        'pc' => $pc, 'os' => sr_clean(isset($summary['os']) ? $summary['os'] : '', 80),
        'score' => $score,
        'prev' => (isset($prev['score']) && $prev['score'] !== null) ? (int)$prev['score'] : null,
        'prev_ts' => isset($prev['ts']) ? (int)$prev['ts'] : 0,
        'done' => $done, 'recs' => $recs, 'sec' => $sec,
        'progs' => $progs, 'progs_more' => $progsMore,
        'asset' => sr_asset_clean(isset($summary['asset']) ? $summary['asset'] : null),
        'backup' => sr_clean(isset($summary['backup']) ? $summary['backup'] : '', 160),
        // v4.4+: what the PC costs to run, worded by the tool from Windows' own on/off record (the app's
        // "Power & running cost" sums). Empty from an older tool, or when Windows kept no record.
        'cost' => sr_clean(isset($summary['cost']) ? $summary['cost'] : '', 160),
        'next_ts' => sr_next_ts(isset($summary['next']) ? $summary['next'] : '', $ts),
        // the same field the guarantee wording branches on, read once at upload time
        'pro' => ((string)(isset($cust['tier']) ? $cust['tier'] : 'free') === 'pro'),
        // the customer ran the service themselves from the app: the email must not say "we did"
        'selfrun' => !empty($summary['selfrun']),
        'ts' => $ts, 'exp' => $exp,
        'url' => sr_link($kh, $machine, $ts, $exp, $q['salt']),
        'st' => 'pending', 'tries' => 0, 'made' => time(),
        // 27 Oct 2026, the household email: which computer this is, and how many the customer has in use (seen in the
        // last 60 days), so sr_process can wait a little for the others serviced the same day and send them together
        'mach' => $machine, 'npc' => sr_active_pcs($cust),
    );
    // A copy for the relative the customer named (report_cc, set by staff once the customer has said yes).
    // It is queued as its own entry so it is sent, retried and stopped on its own, and the customer's email
    // says it went - nothing about this is hidden from the person whose PC it is.
    $famCopy = false;
    $fam = sr_family_cc($cust, $email);
    if ($fam !== null && !isset($q['sr'][$id . '-f'])) {
        $copy = $q['sr'][$id];
        $copy['em'] = $fam['em'];
        $copy['fam'] = array('to' => $fam['nm'], 'for' => $q['sr'][$id]['nm']);
        $q['sr'][$id . '-f'] = $copy;
        $q['sr'][$id]['cc_to'] = rv_first($fam['nm']) !== 'there' ? rv_first($fam['nm']) : 'your family member';
        $famCopy = true;
    }
    // ONE email per service: a pending visit record for the same person within 36 hours
    // of this report is superseded - the report email carries everything it would have.
    $sup = 0;
    foreach ((empty($summary['selfrun']) ? $q['q'] : array()) as $bid => $e) {   // a self-run is not a visit: it never supersedes a visit's own email
        if ((isset($e['em']) ? $e['em'] : '') !== $email) continue;
        if ((isset($e['dn']) ? $e['dn'] : 'pending') !== 'pending') continue;
        $end = isset($e['end']) ? (int)$e['end'] : 0;
        if ($end > 0 && abs($end - $ts) <= 129600) { $q['q'][$bid]['dn'] = 'superseded'; $q['q'][$bid]['dn_by'] = $id; $sup++; }
    }
    rvq_save($q);
    rvq_close($lk);
    return array('queued' => true, 'id' => $id, 'superseded' => $sup, 'score' => $score, 'family' => $famCopy);
}

/* ---- a copy for a family member (v28). The owner's easier alternative to the app's Family view: a
   relative the customer names gets each service report by email. Staff set report_cc in the admin
   console ONLY once the customer has said yes; it records when and who, and no copy is queued without
   that. The relative's email says who asked for it and carries its own one-click stop link, which
   stops their copy only - the customer's own report is untouched. */
function sr_family_cc($cust, $email) {
    $f = (is_array($cust) && isset($cust['report_cc']) && is_array($cust['report_cc'])) ? $cust['report_cc'] : array();
    $fe = strtolower(trim((string)(isset($f['email']) ? $f['email'] : '')));
    if ($fe === '' || !filter_var($fe, FILTER_VALIDATE_EMAIL) || $fe === strtolower(trim((string)$email))) return null;
    if (empty($f['ok'])) return null;   // no recorded consent, no copy
    return array('em' => $fe, 'nm' => rv_clean_name(isset($f['name']) ? $f['name'] : ''));
}
function sr_fam_token($eh, $salt) { return substr(hash_hmac('sha256', 'famcopy|' . $eh, (string)$salt), 0, 24); }
function sr_fam_stop_url($email, $salt) {
    $eh = sha1(strtolower(trim((string)$email)));
    return 'https://365techies.co.uk/api/pcm-review.php?fu=' . $eh . '&t=' . sr_fam_token($eh, $salt);
}
function sr_fam_names($sr) {
    $to = rv_first(isset($sr['fam']['to']) ? $sr['fam']['to'] : '');
    $for = rv_first(isset($sr['fam']['for']) ? $sr['fam']['for'] : '');
    return array($to, $for === 'there' ? '' : $for);
}
function sr_fam_subject($sr) {
    list($to, $for) = sr_fam_names($sr);
    $pc = isset($sr['pc']) ? (string)$sr['pc'] : '';
    return ($for !== '' ? $for . "'s" : 'A') . ' service report, sent at their request - ' . ($pc !== '' ? $pc . ', ' : '') . date('j F', (int)$sr['ts']);
}
function sr_fam_body($sr, $salt) {
    list($to, $for) = sr_fam_names($sr);
    $who = $for !== '' ? $for : 'Our customer';
    return 'Hi ' . $to . ",\r\n\r\n"
         . $who . ' asked us to send you a copy of each service report for their computer, so you' . "\r\n"
         . "can see it is being looked after. Here it is, exactly as we sent it to " . ($for !== '' ? $for : 'them') . ".\r\n\r\n"
         . "------------------------------------------------------------------------\r\n\r\n"
         . sr_body($for !== '' ? $for : 'there', $sr)
         . "\r\n------------------------------------------------------------------------\r\n"
         . 'You are getting this because ' . $who . " asked us to copy you in. To stop your copies\r\n"
         . '(it only stops yours): ' . sr_fam_stop_url(isset($sr['em']) ? $sr['em'] : '', $salt) . "\r\n"
         . "Or just reply to this email, or ring 01202 775566.\r\n";
}
function sr_fam_body_html($sr, $salt) {
    list($to, $for) = sr_fam_names($sr);
    $who = $for !== '' ? $for : 'Our customer';
    $intro = 'Hi ' . rv_h($to) . '. <strong style="color:#0b1226;">' . rv_h($who) . '</strong> asked us to send you a copy of each service report for their computer, '
           . 'so you can see it is being looked after. Here it is, exactly as we sent it to ' . rv_h($for !== '' ? $for : 'them') . '.';
    $foot = 'You are getting this because ' . rv_h($who) . ' asked us to copy you in. '
          . '<a href="' . rv_h(sr_fam_stop_url(isset($sr['em']) ? $sr['em'] : '', $salt)) . '" style="color:#1266a8;font-weight:600;">Stop my copies</a> '
          . '(only yours stop), or reply to this email, or ring 01202&nbsp;775566.';
    return sr_body_html($for !== '' ? $for : 'there', $sr, $intro, $foot);
}

/* ---- the household email (27 Oct 2026, owner: "combine service reports for households with two or more computers").
   A customer whose computers are serviced on the same day used to get one email per computer, minutes apart. Now
   sr_process sends their reports together: one email, one section per computer (the same blocks the one-computer email
   uses), one link per report instead of one big button each, and the shared ending once. */
function sr_multi_pcs($list) {
    $n = array(); foreach ($list as $sr) $n[] = $sr['pc'] !== '' ? $sr['pc'] : 'a computer';
    return $n;
}
function sr_multi_subject($list) {
    return 'Your service reports - ' . count($list) . ' computers, ' . date('j F', (int)$list[0]['ts']);
}
function sr_multi_intro_t($list) {
    $self = true; foreach ($list as $sr) if (empty($sr['selfrun'])) $self = false;
    return ($self ? 'You ran your full 365 service on ' . count($list) . " computers yourself. Here is the short\r\n"
                  : "Today's six-weekly service on your " . count($list) . " computers is done. Here is the short\r\n")
         . "version for each - every full report is one link away, and they are all in\r\nyour portal for good.\r\n\r\n";
}
function sr_multi_body($first, $list) {
    $t = 'Hi ' . $first . ",\r\n\r\n" . sr_multi_intro_t($list);
    foreach ($list as $sr) {
        $pc = $sr['pc'] !== '' ? $sr['pc'] : 'Computer';
        $t .= strtoupper($pc) . "\r\n" . str_repeat('-', min(72, strlen($pc))) . "\r\n" . sr_pc_text($sr) . "\r\n" . 'Full report: ' . $sr['url'] . "\r\n\r\n";
    }
    return $t . "Your portal:  https://365techies.co.uk/portal/\r\n\r\n" . sr_text_tail($list[0]);
}
function sr_multi_body_html($first, $list, $famIntro = '', $famFoot = '') {
    $self = true; foreach ($list as $sr) if (empty($sr['selfrun'])) $self = false;
    $blocks = array(rv_h_p('Hi ' . rv_h($first) . ','),
        rv_h_p(($self ? 'You ran your full 365 service on <strong style="color:#0b1226;">' . count($list) . ' computers</strong> yourself. '
                      : 'Today&rsquo;s six-weekly service on your <strong style="color:#0b1226;">' . count($list) . ' computers</strong> is done. ')
             . 'Here is the short version for each &ndash; every full report is one tap away, and they are all in your portal for good.'));
    foreach ($list as $sr) {
        $blocks[] = '<h2 style="margin:28px 0 12px 0;padding-top:18px;border-top:1px solid #e3eaf4;font-size:21px;line-height:1.3;font-weight:700;color:#0b1226 !important;">'
                  . rv_h($sr['pc'] !== '' ? $sr['pc'] : 'Computer') . '</h2>';
        $blocks = array_merge($blocks, sr_pc_html($sr, true));
    }
    $blocks[] = '<p style="margin:18px 0 18px 0;font-size:14px;line-height:1.6;color:#7c8aa5 !important;text-align:center;">'
              . 'All filed under Service reports in <a href="https://365techies.co.uk/portal/" style="color:#1266a8;font-weight:600;text-decoration:none;">your 365 portal</a>.</p>';
    $blocks = array_merge($blocks, sr_html_tail($list[0]));
    if ($famIntro !== '') array_unshift($blocks, rv_h_note($famIntro));
    if ($famFoot !== '') $blocks[] = '<p style="margin:14px 0 4px 0;font-size:13px;line-height:1.6;color:#7c8aa5 !important;">' . $famFoot . '</p>';
    $scores = array(); foreach ($list as $sr) if (isset($sr['score']) && $sr['score'] !== null) $scores[] = ($sr['pc'] !== '' ? $sr['pc'] : 'computer') . ' ' . (int)$sr['score'] . '%';
    $whoFor = !empty($list[0]['fam']) ? rv_first(isset($list[0]['fam']['for']) ? $list[0]['fam']['for'] : '') : '';
    if ($whoFor === 'there') $whoFor = '';
    return rv_html_shell(array(
        'title' => $famIntro !== '' ? 'A copy of service reports' : 'Your service reports',
        'eyebrow' => 'Service reports · ' . date('j F Y', (int)$list[0]['ts']),
        'heading' => $famIntro !== '' ? (($whoFor !== '' ? $whoFor . "'s " : 'The ') . 'six-weekly service is done') : ($self ? 'Your self-run service is done' : 'Your six-weekly service is done'),
        'preview' => count($list) . ' computers' . ($scores ? ' - ' . implode(', ', $scores) : '') . '. What we did on each today.',
        'blocks' => $blocks,
        'after' => rv_h_referral(),
    ));
}
function sr_fam_multi_subject($list) {
    list($to, $for) = sr_fam_names($list[0]);
    return ($for !== '' ? $for . "'s" : 'A') . ' service reports, sent at their request - ' . count($list) . ' computers, ' . date('j F', (int)$list[0]['ts']);
}
function sr_fam_multi_body($list, $salt) {
    list($to, $for) = sr_fam_names($list[0]);
    $who = $for !== '' ? $for : 'Our customer';
    return 'Hi ' . $to . ",\r\n\r\n"
         . $who . ' asked us to send you a copy of each service report for their computers, so you' . "\r\n"
         . "can see they are being looked after. Here they are, exactly as we sent them to " . ($for !== '' ? $for : 'them') . ".\r\n\r\n"
         . "------------------------------------------------------------------------\r\n\r\n"
         . sr_multi_body($for !== '' ? $for : 'there', $list)
         . "\r\n------------------------------------------------------------------------\r\n"
         . 'You are getting this because ' . $who . " asked us to copy you in. To stop your copies\r\n"
         . '(it only stops yours): ' . sr_fam_stop_url(isset($list[0]['em']) ? $list[0]['em'] : '', $salt) . "\r\n"
         . "Or just reply to this email, or ring 01202 775566.\r\n";
}
function sr_fam_multi_body_html($list, $salt) {
    list($to, $for) = sr_fam_names($list[0]);
    $who = $for !== '' ? $for : 'Our customer';
    $intro = 'Hi ' . rv_h($to) . '. <strong style="color:#0b1226;">' . rv_h($who) . '</strong> asked us to send you a copy of each service report for their computers, '
           . 'so you can see they are being looked after. Here they are, exactly as we sent them to ' . rv_h($for !== '' ? $for : 'them') . '.';
    $foot = 'You are getting this because ' . rv_h($who) . ' asked us to copy you in. '
          . '<a href="' . rv_h(sr_fam_stop_url(isset($list[0]['em']) ? $list[0]['em'] : '', $salt)) . '" style="color:#1266a8;font-weight:600;">Stop my copies</a> '
          . '(only yours stop), or reply to this email, or ring 01202&nbsp;775566.';
    return sr_multi_body_html($for !== '' ? $for : 'there', $list, $intro, $foot);
}
/** How many of the customer's computers are in use: seen by PC Manager in the last 60 days (one with no date counts). */
function sr_active_pcs($cust) {
    $n = 0;
    foreach ((is_array($cust) && isset($cust['machines']) && is_array($cust['machines']) ? $cust['machines'] : array()) as $m) {
        if (!is_array($m)) continue;
        $seen = isset($m['seen']) ? strtotime((string)$m['seen'] . ' UTC') : false;
        if ($seen === false || $seen > time() - 5184000) $n++;
    }
    return max(1, $n);
}
/** Which computer a queued report is for: its own field, else the middle of its id (kh-machine-ts[-f]). */
function sr_mach_of($id, $e) {
    if (!empty($e['mach'])) return (string)$e['mach'];
    return preg_match('/^[a-f0-9]+-([a-f0-9]+)-\d+/', (string)$id, $m) ? $m[1] : (string)$id;
}

/* ---- send them. Mirrors dn_process: quiet hours, mark-before-send, release the
   lock before SMTP, three tries, Slack heartbeat. Never opt-out gated (transactional). */
function sr_process($cap = 5) {
    global $SR_LIVE, $SR_LIVE_SINCE;
    $h = (int)date('G');
    if (!defined('RV_ANY_HOUR') && ($h < 9 || $h >= 20)) return array('skip' => 'quiet_hours');   // RV_ANY_HOUR: defined by CLI tests only
    list($lk, $q) = rvq_open();
    if (!$lk) return array('skip' => 'locked');
    if ((isset($q['srrun_ts']) ? $q['srrun_ts'] : 0) > time() - 60) { rvq_close($lk); return array('skip' => 'ran_recently'); }
    $q['srrun_ts'] = time();
    $picked = array(); $due = 0; $held = 0; $waiting = 0; $super = 0; $cand = array();
    $salt = isset($q['salt']) ? (string)$q['salt'] : '';
    foreach ($q['sr'] as $id => $e) {
        $st = isset($e['st']) ? $e['st'] : 'pending';
        if (!empty($e['fam']) && $st === 'pending' && isset($e['em']) && isset($q['famout'][sha1(strtolower(trim((string)$e['em'])))])) { $q['sr'][$id]['st'] = 'skipped'; $q['sr'][$id]['why'] = 'family_stopped'; continue; }
        $retryable = ($st === 'sending' && (isset($e['snd']) ? $e['snd'] : 0) < time() - 600 && (isset($e['tries']) ? $e['tries'] : 0) < 3);
        if ($st !== 'pending' && !$retryable) continue;
        if ((isset($e['tries']) ? $e['tries'] : 0) >= 3) continue;
        if ((isset($e['ts']) ? (int)$e['ts'] : 0) < (int)$SR_LIVE_SINCE) { $q['sr'][$id]['st'] = 'held'; $q['sr'][$id]['why'] = 'pre_flip'; $held++; continue; }   // arrived while dark: never sent
        if ((isset($e['ts']) ? (int)$e['ts'] : 0) < time() - 1209600) { $q['sr'][$id]['st'] = 'skipped'; continue; }   // >14 days: stale
        if (!isset($e['em']) || !filter_var($e['em'], FILTER_VALIDATE_EMAIL)) { $q['sr'][$id]['st'] = 'skipped'; continue; }
        $cand[strtolower(trim((string)$e['em'])) . (!empty($e['fam']) ? '|f' : '|o')][] = $id;   // by recipient, own copy or a relative's
    }
    /* 27 Oct 2026 (owner: no customer bombarded; "combine service reports for households with two or more computers"):
       per recipient - one report per computer per day (the newest wins; one already emailed that day is not sent again),
       and a household's computers in ONE email, waiting up to 90 minutes after the latest report for the others. */
    foreach ($cand as $g => $ids) {
        $keep = array();
        foreach ($ids as $id) {
            $e = $q['sr'][$id]; $mk = sr_mach_of($id, $e) . '|' . date('Y-m-d', (int)$e['ts']);
            if (isset($keep[$mk]) && (int)$q['sr'][$keep[$mk]]['ts'] >= (int)$e['ts']) { $q['sr'][$id]['st'] = 'superseded'; $q['sr'][$id]['why'] = 'newer_report_same_day'; $super++; continue; }
            if (isset($keep[$mk])) { $q['sr'][$keep[$mk]]['st'] = 'superseded'; $q['sr'][$keep[$mk]]['why'] = 'newer_report_same_day'; $super++; }
            $keep[$mk] = $id;
        }
        foreach ($q['sr'] as $oid => $o) {
            if ((isset($o['st']) ? $o['st'] : '') !== 'sent' || !isset($o['em'])) continue;
            if (strtolower(trim((string)$o['em'])) . (!empty($o['fam']) ? '|f' : '|o') !== $g) continue;
            $omk = sr_mach_of($oid, $o) . '|' . date('Y-m-d', (int)(isset($o['ts']) ? $o['ts'] : 0));
            if (isset($keep[$omk])) { $q['sr'][$keep[$omk]]['st'] = 'skipped'; $q['sr'][$keep[$omk]]['why'] = 'already_sent_today'; unset($keep[$omk]); $super++; }
        }
        if (!$keep) continue;
        $npc = 1; $last = 0;
        foreach ($keep as $id) { $npc = max($npc, (int)(isset($q['sr'][$id]['npc']) ? $q['sr'][$id]['npc'] : 1)); $last = max($last, (int)(isset($q['sr'][$id]['made']) ? $q['sr'][$id]['made'] : 0)); }
        if (count($keep) < $npc && $last > time() - 5400) { $waiting += count($keep); continue; }   // the other computers may be minutes away
        $due += count($keep);
        if ($SR_LIVE && count($picked) < $cap) {
            $pg = array();
            foreach ($keep as $id) {
                $q['sr'][$id]['st'] = 'sending';
                $q['sr'][$id]['snd'] = time();
                $q['sr'][$id]['tries'] = (isset($q['sr'][$id]['tries']) ? $q['sr'][$id]['tries'] : 0) + 1;
                $pg[$id] = $q['sr'][$id];
            }
            uasort($pg, function ($a, $b) { return strcmp((string)$a['pc'], (string)$b['pc']); });   // a steady order: by computer name
            $picked[$g] = $pg;
        }
    }
    rvq_save($q);
    rvq_close($lk);   // NEVER hold the lock across slow SMTP
    if (!$SR_LIVE) return array('mode' => 'safe', 'due_waiting' => $due, 'held_pre_flip' => $held, 'household_wait' => $waiting, 'superseded' => $super, 'sent' => 0);
    $sent = 0; $failed = 0; $names = array();
    foreach ($picked as $g => $pg) {
        $list = array_values($pg); $p = $list[0];
        $first = rv_first(isset($p['nm']) ? $p['nm'] : '');
        if (count($list) > 1) $ok = !empty($p['fam'])
            ? rv_send_raw($p['em'], sr_fam_multi_subject($list), sr_fam_multi_body($list, $salt), '', '', sr_fam_multi_body_html($list, $salt))
            : rv_send_raw($p['em'], sr_multi_subject($list), sr_multi_body($first, $list), '', '', sr_multi_body_html($first, $list));
        else $ok = !empty($p['fam'])
            ? rv_send_raw($p['em'], sr_fam_subject($p), sr_fam_body($p, $salt), '', '', sr_fam_body_html($p, $salt))
            : rv_send_raw($p['em'], sr_subject($p), sr_body($first, $p), '', '', sr_body_html($first, $p));
        list($lk2, $q2) = rvq_open();
        if (!$lk2) continue;
        $n = 0;
        foreach (array_keys($pg) as $id) {
            if (!isset($q2['sr'][$id]) || (isset($q2['sr'][$id]['st']) ? $q2['sr'][$id]['st'] : '') !== 'sending') continue;
            if ($ok) { $q2['sr'][$id]['st'] = 'sent'; $q2['sr'][$id]['sent_ts'] = time(); }
            else $q2['sr'][$id]['st'] = ((isset($q2['sr'][$id]['tries']) ? $q2['sr'][$id]['tries'] : 1) >= 3) ? 'failed' : 'pending';
            $n++;
        }
        if ($n) { if ($ok) { $sent++; $names[] = (isset($p['nm']) ? $p['nm'] : '') . (count($list) > 1 ? ' (' . count($list) . ' computers)' : ''); } else $failed++; }
        rvq_save($q2);
        rvq_close($lk2);
    }
    if ($sent > 0 || $failed > 0) rv_slack_reports(':clipboard: 365 mail: service report emails sent ' . $sent . rv_name_list($names) . ($failed ? (', FAILED ' . $failed . ' - check pcm-review') : ''));
    return array('mode' => 'live', 'due' => $due, 'held_pre_flip' => $held, 'household_wait' => $waiting, 'sent' => $sent, 'failed' => $failed);
}

} // function_exists guard

// ---------------------------------------------------------------- HTTP entry
if (!defined('RV_LIB')) {
    header('Content-Type: application/json; charset=utf-8');
    header('X-Robots-Tag: noindex, nofollow');
    header('Cache-Control: no-store');

    /* A relative stopping their copies of someone's service reports. Same shape as the review
       unsubscribe below: sha1(email) plus an HMAC, nothing identifiable in the URL, and a wrong token
       does nothing. It stops only their copy; the customer keeps getting their own report. */
    if (isset($_GET['fu']) || isset($_POST['fu'])) {
        header('Content-Type: text/html; charset=utf-8');
        $fh = preg_replace('/[^a-f0-9]/', '', (string)(isset($_POST['fu']) ? $_POST['fu'] : $_GET['fu']));
        $ft = preg_replace('/[^a-f0-9]/', '', (string)(isset($_POST['t']) ? $_POST['t'] : (isset($_GET['t']) ? $_GET['t'] : '')));
        // Opening the link only ASKS. Mail security scanners (Microsoft Safe Links and others) open links
        // in emails by themselves, so a GET that acted would switch copies off with nobody clicking.
        $isPost = (isset($_SERVER['REQUEST_METHOD']) ? $_SERVER['REQUEST_METHOD'] : 'GET') === 'POST';
        $valid = false; $done = false;
        if (strlen($fh) === 40 && $ft !== '') {
            list($lk, $q) = rvq_open();
            if ($lk) {
                if (hash_equals(sr_fam_token($fh, isset($q['salt']) ? $q['salt'] : ''), $ft)) {
                    $valid = true;
                    if ($isPost) {
                        if (!isset($q['famout']) || !is_array($q['famout'])) $q['famout'] = array();
                        $q['famout'][$fh] = time();
                        rvq_save($q);
                        $done = true;
                    }
                }
                rvq_close($lk);
            }
        }
        if ($done) rv_slack(':bell: 365 mail: a family member stopped their copies of a customer\'s service reports (stop link) - clear report_cc on that customer in the admin console');
        echo '<!doctype html><html lang="en"><head><meta charset="utf-8">'
           . '<meta name="viewport" content="width=device-width,initial-scale=1">'
           . '<meta name="robots" content="noindex,nofollow"><title>365 Techies</title>'
           . '<style>body{font:16px/1.6 system-ui,-apple-system,"Segoe UI",Arial,sans-serif;'
           . 'background:#070d22;color:#eaf4ff;max-width:34rem;margin:0 auto;padding:3rem 1.2rem}'
           . 'a{color:#6cc4f5}button{font:inherit;font-weight:600;background:#1d97e3;color:#fff;border:0;border-radius:8px;padding:.7rem 1.3rem;cursor:pointer}</style></head><body>'
           . ($done
              ? '<h1>Done - your copies are switched off</h1><p>We will not send you copies of these service reports any more. '
                . 'The person whose computer it is still gets their own, exactly as before.</p>'
              : ($valid
                  ? '<h1>Stop your copies of these service reports?</h1><p>You get a copy because someone asked us to send you one. '
                    . 'This stops your copies only - they still get their own report.</p>'
                    . '<form method="post"><input type="hidden" name="fu" value="' . $fh . '"><input type="hidden" name="t" value="' . $ft . '">'
                    . '<button type="submit">Yes, stop my copies</button></form>'
                  : '<h1>That link did not work</h1><p>It may have been broken by your email program. '
                    . 'Just reply to the email, or call us on 01202 775566, and we will switch it off by hand.</p>'))
           . '<p style="margin-top:2rem"><a href="https://365techies.co.uk/">365techies.co.uk</a> &middot; 01202 775566</p>'
           . '</body></html>';
        exit;
    }

    /* The Store review email's button lands here (msr_landing_html). Public by design: fixed
       words, a fixed Store link, and nothing is read from the request or written anywhere. */
    if (isset($_GET['rate'])) {
        header('Content-Type: text/html; charset=utf-8');
        echo msr_landing_html();
        exit;
    }

    /* Public one-click unsubscribe. No admin pass by design - that is the point.
       Carries only sha1(email) plus an HMAC over it, so nothing identifiable is in
       the URL, and a wrong or truncated token simply does nothing. */
    if (isset($_GET['u'])) {
        header('Content-Type: text/html; charset=utf-8');
        $uh = preg_replace('/[^a-f0-9]/', '', (string)$_GET['u']);
        $ut = preg_replace('/[^a-f0-9]/', '', isset($_GET['t']) ? (string)$_GET['t'] : '');
        $done = false;
        if (strlen($uh) === 40 && $ut !== '') {
            list($lk, $q) = rvq_open();
            if ($lk) {
                if (hash_equals(rv_unsub_token($uh, isset($q['salt']) ? $q['salt'] : ''), $ut)) {
                    $q['optout'][$uh] = time();
                    rvq_save($q);
                    $done = true;
                }
                rvq_close($lk);
            }
        }
        // 21 Dec 2026: someone on the tips-and-offers list (pcm-mailmove-lib.php, the email move's second tick box) is
        // deleted from it there and then - the privacy policy says so
        if ($done) {
            try {
                @include_once __DIR__ . '/pcm-mailmove-lib.php';
                if (function_exists('mm_news_purge')) mm_news_purge(mm_news_file(__DIR__), array($uh => 1));
            } catch (Throwable $e) { }
        }
        echo '<!doctype html><html lang="en"><head><meta charset="utf-8">'
           . '<meta name="viewport" content="width=device-width,initial-scale=1">'
           . '<meta name="robots" content="noindex,nofollow"><title>365 Techies</title>'
           . '<style>body{font:16px/1.6 system-ui,-apple-system,"Segoe UI",Arial,sans-serif;'
           . 'background:#070d22;color:#eaf4ff;max-width:34rem;margin:0 auto;padding:3rem 1.2rem}'
           . 'a{color:#6cc4f5}</style></head><body>'
           . ($done
              // one opt-out list covers the review asks AND the occasional news email (the LinkedIn one), so say both
              ? '<h1>Done - that is switched off</h1><p>We will not email you asking for a review, or with occasional news like this, again. '
                . 'Nothing else changes: booking confirmations, reminders, service reports and anything you have asked us for still come through.</p>'
              : '<h1>That link did not work</h1><p>It may have been broken by your email program. '
                . 'Just reply &ldquo;no thanks&rdquo; to the email, or call us on 01202 775566, and we will switch it off by hand.</p>')
           . '<p style="margin-top:2rem"><a href="https://365techies.co.uk/">365techies.co.uk</a> &middot; 01202 775566</p>'
           . '</body></html>';
        exit;
    }

    // admin pass (same secret as the PCM admin console) unlocks detail + optout
    $rv_admin = false;
    $rv_s = isset($_POST['s']) ? (string)$_POST['s'] : (isset($_GET['s']) ? (string)$_GET['s'] : '');
    if ($rv_s !== '' && is_readable(__DIR__ . '/pcm-admin-secret.php')) {
        require __DIR__ . '/pcm-admin-secret.php';   // $PCM_ADMIN_PASS
        if (!empty($PCM_ADMIN_PASS) && hash_equals($PCM_ADMIN_PASS, $rv_s)) $rv_admin = true;
    }

    /* Mark a customer as having already left a review, so we stop asking. Google
       allows one per person, so this is good manners rather than a filter - and it is
       NOT sentiment gating: it records a fact, not a guess about their opinion. */
    if (isset($_GET['reviewed'])) {
        if (!$rv_admin) { http_response_code(403); echo json_encode(array('ok' => false, 'error' => 'denied')); exit; }
        $em = strtolower(trim((string)$_GET['reviewed']));
        if (!filter_var($em, FILTER_VALIDATE_EMAIL)) { echo json_encode(array('ok' => false, 'error' => 'bad_email')); exit; }
        list($lk, $q) = rvq_open();
        if (!$lk) { echo json_encode(array('ok' => false, 'error' => 'locked')); exit; }
        $eh = sha1($em);
        if (isset($_GET['undo'])) unset($q['reviewed'][$eh]); else $q['reviewed'][$eh] = time();
        rvq_save($q);
        rvq_close($lk);
        echo json_encode(array('ok' => true, 'reviewed' => !isset($_GET['undo'])));
        exit;
    }

    /* Read-only census of the backfill ledger. Answers "who is left to ask?" - the
       question bf_process()'s own census cannot, because it drops a segment before
       counting it and only runs while BF_LIVE is false. Opens the queue, tallies and
       closes WITHOUT saving: no sends, no writes, and no names or addresses in the
       output. Counts only, so the result is safe to paste around. */
    if (isset($_GET['census'])) {
        if (!$rv_admin) { http_response_code(403); echo json_encode(array('ok' => false, 'error' => 'denied')); exit; }
        list($lk, $q) = rvq_open();
        if (!$lk) { echo json_encode(array('ok' => false, 'error' => 'locked')); exit; }
        $seg_status = array(); $askable = array(); $blocked = array(
            'already_reviewed' => 0, 'opted_out' => 0, 'asked_within_cooldown' => 0,
            'no_usable_email' => 0, 'gave_up_after_3_tries' => 0);
        foreach ($q['bf'] as $e) {
            if (!is_array($e)) continue;
            $seg = isset($e['seg']) ? $e['seg'] : 'catalogue';
            $st  = isset($e['st'])  ? $e['st']  : 'unknown';
            if (!isset($seg_status[$seg])) $seg_status[$seg] = array();
            if (!isset($seg_status[$seg][$st])) $seg_status[$seg][$st] = 0;
            $seg_status[$seg][$st]++;
            if ($st !== 'pending') continue;
            $em = isset($e['em']) ? $e['em'] : '';
            if ($em === '' || !filter_var($em, FILTER_VALIDATE_EMAIL)) { $blocked['no_usable_email']++; continue; }
            if ((isset($e['tries']) ? $e['tries'] : 0) >= 3)           { $blocked['gave_up_after_3_tries']++; continue; }
            $eh = sha1($em);
            if (isset($q['optout'][$eh]))   { $blocked['opted_out']++; continue; }
            if (isset($q['reviewed'][$eh])) { $blocked['already_reviewed']++; continue; }
            if ((isset($q['last'][$eh]) ? $q['last'][$eh] : 0) > time() - $GLOBALS['RV_ASK_COOLDOWN'])
                                            { $blocked['asked_within_cooldown']++; continue; }
            if (!isset($askable[$seg])) $askable[$seg] = 0;
            $askable[$seg]++;
        }
        rvq_close($lk);   /* deliberately NOT rvq_save() - this must never change state */
        echo json_encode(array('ok' => true, 'mode' => 'census', 'read_only' => true,
            'ledger_total' => count($q['bf']),
            'askable_now_by_segment' => $askable,
            'segments_currently_enabled' => (array)$GLOBALS['BF_SEGMENTS'],
            'blocked' => $blocked,
            'by_segment_and_status' => $seg_status,
            'already_left_a_review' => count($q['reviewed']),
            'opted_out_total' => count($q['optout'])));
        exit;
    }

    if (isset($_GET['optout'])) {
        if (!$rv_admin) { http_response_code(403); echo json_encode(array('ok' => false, 'error' => 'denied')); exit; }
        $em = strtolower(trim((string)$_GET['optout']));
        if (!filter_var($em, FILTER_VALIDATE_EMAIL)) { echo json_encode(array('ok' => false, 'error' => 'bad_email')); exit; }
        list($lk, $q) = rvq_open();
        if (!$lk) { echo json_encode(array('ok' => false, 'error' => 'locked')); exit; }
        if (isset($_GET['undo'])) unset($q['optout'][sha1($em)]);
        else $q['optout'][sha1($em)] = time();
        rvq_save($q);
        rvq_close($lk);
        echo json_encode(array('ok' => true, 'optout' => !isset($_GET['undo']))); exit;
    }

    if (isset($_GET['test'])) {
        // Target is info@365techies.co.uk unless an ADMIN-authenticated caller names another
        // address (&to=). That gate matters: it lets us send a real, unforwarded copy to an
        // external mailbox (Gmail) or to a checker like mail-tester.com to prove SPF/DKIM/
        // DMARC alignment - a FORWARDED email can't prove it, because the receiver then
        // authenticates the forwarder, not us. Content is fixed, so this is never a useful
        // spam vector even if the pass leaked; anonymous callers can still only mail us.
        $tto = 'info@365techies.co.uk';
        $tnote = '';
        if (isset($_GET['to'])) {
            $cand = strtolower(trim((string)$_GET['to']));
            // say WHY a requested target was ignored - silently mailing ourselves instead
            // looks like success and wastes the tester's time
            if (!$rv_admin) $tnote = ($rv_s === '')
                ? 'to= ignored: no admin password given. Add &s=<your PC Manager admin password> to the address.'
                : 'to= ignored: that admin password was not accepted. If it contains & + # or a space, those must be percent-encoded in a URL (& is %26, + is %2B, # is %23, space is %20).';
            elseif (!filter_var($cand, FILTER_VALIDATE_EMAIL)) $tnote = 'to= ignored: that is not a valid email address.';
            else $tto = $cand;
        }
        // exact customer email, to OUR OWN inbox only - never a caller-supplied address.
        // ?test=1 sends the review ask; ?test=done sends the job-done visit record.
        $tmap = array('1' => 'review', 'review' => 'review', 'done' => 'done',
                      'confirm' => 'confirm', 'change' => 'change', 'cancel' => 'cancel', 'remind' => 'remind',
                      'welcome' => 'welcome', 'launch' => 'launch', 'report' => 'report',
                      'series' => 'series', 'cancels' => 'cancels', 'linkedin' => 'linkedin', 'store' => 'store', 'thanks' => 'thanks');
        // NOTE the shape: the kind is the VALUE of ?test (?test=welcome). An unknown
        // value silently falls back to 'review', so a mistyped kind looks like it
        // worked - check the "kind" field in the reply, not just ok:true.
        $tk = (string)$_GET['test'];
        $tkind = isset($tmap[$tk]) ? $tmap[$tk] : 'review';
        $tstamp = ($tkind === 'review') ? 'test_ts' : (($tkind === 'done') ? 'dn_test_ts' : ('cf_test_' . $tkind));   // independent throttles
        list($lk, $q) = rvq_open();
        if (!$lk) { echo json_encode(array('ok' => false, 'error' => 'locked')); exit; }
        if ((isset($q[$tstamp]) ? $q[$tstamp] : 0) > time() - 600) {
            $wait = 600 - (time() - $q[$tstamp]);
            rvq_close($lk);
            echo json_encode(array('ok' => false, 'error' => 'throttled', 'retry_in_s' => $wait)); exit;
        }
        $q[$tstamp] = time();
        rvq_save($q);
        rvq_close($lk);
        if ($tkind === 'review' || $tkind === 'done') $ok = rv_send($tto, 'Steve', $tkind);
        elseif ($tkind === 'welcome') {
            // Deliberately ignores $WC_LIVE: the whole point of a test send is to see it
            // in your own inbox BEFORE you let it loose on customers.
            $ok = rv_send_raw($tto, wc_subject(), wc_body('Steve'), '', '', wc_body_html('Steve'));
        }
        elseif ($tkind === 'launch') {
            $ok = rv_send_raw($tto, wl_subject(), wl_body('Steve'), '', '', wl_body_html('Steve'));
        }
        elseif ($tkind === 'thanks') {
            // the payment thank-you (3 Nov 2026) with sample facts, the review ask shown and no attachment;
            // the queue is not touched, so nobody's review stamp moves
            $ts0 = time(); $n0 = array('4905/000');
            $ok = rv_send_raw($tto, ty_subject($n0), ty_body('Steve', 60, $n0, $ts0, true, false), '', '', ty_body_html('Steve', 60, $n0, $ts0, true, false));
        }
        elseif ($tkind === 'report') {
            // the six-weekly service report, with fixed sample facts; the button goes to
            // the portal because a sample has no stored report to sign a link for
            $smp = sr_sample();
            $ok = rv_send_raw($tto, sr_subject($smp), sr_body('Steve', $smp), '', '', sr_body_html('Steve', $smp));
        }
        elseif ($tkind === 'series' || $tkind === 'cancels') {
            // a six-weekly plan of six visits from next Tuesday (28 Oct 2026: the recurring-series emails)
            $sv0 = strtotime('next tuesday 10:00'); $vs = array();
            for ($i = 0; $i < 6; $i++) { $vt = strtotime(date('Y-m-d', $sv0) . ' +' . (42 * $i) . ' days 10:00'); $vs[] = array('bid' => 'sample' . $i, 'start' => $vt, 'end' => $vt + 5400); }
            if ($tkind === 'series') {
                $ev = array(); foreach ($vs as $v) $ev[] = array($v['start'], $v['end'], 'sb-' . $v['bid'] . '@365techies.co.uk');
                $ok = rv_send_raw($tto, cf_series_subject('365 Techies Full Computer Service', $vs), cf_series_body('Steve', '365 Techies Full Computer Service', $vs, 'SAMPLE'),
                                  '365-techies-visits.ics', ics_build_many('365 Techies Full Computer Service', $ev, time()),
                                  cf_series_body_html('Steve', '365 Techies Full Computer Service', $vs, 'SAMPLE'));
            } else {
                $ls = array(); foreach ($vs as $v) $ls[] = $v['start'];
                $ok = rv_send_raw($tto, cx_subject('365 Techies Full Computer Service', $ls), cx_body('Steve', '365 Techies Full Computer Service', $ls), '', '',
                                  cx_body_html('Steve', '365 Techies Full Computer Service', $ls));
            }
        }
        elseif ($tkind === 'linkedin') {
            // ignores $LA_LIVE on purpose: the owner sees it in our own inbox BEFORE any customer does
            $lsl = rv_salt();
            $ok = rv_send_raw($tto, la_subject(), la_body('Steve', $tto, $lsl), '', '', la_body_html('Steve', $tto, $lsl));
        }
        elseif ($tkind === 'store') {
            // the Store review ask; ignores $MSR_LIVE on purpose, like the LinkedIn test
            $msl = rv_salt();
            $ok = rv_send_raw($tto, msr_subject(), msr_body('Steve', $tto, $msl), '', '', msr_body_html('Steve', $tto, $msl));
        }
        elseif ($tkind === 'remind') {
            $rts = strtotime('tomorrow 14:00');
            $ok = rv_send_raw($tto, rm_subject('tomorrow'), rm_body('Steve', 'Computer Health Check', $rts), '', '', rm_body_html('Steve', 'Computer Health Check', $rts));
        } else {
            $sts = strtotime('next tuesday 10:00');
            $icsD = ($tkind === 'cancel') ? '' : ics_build('Computer Health Check', $sts, $sts + 5400, 'sb-sample@365techies.co.uk', time());
            $ok = rv_send_raw($tto, cf_subject($tkind, 'Computer Health Check', $sts),
                              cf_body($tkind, 'Steve', 'Computer Health Check', $sts, 'SAMPLE'),
                              $icsD === '' ? '' : '365-techies-booking.ics', $icsD,
                              cf_body_html($tkind, 'Steve', 'Computer Health Check', $sts, 'SAMPLE'));
        }
        echo json_encode(array('ok' => (bool)$ok, 'mode' => 'test', 'kind' => $tkind, 'to' => $tto,
                               'note' => ($tnote !== '' ? $tnote : ($ok ? 'check the inbox (and spam folder on first send)' : 'send failed - check server mail config'))));
        exit;
    }

    if (isset($_GET['run'])) {
        $r = rv_process(5);
        $r2 = dn_process(5);
        $r3 = rm_process(8);
        cx_process(5);   // settled cancellations (28 Oct 2026)
        $r4 = wc_process(5);
        // Backfill: seeding is harmless and idempotent (read-only on the customer DB);
        // whether anything is SENT is governed by $BF_LIVE, which ships false.
        $r6 = bf_seed();
        $r7 = bf_process(3);
        // "We're now on LinkedIn": seeding is read-only and idempotent; sending is governed by $LA_LIVE (on since 1 Nov 2026)
        $r10 = la_seed();
        $r11 = la_process(3);
        // "Would you rate 365 PC Manager?": seeding is read-only and idempotent; sending is governed by $MSR_LIVE (on since 1 Nov 2026) and $MSR_FROM
        $r12 = msr_seed();
        $r13 = msr_process(3);
        $r9 = sr_resend_as_visit_once(__DIR__ . '/pcm-data.json');   // 14 Sep 2026 one shot; self-guarding, a no-op after
        $r8 = sr_process(5);   // six-weekly service report emails, governed by $SR_LIVE
        // (since 2 Nov 2026 the three drip campaigns above also ride the 5-minute poll, through camp_tick())
        // this entry point is the 2-hourly GitHub cron, which runs on a machine SiteGround
        // cannot take down - so it is the right place to notice SiteGround's cron has died
        $r5 = mail_watchdog();
        // anonymous callers (the cron) learn nothing; the admin pass unlocks the stats
        if ($rv_admin) echo json_encode(array('ok' => true, 'mode' => 'run',
            'review' => array('live' => (bool)$GLOBALS['RV_LIVE'], 'result' => $r),
            'done' => array('live' => (bool)$GLOBALS['DN_LIVE'], 'result' => $r2),
            'resend' => $r9,
            'remind' => array('live' => (bool)$GLOBALS['RM_LIVE'], 'result' => $r3),
            'welcome' => array('live' => (bool)$GLOBALS['WC_LIVE'], 'result' => $r4),
            'watchdog' => $r5,
            'report' => array('live' => (bool)$GLOBALS['SR_LIVE'], 'result' => $r8),
            'backfill' => array('live' => (bool)$GLOBALS['BF_LIVE'], 'seed' => $r6, 'result' => $r7),
            'linkedin' => array('live' => (bool)$GLOBALS['LA_LIVE'], 'seed' => $r10, 'result' => $r11),
            'storereview' => array('live' => (bool)$GLOBALS['MSR_LIVE'], 'seed' => $r12, 'result' => $r13)));
        else echo json_encode(array('ok' => true));
        exit;
    }

    echo json_encode($rv_admin
        ? array('ok' => true, 'service' => '365 Techies review mail', 'live' => (bool)$GLOBALS['RV_LIVE'])
        : array('ok' => true));
}
