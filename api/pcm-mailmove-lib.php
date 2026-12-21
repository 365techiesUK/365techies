<?php
/*
 * Shared by the free Virgin email tools in 365 PC Manager v30 (launch 2026):
 *   pcm-mailmover.php      the FREE route: {"free":1,"machine","ver"} gets the signed Mail Mover, no licence key
 *   pcm-mailmove-help.php  "Stuck? We'll do it for you": a call-back card to Slack #365-job-tracker
 *   pcm-mailmove-done.php  (build 54) the "move finished" email, and the tips-and-offers list, each only for
 *                          people who ticked its own box
 *
 * FUNCTIONS ONLY. Nothing here prints or runs on its own, so fetching it over HTTP returns an empty body (and
 * .htaccess denies it anyway). Include it at TOP-LEVEL scope. Tested by pcm-mailmove-test.php (CLI only).
 *
 * THE RATE STORE (the only thing either endpoint writes)
 * One small JSON file of counters for the current UTC day: {"d":"2026-10-01","c":{"f:<machine>":3,...}}. It starts
 * again at midnight UTC, so nothing in it outlives the day. Its name is sha1('pcm-mailmove-rate') + ".json" ON PURPOSE:
 * gitignored api/ stores are otherwise served publicly, and a 40-hex-character .json name is already refused by the
 * existing ^[a-f0-9]{40}\.json$ rule in the root .htaccess, from the moment the file is first written.
 * IP addresses are never stored: only a daily-changing hash of one, used as a counter key.
 *
 * SiteGround bills every second a PHP script runs: everything here is a single locked read-modify-write of a small
 * file, and the one outbound call (Slack) has a 4 s connect / 8 s total limit. NO closing tag in this file.
 */

if (!function_exists('mm_rate_file')) {

define('MM_RATE_MAX_KEYS', 100000);   // a runaway store refuses new keys rather than growing without end

function mm_rate_file($dir) { return rtrim($dir, '/\\') . '/' . sha1('pcm-mailmove-rate') . '.json'; }

// A daily-changing hash of the caller's IP: enough to count with, useless for anything else by tomorrow.
function mm_ip_key() {
    $ip = isset($_SERVER['REMOTE_ADDR']) ? (string)$_SERVER['REMOTE_ADDR'] : '';
    return substr(sha1(gmdate('Y-m-d') . '|' . $ip . '|mm365'), 0, 16);
}

/* Take one from every bucket at once, or from none. $buckets = array(array(key, limit), ...).
   Returns true (taken), false (a bucket is at its limit today) or 'busy' (the store could not be used). */
function mm_rate_take($file, $buckets, $now = null) {
    $day = gmdate('Y-m-d', $now === null ? time() : $now);
    $fp = @fopen($file, 'c+');
    if (!$fp) return 'busy';
    if (!@flock($fp, LOCK_EX)) { @fclose($fp); return 'busy'; }
    $st = json_decode((string)stream_get_contents($fp), true);
    if (!is_array($st) || !isset($st['d']) || $st['d'] !== $day || !isset($st['c']) || !is_array($st['c'])) $st = array('d' => $day, 'c' => array());
    $ok = true;
    foreach ($buckets as $b) {
        $n = isset($st['c'][$b[0]]) ? (int)$st['c'][$b[0]] : 0;
        if ($n >= (int)$b[1]) { $ok = false; break; }
        if ($n === 0 && count($st['c']) >= MM_RATE_MAX_KEYS) { $ok = 'busy'; break; }
    }
    if ($ok === true) {
        foreach ($buckets as $b) $st['c'][$b[0]] = (isset($st['c'][$b[0]]) ? (int)$st['c'][$b[0]] : 0) + 1;
        @ftruncate($fp, 0); @rewind($fp);
        @fwrite($fp, json_encode($st, JSON_UNESCAPED_SLASHES));
        @fflush($fp);
    }
    @flock($fp, LOCK_UN); @fclose($fp);
    return $ok;
}

// The app's machine id (12 hex characters today; up to 32 accepted), lower case, or '' when it is not one.
function mm_machine($v) {
    if (!is_scalar($v)) return '';
    $v = strtolower(trim((string)$v));
    return preg_match('/^[a-f0-9]{8,32}$/', $v) ? $v : '';
}

// Trimmed, control characters removed, whitespace runs collapsed. Length is checked by the caller.
function mm_clean($v) {
    if (!is_scalar($v)) return '';
    $v = (string)$v;
    if (!preg_match('//u', $v)) $v = mm_latin1_to_utf8($v);
    $v = preg_replace('/[\p{C}]+/u', ' ', $v);
    return trim(preg_replace('/\s+/u', ' ', $v));
}
function mm_latin1_to_utf8($s) {   // a body that is not valid UTF-8 is read as Latin-1 rather than dropped
    return preg_replace_callback('/[\x80-\xFF]/', function ($m) { $o = ord($m[0]); return chr(0xC0 | ($o >> 6)) . chr(0x80 | ($o & 0x3F)); }, $s);
}
function mm_len($s) { return (int)preg_match_all('/./us', (string)$s); }   // characters, not bytes (no mbstring needed)

/* A UK phone number, returned in a readable shape ("01202 775566", "07700 900123", "020 7946 0000"), or '' when it
   is not one. Accepts spaces, dashes, dots, brackets, +44 / 0044 and the "+44 (0)" habit. */
function mm_uk_phone($v) {
    $s = preg_replace('/[\s\-\.\(\)\/]/', '', (string)$v);
    if (strpos($s, '+44') === 0) $s = substr($s, 3);
    elseif (strpos($s, '0044') === 0) $s = substr($s, 4);
    elseif ($s !== '' && $s[0] === '0') $s = substr($s, 1);
    else return '';
    if ($s !== '' && $s[0] === '0') $s = substr($s, 1);   // the "(0)" in "+44 (0)1202 ..."
    $s = '0' . $s;
    if (!preg_match('/^0[1-9][0-9]{8,9}$/', $s)) return '';
    if (strlen($s) === 11 && strpos($s, '02') === 0) return substr($s, 0, 3) . ' ' . substr($s, 3, 4) . ' ' . substr($s, 7);
    return substr($s, 0, 5) . ' ' . substr($s, 5);
}

function mm_email_ok($v) { $v = (string)$v; return $v !== '' && strlen($v) <= 160 && filter_var($v, FILTER_VALIDATE_EMAIL) !== false; }

// The #365-job-tracker webhook, read from api/slack-webhook.php (server-only, gitignored, .htaccess-denied) by pattern,
// exactly as slack-lead.php does, so it is never printed. The override exists ONLY under PHP's built-in test server
// (SAPI "cli-server"), which is what pcm-mailmove-test.php runs; the live site's PHP can never take it.
function mm_hook($dir) {
    if (PHP_SAPI === 'cli-server' && getenv('MM_FAKE_SLACK')) return (string)getenv('MM_FAKE_SLACK');
    $src = (string)@file_get_contents(rtrim($dir, '/\\') . '/slack-webhook.php');
    return preg_match('#(https://hooks\.slack\.com/[^\'"\s]+)#', $src, $m) ? $m[1] : '';
}

function mm_post_slack($hook, $payload) {
    if ($hook === '' || !function_exists('curl_init')) return false;
    $ch = curl_init($hook);
    curl_setopt_array($ch, array(CURLOPT_RETURNTRANSFER => true, CURLOPT_POST => true, CURLOPT_CONNECTTIMEOUT => 4, CURLOPT_TIMEOUT => 8,
        CURLOPT_HTTPHEADER => array('Content-Type: application/json'), CURLOPT_POSTFIELDS => json_encode($payload)));
    @curl_exec($ch);
    $code = (int)curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
    curl_close($ch);
    return $code >= 200 && $code < 300;
}

function mm_esc($s) { return str_replace(array('&', '<', '>'), array('&amp;', '&lt;', '&gt;'), (string)$s); }

function mm_phase_label($p) {
    $l = array('' => 'Not started yet', 'none' => 'Not started yet', 'check' => 'Checked the mailbox', 'export' => 'Copying from Virgin',
               'upload' => 'Sending to Gmail', 'verify' => 'Checking Gmail', 'finished' => 'Finished', 'stopped' => 'Stopped part-way');
    return isset($l[$p]) ? $l[$p] : ucfirst($p);
}

/* The Slack card (Block Kit + a plain-text fallback). $f: name, phone, email, virgin, count, mb, phase, ver, machine.
   450 MB a day is the Mail Mover's own pace under Gmail's 500 MB-a-day IMAP limit, so the days match the app's. */
function mm_help_card($f, $now = null) {
    require_once __DIR__ . '/pcm-vname-lib.php';   // 9 Oct 2026: "36.1" for build 37
    $mb = (float)$f['mb'];
    $size = $mb >= 1024 ? number_format($mb / 1024, 1) . ' GB' : number_format($mb, 0) . ' MB';
    $days = $mb > 0 ? max(1, (int)ceil($mb / 450)) : 0;
    $box = ($f['count'] > 0 || $mb > 0) ? number_format((int)$f['count']) . ' emails · ' . $size . ($days ? ' · about ' . $days . ' day' . ($days === 1 ? '' : 's') . ' into Gmail' : '') : 'not checked yet';
    $fields = array(
        array('type' => 'mrkdwn', 'text' => "*Name:*\n" . mm_esc($f['name'])),
        array('type' => 'mrkdwn', 'text' => "*Phone:*\n" . mm_esc($f['phone'])),
    );
    if ($f['email'] !== '')  $fields[] = array('type' => 'mrkdwn', 'text' => "*Email:*\n" . mm_esc($f['email']));
    if ($f['virgin'] !== '') $fields[] = array('type' => 'mrkdwn', 'text' => "*Virgin address:*\n" . mm_esc($f['virgin']));
    $fields[] = array('type' => 'mrkdwn', 'text' => "*Mailbox:*\n" . $box);
    $fields[] = array('type' => 'mrkdwn', 'text' => "*Got as far as:*\n" . mm_esc(mm_phase_label($f['phase'])));
    $tz = new DateTimeZone('Europe/London');
    $when = (new DateTime('@' . ($now === null ? time() : $now)))->setTimezone($tz)->format('H:i, D j M');
    $blocks = array(
        array('type' => 'header', 'text' => array('type' => 'plain_text', 'text' => "\xF0\x9F\x93\xA7 Virgin email move: please ring back", 'emoji' => true)),
        array('type' => 'section', 'fields' => $fields),
        array('type' => 'section', 'text' => array('type' => 'mrkdwn', 'text' => 'They pressed *Stuck? We\'ll do it for you* in the free email tools. The move is *£60 per email address*, including a full PC service with a written report - agree it on the phone before starting.')),
        array('type' => 'context', 'elements' => array(array('type' => 'mrkdwn', 'text' => 'via 365 PC Manager v' . pcm_vname((int)$f['ver']) . ' · PC ' . mm_esc($f['machine']) . ' · ' . $when))),
    );
    return array('text' => 'Virgin email move: please ring ' . mm_esc($f['name']) . ' on ' . mm_esc($f['phone']), 'blocks' => $blocks, 'unfurl_links' => false);
}

/* ---- 21 Dec 2026 (PC Manager build 54; owner: "when it completes ... they get an email ... asking for a review"):
   the "move finished" email, sent ONLY to people who ticked "Email me when my move has finished, and ask me how it
   went" in the app (pcm-mailmove-done.php). One email per address, ever.
   THE STORE: sha1('pcm-mailmove-done') + ".json" (refused over HTTP by the same 40-hex rule as the rate counter) =
   {"v":1,"n":<emails sent>,"s":{"<code>":"<day>"}}. <code> is a one-way scramble of the address, there only so the
   same address is never emailed twice; it cannot be turned back into the address. The address itself is used to send
   the one email and is not kept. Codes older than two years are dropped. */
function mm_done_file($dir) { return rtrim($dir, '/\\') . '/' . sha1('pcm-mailmove-done') . '.json'; }
function mm_done_key($email) { return substr(sha1('mmdone|' . strtolower(trim((string)$email))), 0, 24); }
function mm_done_edit($file, $fn) {
    $fp = @fopen($file, 'c+');
    if (!$fp) return 'busy';
    if (!@flock($fp, LOCK_EX)) { @fclose($fp); return 'busy'; }
    $raw = (string)stream_get_contents($fp);
    $st = json_decode($raw, true);
    if (!is_array($st) && trim($raw) !== '') { @flock($fp, LOCK_UN); @fclose($fp); return 'busy'; }   // unreadable: never start again from empty
    if (!is_array($st)) $st = array();
    if (!isset($st['s']) || !is_array($st['s'])) $st['s'] = array();
    $st['v'] = 1; $st['n'] = isset($st['n']) ? (int)$st['n'] : 0;
    $res = $fn($st);
    if ($res === true) {
        @ftruncate($fp, 0); @rewind($fp);
        @fwrite($fp, json_encode($st, JSON_UNESCAPED_SLASHES));
        @fflush($fp);
    }
    @flock($fp, LOCK_UN); @fclose($fp);
    return $res;
}
// true = this address has not had the email: it is marked now. false = it has had it. 'busy' = the store could not be used.
function mm_done_claim($file, $key, $now = null) {
    $now = $now === null ? time() : (int)$now;
    return mm_done_edit($file, function (&$st) use ($key, $now) {
        if (isset($st['s'][$key])) return false;
        $cut = gmdate('Y-m-d', $now - 730 * 86400);
        foreach ($st['s'] as $k => $d) if ((string)$d < $cut) unset($st['s'][$k]);
        if (count($st['s']) >= 200000) return 'busy';
        $st['s'][$key] = gmdate('Y-m-d', $now); $st['n']++;
        return true;
    });
}
// the send failed: unmark it, so the app's next try can go
function mm_done_release($file, $key) {
    return mm_done_edit($file, function (&$st) use ($key) {
        if (!isset($st['s'][$key])) return false;
        unset($st['s'][$key]); $st['n'] = max(0, $st['n'] - 1);
        return true;
    });
}
function mm_done_count($file) {
    $st = @json_decode((string)@file_get_contents($file), true);
    return (is_array($st) && isset($st['n'])) ? max(0, (int)$st['n']) : 0;
}
// what the app says about the move: numbers only - how many emails and folders, and how many folders came up short
function mm_done_facts($in) {
    $num = function ($k, $max) use ($in) { return (is_array($in) && isset($in[$k]) && is_numeric($in[$k])) ? max(0, min($max, (int)$in[$k])) : 0; };
    $f = array('emails' => $num('emails', 10000000), 'folders' => $num('folders', 5000), 'bad' => $num('bad', 5000));
    if ($f['bad'] > $f['folders']) $f['bad'] = $f['folders'];
    return $f;
}
function mm_done_subject() { return 'Your Virgin email is all in Gmail'; }

/* ---- 21 Dec 2026 (owner: "would we be able to produce a mailing list from it?"): the SECOND tick box on the same form,
   also off unless ticked - "Also send me occasional PC tips and offers from 365 Techies". Only those addresses are
   kept, in sha1('pcm-mailmove-news') + ".json" (refused over HTTP by the 40-hex rule) =
   {"l":{"<address>":{"d":"<day they ticked>","c":"<country>","w":1}}}. w = which wording they agreed to (1 = the
   words above). Nothing else about the person or the PC. An address on the no-thanks list (pcm-review.php's opt-out,
   keyed by sha1 of the address - the unsubscribe link in every email writes there) is never added, never listed, and
   is dropped from the store the next time the list is read for export. */
function mm_news_file($dir) { return rtrim($dir, '/\\') . '/' . sha1('pcm-mailmove-news') . '.json'; }
// true = added | false = already on it | 'busy' = the store could not be used
function mm_news_add($file, $email, $cc = '', $now = null) {
    $email = strtolower(trim((string)$email));
    if (!mm_email_ok($email)) return false;
    $day = gmdate('Y-m-d', $now === null ? time() : (int)$now);
    $cc = substr(preg_replace('/[^A-Z]/', '', strtoupper((string)$cc)), 0, 2);
    return mm_done_edit($file, function (&$st) use ($email, $day, $cc) {
        if (!isset($st['l']) || !is_array($st['l'])) $st['l'] = array();
        if (isset($st['l'][$email])) return false;
        if (count($st['l']) >= 100000) return 'busy';
        $st['l'][$email] = array('d' => $day, 'c' => $cc, 'w' => 1);
        return true;
    });
}
// the list, newest first, without anyone on the no-thanks list ($optout: sha1(address) => anything)
function mm_news_list($file, $optout = array()) {
    $st = @json_decode((string)@file_get_contents($file), true);
    $out = array();
    foreach ((is_array($st) && isset($st['l']) && is_array($st['l'])) ? $st['l'] : array() as $e => $r) {
        $e = (string)$e;
        if (!mm_email_ok($e) || isset($optout[sha1($e)])) continue;
        $out[] = array('e' => $e, 'd' => (string)(is_array($r) && isset($r['d']) ? $r['d'] : ''), 'c' => (string)(is_array($r) && isset($r['c']) ? $r['c'] : ''));
    }
    usort($out, function ($a, $b) { $c = strcmp($b['d'], $a['d']); return $c !== 0 ? $c : strcmp($a['e'], $b['e']); });
    return $out;
}
// drop everyone on the no-thanks list from the store itself; returns how many went
function mm_news_purge($file, $optout) {
    $gone = 0;
    if (!is_array($optout) || !$optout || !is_file($file)) return 0;
    mm_done_edit($file, function (&$st) use ($optout, &$gone) {
        foreach ((isset($st['l']) && is_array($st['l'])) ? $st['l'] : array() as $e => $r) if (isset($optout[sha1((string)$e)])) { unset($st['l'][$e]); $gone++; }
        return $gone > 0;
    });
    return $gone;
}
// the words, once, for the plain and the HTML email alike. No reward, no star count asked for: an honest review.
function mm_done_parts($f) {
    $n = (int)$f['emails']; $fo = (int)$f['folders']; $bad = (int)$f['bad'];
    $got = $n > 0
        ? number_format($n) . ($n === 1 ? ' email' : ' emails') . ($fo > 1 ? ' in ' . number_format($fo) . ' folders' : '') . ($n === 1 ? ' is' : ' are') . ' now in your Gmail'
        : 'Your Virgin email is now in your Gmail';
    return array(
        'lead' => 'Good news: your move has finished. ' . $got . ', under the label "Virgin Media".',
        'bad' => $bad > 0 ? ($bad === 1 ? 'One folder has' : $bad . ' folders have') . ' fewer emails in Gmail than in Virgin, and 365 PC Manager shows which. Gmail keeps only one copy of emails that are exactly the same, so a few fewer is normal.' : '',
        'next' => 'What to do next',
        'steps' => array(
            'Open Gmail and look for Virgin Media on the left-hand side. Your folders are inside it.',
            'Tell the companies that email you your new address. Step 3 in 365 PC Manager lists them, banks and bills first. Sign in to each one the normal way, and never use a link in an email to do it.',
            'If you want new emails to follow you, set up forwarding to your Gmail address in Virgin\'s webmail.',
            'Nothing was deleted from Virgin, so you still have both until you are happy it is all there.',
        ),
        'ask1' => 'You asked us to check how it went. Moving your email with 365 PC Manager is free, and an honest review on the Microsoft Store helps other Virgin customers find it. If you have a minute, open this on your Windows computer:',
        'ask2' => 'Good or bad, we would like to hear, and you can simply reply to this email.',
        'news' => !empty($f['news']) ? 'You also asked for occasional PC tips and offers from us. They will come to this address, and every one has a link to stop them.' : '',
        'why' => 'You are getting this email because you ticked "Email me when my move has finished" in 365 PC Manager.'
            . (!empty($f['news']) ? ' You also ticked to get occasional PC tips and offers from us, so we have kept this address for that, until you tell us to stop.' : ' It is the only one, and we have not kept your address.'),
        'not' => '365 Techies is an independent IT support company in Bournemouth. We are not connected with Virgin Media or Google.',
    );
}
function mm_done_text($f, $rateUrl, $unsub = '') {
    $p = mm_done_parts($f);
    $t = "Hello,\r\n\r\n" . wordwrap($p['lead'], 74, "\r\n") . "\r\n\r\n";
    if ($p['bad'] !== '') $t .= wordwrap($p['bad'], 74, "\r\n") . "\r\n\r\n";
    $t .= $p['next'] . "\r\n";
    foreach ($p['steps'] as $i => $s) $t .= wordwrap(($i + 1) . '. ' . $s, 74, "\r\n   ") . "\r\n";
    $t .= "\r\n" . wordwrap($p['ask1'], 74, "\r\n") . "\r\n" . $rateUrl . "\r\n\r\n" . wordwrap($p['ask2'], 74, "\r\n") . "\r\n\r\n"
        . ($p['news'] !== '' ? wordwrap($p['news'], 74, "\r\n") . "\r\n\r\n" : '')
        . "David & Steve\r\n365 Techies - family-run IT support in Bournemouth since 1995\r\n01202 775566 - https://365techies.co.uk\r\n\r\n"
        . '(' . wordwrap($p['why'] . ' ' . $p['not'], 74, "\r\n") . ($unsub !== '' ? "\r\nTo make sure we never email this address again:\r\n" . $unsub : '') . ")\r\n";
    return $t;
}
// the HTML twin, on the house shell (pcm-review.php, loaded by the caller); '' when that is not loaded
function mm_done_html($f, $rateUrl, $unsub = '') {
    if (!function_exists('rv_html_shell')) return '';
    $p = mm_done_parts($f);
    $blocks = array(rv_h_p('Hello,'), rv_h_p(rv_h($p['lead'])));
    if ($p['bad'] !== '') $blocks[] = rv_h_note(rv_h($p['bad']));
    $li = '';
    foreach ($p['steps'] as $s) $li .= '<li style="margin:0 0 9px 0;">' . rv_h($s) . '</li>';
    $blocks[] = rv_h_panel(rv_h($p['next']), '<ol style="margin:0;padding:0 0 0 22px;">' . $li . '</ol>');
    $blocks[] = rv_h_p(rv_h($p['ask1']));
    $blocks[] = rv_h_cta('Write a review of 365 PC Manager', $rateUrl);
    $blocks[] = '<div style="height:14px;line-height:14px;font-size:0;">&nbsp;</div>';
    $blocks[] = rv_h_p(rv_h($p['ask2']));
    if ($p['news'] !== '') $blocks[] = rv_h_p(rv_h($p['news']));
    return rv_html_shell(array(
        'title' => mm_done_subject(), 'eyebrow' => 'Your email move', 'heading' => mm_done_subject(),
        'preview' => $p['lead'],
        'blocks' => $blocks,
        'legal' => $p['why'] . ' ' . $p['not'],
        'footnote' => $unsub !== '' ? '<a href="' . rv_h($unsub) . '" style="color:#7c8aa5;">Never email this address again</a>' : '',
    ));
}

}
