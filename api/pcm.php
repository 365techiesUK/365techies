<?php
/**
 * 365 PC Manager - app-facing licensing + telemetry API.
 * The tray app POSTs JSON here. Server-only data store (gitignored).
 *
 *  action=activate {key, machine, name}   -> validates a licence key, binds the machine, returns tier+customer+next
 *  action=checkin  {key, machine, score}  -> records health; returns current tier (so lapsed support downgrades)
 *  action=help     {key, machine, message}-> relays a panic request to Slack (via slack-lead.php webhook file)
 *  action=photoask / photostatus {key, machine} and photoup {t|code, img} -> v36 "Send us a photo" from a phone
 *
 * Data file api/pcm-data.json:
 *  { "customers": { "<KEY>": {name, email, tier, next, created, machines:{<id>:{name,score,verdict,seen}} } } }
 */
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex, nofollow');
header('Cache-Control: no-store');

$DATA = __DIR__ . '/pcm-data.json';
$WEBHOOK = __DIR__ . '/slack-webhook.php'; // returns $SLACK_WEBHOOK (server-only, gitignored)

// Safe-maintenance allow-list. The APP holds the real gate: it maps each id to a hard-coded,
// parameter-free, non-destructive routine and ignores anything not in its own switch. The server
// never sends a command string or arguments - only one of these fixed ids. Validating here too
// is defence-in-depth: a bad/unknown id can't even be queued. Nothing here deletes user data,
// changes settings permanently, installs software, or reads personal files. Each runs without
// elevation and without spawning processes or touching the registry (keeps the unsigned binary
// from tripping AV heuristics). Disruptive/admin fixes arrive later with the signed elevated helper.
$PCM_CMDS = array('flushdns','cleartemp','collectlogs');

// Load the DB. A missing file is a legitimately-empty DB; a PRESENT-but-unparseable file is
// NOT - returning empty there and saving would silently wipe every customer. So we throw.
function load($f){
    if (!file_exists($f)) return array('customers'=>array());
    $raw = (string)@file_get_contents($f);
    if ($raw === '') { http_response_code(503); exit(json_encode(array('ok'=>false,'error'=>'db_unavailable'))); }   // 8 Oct 2026: a 0-byte customer file is a failure, never an empty shop
    $d = json_decode($raw, true);
    if (!is_array($d)) { http_response_code(503); exit(json_encode(array('ok'=>false,'error'=>'db_unavailable'))); }
    if (!isset($d['customers'])) $d['customers'] = array();
    return $d;
}
// Atomic write (temp + rename) so a crash mid-write can't leave a torn file that load() rejects.
function save($f,$d){
    $tmp = $f . '.' . getmypid() . '.tmp';
    { require_once __DIR__ . '/pcm-dbsafe-lib.php'; pcm_db_put($tmp, $d, $f); }   // 8 Oct 2026: never an empty file over the customers
}
// 8 Oct 2026 (pcm-rehome-lib.php): a re-homed key's reply tells a v36+ app the key to keep from now on (rekey), and a
// key that opens nothing is said to be unknown (known:false) - only ever with customer records to hand, so a lost data
// file can never sign every PC out
function out($a){
    global $PCM_REKEY, $PCM_KEYGONE;
    if (is_array($a) && !empty($a['ok']) && !empty($PCM_REKEY)) $a['rekey'] = $PCM_REKEY;
    if (is_array($a) && !empty($PCM_KEYGONE)) $a['known'] = false;
    echo json_encode($a); exit;
}
/* uploader-supplied text that reaches customers' emails and the portal: tags out, control
   bytes out, capped. The uploader is our own tool, but its input is a customer's PC. */
function pcm_txt($s, $max) { $s = trim(preg_replace('/[\x00-\x1F\x7F]+|\s+/', ' ', strip_tags((string)$s))); return function_exists('mb_substr') ? mb_substr($s, 0, $max, 'UTF-8') : substr($s, 0, $max); }
function pcm_drives_in($v) {
    $o = array();
    foreach ((array)$v as $d) {
        if (!is_array($d)) continue;
        $m = pcm_txt(isset($d['model']) ? $d['model'] : '', 60); $g = (int)(isset($d['sizeGB']) ? $d['sizeGB'] : 0);
        if ($m === '' || $g <= 0) continue;
        $row = array('model' => $m, 'sizeGB' => $g);
        if (isset($d['tbw']) && is_numeric($d['tbw']) && (float)$d['tbw'] >= 0 && (float)$d['tbw'] < 100000) $row['tbw'] = round((float)$d['tbw'], 2);   // TB written so far
        if (isset($d['wear']) && is_numeric($d['wear'])) $row['wear'] = max(0, min(255, (int)$d['wear']));
        if (isset($d['hours']) && is_numeric($d['hours']) && (float)$d['hours'] >= 0) $row['hours'] = min(1000000, (int)$d['hours']);   // Service Pass 4.39: power-on hours (the app's This PC)
        $o[] = $row;
        if (count($o) >= 6) break;
    }
    return $o;
}
/* drive encryption from a service report (Service Pass 4.34, 17 Oct 2026; owner: "add the key ID to the service pass"):
   on / encrypted / a recovery key exists / the recovery Key IDs - 8 hex characters each, exactly as the BitLocker screen
   and the Microsoft account's recovery-key list show them. IDs only: anything that is not 8 hex characters is dropped, so
   a 48-digit key can never be stored here. null = the report could not read it (the last one stands). */
function pcm_bitlocker_in($v) {
    if (!is_array($v)) return null;
    $ids = array();
    foreach (array_slice(isset($v['ids']) && is_array($v['ids']) ? array_values($v['ids']) : array(), 0, 8) as $id) {
        $id = is_string($id) ? strtoupper(trim($id)) : '';
        if (preg_match('/^[0-9A-F]{8}$/', $id) && !in_array($id, $ids, true)) $ids[] = $id;
        if (count($ids) >= 4) break;
    }
    // Service Pass 4.35: where the key most likely went - 'online' (a Microsoft/work account is on the PC), 'setup' (none is:
    // the account used at set-up - ours, for the PCs we set up), '' unknown. A hint for the team, never proof; closed values only
    $home = isset($v['home']) && is_string($v['home']) && in_array($v['home'], array('online', 'setup'), true) ? $v['home'] : '';
    return array('on' => !empty($v['on']), 'enc' => !empty($v['enc']) || !empty($v['on']), 'key' => !empty($v['key']) || count($ids) > 0, 'ids' => $ids,
                 'home' => $home);
}

/* software inventory (P0): the snapshot the six-weekly service uploads in summary.software.
   Every field is untrusted text - capped and stripped, exactly like pcm_drives_in. Returns null
   when there is nothing to store, so an older uploader that sends no software block changes nothing. */
function pcm_software_in($v) {
    if (!is_array($v)) return null;
    $count = max(0, min(5000, (int)(isset($v['total']) ? $v['total'] : 0)));
    $upd   = max(0, min(5000, (int)(isset($v['updated']) ? $v['updated'] : 0)));
    $out   = max(0, min(5000, (int)(isset($v['outdated']) ? $v['outdated'] : 0)));
    $items = array();
    foreach ((array)(isset($v['items']) ? $v['items'] : array()) as $it) {
        if (!is_array($it)) continue;
        $n = pcm_txt(isset($it['n']) ? $it['n'] : '', 80);
        if ($n === '') continue;
        $items[] = array('n' => $n,
            'v'   => pcm_txt(isset($it['v'])   ? $it['v']   : '', 24),
            'pub' => pcm_txt(isset($it['pub']) ? $it['pub'] : '', 48),
            'upd' => !empty($it['upd']));
        if (count($items) >= 200) break;
    }
    if ($count === 0 && $upd === 0 && $out === 0 && !count($items)) return null;
    return array('ts' => time(), 'count' => $count, 'updated' => $upd, 'outdated' => $out, 'items' => $items);
}

// Serialise the whole read-modify-write so concurrent check-ins / the SimplyBook callback
// can't lost-update each other. Returns the lock handle (release by fclose).
function db_lock($f){ $lk = @fopen($f . '.lock', 'c'); if ($lk) @flock($lk, LOCK_EX); return $lk; }

// Windows PowerShell 5.1's Invoke-RestMethod encodes a string -Body as ISO-8859-1 unless the content type names a
// charset, so one "®" or "°" in a software name arrives as a single byte that is not UTF-8 and json_decode refuses
// the whole upload. 17 Sep 2026: a customer's service report came back "Portal copy: not stored - server said:
// bad_request" (ServicePass v4.1 sends the software inventory). A body that is NOT valid UTF-8 is re-read as
// Latin-1 - exactly what that client sent; a valid UTF-8 body is never touched. ServicePass 4.2 sends UTF-8 itself.
function pcm_json_body($raw) {
    $in = json_decode((string)$raw, true);
    if (!is_array($in) && is_string($raw) && $raw !== '' && !preg_match('//u', $raw)) {
        $in = json_decode(preg_replace_callback('/[\x80-\xFF]/', function ($m) {
            $o = ord($m[0]);
            return chr(0xC0 | ($o >> 6)) . chr(0x80 | ($o & 0x3F));
        }, $raw), true);
    }
    return $in;
}

// The "next service" the APP is told. Nothing clears a booking once its date has passed - only a cancellation
// or a new booking replaces it - so after every visit the app kept showing that visit as the next service
// (the owner's DELL3520, 26 Sep 2026: "Next service: Mon 27 Jul" two months on). Three hours after the visit's
// start it is answered as 'not booked yet' with no time. Words, not an empty string: apps up to v26 keep their
// old date when "next" comes back empty, but show these words after "Next service:"; v28 reads them as no
// booking and offers "tap Book a visit". The stored record is untouched, and the portal gets the raw fields
// (it already hides a passed booking itself, and treats any "next" as booked).
function pcm_next_out($c) {
    $ts = intval(isset($c['next_ts']) ? $c['next_ts'] : 0);
    if ($ts > 0 && $ts < time() - 3 * 3600) return array('not booked yet', 0);
    return array((string)(isset($c['next']) ? $c['next'] : ''), $ts);
}

// "News from 365" (app v28): ONE short notice the owner sets in pcm-admin, shown on the app's Home page until the
// customer dismisses it. Sent on every check-in as flat fields (the app's reader is flat). Nothing is sent when no
// notice is set, when it has passed its end date, or when it is for plan customers and this PC is not on a plan.
// The id changes every time the notice is saved, so an edited notice shows again to people who dismissed the old one.
function pcm_news_out($db, $tier) {
    $n = (isset($db['news']) && is_array($db['news'])) ? $db['news'] : null;
    if (!$n || empty($n['id']) || (string)($n['title'] ?? '') === '') return array();
    if (!empty($n['until']) && intval($n['until']) < time()) return array();
    if (($n['who'] ?? 'all') === 'pro' && $tier !== 'pro') return array();
    if (($n['who'] ?? 'all') === 'free' && $tier === 'pro') return array();   // 16 Dec 2026: 'free' = everyone NOT on a support plan (their service is done by us)
    return array('news_id' => (string)intval($n['id']), 'news_title' => (string)$n['title'],
                 'news_text' => (string)($n['text'] ?? ''), 'news_url' => (string)($n['url'] ?? ''));
}

// The 365 Email Mover browser add-on (app v31 on): its Chrome Web Store page goes to every app on every check-in, and
// the app then offers "Add to Chrome" on its Virgin email page. EMPTY until the store has approved it (item
// gfhaolhbpbjdfjgacpehimkjjnhcipjd, submitted 2 Oct 2026): an unapproved item's page is a dead end. When it is live, set
// it to 'https://chromewebstore.google.com/detail/gfhaolhbpbjdfjgacpehimkjjnhcipjd' and push. The app only takes a
// https://chromewebstore.google.com/detail/ link; an empty value takes the button away again.
const PCM_MM_ADDON_URL = 'https://chromewebstore.google.com/detail/gfhaolhbpbjdfjgacpehimkjjnhcipjd';   // approved and live 5 Oct 2026 (owner: switch it on)
function pcm_mm_addon_out() { return PCM_MM_ADDON_URL !== '' ? array('mm_addon' => PCM_MM_ADDON_URL) : array(); }

require_once __DIR__ . '/pcm-programs-lib.php';   // programs check: the list + the matching (top-level scope on purpose)
require_once __DIR__ . '/pcm-gate.php';            // 29 Sep 2026: the minute poll answered by .htaccess while nothing waits
require_once __DIR__ . '/pcm-installs-lib.php';    // 1 Oct 2026: installs counted from check-ins (top-level scope on purpose)
require_once __DIR__ . '/pcm-rehome-lib.php';      // 8 Oct 2026: a key that no longer opens a record finds its way home
require_once __DIR__ . '/pcm-vname-lib.php';       // 9 Oct 2026: the app's version as people see it ("36.1")
// 8 Oct 2026: the paid app abroad, "Unlock everything" - switched off until the owner says go. Guarded, and every call is
// behind function_exists: a missing file (a deploy may upload it after this one) can never stop a check-in.
if (is_readable(__DIR__ . '/pcm-plus-lib.php')) require_once __DIR__ . '/pcm-plus-lib.php';

$raw = file_get_contents('php://input');
$in = pcm_json_body($raw);
if (!is_array($in)) out(array('ok'=>false,'error'=>'bad_request'));

$action  = isset($in['action'])  ? preg_replace('/[^a-z]/','',$in['action']) : '';

// the list itself - public, the same for everyone, so no key and no customer data are involved (before the data lock)
if ($action === 'progrules') {
    $p = pcm_prog_rules();
    if (!$p) out(array('ok'=>false,'error'=>'unavailable'));
    out(array('ok'=>true,'ver'=>$p['ver'],'rules'=>$p['rules']));
}
// PC Service Professional's check for its own report: the installed programs and Windows' register of security
// programs in, findings out. Pure computation on what it sends - no key, nothing stored, reasons from our list.
if ($action === 'progcheck') {
    $p = pcm_prog_rules();
    if (!$p) out(array('ok'=>false,'error'=>'unavailable'));
    $inst = array();
    foreach ((array)($in['items'] ?? array()) as $it) { if (is_array($it) && isset($it[0])) $inst[] = array(substr((string)$it[0], 0, 120), substr((string)($it[1] ?? ''), 0, 80)); if (count($inst) >= 400) break; }
    $r = pcm_prog_eval($inst, pcm_prog_av_in($in['av'] ?? null), $p['rules']);
    out(array('ok'=>true,'ver'=>$p['ver']) + $r);
}
$key     = isset($in['key'])      ? strtoupper(preg_replace('/[^A-Za-z0-9\-]/','',$in['key'])) : '';
$machine = isset($in['machine'])  ? preg_replace('/[^a-f0-9]/','',substr($in['machine'],0,32)) : '';

$db_lock = db_lock($DATA); // held until this request exits; serialises read-modify-write
$db = load($DATA);
$now = gmdate('Y-m-d H:i');
// 8 Oct 2026: a key that no longer opens a record (deleted, merged, or a sign-in record deleted while it waited for
// approval) re-homes where we hold proof - pcm-rehome-lib.php. From here on $key is the record it leads to.
// (Re-sent 8 Oct 2026: the first upload of this file, 35ed20b9, did not take on the server.)
$PCM_REKEY = ''; $PCM_KEYGONE = false;
if ($key !== '' && !(function_exists('plus_is_key') && plus_is_key($key))) {
    $rhName = isset($in['name']) ? (string)$in['name'] : '';
    list($rhKey, $rhHow, $rhChanged) = rehome_resolve($db, $key, $machine, $rhName);
    if ($rhHow === 'merged' || $rhHow === 'alias') { $PCM_REKEY = $rhKey; $key = $rhKey; }
    elseif ($rhHow === 'unknown') $PCM_KEYGONE = count($db['customers']) > 0;
    if ($rhChanged) { save($DATA, $db); rehome_slack_later(rehome_note($db, $rhKey, $rhHow, $rhName), $db_lock); }
}
pcm_gate_mark_sb($db, $key);   // an SB key's 67-byte "services" post must keep reaching PHP from this address (pcm-gate.php)

if ($action === 'activate') {
    // 8 Oct 2026: an "Unlock everything" key (pcm-plus-lib.php) binds this PC if the key has room - a customer key always wins
    if ($key !== '' && !isset($db['customers'][$key]) && function_exists('plus_is_key') && plus_is_key($key)) {
        $pr = plus_check($key, $machine, true);
        out($pr['ok'] ? array('ok'=>true,'tier'=>'plus','customer'=>'','next'=>'','expires'=>(int)$pr['expires']) : array('ok'=>false,'error'=>'plus_' . $pr['error']));
    }
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    $c =& $db['customers'][$key];
    // any valid key binds the machine and registers it for health monitoring; tier decides features
    $tier = (($c['tier'] ?? 'free') === 'pro') ? 'pro' : 'free';
    if (!isset($c['machines'])) $c['machines'] = array();
    if ($machine !== '' && !isset($c['machines'][$machine]) && count($c['machines']) < 25)
        $c['machines'][$machine] = array('name'=>substr((string)($in['name']??''),0,60),'score'=>0,'verdict'=>'','seen'=>$now,'activated'=>$now);
    save($DATA,$db);
    list($nextOut) = pcm_next_out($c);
    out(array('ok'=>true,'tier'=>$tier,'customer'=>$c['name'] ?? '','next'=>$nextOut));
}

if ($action === 'checkin') {
    $upd = pcm_update_info();   // latest app build (ver/url/sha) - sent to every check-in, keyed or not
    // 10 Dec 2026 (PC Manager build 52): the support plans' "from" price rides along, in the UK only (no UK plan prices
    // abroad) - pcm-buy-config.php $PLAN_FROM. Older builds ignore it.
    try {
        if (function_exists('plus_config') && function_exists('plus_is_uk')) {
            $pfCc = geo_cc((string)($_SERVER['REMOTE_ADDR'] ?? '')); $pfCfg = plus_config();
            if (($pfCc === '' || plus_is_uk($pfCc)) && ($pfCfg['plan_from'] ?? '') !== '') $upd['plan_from'] = $pfCfg['plan_from'];
        }
    } catch (Throwable $e) { }
    // 1 Oct 2026: count the install, linked or not (pcm-installs-lib.php) - at most one write a day per install, and
    // never in the way of the answer
    try {
        $instLinked = ($key !== '' && isset($db['customers'][$key]));
        // 21 Dec 2026: where its Virgin email move has got to, from the "mmst" every copy since v29 sends (numbers only)
        $instMm = (isset($in['mmst']) && is_array($in['mmst'])) ? $in['mmst'] : array();
        inst_note($machine, (int)($in['ver'] ?? 0), !empty($in['w10']), $instLinked,
            $instLinked && (($db['customers'][$key]['tier'] ?? 'free') === 'pro'), (string)($_SERVER['REMOTE_ADDR'] ?? ''), null,
            inst_mm_code($instMm['phase'] ?? ''), (isset($instMm['ts']) && is_numeric($instMm['ts'])) ? (int)$instMm['ts'] : 0);
    } catch (Throwable $e) { }
    // 8 Oct 2026: an "Unlock everything" key - good for this PC: 'plus'; expired, refunded or never activated here: 'free'
    // with the reason, so the app can say so. Offered nothing.
    if ($key !== '' && !isset($db['customers'][$key]) && function_exists('plus_is_key') && plus_is_key($key)) {
        // 16 Dec 2026 (owner: free in every country where the key isn't sold): there, a free-month key carries on - topped
        // up BEFORE it is checked, so a month that had ended comes back (pcm-plus-lib.php plus_trial_keep_free)
        $cc = geo_cc((string)($_SERVER['REMOTE_ADDR'] ?? ''));
        $freeC = false;
        try { if (function_exists('plus_free_country') && plus_free_country($cc)) $freeC = plus_trial_keep_free($key) > 0; } catch (Throwable $e) { }
        $pr = plus_check($key, $machine, false);
        // 9 Oct 2026: a free month (staff gave it in the portal) says so - and when it is over, where this PC is decides what's
        // offered next: our plans in the UK (always), "Unlock everything" abroad where the paid app is switched on
        $tri = plus_trial_of($key);
        $trOut = $tri ? array('trial'=>1, 'trial_until'=>(int)$tri['until'], 'region'=>($cc === '' || in_array($cc, array('GB','IM','JE','GG'), true)) ? 'uk' : 'abroad') : array();
        if ($tri && !$pr['ok'] && $pr['error'] === 'expired') $trOut['trial_ended'] = 1;
        if ($tri && $freeC && $pr['ok']) $trOut['trial_free'] = 1;   // build 53 on: "free in your country", no end date shown
        // (a key that has run out is offered "Unlock everything" again - to renew - where the paid app is offered at all)
        // 18 Oct 2026 (owner: the free month's last-days reminders should mention the key too): a free month that is still
        // running is sent the offer as well, so the app knows the key and its price for that reminder. The app never sells
        // while a key is good (Buy.Offered needs !IsPlus), so nothing on screen changes until the month is over.
        $offer = ($pr['ok'] && !$tri) ? array() : plus_offer_out($cc, plus_mhash($machine));
        if ($tri && !$pr['ok'] && !isset($offer['offer']) && $trOut['region'] === 'uk') $offer = array('offer'=>'plan');
        // 9 Nov 2026: this key signed in to book on this PC - the customer record it signed in as and that record's plan
        // (pcm-pluslink-lib.php), so the app (build 49 on) moves onto the record when staff make it Pro or the month ends
        $plOut = array();
        if (is_readable(__DIR__ . '/pcm-pluslink-lib.php')) { require_once __DIR__ . '/pcm-pluslink-lib.php'; $plOut = pl_cust_out($db, $key, $machine); }
        out(array('ok'=>true,'tier'=>$pr['ok'] ? 'plus' : 'free') + ($pr['ok'] ? array('expires'=>(int)$pr['expires']) + $offer
                : array('plus_error'=>$pr['error']) + $offer) + $trOut + $plOut
            + $upd + pcm_news_out($db, 'free') + pcm_prog_ver() + pcm_mm_addon_out());
    }
    // 17 Oct 2026: a PC that lost its link on the PC gets its key back (pcm_relink_key) - and no free month in its place
    $rk = ($key === '' && (int)($in['ver'] ?? 0) >= 43) ? pcm_relink_key($db, $machine) : '';
    // 9 Oct 2026: a free month waiting for this PC (staff gave it in the portal's installs card) is handed over here - to
    // build 37 ("36.1") on, the first that knows what to do with it; an older copy gets it once it has updated itself
    // 13 Oct 2026 (owner: "Yes, automatic"): a NEW UK install, not linked to a customer, is given its free month by itself
    // (pcm-plus-lib.php plus_trial_auto_uk - first seen from $TRIAL_AUTO_UK_FROM on, one per PC ever) and handed it below
    if ($key === '' && $rk === '' && function_exists('plus_trial_auto_uk') && (int)($in['ver'] ?? 0) >= PLUS_TRIAL_MIN_VER) {
        try {
            $auCc = geo_cc((string)($_SERVER['REMOTE_ADDR'] ?? ''));
            if (plus_is_uk($auCc)) {
                $auD = @json_decode((string)@file_get_contents(inst_file()), true);
                $auId = plus_mhash($machine);
                if ($auId !== '' && is_array($auD) && isset($auD['m'][$auId])) plus_trial_auto_uk($auId, $auCc, (int)$in['ver'], $auD['m'][$auId]);
            } elseif ($auCc !== '' && function_exists('plus_trial_auto_abroad')) {
                // 18 Oct 2026: and abroad (plus_trial_auto_abroad - from $TRIAL_AUTO_ABROAD_FROM, never a no-sale country)
                $auD = @json_decode((string)@file_get_contents(inst_file()), true);
                $auId = plus_mhash($machine);
                // 16 Dec 2026: where the key isn't sold, an install from before the start date gets its free key too
                if ($auId !== '' && is_array($auD) && isset($auD['m'][$auId])) plus_trial_auto_abroad($auId, $auCc, (int)$in['ver'], $auD['m'][$auId], null, null, null,
                    function_exists('plus_free_country') && plus_free_country($auCc));
            }
        } catch (Throwable $e) { }
    }
    $trHand = ($key === '' && $rk === '' && function_exists('plus_trial_handover')) ? plus_trial_handover(plus_mhash($machine), (int)($in['ver'] ?? 0)) : null;
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>true,'tier'=>'free') + $upd + pcm_news_out($db, 'free') + pcm_prog_ver() + pcm_mm_addon_out()
        + ($trHand ? array('trial_key'=>$trHand['key'], 'trial_until'=>$trHand['until'], 'trial_days'=>$trHand['days'])
            + ((function_exists('plus_free_country') && plus_free_country(geo_cc((string)($_SERVER['REMOTE_ADDR'] ?? '')))) ? array('trial_free'=>1) : array()) : array())
        + ($rk !== '' ? array('relink_key'=>$rk) : array())
        // 8 Oct 2026: abroad, with the paid app switched on: "Unlock everything" in place of our UK plans (nothing while off)
        + (function_exists('plus_offer_out') ? plus_offer_out(geo_cc((string)($_SERVER['REMOTE_ADDR'] ?? '')), plus_mhash($machine)) : array())); // key gone => downgrade
    $c =& $db['customers'][$key];
    $tier = ($c['tier'] ?? 'free');
    if ($machine !== '') {
        if (!isset($c['machines'])) $c['machines'] = array();
        // abuse cap: one key registers a sane number of machines, not unbounded DB/disk growth
        if (!isset($c['machines'][$machine]) && count($c['machines']) >= 25)
            out(array('ok'=>true,'tier'=>$tier) + $upd);
        $c['machines'][$machine] = array_merge($c['machines'][$machine] ?? array(), array(
            'name'=>substr((string)($in['name']??($c['machines'][$machine]['name']??'')),0,60),
            'score'=>intval($in['score']??0), 'verdict'=>substr((string)($in['verdict']??''),0,24), 'seen'=>$now,
            'av'=>substr((string)($in['av']??''),0,8), 'backup'=>!empty($in['backup']),
            'diskpct'=>intval($in['diskpct']??0), 'w10'=>!empty($in['w10']), 'reboot'=>!empty($in['reboot']),
            'ver'=>intval($in['ver']??0),
            // 9 Oct 2026: the version as people see it ("36.1" from build 37) - pcm-vname-lib.php; older apps send none
            'vn'=>(isset($in['vn']) && is_string($in['vn']) && preg_match('/^\d{1,3}(\.\d{1,3}){0,2}$/', $in['vn'])) ? $in['vn'] : '',
            'crs'=>substr((string)($in['crs']??''),0,8), 'crst'=>substr((string)($in['crst']??''),0,420),
            'batt'=>max(0,min(100,intval($in['batt']??0))),
            // customer's in-app "let 365 run safe maintenance" consent. Old apps never send it,
            // so it defaults OFF here every check-in - a machine can only be opted IN by v18+.
            'rmaint'=>!empty($in['rmaint'])));
        // opting OUT of remote maintenance clears any queued commands, so a command the customer
        // just revoked can never resurrect and run when they later opt back in.
        if (empty($in['rmaint'])) unset($c['machines'][$machine]['cmdq']);
        // PC Manager v31+: the Windows version ("24H2") and the Secure Boot 2023 certificate status (Updated / InProgress /
        // NotStarted / Error, "nosb" = Secure Boot off or none, "" = Windows hasn't said), so the portal can list plan PCs
        // still waiting. Only a v31+ app sends them; an older app's check-in leaves what was there.
        if (isset($in['wv'])) $c['machines'][$machine]['wv'] = substr(preg_replace('/[^A-Za-z0-9]/', '', (string)$in['wv']), 0, 8);
        if (isset($in['sbc'])) { $sbc = (string)$in['sbc']; $c['machines'][$machine]['sbc'] = in_array($sbc, array('Updated', 'InProgress', 'NotStarted', 'Error', 'nosb', ''), true) ? $sbc : ''; }
        // 29 Oct 2026 (36.7): Cyber Essentials readiness - one letter per area (r ready, a attention, u couldn't check: firewall,
        // set-up, updates, accounts, malware), how many things need attention, and the requirements version (33 = v3.3)
        if (isset($in['ce'])) { $c['machines'][$machine]['ce'] = substr(preg_replace('/[^rau]/', '', (string)$in['ce']), 0, 5); $c['machines'][$machine]['cen'] = max(0, min(99, intval($in['cen'] ?? 0))); $c['machines'][$machine]['cev'] = substr(preg_replace('/[^0-9]/', '', (string)($in['cev'] ?? '')), 0, 3); $c['machines'][$machine]['ceat'] = $now; }
        // 29 Oct 2026 (36.7): Cyber Essentials Ready - the watch, each month's update and a day-by-day record (pcm-ce-lib.php)
        if (isset($in['ce'])) { require_once __DIR__ . '/pcm-ce-lib.php'; pce_store($c['machines'][$machine], $in, $now); }
        // 9 Oct 2026 (owner: "more information on each customer's PC ... spec ... how quickly does it refresh"): WHY there is
        // or isn't a backup - every app since v28 sends bstate, the server used to drop it, so the portal could only say
        // "no backup" for a backup that ran but failed. v37 adds when, which kind, its own words, and the PC's spec and
        // the reasons behind its score. All closed lists or capped text; an older app's check-in leaves what was there.
        if (isset($in['bstate'])) { $bs = (string)$in['bstate']; $c['machines'][$machine]['bstate'] = in_array($bs, array('ok', 'none', 'stale', 'failed', 'unknown', 'norecord', 'partial', 'photos'), true) ? $bs : ''; }
        if (isset($in['bwhen'])) $c['machines'][$machine]['bwhen'] = pcm_txt($in['bwhen'], 24);
        if (isset($in['bkind'])) { $bk = (string)$in['bkind']; $c['machines'][$machine]['bkind'] = in_array($bk, array('filehistory', 'onedrive', 'winbackup', 'usbphotos', ''), true) ? $bk : ''; }
        if (isset($in['bnote'])) $c['machines'][$machine]['bnote'] = pcm_txt($in['bnote'], 160);
        if (isset($in['ram'])) $c['machines'][$machine]['ram'] = max(0, min(1024, intval($in['ram'])));
        if (isset($in['cpu'])) $c['machines'][$machine]['cpu'] = pcm_txt($in['cpu'], 80);
        if (isset($in['pcmodel'])) { $pm = pcm_txt($in['pcmodel'], 80); if ($pm !== '') $c['machines'][$machine]['model'] = $pm; }
        if (isset($in['upd'])) $c['machines'][$machine]['upd'] = max(0, min(3650, intval($in['upd'])));
        // app 36.4 (15 Oct 2026): Windows' start-up partition - size in MB, free space in KB. Under 15 MB free the next big
        // Windows update fails ("We couldn't update the system reserved partition"); the portal lists those PCs.
        // app 36.4: the hottest internal drive (C) against its warning level (its maker's own, else 70 SSD / 55 hard drive),
        // and whether Windows is slowing the processor for heat. Only an app that read them sends them.
        if (isset($in['dtemp']) && isset($in['dwarn'])) {
            $c['machines'][$machine]['dtemp'] = max(0, min(130, intval($in['dtemp'])));
            $c['machines'][$machine]['dwarn'] = max(30, min(130, intval($in['dwarn'])));
        }
        if (isset($in['heatslow'])) $c['machines'][$machine]['heatslow'] = !empty($in['heatslow']) ? 1 : 0;
        if (isset($in['espmb']) && isset($in['espfree'])) {
            $c['machines'][$machine]['espmb'] = max(1, min(100000, intval($in['espmb'])));
            $c['machines'][$machine]['espfree'] = max(0, min(100000000, intval($in['espfree'])));
        }
        if (isset($in['w11'])) { $w11 = (string)$in['w11']; $c['machines'][$machine]['w11'] = in_array($w11, array('yes', 'no', ''), true) ? $w11 : ''; }
        if (isset($in['dsk']) && is_array($in['dsk'])) {
            $dl = array();
            foreach (array_slice($in['dsk'], 0, 6) as $D) {
                if (!is_array($D)) continue;
                $dt = (string)($D['t'] ?? '');
                $dl[] = array('t' => in_array($dt, array('SSD', 'NVMe', 'HDD', ''), true) ? $dt : '', 'gb' => max(0, min(100000, intval($D['gb'] ?? 0))),
                              'free' => max(0, min(100000, intval($D['free'] ?? 0))), 'sys' => !empty($D['sys']));
            }
            $c['machines'][$machine]['dsk'] = $dl;
        }
        if (isset($in['notes']) && is_array($in['notes'])) {
            $nl = array();
            foreach (array_slice($in['notes'], 0, 10) as $N) { $N = pcm_txt(is_scalar($N) ? $N : '', 200); if ($N !== '') $nl[] = $N; }
            $c['machines'][$machine]['notes'] = $nl;
        }
        // PC Manager v32+: which Office and whether its licence is good, "<id>:<state>:<valid until yyyyMMdd>", e.g.
        // "O365HomePremRetail:licensed:20261216" (state licensed / grace / lapsed / nolicence / "" = can't tell).
        // No email or account id is ever sent. Only a v32+ app sends it; an older app's check-in leaves what was there.
        if (isset($in['ofc'])) { $ofc = (string)$in['ofc']; $c['machines'][$machine]['ofc'] = preg_match('/^[A-Za-z0-9]{0,40}:(licensed|grace|lapsed|nolicence|):[0-9]{0,8}$/', $ofc) ? $ofc : ''; }
        // PC Manager v29+: the last jobs it ran (the full service inside the app, ...) for the portal's "What we've done".
        // Replaced whole each check-in; an older app never sends it, so its machines keep whatever they had.
        if (isset($in['jobs']) && is_array($in['jobs'])) {
            $jl = array();
            foreach (array_slice($in['jobs'], -10) as $J) {
                if (!is_array($J)) continue;
                $how = (string)($J['how'] ?? '');
                $jl[] = array('ts'=>max(0, intval($J['ts'] ?? 0)), 'job'=>substr(preg_replace('/[^a-z]/', '', (string)($J['job'] ?? '')), 0, 16),
                    'ok'=>!empty($J['ok']), 'how'=>in_array($how, array('self', 'tech', 'visit'), true) ? $how : '');
            }
            $c['machines'][$machine]['jobs'] = $jl;
        }
        // v29: where an email move (365 Mail Mover inside the app) has got to. Numbers and a short note only - no
        // addresses. When it says finished, the staff switch turns itself off (owner's plan: "switches itself off when
        // done"); staff switch it on again for a top-up.
        if (isset($in['mmst']) && is_array($in['mmst'])) {
            $ms0 = $in['mmst'];
            $ph0 = (string)($ms0['phase'] ?? '');
            $mst = array('phase'=>in_array($ph0, array('export', 'upload', 'finished', 'stopped'), true) ? $ph0 : '',
                'done'=>max(0, intval($ms0['done'] ?? 0)), 'total'=>max(0, intval($ms0['total'] ?? 0)),
                'note'=>substr(preg_replace('/[^\x20-\x7E]/', '', (string)($ms0['note'] ?? '')), 0, 120), 'ts'=>max(0, intval($ms0['ts'] ?? 0)));
            $c['machines'][$machine]['mmst'] = $mst;
            if ($mst['phase'] === 'finished' && !empty($c['machines'][$machine]['mailmove'])) {
                unset($c['machines'][$machine]['mailmove']);
                $c['machines'][$machine]['mailmove_done'] = $now;
            }
        }
        // software count from the app (P0, decision A): a cheap between-visits freshness signal.
        // The full list arrives with the six-weekly service; here we only refresh the total.
        if (isset($in['swc'])) {
            $sw = isset($c['machines'][$machine]['sw']) && is_array($c['machines'][$machine]['sw']) ? $c['machines'][$machine]['sw'] : array();
            $sw['count'] = max(0, min(5000, intval($in['swc'])));
            $sw['ts'] = $now;
            $c['machines'][$machine]['sw'] = $sw;
        }
        // daily score history for the portal trend (one point per day, ~90 days)
        $hd = gmdate('Y-m-d');
        $hist = isset($c['machines'][$machine]['hist']) && is_array($c['machines'][$machine]['hist']) ? $c['machines'][$machine]['hist'] : array();
        $nH = count($hist);
        if ($nH > 0 && $hist[$nH-1][0] === $hd) $hist[$nH-1][1] = intval($in['score']??0);
        else { $hist[] = array($hd, intval($in['score']??0)); if (count($hist) > 90) array_shift($hist); }
        $c['machines'][$machine]['hist'] = $hist;
        unset($c['machines'][$machine]['req_check']);   // this IS a fresh check-in - request satisfied
        // reminder preferences (for the SMS cron): minutes-before + wants-sms
        if (isset($in['remind_min'])) $c['remind_min'] = max(5, min(2880, intval($in['remind_min'])));
        if (isset($in['remind_sms'])) $c['remind_sms'] = !empty($in['remind_sms']);
        save($DATA,$db);
    }
    // Message us (the app): unread engineer replies on THIS machine's thread, so the app can
    // raise its balloon. A lock-free read of the blob - it must never stall a check-in.
    $msgUnread = 0;
    if ($machine !== '') { require_once __DIR__ . '/pcm-msg-lib.php'; try { $msgUnread = msg_app_unread($key, $machine); } catch (Throwable $e) { $msgUnread = 0; } }
    // ready = the owner has asked this customer to confirm their PC is on and ready to connect
    $ready = (!empty($c['ready_ask']) && empty($c['ready_confirm'])) ? $c['ready_ask'] : '';
    // family view state, so the app's "Shared with ..." card survives reinstalls
    $fam = isset($c['family']['name']) ? (string)$c['family']['name'] : '';
    $famUrl = isset($c['family']['token']) ? 'https://365techies.co.uk/family/?c='.$c['family']['token'] : '';
    /* The contact details we hold, so the app can show them back and ask "still
       right?" - the commonest reason we cannot reach someone is a number that
       changed years ago. Display form, and READ-ONLY here: the portal stays the
       one place they are edited, so there is a single writer (pcm-phone-lib.php). */
    require_once __DIR__ . '/pcm-phone-lib.php';
    $ph = pcm_phones_payload($c);
    $detail = array(
        'tel' => $ph['tel_display'], 'mobile' => $ph['mobile_display'],
        'addr' => (!empty($c['addr']) && is_array($c['addr']))
            ? trim(preg_replace('/\s*,\s*,+/', ',', implode(', ', array_filter(array(
                (string)($c['addr']['line1'] ?? ''), (string)($c['addr']['line2'] ?? ''),
                (string)($c['addr']['city'] ?? ''), (string)($c['addr']['postcode'] ?? ''))))))
            : '');
    $detail['have'] = ($detail['tel'] !== '' || $detail['mobile'] !== '' || $detail['addr'] !== '');
    list($nextOut, $nextTsOut) = pcm_next_out($c);   // a visit that has passed is not the next service
    // v29: staff have switched the email move (365 Mail Mover) on for this PC - the app shows its page
    $mmOn = ($machine !== '' && !empty($c['machines'][$machine]['mailmove'])) ? 1 : 0;
    // app 36.4: when this PC last had a full service - our six-weekly one or one run from the app (pcm-lastsvc-lib.php)
    require_once __DIR__ . '/pcm-lastsvc-lib.php';
    list($lastSvc, $lastSvcK) = pcm_last_service(($machine !== '' && isset($c['machines'][$machine])) ? $c['machines'][$machine] : null);
    // 17 Oct 2026 (owner: a refurb bought from us a year ago showed as "5-6 years old"): when we sold this PC, its
    // guarantee and its drives' purchase dates + running hours - READ ONLY from what the register already holds (the
    // QuickBooks look-up runs in the 5-minute poll, pcm-asset-backfill.php, never under this request's lock).
    require_once __DIR__ . '/pcm-asset-lib.php';
    $assetOut = pcm_asset_app_out(($machine !== '' && isset($c['machines'][$machine])) ? $c['machines'][$machine] : null, $tier === 'pro');
    require_once __DIR__ . '/pcm-ce-lib.php';   // 36.7: Cyber Essentials Ready on a business plan - the app switches its watch on
    out(array('ok'=>true,'tier'=>$tier,'ceready'=>(pce_ready($c) ? '1' : '0'),'next'=>$nextOut,'next_ts'=>$nextTsOut,'ready'=>$ready,'fam'=>$fam,'fam_url'=>$famUrl,'detail'=>$detail,'msg_unread'=>$msgUnread,'mm'=>$mmOn,'lastsvc'=>$lastSvc,'lastsvck'=>$lastSvcK) + $assetOut + $upd + pcm_news_out($db, $tier === 'pro' ? 'pro' : 'free') + pcm_prog_ver() + pcm_mm_addon_out());
}

// 17 Oct 2026 (app 36.4.2, build 43): a PC that was linked to a customer but has lost its link ON THE PC (36.4 froze some
// Dell OptiPlexes; switching them off at the wall could empty the app's licence.txt) checks in with no key. If its machine
// id is on a customer record that saw it in the last 60 days, that record's key is handed back for the app to adopt - it
// then activates exactly as "Link this PC" does. The newest such record wins (a PC that moved between records). Read only.
function pcm_relink_key($db, $machine) {
    if (!is_string($machine) || !preg_match('/^[0-9a-f]{12}$/', $machine)) return '';
    $best = ''; $bestSeen = 0; $cut = time() - 60 * 86400;
    foreach ((isset($db['customers']) && is_array($db['customers']) ? $db['customers'] : array()) as $k => $c) {
        if (!is_array($c) || !empty($c['merged_into']) || !isset($c['machines'][$machine]) || !is_array($c['machines'][$machine])) continue;
        $seen = strtotime((string)($c['machines'][$machine]['seen'] ?? '') . ' UTC');
        if ($seen === false || $seen < $cut) continue;
        if ($seen > $bestSeen) { $best = (string)$k; $bestSeen = $seen; }
    }
    return $best;
}

// latest published app build, from the git-deployed manifest (downloads/pcm/version.json).
// Absent/unreadable manifest = no update offered - the app treats missing fields as "up to date".
function pcm_update_info() {
    $f = __DIR__ . '/../downloads/pcm/version.json';
    if (!is_readable($f)) return array();
    $raw = (string)@file_get_contents($f);
    if (substr($raw, 0, 3) === "\xEF\xBB\xBF") $raw = substr($raw, 3);   // tolerate a UTF-8 BOM
    $j = json_decode($raw, true);
    if (!is_array($j) || empty($j['ver']) || empty($j['url']) || empty($j['sha256'])) return array();
    return array('upd_ver'=>intval($j['ver']), 'upd_url'=>(string)$j['url'], 'upd_sha'=>(string)$j['sha256']);
}

if ($action === 'ready') {
    // the customer tapped "my PC is ready to connect" - stamp it + tell the tech on Slack
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    $c =& $db['customers'][$key];
    $c['ready_confirm'] = $now; unset($c['ready_ask']);
    save($DATA,$db);
    $clean = function($s){ return str_replace(array("\r","\n",'<','>','&'), array(' ',' ','&lt;','&gt;','&amp;'), (string)$s); };
    $cust = $clean(substr((string)($c['name'] ?? '(customer)'),0,60));
    $sent = false;
    if (file_exists($WEBHOOK)) {
        include $WEBHOOK;
        if (!empty($SLACK_WEBHOOK)) {
            $text = ":white_check_mark: *PC ready to connect*\n*".$cust."* confirmed their computer is on and ready for you.\nMachine ".$machine." · key ".$key;
            $ch = curl_init($SLACK_WEBHOOK);
            curl_setopt_array($ch, array(CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true, CURLOPT_TIMEOUT=>6,
                CURLOPT_HTTPHEADER=>array('Content-Type: application/json'), CURLOPT_POSTFIELDS=>json_encode(array('text'=>$text))));
            $r = curl_exec($ch); $sent = ($r === 'ok'); curl_close($ch);
        }
    }
    out(array('ok'=>true,'sent'=>$sent));
}

// Portal overview: everything the signed-in customer's dashboard shows. Web sessions present
// an expiring wtoken (minted at sign-in, resolved + slid here); the app may use its key.
/* The customer's own postal address. Saved by them, so David is not chasing it at
   invoicing time. Account-level data belongs to the account holder: a company team
   member is refused, exactly like billing above.
   ⚠ Action names are sanitised to lowercase letters only upstream - 'custaddr' is
   safe, 'cust_addr' or 'setAddr' would silently become something else. */
if ($action === 'custaddr') {
    $wt = isset($in['wtoken']) ? preg_replace('/[^a-f0-9]/','', (string)$in['wtoken']) : '';
    if ($wt === '') out(array('ok'=>false,'error'=>'expired'));
    $ws = isset($db['websessions'][$wt]) ? $db['websessions'][$wt] : null;
    if ($ws && !empty($ws['forever'])) { $slide = 31536000; $cap = PHP_INT_MAX; }
    else { $slide = ($ws && !empty($ws['long'])) ? 5184000 : 43200; $cap = ($ws && !empty($ws['long'])) ? 7776000 : 86400; }
    $fresh = $ws && intval($ws['ts'] ?? 0) > time() - $slide && ($cap === PHP_INT_MAX || intval($ws['iat'] ?? 0) > time() - $cap);
    if ($fresh && !empty($ws['machine']) && $ws['machine'] !== $machine) $fresh = false;
    if (!$fresh) { if ($ws) { unset($db['websessions'][$wt]); save($DATA,$db); } out(array('ok'=>false,'error'=>'expired')); }
    if (!empty($ws['viewas'])) out(array('ok'=>false,'error'=>'expired'));           // staff impersonation never writes
    if (!empty($ws['member'])) out(array('ok'=>false,'error'=>'ask_your_manager'));  // account data is the director's
    $key = (string)$ws['key'];
    if (!isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));

    $clean = function ($v, $max) {
        $s = trim(preg_replace('/[\x00-\x1F\x7F]+/', ' ', (string)$v));
        $s = preg_replace('/\s{2,}/', ' ', $s);
        return function_exists('mb_substr') ? mb_substr($s, 0, $max, 'UTF-8') : substr($s, 0, $max);
    };
    $line1 = $clean(isset($in['line1']) ? $in['line1'] : '', 90);
    $line2 = $clean(isset($in['line2']) ? $in['line2'] : '', 90);
    $city  = $clean(isset($in['city'])  ? $in['city']  : '', 60);
    $pc    = strtoupper($clean(isset($in['postcode']) ? $in['postcode'] : '', 12));
    // normalise the space in a UK postcode, but never REJECT one - overseas customers
    // and BFPO exist, and a refused address is worse than an odd-looking one
    $pcSquash = preg_replace('/\s+/', '', $pc);
    if (preg_match('/^([A-Z]{1,2}[0-9][A-Z0-9]?)([0-9][A-Z]{2})$/', $pcSquash, $pm)) $pc = $pm[1] . ' ' . $pm[2];

    if ($line1 === '' && $line2 === '' && $city === '' && $pc === '') {
        unset($db['customers'][$key]['addr']);                                       // cleared on purpose
    } else {
        $db['customers'][$key]['addr'] = array('line1'=>$line1, 'line2'=>$line2, 'city'=>$city,
            'postcode'=>$pc, 'ts'=>time(), 'by'=>'customer');
    }
    /* Phone numbers ride on the same save, under the same lock, WHEN the editor
       sends them (the portal "Your details" card does; the booking step never
       does, so a booking can never blank a number). Stored as customers[key]['tel']
       and ['mobile'] - the names comms-lib already matches inbound texts and
       voicemails against - in the tidy form pcm-phone-lib.php describes. Blank
       clears that one number on purpose; never refused (see the lib). */
    require_once __DIR__ . '/pcm-phone-lib.php';
    $phones = null;
    if (array_key_exists('landline', $in) || array_key_exists('mobile', $in)) {
        $tel = pcm_phone_norm(isset($in['landline']) ? $in['landline'] : '');
        $mob = pcm_phone_norm(isset($in['mobile']) ? $in['mobile'] : '');
        if ($tel === '') unset($db['customers'][$key]['tel']); else $db['customers'][$key]['tel'] = $tel;
        if ($mob === '') unset($db['customers'][$key]['mobile']); else $db['customers'][$key]['mobile'] = $mob;
        $db['customers'][$key]['phones_ts'] = time();
        $db['customers'][$key]['phones_by'] = 'customer';
        $phones = array('tel'=>$tel, 'mobile'=>$mob,
                        'tel_display'=>pcm_phone_display($tel), 'mobile_display'=>pcm_phone_display($mob));
    }
    save($DATA,$db);
    out(array('ok'=>true, 'addr'=>array('line1'=>$line1,'line2'=>$line2,'city'=>$city,'postcode'=>$pc), 'phones'=>$phones));
}

if ($action === 'overview') {
    require_once __DIR__ . '/pcm-phone-lib.php';
    $wt = isset($in['wtoken']) ? preg_replace('/[^a-f0-9]/','', (string)$in['wtoken']) : '';
    $member = '';                     // set only for a company team member's session
    if ($wt !== '') {
        $ws = isset($db['websessions'][$wt]) ? $db['websessions'][$wt] : null;
        // "remember me": forever sessions slide a full year and renew on every visit (an
        // active customer never signs in again; an idle year = re-verify; still revocable
        // server-side and machine-bound). Long = 60d/90d; legacy short = 12h/24h.
        if ($ws && !empty($ws['forever'])) { $slide = 31536000; $cap = PHP_INT_MAX; }
        else { $slide = ($ws && !empty($ws['long'])) ? 5184000 : 43200; $cap = ($ws && !empty($ws['long'])) ? 7776000 : 86400; }
        $fresh = $ws && intval($ws['ts'] ?? 0) > time() - $slide && ($cap === PHP_INT_MAX || intval($ws['iat'] ?? 0) > time() - $cap);
        // soft device binding (like staff tokens): a stolen token replayed from another
        // browser is refused; legacy sessions without a machine field still work
        if ($fresh && !empty($ws['machine']) && $ws['machine'] !== $machine) $fresh = false;
        if (!$fresh) { if ($ws) { unset($db['websessions'][$wt]); save($DATA,$db); } out(array('ok'=>false,'error'=>'expired')); }
        $key = (string)$ws['key'];
        $member = isset($ws['member']) ? strtolower((string)$ws['member']) : '';
        $db['websessions'][$wt]['ts'] = time(); save($DATA,$db);   // sliding, capped by iat
    }
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    $c = $db['customers'][$key];
    // BUSINESS TEAM SCOPING. A staff member of a company account sees only the
    // computers assigned to them - not a colleague's machine and not a penny of
    // billing. This filter is the enforcement; the portal's UI is only the
    // presentation of it, so it must never be the only thing standing in the way.
    // null = see everything (the director, or a manager they nominated).
    require_once __DIR__ . '/pcm-team-lib.php';
    $visible = team_visible_pcs($c, $member);
    require_once __DIR__ . '/pcm-ce-lib.php';
    $ms = array();
    foreach ((isset($c['machines']) ? $c['machines'] : array()) as $id => $m) {
        if ($visible !== null && !in_array((string)$id, $visible, true)) continue;
        $avr = strtolower(trim((string)($m['av'] ?? '')));
        // sanitised audit trail for the customer consent ledger: action + outcome + when only.
        // Deliberately omits 'by' (internal staff login) and 'out' (may carry paths/hostnames).
        $log = array();
        if (isset($m['cmdlog']) && is_array($m['cmdlog'])) {
            foreach (array_slice($m['cmdlog'], -6) as $L) {
                $log[] = array('act'=>(string)($L['act'] ?? ''), 'ok'=>!empty($L['ok']),
                    'ts'=>intval(isset($L['done']) ? $L['done'] : (isset($L['ts']) ? $L['ts'] : 0)));
            }
        }
        $ms[] = array('name'=>(string)($m['name'] ?? 'PC'), 'score'=>intval($m['score'] ?? 0),
            'verdict'=>(string)($m['verdict'] ?? ''), 'seen'=>(string)($m['seen'] ?? ''),
            'disk'=>intval($m['diskpct'] ?? 0), 'backup'=>!empty($m['backup']), 'ver'=>intval($m['ver'] ?? 0), 'vn'=>pcm_vname_m($m),
            'fresh'=>!isset($m['diskpct']),
            'id'=>(string)$id, 'batt'=>intval($m['batt'] ?? 0),
            'avon'=>($avr==='on'), 'avoff'=>($avr==='off'), 'w10'=>!empty($m['w10']),
            'reboot'=>!empty($m['reboot']), 'rmaint'=>!empty($m['rmaint']),
            'wv'=>(string)($m['wv'] ?? ''), 'sbc'=>(string)($m['sbc'] ?? ''),   // v31: stored sanitised at check-in
            'ce'=>(string)($m['ce'] ?? ''), 'cen'=>intval($m['cen'] ?? 0), 'cev'=>(string)($m['cev'] ?? ''), 'ceat'=>(string)($m['ceat'] ?? ''),   // 36.7: Cyber Essentials readiness
            'ce2'=>pce_portal($m),   // 36.7: Cyber Essentials Ready - the watch, each month's update, the day-by-day record
            'ofc'=>(string)($m['ofc'] ?? ''),   // v32: Office licence, stored sanitised at check-in
            'crs'=>(string)($m['crs'] ?? ''), 'crst'=>(string)($m['crst'] ?? ''),
            'hist'=>isset($m['hist']) && is_array($m['hist']) ? array_slice($m['hist'], -60) : array(),
            'log'=>$log,
            'jobs'=>isset($m['jobs']) && is_array($m['jobs']) ? $m['jobs'] : array(),   // v29: stored sanitised at check-in
            'sw'=>(isset($m['sw']) && is_array($m['sw'])) ? array('count'=>intval($m['sw']['count'] ?? 0), 'updated'=>intval($m['sw']['updated'] ?? 0), 'outdated'=>intval($m['sw']['outdated'] ?? 0), 'ts'=>intval($m['sw']['ts'] ?? 0)) : null,
            'reps'=>isset($m['reps']) && is_array($m['reps']) ? $m['reps'] : array(),
            'repk'=>isset($m['repk']) && is_array($m['repk']) ? $m['repk'] : array());   // ts => 'service' for six-weekly reports
    }
    $fam = isset($c['family']['name']) ? (string)$c['family']['name'] : '';
    // is a Pro plan waiting for the owner to link this self-serve identity?
    $pend = false;
    foreach ($db['customers'] as $c2) if (isset($c2['pending_signin']['link']) && $c2['pending_signin']['link'] === $key) { $pend = true; break; }
    // GoCardless payment summary ONLY for owner-created records. A self-serve sign-in's email
    // is unverified (SimplyBook client accounts can be registered with anyone's email), so an
    // email-keyed payment lookup for those would leak another person's Direct Debit details.
    $ownerMade = (($c['via'] ?? '') !== 'signin');
    // Which support plan this account is on. 'free' is not a plan, it is the 365 Club.
    // Only the owner sets 'business' (pcm-admin) - it is never guessed from the data,
    // because a wrong guess either hides features someone is paying for or shows a
    // home customer a console full of things that do not apply to them.
    $plan = (($c['tier'] ?? 'free') === 'pro') ? (((string)($c['plan'] ?? '') === 'business') ? 'business' : 'home') : 'free';
    // who is looking: '' = the account holder, else a company team member
    $mrec = ($member !== '' && isset($c['org']['members'][$member])) ? $c['org']['members'][$member] : null;
    $role = $member === '' ? 'director' : ((($mrec['role'] ?? 'staff') === 'manager') ? 'manager' : 'staff');
    $teamN = isset($c['org']['members']) && is_array($c['org']['members']) ? count($c['org']['members']) : 0;
    out(array('ok'=>true,
        // a staff member is greeted by their OWN name, not the company's - being
        // called "Acme Ltd" by your own computer's portal is a small thing that
        // makes the whole product feel like it was not built for you
        'name'=>($mrec ? (string)($mrec['name'] ?? '') : (string)($c['name'] ?? '')),
        'tier'=>(($c['tier'] ?? 'free')==='pro'?'pro':'free'),
        'plan'=>$plan, 'role'=>$role, 'member'=>$member, 'ceready'=>pce_ready($c),
        'org'=>(string)($c['org']['name'] ?? ''), 'company'=>(string)($c['name'] ?? ''),
        'team'=>$teamN, 'domains'=>array_values((array)($c['org']['domains'] ?? array())),
        'next'=>(string)($c['next'] ?? ''), 'next_ts'=>intval($c['next_ts'] ?? 0),
        // the account holder's postal address - a team member never sees or edits it
        'addr'=>($member === '' && isset($c['addr']) && is_array($c['addr'])) ? array(
            'line1'=>(string)($c['addr']['line1'] ?? ''), 'line2'=>(string)($c['addr']['line2'] ?? ''),
            'city'=>(string)($c['addr']['city'] ?? ''), 'postcode'=>(string)($c['addr']['postcode'] ?? ''),
            // who put it there: 'customer' (they typed it) or 'simplybook' (pulled
            // from their booking record). The card says so, because an address
            // they never typed appearing unexplained invites no correction.
            'src'=>(string)($c['addr']['by'] ?? '')) : null,
        // their landline and mobile, same ownership rule as the address (pcm-phone-lib.php)
        'phones'=>($member === '') ? pcm_phones_payload($c) : null,
        /* Is it worth asking SimplyBook to fill a gap? True only when this record
           is linked to a SimplyBook client and we have not tried in the last week
           (the same cool-down custpull enforces server-side). A plain field read:
           overview never talks to SimplyBook, which is why the address that lived
           only on the booking side was invisible here until now. */
        'sbpull'=>($member === '' && !empty($c['sb_client_id'])
                   && (empty($c['sb_pull_ts']) || (int)$c['sb_pull_ts'] < time() - 604800)),
        'machines'=>$ms, 'fam'=>($member === '' ? $fam : ''), 'pending'=>$pend, 'appreq'=>(string)($c['app_req'] ?? ''),
        // billing is the account holder's business and nobody else's
        'gc'=>($ownerMade && $member === '') ? pcm_gc_summary((string)($c['email'] ?? '')) : null));
}

// GoCardless read-only summary (plan + Direct Debit + last payment) for the portal.
// Feature-flagged on the server-only token file; 10-min cached per email; masked data only.
// GET /customers has no email filter (27 Oct 2026): the customer is found in the shared, paged customer
// index (pcm-gc-lib.php), and every GoCardless record with this email counts. $get is the test's stub;
// live callers pass nothing.
function pcm_gc_summary($email, $get = null) {
    $cfg = __DIR__ . '/pcm-gocardless.php';        // server-only: <?php $GC_TOKEN = 'live_....';
    if (!is_readable($cfg) || $email === '') return null;
    include $cfg; if (empty($GC_TOKEN)) return null;
    $ck = __DIR__ . '/pcm-gc-cache.json';
    $cache = @json_decode((string)@file_get_contents($ck), true); if (!is_array($cache)) $cache = array();
    $ek = sha1(strtolower($email));
    if (isset($cache[$ek]) && ($cache[$ek]['ts'] ?? 0) > time() - 600) return $cache[$ek]['data'];
    $gc = $get ? $get : function($path) use ($GC_TOKEN) {
        $ch = curl_init('https://api.gocardless.com' . $path);
        // a page of 500 customers takes longer than one customer's plans
        curl_setopt_array($ch, array(CURLOPT_RETURNTRANSFER=>true, CURLOPT_CONNECTTIMEOUT=>3, CURLOPT_TIMEOUT=>(strpos($path, '/customers?') === 0 ? 10 : 4),
            CURLOPT_HTTPHEADER=>array('Authorization: Bearer ' . $GC_TOKEN, 'GoCardless-Version: 2015-07-06')));
        $r = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
        return ($r !== false && $code >= 200 && $code < 300) ? json_decode($r, true) : null;
    };
    require_once __DIR__ . '/pcm-gc-lib.php';
    $idx = gcl_index($gc);
    if ($idx === null) return null;                  // could not read the customer list: don't cache a made-up "no plan"
    $data = gcl_summary($gc, gcl_ids($idx, $email)); // null = no GoCardless customer with this email
    if ($data === false) return null;                // transport failure: don't cache a made-up "no plan"
    $cache[$ek] = array('ts'=>time(), 'data'=>$data);
    @file_put_contents($ck, json_encode($cache), LOCK_EX);
    return $data;
}

// Portal: "Install the app for me" - the signing-decision demand meter. Stamps the record
// and pings Slack so the team follows up; the button becomes the trigger metric.
if ($action === 'appreq') {
    $wt = isset($in['wtoken']) ? preg_replace('/[^a-f0-9]/','', (string)$in['wtoken']) : '';
    $ws = $wt !== '' && isset($db['websessions'][$wt]) ? $db['websessions'][$wt] : null;
    if (!$ws) out(array('ok'=>false,'error'=>'expired'));
    if (!empty($ws['machine']) && $ws['machine'] !== $machine) out(array('ok'=>false,'error'=>'expired'));
    $key = (string)$ws['key'];
    if (!isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    $db['customers'][$key]['app_req'] = gmdate('Y-m-d H:i');
    save($DATA,$db);
    $wh = __DIR__ . '/slack-webhook.php';
    $SLACK_WEBHOOK = '';
    if (file_exists($wh)) { ob_start(); include $wh; ob_end_clean(); }
    if (empty($SLACK_WEBHOOK) && file_exists($wh)) {
        $rawWh = (string)@file_get_contents($wh);
        if (preg_match('#https://hooks\.slack\.com/\S+#', $rawWh, $mWh)) $SLACK_WEBHOOK = trim($mWh[0]);
    }
    if (!empty($SLACK_WEBHOOK)) {
        $nm = str_replace(array("\r","\n",'<','>','&'), ' ', (string)($db['customers'][$key]['name'] ?? ''));
        $ch = curl_init($SLACK_WEBHOOK);
        curl_setopt_array($ch, array(CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true, CURLOPT_TIMEOUT=>6,
            CURLOPT_HTTPHEADER=>array('Content-Type: application/json'),
            CURLOPT_POSTFIELDS=>json_encode(array('text'=>":arrow_down: *App install request* from portal member *".$nm."* - book them a free health check / remote session to pop 365 PC Manager on. (This counter is the code-signing demand meter.)"))));
        curl_exec($ch); curl_close($ch);
    }
    out(array('ok'=>true));
}

// Portal beta feedback: a signed-in customer's note on the 365 PC Manager preview,
// relayed to Slack (never stored on disk - no PII at rest). Auth mirrors appreq.
if ($action === 'feedback') {
    $wt = isset($in['wtoken']) ? preg_replace('/[^a-f0-9]/','', (string)$in['wtoken']) : '';
    $ws = $wt !== '' && isset($db['websessions'][$wt]) ? $db['websessions'][$wt] : null;
    if (!$ws) out(array('ok'=>false,'error'=>'expired'));
    if (!empty($ws['machine']) && $ws['machine'] !== $machine) out(array('ok'=>false,'error'=>'expired'));
    $key = (string)$ws['key'];
    if (!isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    $msg = isset($in['text']) ? trim((string)$in['text']) : '';
    $msg = preg_replace('/[^\P{C}\n]/u', '', $msg);   // strip control chars, keep newlines
    $msg = function_exists('mb_substr') ? mb_substr($msg, 0, 1500) : substr($msg, 0, 1500);
    if ($msg === '') out(array('ok'=>false,'error'=>'empty'));
    // rate limit: 20 feedbacks/min site-wide (spam floor)
    $RLF = __DIR__ . '/pcm-fb-rate.json';
    $minb = (int)floor(time()/60);
    $rc = @json_decode((string)@file_get_contents($RLF), true);
    if (!is_array($rc) || (isset($rc['min']) ? $rc['min'] : null) !== $minb) $rc = array('min'=>$minb,'n'=>0);
    if ((isset($rc['n']) ? $rc['n'] : 0) >= 20) out(array('ok'=>false,'error'=>'rate'));
    $rc['n']++; @file_put_contents($RLF, json_encode($rc), LOCK_EX);
    $wh = __DIR__ . '/slack-webhook.php';
    $SLACK_WEBHOOK = '';
    if (file_exists($wh)) { ob_start(); include $wh; ob_end_clean(); }
    if (empty($SLACK_WEBHOOK) && file_exists($wh)) {
        $rawWh = (string)@file_get_contents($wh);
        if (preg_match('#https://hooks\.slack\.com/\S+#', $rawWh, $mWh)) $SLACK_WEBHOOK = trim($mWh[0]);
    }
    if (!empty($SLACK_WEBHOOK)) {
        $esc = function($s){ return str_replace(array('&','<','>'), array('&amp;','&lt;','&gt;'), (string)$s); };
        $nm = str_replace(array("\r","\n"), ' ', (string)($db['customers'][$key]['name'] ?? 'a customer'));
        $mc = isset($in['machine']) ? preg_replace('/[^A-Za-z0-9_\-]/','', (string)$in['machine']) : '';
        $tier = ((($db['customers'][$key]['tier'] ?? 'free')) === 'pro') ? 'Pro' : 'free';
        $txt = ":speech_balloon: *365 PC Manager beta feedback* from *".$esc($nm)."* (".$tier.")"
             . ($mc !== '' ? " \xC2\xB7 machine `".substr($mc,0,12)."`" : "")
             . "\n> ".str_replace("\n", "\n> ", $esc($msg));
        $ch = curl_init($SLACK_WEBHOOK);
        curl_setopt_array($ch, array(CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true, CURLOPT_TIMEOUT=>6,
            CURLOPT_HTTPHEADER=>array('Content-Type: application/json'),
            CURLOPT_POSTFIELDS=>json_encode(array('text'=>$txt, 'unfurl_links'=>false))));
        curl_exec($ch); curl_close($ch);
    }
    out(array('ok'=>true));
}

// Family View: with the customer's explicit in-app consent, create (or replace) a share
// token so someone they trust can see a read-only health glance at /family/?c=TOKEN.
// Minimal by design - the page shows health basics only. famstop revokes instantly.
if ($action === 'famshare') {
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    $fname = trim(mb_substr((string)preg_replace('/[^\p{L}\p{N} \'\-\.]/u','', (string)($in['fname']??'')),0,30));
    if ($fname === '') out(array('ok'=>false,'error'=>'no_name'));
    $fsms = substr(preg_replace('/[^0-9+]/','', (string)($in['fsms']??'')),0,16);
    // a wrong number would text a stranger - insist it at least looks like a UK mobile
    if ($fsms !== '' && !preg_match('/^(07[0-9]{9}|\+?447[0-9]{9})$/', $fsms)) out(array('ok'=>false,'error'=>'bad_mobile'));
    // re-sharing updates name/mobile but KEEPS the existing link working (so a customer can
    // change details - or clear the mobile to stop the texts - without breaking the share)
    $tok = isset($db['customers'][$key]['family']['token']) ? $db['customers'][$key]['family']['token'] : bin2hex(random_bytes(12));
    $db['customers'][$key]['family'] = array('token'=>$tok,'name'=>$fname,'sms'=>$fsms,'created'=>gmdate('Y-m-d'));
    save($DATA,$db);
    out(array('ok'=>true,'url'=>'https://365techies.co.uk/family/?c='.$tok,'name'=>$fname));
}
if ($action === 'famstop') {
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    unset($db['customers'][$key]['family']);
    save($DATA,$db);
    out(array('ok'=>true));
}

// Verified-Call Shield: the app polls this every minute (registered machines only).
// Read-only - returns the active "we're about to ring you" code set from the admin console.
// No scammer can produce the code, so "the caller will say NNNN" proves it's really us.
if ($action === 'shield') {
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>true));
    $c = $db['customers'][$key];
    // the portal's "run a fresh health check" request rides this same minute-poll
    $req = '';
    $dirty = false;
    if ($machine !== '' && !empty($c['machines'][$machine]['req_check'])) {
        $req = 'checkin';
        unset($db['customers'][$key]['machines'][$machine]['req_check']);
        $dirty = true;
    }
    // Safe-maintenance command delivery. Only ever offered to a machine the customer has
    // opted in (rmaint), and only ids on the server allow-list. We hand out the head of the
    // queue, stamp sent_ts, and leave it queued until the app reports a result (cmdresult) -
    // the app dedupes by id so a re-poll before the result lands won't double-run it.
    $cmd = null;
    if ($machine !== '' && isset($db['customers'][$key]['machines'][$machine])) {
        $mm =& $db['customers'][$key]['machines'][$machine];
        if (!empty($mm['rmaint']) && !empty($mm['cmdq']) && is_array($mm['cmdq'])) {
            $tnow = time();
            $keep = array();
            foreach ($mm['cmdq'] as $q) {
                // whole lifecycle is bounded to 15 min from when staff queued it (by 'ts'), so a
                // command can never linger and run much later - delivered-but-unanswered AND
                // never-picked-up both expire here, with an audit label that says which.
                if (($tnow - intval(isset($q['ts']) ? $q['ts'] : 0)) > 900) {
                    pcm_cmdlog($mm, $q, false, !empty($q['sent']) ? 'delivered - no result within 15 min' : 'expired - PC did not pick it up within 15 min');
                    $dirty = true; continue;
                }
                $keep[] = $q;
            }
            $mm['cmdq'] = array_values($keep);
            foreach ($mm['cmdq'] as $i => $q) {
                if (!in_array($q['act'], $GLOBALS['PCM_CMDS'], true)) continue;   // defence-in-depth
                $sent = intval(isset($q['sent']) ? $q['sent'] : 0);
                if ($sent === 0 || ($tnow - $sent) > 90) {   // fresh, or retry after 90s of silence
                    $mm['cmdq'][$i]['sent'] = $tnow;
                    $cmd = array('id'=>(string)$q['id'], 'act'=>(string)$q['act']);
                    $dirty = true;
                }
                break;   // one in flight at a time
            }
        }
        unset($mm);
    }
    if ($dirty) save($DATA,$db);
    $ts = intval($c['shield_ts'] ?? 0);
    $resp = array('ok'=>true,'req'=>$req);
    if ($cmd) $resp['cmd'] = $cmd;
    if ($ts > 0 && (time() - $ts) < 900 && !empty($c['shield_code'])) {
        $resp['code'] = (string)$c['shield_code']; $resp['ask'] = $ts;
    }
    pcm_gate_sync($db);   // nothing left waiting for any PC -> .htaccess answers the next polls itself (pcm-gate.php)
    out($resp);
}

// Append a finished command to the machine's capped audit log. $mm is a reference into $db.
function pcm_cmdlog(&$mm, $q, $ok, $outText) {
    if (!isset($mm['cmdlog']) || !is_array($mm['cmdlog'])) $mm['cmdlog'] = array();
    $mm['cmdlog'][] = array(
        'id'   => (string)(isset($q['id']) ? $q['id'] : ''),
        'act'  => (string)(isset($q['act']) ? $q['act'] : ''),
        'by'   => (string)(isset($q['by']) ? $q['by'] : ''),
        'ts'   => intval(isset($q['ts']) ? $q['ts'] : 0),
        'done' => time(),
        'ok'   => $ok ? 1 : 0,
        'out'  => substr((string)$outText, 0, 300));
    while (count($mm['cmdlog']) > 20) array_shift($mm['cmdlog']);
}

// app: report the outcome of a safe-maintenance command it just ran (key+machine authed).
if ($action === 'cmdresult') {
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    if ($machine === '' || !isset($db['customers'][$key]['machines'][$machine])) out(array('ok'=>false,'error'=>'unknown_machine'));
    $cid = preg_replace('/[^a-f0-9]/','', substr((string)($in['id'] ?? ''), 0, 32));
    if ($cid === '') out(array('ok'=>false,'error'=>'bad_request'));
    $mm =& $db['customers'][$key]['machines'][$machine];
    $ok = !empty($in['ok']);
    $outText = substr((string)($in['out'] ?? ''), 0, 300);
    $q = null; $keep = array();
    foreach ((isset($mm['cmdq']) && is_array($mm['cmdq']) ? $mm['cmdq'] : array()) as $row) {
        if ($q === null && (string)$row['id'] === $cid) { $q = $row; continue; }
        $keep[] = $row;
    }
    if ($q === null) out(array('ok'=>true,'dup'=>true));   // already logged / unknown id - idempotent
    $mm['cmdq'] = array_values($keep);
    pcm_cmdlog($mm, $q, $ok, $outText);
    unset($mm);
    save($DATA,$db);
    out(array('ok'=>true));
}

// app: upload a plain-text diagnostic bundle produced by the collectlogs command (key+machine authed).
// Text only, size-capped, one current bundle per machine. No personal files are ever gathered.
if ($action === 'logup') {
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    if ($machine === '' || !isset($db['customers'][$key]['machines'][$machine])) out(array('ok'=>false,'error'=>'unknown_machine'));
    $b = base64_decode(substr((string)($in['txt'] ?? ''), 0, 400000), true);
    if ($b === false || strlen($b) < 20 || strlen($b) > 260000) out(array('ok'=>false,'error'=>'bad_bundle'));
    // must be OUR diagnostics format (like reportup sniffs for <html>), and strip control bytes so
    // a tampered client can't smuggle markup/binary into text a staff panel later displays.
    if (strncmp($b, '365 PC Manager', 14) !== 0) out(array('ok'=>false,'error'=>'bad_bundle'));
    $b = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/', '', (string)$b);
    $kh = substr(hash('sha256', $key), 0, 12);
    $lts = time();
    $prev = isset($db['customers'][$key]['machines'][$machine]['logf']) ? (string)$db['customers'][$key]['machines'][$machine]['logf'] : '';
    if (@file_put_contents(__DIR__ . '/pcm-log-' . $kh . '-' . $machine . '-' . $lts . '.txt', $b, LOCK_EX) === false) out(array('ok'=>false,'error'=>'store_failed'));
    if ($prev !== '' && preg_match('/^pcm-log-[a-f0-9]{12}-[a-f0-9]{1,32}-\d+\.txt$/', $prev)) @unlink(__DIR__ . '/' . $prev);
    $db['customers'][$key]['machines'][$machine]['logf'] = 'pcm-log-' . $kh . '-' . $machine . '-' . $lts . '.txt';
    $db['customers'][$key]['machines'][$machine]['logts'] = $lts;
    save($DATA,$db);
    out(array('ok'=>true));
}

// app: a freshly generated service/health report - store a portal copy (per machine, capped)
/* The asset register for this machine: when did we sell this PC, and this drive? PC Service
   Professional asks BEFORE it writes the report so the report can print the dates, and the
   service-report email reuses the same answer. Read-only against QuickBooks, cached a day
   (pcm-asset-lib.php). No match = no lines, never a guess. */
if ($action === 'asset') {
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    if ($machine === '' || !isset($db['customers'][$key]['machines'][$machine])) out(array('ok'=>false,'error'=>'unknown_machine'));
    $mrec = &$db['customers'][$key]['machines'][$machine];
    $modelIn = pcm_txt($in['model'] ?? '', 80);
    if ($modelIn !== '') $mrec['model'] = $modelIn;
    $drivesIn = pcm_drives_in($in['drives'] ?? null);
    if ($drivesIn) $mrec['drives'] = $drivesIn;
    $model = $modelIn !== '' ? $modelIn : (string)($mrec['model'] ?? '');
    $drives = $drivesIn ? $drivesIn : (array)($mrec['drives'] ?? array());
    // 17 Oct 2026 (review): this request holds the whole customer file's lock, so QuickBooks is asked here only for a PC's
    // FIRST register (or on request); after that pcm-asset-backfill.php (the 5-minute poll, no lock held) keeps it current.
    // A failed look-up never replaces a register we had.
    $cur = (isset($mrec['asset']) && is_array($mrec['asset'])) ? $mrec['asset'] : null;
    $fresh = $cur && (int)($cur['v'] ?? 0) >= 2 && empty($in['refresh']);   // a pre-rule (v1) register is worked out again once, here, like none (review)
    if (!$fresh) {
        require_once __DIR__ . '/pcm-asset-lib.php';
        $new = pcm_asset_for_machine($db['customers'][$key], $machine, $model, $drives);
        if (!$cur || !empty($new['ok'])) $mrec['asset'] = $new;
    }
    $asset = $mrec['asset'];
    // a register worked out before the sale rule (v1) may name a repair as the purchase: no purchase or drive dates from
    // it until the poll redoes it
    if ((int)($asset['v'] ?? 0) < 2) { $asset['pc'] = null; $asset['drives'] = array(); $asset['terms'] = array(); }   // terms carried v1 purchase dates in their text
    unset($mrec);
    save($DATA,$db);
    out(array('ok'=>true, 'asset'=>$asset, 'cached'=>$fresh));
}

if ($action === 'reportup') {
    // 8 Oct 2026, "Unlock everything": an Unlock key's reports stay on the PC (owner's choice) - taken, not kept; no Slack, no email
    if ($key !== '' && !isset($db['customers'][$key]) && function_exists('plus_is_key') && plus_is_key($key)) out(array('ok'=>true,'kept'=>false));
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    if ($machine === '' || !isset($db['customers'][$key]['machines'][$machine])) out(array('ok'=>false,'error'=>'unknown_machine'));
    $b = base64_decode(substr((string)($in['html'] ?? ''), 0, 600000), true);
    if ($b === false || strlen($b) < 500 || strlen($b) > 420000) out(array('ok'=>false,'error'=>'bad_report'));
    if (stripos(substr($b, 0, 200), '<html') === false && stripos(substr($b, 0, 200), '<!doctype') === false) out(array('ok'=>false,'error'=>'bad_report'));
    // kind: 'health' = the app's own check (default); 'service' = the six-weekly Service
    // Report written by PC Service Professional. Kept apart so the portal can label them
    // and so a run of health checks never pushes a service report out of the store.
    $kind = ((string)($in['kind'] ?? '')) === 'service' ? 'service' : 'health';
    $kh = substr(hash('sha256', $key), 0, 12);
    $rts = time();
    $mrec = &$db['customers'][$key]['machines'][$machine];
    $reps = isset($mrec['reps']) && is_array($mrec['reps']) ? $mrec['reps'] : array();
    $repk = isset($mrec['repk']) && is_array($mrec['repk']) ? $mrec['repk'] : array();
    $repm = isset($mrec['repm']) && is_array($mrec['repm']) ? $mrec['repm'] : array();   // ts => {score}: the service scores, for "up 3 since"
    // ts => content hash (17 Sep 2026). The same report arriving twice - ServicePass's "Resend last report" after a
    // reply went missing, or a double tap - is answered as stored and changes nothing: no second copy, no second
    // Slack card, no second customer email.
    $reph = isset($mrec['reph']) && is_array($mrec['reph']) ? $mrec['reph'] : array();
    $rhash = substr(sha1($b), 0, 20);
    foreach ($reps as $t0) {
        if (($reph[(string)$t0] ?? '') === $rhash) {
            out(array('ok'=>true, 'kind'=>$kind, 'ts'=>(int)$t0, 'duplicate'=>true,
                'slack'=>array('posted'=>false, 'file'=>false, 'error'=>'already stored'),
                'email'=>array('queued'=>false, 'why'=>'already stored - the first upload queued it')));
        }
    }
    // the structured twin of a service report (score, task list, top recommendations,
    // backup line, next date) - what the Slack post and the customer's email are built from
    $sumr = is_array($in['summary'] ?? null) ? $in['summary'] : array();
    $scoren = null;
    if ($kind === 'service') {
        if (isset($sumr['scoren']) && is_numeric($sumr['scoren'])) $scoren = (int)$sumr['scoren'];
        elseif (preg_match('/(\d{1,3})\s*%/', (string)($sumr['score'] ?? ''), $sm)) $scoren = (int)$sm[1];   // older uploader: "81% - Very good"
        if ($scoren !== null) $scoren = max(0, min(100, $scoren));
    }
    while (in_array($rts, array_map('intval', $reps), true)) $rts++;   // two uploads inside one second
    // the previous SCORED service, found before this one joins the map
    $prev = array();
    foreach ($repm as $pts => $pm) {
        $pts = (int)$pts;
        if ($pts >= $rts || !is_array($pm) || !isset($pm['score']) || $pm['score'] === null) continue;
        if (!$prev || $pts > $prev['ts']) $prev = array('ts' => $pts, 'score' => (int)$pm['score']);
    }
    if (@file_put_contents(__DIR__ . '/pcm-rep-' . $kh . '-' . $machine . '-' . $rts . '.html', $b, LOCK_EX) === false) out(array('ok'=>false,'error'=>'store_failed'));
    $reps[] = $rts;
    // Self-run or visit? A v3.8+ script served to the customer's own app declares itself
    // (summary.selfrun). Older payloads are inferred from the serve stamp pcm-service.php
    // left within the last 8 hours. Consumed here, so one serve tags exactly one report and
    // an abandoned self-run cannot mislabel a technician's visit days later.
    $selfrun = false;
    if ($kind === 'service') {
        if (array_key_exists('selfrun', $sumr)) $selfrun = !empty($sumr['selfrun']);
        elseif (!empty($mrec['selfrun_served']) && (time() - (int)$mrec['selfrun_served']) < 8 * 3600) $selfrun = true;
        unset($mrec['selfrun_served']);
        // A booked visit within 36 hours means the team pressed the app's button during the visit
        // (Splashtop, from the customer's own app): the report is the visit's, not a self-run.
        if ($selfrun) {
            if (!defined('RV_LIB')) define('RV_LIB', 1);
            require_once __DIR__ . '/pcm-review.php';   // top-level scope on purpose (php-include-scope-trap)
            $cem = strtolower(trim((string)(isset($db['customers'][$key]['email']) ? $db['customers'][$key]['email'] : '')));
            $cnm = (string)(isset($db['customers'][$key]['name']) ? $db['customers'][$key]['name'] : '');
            if (function_exists('sr_visit_booked') && sr_visit_booked($cem, $rts, $cnm, isset($db['sbv']) && is_array($db['sbv']) ? $db['sbv'] : array())) { $selfrun = false; $sumr['selfrun_booked'] = true; }
        }
        $sumr['selfrun'] = $selfrun;   // what Slack and the customer email are built from
    }
    if ($kind === 'service') { $repk[(string)$rts] = $selfrun ? 'selfrun' : 'service'; $repm[(string)$rts] = array('score' => $scoren); }
    $reph[(string)$rts] = $rhash;
    // prune per kind, oldest first: 12 health checks, 24 service reports (three years of visits)
    foreach (array('health' => 12, 'service' => 24, 'selfrun' => 24) as $k => $cap) {
        $mine = array_values(array_filter($reps, function ($t) use ($repk, $k) { return (($repk[(string)$t] ?? 'health') === $k); }));
        while (count($mine) > $cap) {
            $old = array_shift($mine);
            @unlink(__DIR__ . '/pcm-rep-' . $kh . '-' . $machine . '-' . $old . '.html');
            $reps = array_values(array_filter($reps, function ($t) use ($old) { return intval($t) !== intval($old); }));
            unset($repk[(string)$old], $repm[(string)$old], $reph[(string)$old]);
        }
    }
    $mrec['reps'] = $reps;
    $mrec['repk'] = $repk;
    $mrec['repm'] = $repm;
    $mrec['reph'] = $reph;
    if ($kind === 'service') {
        // what the report saw: the model and the fixed drives, for the asset register
        $modelIn = pcm_txt(isset($sumr['model']) && $sumr['model'] !== '' ? $sumr['model'] : ($sumr['pc'] ?? ''), 80);
        if ($modelIn !== '') $mrec['model'] = $modelIn;
        $drivesIn = pcm_drives_in($sumr['drives'] ?? null);
        if ($drivesIn) $mrec['drives'] = $drivesIn;
        // drive encryption + recovery Key IDs, for the staff PC card (a report that couldn't read it leaves the last one)
        $blIn = pcm_bitlocker_in($sumr['bitlocker'] ?? null);
        if ($blIn !== null) $mrec['bl'] = $blIn + array('ts' => $rts);
        // software inventory (P0): store the snapshot, capped + sanitised
        $swIn = pcm_software_in(isset($sumr['software']) ? $sumr['software'] : null);
        if ($swIn !== null) $mrec['sw'] = $swIn;
        // programs check on what this service uploaded (v4.11 also sends summary.av, Windows' register of security
        // programs). The findings and their wording come from OUR list, never from the PC: anything it sent is dropped.
        unset($sumr['progs']);
        if (isset($sumr['software']) && is_array($sumr['software']) && pcm_prog_rules())
            $sumr['progs'] = pcm_prog_eval(pcm_prog_from_software($sumr['software']), pcm_prog_av_in($sumr['av'] ?? null));
        // the tool normally asked (action=asset) minutes ago; only look now if nobody has this week
        // 17 Oct 2026 (review): only a PC with NO register is looked up here (this request holds the customer file's lock);
        // the 5-minute poll keeps existing ones current, and a failed look-up never replaces one
        $have = isset($mrec['asset']) && is_array($mrec['asset']);
        if (!$have && ($modelIn !== '' || $drivesIn)) {
            require_once __DIR__ . '/pcm-asset-lib.php';
            $mrec['asset'] = pcm_asset_for_machine($db['customers'][$key], $machine, $modelIn !== '' ? $modelIn : (string)($mrec['model'] ?? ''), $drivesIn ? $drivesIn : (array)($mrec['drives'] ?? array()));
        }
    }
    $assetNow = isset($mrec['asset']) ? $mrec['asset'] : null;
    if (is_array($assetNow) && (int)($assetNow['v'] ?? 0) < 2) { $assetNow['pc'] = null; $assetNow['drives'] = array(); $assetNow['terms'] = array(); }   // v1: no purchase claims in the email
    unset($mrec);
    save($DATA,$db);
    // a service report is also the team's cue: post it to Slack with the file attached...
    $slack = array('posted' => false, 'file' => false, 'error' => 'not_service');
    $email = array('queued' => false, 'why' => 'not_service');
    if ($kind === 'service') {
        require_once __DIR__ . '/pcm-slack-lib.php';   // top-level scope on purpose (php-include-scope-trap)
        $slack = pcm_service_report_to_slack($db['customers'][$key], $machine, $rts, $b, $sumr);
        // ...and the customer's: queue the service report email. Sent by the mail cron and
        // governed by $SR_LIVE in pcm-review.php, so nothing reaches a customer until that flips.
        // Same include discipline: this file's data lock is held for the whole request and the
        // queue lock is taken inside - the order every other caller of the queue already uses.
        if (!defined('RV_LIB')) define('RV_LIB', 1);
        require_once __DIR__ . '/pcm-review.php';      // top-level scope on purpose: its $RV_Q must be a global
        $email = sr_record($key, $machine, $rts, $sumr + array('scoren' => $scoren, 'asset' => $assetNow), $db['customers'][$key], $prev);
    }
    out(array('ok'=>true, 'kind'=>$kind, 'ts'=>$rts, 'slack'=>$slack, 'email'=>$email));
}

// PC Service Professional's notice that a service report did NOT reach the portal (27 Sep 2026, owner: "can we just have
// like a service report channel on Slack and then just post it to there"). It goes to the service reports channel through
// the Slack app, beside the reports themselves - it used to go through the website-enquiry webhook to #365-job-tracker,
// headed "New website enquiry". Text only, built here from short capped fields, and only for a licence we know, so the
// channel is not open to anyone. An unknown licence is exactly when the tool falls back to that webhook itself.
if ($action === 'reportnote') {
    // 8 Oct 2026: the Service Pass's "not in the portal" notice for an Unlock key - noted, never posted (the owner chose that
    // an Unlock buyer's report stays on their PC). Answering ok also stops its last-resort post to the enquiries channel.
    if ($key !== '' && !isset($db['customers'][$key]) && function_exists('plus_is_key') && plus_is_key($key)) out(array('ok'=>true,'posted'=>false));
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    $esc = function ($s) { return str_replace(array('&', '<', '>'), array('&amp;', '&lt;', '&gt;'), (string)$s); };
    $cn = pcm_txt(isset($db['customers'][$key]['name']) ? $db['customers'][$key]['name'] : '', 80);
    $pcn = pcm_txt($in['computer'] ?? '', 80);
    $lines = array(':warning: *Service report not in the portal* - ' . $esc($cn !== '' ? $cn : ($pcn !== '' ? $pcn : 'unknown customer')) . ($cn !== '' && $pcn !== '' ? ' (' . $esc($pcn) . ')' : ''));
    foreach (array('pc' => 'PC', 'os' => 'OS', 'score' => 'Score') as $f => $label) { $v = pcm_txt($in[$f] ?? '', 160); if ($v !== '') $lines[] = $label . ': ' . $esc($v); }
    $notes = array();
    foreach (array_slice(is_array($in['notes'] ?? null) ? $in['notes'] : array(), 0, 3) as $n) { $n = pcm_txt($n, 400); if ($n !== '') $notes[] = '- ' . $esc($n); }
    if ($notes) $lines[] = "Top notes:\n" . implode("\n", $notes);
    $v = pcm_txt($in['file'] ?? '', 160); if ($v !== '') $lines[] = 'Report left on Desktop: ' . $esc($v);
    $v = pcm_txt($in['why'] ?? '', 400); $lines[] = 'Why it is not in the portal: ' . $esc($v !== '' ? $v : 'not given');
    if (!empty($in['saved'])) $lines[] = '_Saved on that PC: open PC Service Professional there and press Resend last report._';
    require_once __DIR__ . '/pcm-slack-lib.php';   // top-level scope on purpose (php-include-scope-trap)
    if (!slk_ready()) out(array('ok'=>false,'error'=>'slack_not_configured'));
    $r = slk_call('chat.postMessage', array('channel' => slk_report_channel(), 'text' => implode("\n", $lines)));
    out(array('ok' => !empty($r['ok']), 'error' => empty($r['ok']) ? (string)($r['error'] ?? 'unknown') : ''));
}

// portal: ask a machine for a fresh health check (the app's minute-poll picks it up)
if ($action === 'runcheck') {
    $wt = isset($in['wtoken']) ? preg_replace('/[^a-f0-9]/','', (string)$in['wtoken']) : '';
    $ws = $wt !== '' && isset($db['websessions'][$wt]) ? $db['websessions'][$wt] : null;
    if (!$ws) out(array('ok'=>false,'error'=>'expired'));
    if (!empty($ws['machine']) && $ws['machine'] !== $machine) out(array('ok'=>false,'error'=>'expired'));
    $key = (string)$ws['key'];
    $mid2 = preg_replace('/[^a-f0-9]/','', substr((string)($in['pc'] ?? ''), 0, 32));
    if (!isset($db['customers'][$key]['machines'][$mid2])) out(array('ok'=>false,'error'=>'unknown_machine'));
    $db['customers'][$key]['machines'][$mid2]['req_check'] = time();
    save($DATA,$db);
    pcm_gate_sync($db);   // let the minute polls through until the PC has picked it up (pcm-gate.php)
    out(array('ok'=>true));
}

// portal: fetch one of MY OWN reports (wtoken-authed POST; the page opens it as a blob)
if ($action === 'reportget') {
    $wt = isset($in['wtoken']) ? preg_replace('/[^a-f0-9]/','', (string)$in['wtoken']) : '';
    $ws = $wt !== '' && isset($db['websessions'][$wt]) ? $db['websessions'][$wt] : null;
    if (!$ws) out(array('ok'=>false,'error'=>'expired'));
    if (!empty($ws['machine']) && $ws['machine'] !== $machine) out(array('ok'=>false,'error'=>'expired'));
    $key = (string)$ws['key'];
    $mid2 = preg_replace('/[^a-f0-9]/','', substr((string)($in['pc'] ?? ''), 0, 32));
    $rts = intval($in['ts'] ?? 0);
    $reps = isset($db['customers'][$key]['machines'][$mid2]['reps']) ? $db['customers'][$key]['machines'][$mid2]['reps'] : array();
    if (!in_array($rts, array_map('intval', $reps), true)) out(array('ok'=>false,'error'=>'not_found'));
    $kh = substr(hash('sha256', $key), 0, 12);
    $f = __DIR__ . '/pcm-rep-' . $kh . '-' . $mid2 . '-' . $rts . '.html';
    if (!is_readable($f)) out(array('ok'=>false,'error'=>'not_found'));
    out(array('ok'=>true, 'html'=>base64_encode((string)file_get_contents($f))));
}

/* v36 "Send us a photo" (owner, 7 Oct 2026). The app shows a QR code; the customer's phone opens /photo/?t=<token>, or
   types the 6-digit code at 365techies.co.uk/photo, and sends up to 6 photos - an error on the screen, a printer's
   display, a label. A token is minted only for a registered key + machine (like help), lasts 30 minutes and is the only
   permission the phone page has. The page shrinks each photo to a JPEG first, which also drops its location data.
   Files are pcm-sos-<keyhash>-<machine>-<time>-<n>.jpg, so the .htaccess rule that keeps the SOS screenshots off the
   web covers them too; staff open them in pcm-admin.php (?shot=). Kept 30 days. Wrong codes: 12 an hour per address. */
function pcm_photo_prune(&$db) {
    $t = time();
    foreach ((array)($db['photo_tokens'] ?? array()) as $tk => $p) if (intval($p['exp'] ?? 0) < $t - 86400) unset($db['photo_tokens'][$tk]);
    foreach ((array)($db['photo_fail'] ?? array()) as $ik => $f) if (intval($f['h'] ?? 0) < intval($t / 3600) - 1) unset($db['photo_fail'][$ik]);
    if (intval($db['photo_prune'] ?? 0) < $t - 3600) {   // the files themselves, at most once an hour
        $db['photo_prune'] = $t;
        foreach ((array)glob(__DIR__ . '/pcm-sos-*-*-*-*.jpg') as $f)
            if (preg_match('/^pcm-sos-[a-f0-9]{12}-[a-f0-9]{1,32}-[a-f0-9]{8}-\d\.jpg$/', basename($f)) && @filemtime($f) < $t - 30 * 86400) @unlink($f);
    }
}
function pcm_photo_slack($webhookFile, $text) {
    $SLACK_WEBHOOK = '';
    if (file_exists($webhookFile)) { ob_start(); include $webhookFile; ob_end_clean(); }
    if (empty($SLACK_WEBHOOK) && file_exists($webhookFile)) {
        $rawWh = (string)@file_get_contents($webhookFile);
        if (preg_match('#https://hooks\.slack\.com/\S+#', $rawWh, $mWh)) $SLACK_WEBHOOK = trim($mWh[0]);
    }
    if (empty($SLACK_WEBHOOK)) return false;
    $ch = curl_init($SLACK_WEBHOOK);
    curl_setopt_array($ch, array(CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true, CURLOPT_TIMEOUT=>6,
        CURLOPT_HTTPHEADER=>array('Content-Type: application/json'), CURLOPT_POSTFIELDS=>json_encode(array('text'=>$text))));
    $r = curl_exec($ch); curl_close($ch);
    return $r === 'ok';
}
// the app asks for a code to show as a QR code
if ($action === 'photoask') {
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key'));
    if ($machine === '' || !isset($db['customers'][$key]['machines'][$machine])) out(array('ok'=>false,'error'=>'unknown_machine'));
    pcm_photo_prune($db);
    $t = time(); $made = 0;
    foreach ((array)($db['photo_tokens'] ?? array()) as $p) if (($p['key'] ?? '') === $key && intval($p['made'] ?? 0) > $t - 3600) $made++;
    if ($made >= 6) out(array('ok'=>false,'error'=>'rate'));
    $tok = bin2hex(random_bytes(12));
    do {
        $code = sprintf('%06d', random_int(0, 999999)); $clash = false;
        foreach ((array)($db['photo_tokens'] ?? array()) as $p) if (($p['code'] ?? '') === $code && intval($p['exp'] ?? 0) > $t) $clash = true;
    } while ($clash);
    $db['photo_tokens'][$tok] = array('key'=>$key, 'machine'=>$machine, 'code'=>$code, 'made'=>$t, 'exp'=>$t + 1800, 'n'=>0,
        'cust'=>pcm_txt($in['customer'] ?? '', 60), 'pc'=>pcm_txt($in['pc'] ?? '', 60));
    save($DATA, $db);
    out(array('ok'=>true, 'url'=>'https://365techies.co.uk/photo/?t=' . $tok, 'token'=>$tok, 'code'=>$code, 'mins'=>30));
}
// the app, while its QR code is showing: how many photos have arrived
if ($action === 'photostatus') {
    $tok = preg_replace('/[^a-f0-9]/', '', substr((string)($in['token'] ?? ''), 0, 32));
    $p = ($tok !== '') ? ($db['photo_tokens'][$tok] ?? null) : null;
    if (!$p || ($p['key'] ?? '') !== $key || ($p['machine'] ?? '') !== $machine) out(array('ok'=>false,'error'=>'unknown_token'));
    out(array('ok'=>true, 'n'=>intval($p['n'] ?? 0), 'left'=>max(0, intval($p['exp'] ?? 0) - time())));
}
// the phone page (no key: the token, or its 6-digit code, is the permission). No img = just check the code.
if ($action === 'photoup') {
    $t = time(); $hr = intval($t / 3600);
    $ipk = substr(hash('sha256', (string)($_SERVER['REMOTE_ADDR'] ?? '') . '|pcm-photo'), 0, 16);
    $fl = $db['photo_fail'][$ipk] ?? array('h'=>$hr, 'n'=>0);
    if (intval($fl['h'] ?? 0) !== $hr) $fl = array('h'=>$hr, 'n'=>0);
    if (intval($fl['n']) >= 12) out(array('ok'=>false,'error'=>'rate'));
    $tok = preg_replace('/[^a-f0-9]/', '', substr((string)($in['t'] ?? ''), 0, 32));
    $code = preg_replace('/[^0-9]/', '', substr((string)($in['code'] ?? ''), 0, 12));
    if ($tok === '' && strlen($code) === 6)
        foreach ((array)($db['photo_tokens'] ?? array()) as $tk => $p) if (($p['code'] ?? '') === $code && intval($p['exp'] ?? 0) > $t) { $tok = (string)$tk; break; }
    $p = ($tok !== '') ? ($db['photo_tokens'][$tok] ?? null) : null;
    if (!$p || intval($p['exp'] ?? 0) < $t || !isset($db['customers'][(string)$p['key']]['machines'][(string)$p['machine']])) {
        $fl['n'] = intval($fl['n']) + 1; $db['photo_fail'][$ipk] = $fl; save($DATA, $db);
        out(array('ok'=>false,'error'=>'expired'));
    }
    if (empty($in['img'])) out(array('ok'=>true, 't'=>$tok, 'n'=>intval($p['n'] ?? 0), 'max'=>6, 'left'=>intval($p['exp']) - $t));
    if (intval($p['n'] ?? 0) >= 6) out(array('ok'=>false,'error'=>'full'));
    $b = base64_decode(substr((string)$in['img'], 0, 6000000), true);
    if ($b === false || strlen($b) < 2000 || strlen($b) > 4400000 || substr($b, 0, 3) !== "\xFF\xD8\xFF") out(array('ok'=>false,'error'=>'not_a_photo'));
    if (function_exists('getimagesizefromstring')) { $gi = @getimagesizefromstring($b); if (!$gi || intval($gi[2] ?? 0) !== IMAGETYPE_JPEG) out(array('ok'=>false,'error'=>'not_a_photo')); }
    $pk = (string)$p['key']; $pm = (string)$p['machine'];
    $kh = substr(hash('sha256', $pk), 0, 12); $n = intval($p['n'] ?? 0) + 1;
    $file = 'pcm-sos-' . $kh . '-' . $pm . '-' . sprintf('%08x', $t) . '-' . $n . '.jpg';
    if (@file_put_contents(__DIR__ . '/' . $file, $b, LOCK_EX) === false) out(array('ok'=>false,'error'=>'save'));
    $db['photo_tokens'][$tok]['n'] = $n;
    $ph = (array)($db['customers'][$pk]['machines'][$pm]['photos'] ?? array());
    $ph[] = array('f'=>substr($file, 8, -4), 't'=>$now);   // the id pcm-admin.php?shot= streams
    $db['customers'][$pk]['machines'][$pm]['photos'] = array_slice($ph, -12);
    pcm_photo_prune($db);
    save($DATA, $db);
    // Slack: a line per photo (6 at most per code) - the picture itself stays on our server
    $clean = function($s){ return str_replace(array("\r","\n",'<','>','&'), array(' ',' ','&lt;','&gt;','&amp;'), (string)$s); };
    $who = $clean($p['cust'] ?? '') !== '' ? $clean($p['cust']) : '(registered)';
    pcm_photo_slack($WEBHOOK, ":camera_with_flash: *Photo from a customer's phone* - *" . $who . "*" . (($p['pc'] ?? '') !== '' ? ' (' . $clean($p['pc']) . ')' : '')
        . " - photo " . $n . "\nView it in the PCM admin console\nMachine " . $pm . " · key " . $pk);
    out(array('ok'=>true, 'n'=>$n, 'max'=>6));
}

// 29 Oct 2026 (build 47, owner: "a part on the 365 PC Manager where people can leave suggestions or features"): Suggest an
// idea. Any copy of the app, linked or not, UK or abroad - but only one that has checked in (pcm-installs.json), so it
// can't be fired from anywhere. Stored (pcm-ideas-lib.php) for the portal list and posted to Slack: its own webhook
// (slack-webhook-ideas.php) when there is one, the main one otherwise. No reply is promised unless they left an email.
if ($action === 'idea') {
    require_once __DIR__ . '/pcm-installs-lib.php';
    require_once __DIR__ . '/pcm-ideas-lib.php';
    if (strlen($machine) < 8) out(array('ok'=>false,'error'=>'unknown'));
    $iid = substr(sha1('365inst|' . $machine), 0, 16);
    $inst = @json_decode((string)@file_get_contents(inst_file()), true);
    $ie = (is_array($inst) && isset($inst['m'][$iid]) && is_array($inst['m'][$iid])) ? $inst['m'][$iid] : null;
    $linked = $key !== '' && isset($db['customers'][$key]);
    if (!$ie && !$linked) out(array('ok'=>false,'error'=>'unknown'));
    $cc = $ie ? (string)($ie['c'] ?? '') : 'GB';
    $r = ideas_add(array('k'=>(string)($in['kind'] ?? ''), 'x'=>(string)($in['text'] ?? ''), 'e'=>(string)($in['email'] ?? ''),
        'v'=>(int)($in['ver'] ?? 0), 'c'=>$cc, 'l'=>$linked ? 1 : 0, 'm'=>$iid));
    if ($r !== 'ok') out(array('ok'=>false,'error'=>$r));
    $wh = file_exists(__DIR__ . '/slack-webhook-ideas.php') ? __DIR__ . '/slack-webhook-ideas.php' : $WEBHOOK;
    $SLACK_WEBHOOK = '';
    if (file_exists($wh)) { ob_start(); include $wh; ob_end_clean(); }
    if (empty($SLACK_WEBHOOK) && file_exists($wh)) {
        $rawWh = (string)@file_get_contents($wh);
        if (preg_match('#https://hooks\.slack\.com/\S+#', $rawWh, $mWh)) $SLACK_WEBHOOK = trim($mWh[0]);
    }
    if (!empty($SLACK_WEBHOOK)) {
        $esc = function($s){ return str_replace(array('&','<','>'), array('&amp;','&lt;','&gt;'), (string)$s); };
        $kinds = array('feature'=>'a new feature', 'wrong'=>'something that isn\'t right', 'confusing'=>'something confusing', 'other'=>'an idea');
        $k = (string)($in['kind'] ?? ''); $kt = $kinds[$k] ?? 'an idea';
        $em = strtolower(trim((string)($in['email'] ?? '')));
        $em = ($em !== '' && filter_var($em, FILTER_VALIDATE_EMAIL)) ? $em : '';
        $who = $linked ? '*' . $esc(str_replace(array("\r","\n"), ' ', (string)($db['customers'][$key]['name'] ?? 'a customer'))) . '*' : 'a free user' . ($cc !== '' ? ' (' . $esc($cc) . ')' : '');
        $txt = ":bulb: *PC Manager idea* - " . $kt . " - from " . $who . " \xC2\xB7 build " . (int)($in['ver'] ?? 0)
             . "\n> " . str_replace("\n", "\n> ", $esc(ideas_clean_text($in['text'] ?? '')))
             . ($em !== '' ? "\nWould like a reply: " . $esc($em) : "\nNo reply asked for.");
        $ch = curl_init($SLACK_WEBHOOK);
        curl_setopt_array($ch, array(CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true, CURLOPT_TIMEOUT=>6,
            CURLOPT_HTTPHEADER=>array('Content-Type: application/json'),
            CURLOPT_POSTFIELDS=>json_encode(array('text'=>$txt, 'unfurl_links'=>false))));
        curl_exec($ch); curl_close($ch);
    }
    out(array('ok'=>true));   // stored = sent: the portal list has it even if Slack didn't answer
}

// 18 Nov 2026 (owner: "if an existing customer downloads the PC Manager and wants support ... we want it to be easy ... to sign
// in"): "Ask us to link this PC" - a customer who knows neither a key nor their booking password sends a name and a phone
// number or email. It goes to Slack and staff send that PC its activation link (portal: the customer -> Key -> link, opened ON
// the PC). NOTHING is linked here: a name typed into an app proves nothing. Only an install that has checked in
// (pcm-installs.json) or a key we know may ask; per install 3 a day, everyone 30 an hour (pcm-linkask.json, denied in .htaccess).
if ($action === 'linkask') {
    require_once __DIR__ . '/pcm-installs-lib.php';
    if (strlen($machine) < 8) out(array('ok'=>false,'error'=>'unknown'));
    $iid = substr(sha1('365inst|' . $machine), 0, 16);
    $inst = @json_decode((string)@file_get_contents(inst_file()), true);
    $ie = (is_array($inst) && isset($inst['m'][$iid]) && is_array($inst['m'][$iid])) ? $inst['m'][$iid] : null;
    $known = $key !== '' && isset($db['customers'][$key]);
    if (!$ie && !$known) out(array('ok'=>false,'error'=>'unknown'));
    $who = pcm_txt($in['who'] ?? '', 60); $contact = pcm_txt($in['contact'] ?? '', 80); $pcName = pcm_txt($in['pc'] ?? '', 40);
    if (strlen($who) < 2 || strlen($contact) < 5) out(array('ok'=>false,'error'=>'empty'));
    $rf = isset($GLOBALS['PCM_LINKASK_FILE']) ? $GLOBALS['PCM_LINKASK_FILE'] : __DIR__ . '/pcm-linkask.json';
    $now = time(); $day = gmdate('Ymd', $now); $hour = intdiv($now, 3600);
    $fh = @fopen($rf, 'c+');
    if ($fh) {
        flock($fh, LOCK_EX);
        $rd = json_decode((string)stream_get_contents($fh), true); if (!is_array($rd)) $rd = array();
        $rate = (isset($rd['rate'][$day]) && is_array($rd['rate'][$day])) ? $rd['rate'][$day] : array();
        $hn = (isset($rd['hr']['h']) && (int)$rd['hr']['h'] === $hour) ? (int)($rd['hr']['n'] ?? 0) : 0;
        if ((int)($rate[$iid] ?? 0) >= 3 || $hn >= 30) { flock($fh, LOCK_UN); fclose($fh); out(array('ok'=>false,'error'=>'rate')); }
        $rate[$iid] = (int)($rate[$iid] ?? 0) + 1;
        $rd = array('rate'=>array($day=>$rate), 'hr'=>array('h'=>$hour, 'n'=>$hn + 1));   // only today's counts are kept
        ftruncate($fh, 0); rewind($fh); fwrite($fh, json_encode($rd)); fflush($fh); flock($fh, LOCK_UN); fclose($fh);
    }
    $esc = function($s){ return str_replace(array('&','<','>'), array('&amp;','&lt;','&gt;'), (string)$s); };
    $state = $known ? 'linked to *' . $esc(pcm_txt($db['customers'][$key]['name'] ?? 'a customer record', 60)) . '* already (check it is the right record)'
           : (strpos($key, 'UNLK-') === 0 ? 'on its free month' : 'not linked');
    $txt = ":link: *PC Manager: a customer wants this PC linked*\n*" . $esc($who) . "* - " . $esc($contact)
         . "\nPC \"" . $esc($pcName !== '' ? $pcName : '?') . "\" - " . $state . " - build " . (int)($in['ver'] ?? 0)
         . "\nTo link it: portal -> find the customer -> :key: Key -> send them the link, and they open it on that PC.";
    $SLACK_WEBHOOK = '';
    if (file_exists($WEBHOOK)) { ob_start(); include $WEBHOOK; ob_end_clean(); }
    if (empty($SLACK_WEBHOOK) && file_exists($WEBHOOK)) {
        $rawWh = (string)@file_get_contents($WEBHOOK);
        if (preg_match('#https://hooks\.slack\.com/\S+#', $rawWh, $mWh)) $SLACK_WEBHOOK = trim($mWh[0]);
    }
    $sent = false;
    if (!empty($SLACK_WEBHOOK) && empty($GLOBALS['PCM_LINKASK_NOSEND'])) {
        $ch = curl_init($SLACK_WEBHOOK);
        curl_setopt_array($ch, array(CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true, CURLOPT_TIMEOUT=>6,
            CURLOPT_HTTPHEADER=>array('Content-Type: application/json'),
            CURLOPT_POSTFIELDS=>json_encode(array('text'=>$txt, 'unfurl_links'=>false))));
        $resp = curl_exec($ch); $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
        $sent = $code >= 200 && $code < 300;
    }
    out(array('ok'=>$sent, 'error'=>$sent ? '' : 'send'));
}

if ($action === 'help') {
    // only registered machines can raise a help request (stops anonymous relay abuse)
    if ($key === '' || !isset($db['customers'][$key])) out(array('ok'=>false,'error'=>'unknown_key','sent'=>false));
    // optional SOS screenshot (user-previewed + consented in the app): base64 JPEG,
    // validated + size-capped, one per key+machine (overwrite = self-rotating; the key-hash
    // in the filename stops one key overwriting another customer's screenshot), rate-limited,
    // never web-served directly (.htaccess denies pcm-sos-*) - staff view via the authed admin.
    $shot = false;
    if (!empty($in['shot']) && $machine !== '' && isset($db['customers'][$key]['machines'][$machine])) {
        $okRate = true;   // max 6 screenshot writes per key per hour
        $rl = intval($db['customers'][$key]['shot_hr'] ?? 0);
        $rlN = intval($db['customers'][$key]['shot_n'] ?? 0);
        $hr = intval(time() / 3600);
        if ($rl !== $hr) { $rlN = 0; }
        if ($rlN >= 6) $okRate = false;
        if ($okRate) {
            $b = base64_decode(substr((string)$in['shot'], 0, 900000), true);
            if ($b !== false && strlen($b) > 1000 && strlen($b) < 650000 && substr($b, 0, 3) === "\xFF\xD8\xFF") {
                $kh = substr(hash('sha256', $key), 0, 12);
                if (@file_put_contents(__DIR__ . '/pcm-sos-' . $kh . '-' . $machine . '.jpg', $b, LOCK_EX) !== false) {
                    $shot = true;
                    $db['customers'][$key]['shot_hr'] = $hr;
                    $db['customers'][$key]['shot_n'] = $rlN + 1;
                }
            }
        }
    }
    // relay to Slack; degrade gracefully if webhook file is absent.
    // escaping < > & neutralises all Slack link / mention / command syntax in webhook text.
    $clean = function($s){ return str_replace(array("\r","\n",'<','>','&'), array(' ',' ','&lt;','&gt;','&amp;'), (string)$s); };
    $cust = $clean(substr((string)($in['customer']??''),0,60));
    $msg  = $clean(substr((string)($in['message']??''),0,600));
    $score= intval($in['score']??0);
    $text = ":rotating_light: *PC Manager help request*\n*".($cust!==''?$cust:'(registered)')."* — health {$score}%\n".$msg
          .($shot ? "\n:camera: they attached a picture of their screen — view it in the PCM admin console" : "")
          ."\nMachine ".$machine." · key ".$key;
    $sent = false;
    if (true) {
        // buffered loader: the webhook file may be plain-URL format - a bare include would
        // echo it into the response (leak) and leave $SLACK_WEBHOOK unset (silent send fail)
        $SLACK_WEBHOOK = '';
        if (file_exists($WEBHOOK)) { ob_start(); include $WEBHOOK; ob_end_clean(); }
        if (empty($SLACK_WEBHOOK) && file_exists($WEBHOOK)) {
            $rawWh = (string)@file_get_contents($WEBHOOK);
            if (preg_match('#https://hooks\.slack\.com/\S+#', $rawWh, $mWh)) $SLACK_WEBHOOK = trim($mWh[0]);
        }
        if (!empty($SLACK_WEBHOOK)) {
            $ch = curl_init($SLACK_WEBHOOK);
            curl_setopt_array($ch, array(CURLOPT_POST=>true, CURLOPT_RETURNTRANSFER=>true, CURLOPT_TIMEOUT=>6,
                CURLOPT_HTTPHEADER=>array('Content-Type: application/json'),
                CURLOPT_POSTFIELDS=>json_encode(array('text'=>$text))));
            $r = curl_exec($ch); $sent = ($r === 'ok'); curl_close($ch);
        }
    }
    // also stamp the machine's last help ping (+ screenshot marker) for the admin view
    if ($key!=='' && isset($db['customers'][$key]['machines'][$machine])) {
        $db['customers'][$key]['machines'][$machine]['help'] = $now;
        if ($shot) $db['customers'][$key]['machines'][$machine]['shot'] = $now;
        save($DATA,$db);
    }
    out(array('ok'=>true,'sent'=>$sent));
}

out(array('ok'=>false,'error'=>'unknown_action'));
