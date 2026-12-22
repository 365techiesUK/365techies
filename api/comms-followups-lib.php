<?php
/*
 * "David's follow-ups" on the staff portal's Today tab (4 Dec 2026). Owner: "David has a Google Calendar, which he's got
 * all the callbacks and all the appointment things on for people that aren't on our support. How can we integrate his
 * Google Calendar basically into our portal".
 *
 * WHERE FROM. The calendar is the one HubSpot fills with David's tasks ("Hubspot Task"). Google gives every calendar a
 * private read-only feed address ("Secret address in iCal format"); the owner pastes it into ONE server-only file,
 * api/followups-ical.php (never in git; .htaccess-denied; see followups-ical.php.example):
 *     $FU_ICAL_URL = 'https://calendar.google.com/calendar/ical/.../private-.../basic.ics';
 * That address is a secret: it is never sent to the browser, never logged and never put in an error message.
 *
 * READ-ONLY. We only ever GET that feed. Nothing is written to Google or to HubSpot, and nothing here sends anything
 * to a customer. David keeps working exactly as he does now.
 *
 * WHAT COMES OUT. The entries from FU_BACK_DAYS ago to FU_AHEAD_DAYS ahead (repeating ones worked out), without the
 * private ones (his lunch) and the cancelled ones. For each: when, his title, the HubSpot contact and company, his note
 * as plain text, the link to the HubSpot task, and a phone number when the contact's name matches exactly one person in
 * the customer book or the job list. A feed cannot say whether a task was ticked off in HubSpot, so the portal shows
 * past days folded away and says so.
 *
 * Kept for FU_CACHE_SECS in api/comms-followups.json (denied, gitignored), refreshed when a signed-in member of staff
 * opens Today - no cron, nothing to set up beyond the one file. If Google does not answer, the last good list stays,
 * with the error beside it.
 *
 * Library only - no top-level side effects. Works without mbstring. NO closing tag in this file.
 */

define('FU_CACHE_SECS', 600);    // how long one read of the feed is kept
define('FU_FORCE_SECS', 60);     // "Check now" never reads the feed more often than this
define('FU_BACK_DAYS', 7);
define('FU_AHEAD_DAYS', 14);
define('FU_MAX_BYTES', 12000000);
define('FU_MAX_ITEMS', 150);
define('FU_TZ', 'Europe/London');

/* ---------------- the one setting ---------------- */
function fu_url_ok($u) { return (bool)preg_match('#^https://calendar\.google\.com/calendar/ical/[A-Za-z0-9%@._~\-]+/[A-Za-z0-9%._~\-]+/[A-Za-z0-9._\-]+\.ics$#', (string)$u); }
function fu_config($file = null) {
    $src = (string)@file_get_contents($file !== null ? $file : __DIR__ . '/followups-ical.php');
    if (!preg_match('/\$FU_ICAL_URL\s*=\s*[\'"]([^\'"]+)[\'"]/', $src, $m)) return '';
    $u = trim($m[1]);
    return fu_url_ok($u) ? $u : '';
}

/* ---------------- the feed ---------------- */
/* Google's calendar feed only, over https, no redirects followed. The error never names the address. */
function fu_fetch($url, &$err) {
    $err = '';
    if (!fu_url_ok($url)) { $err = 'the feed address is not a Google Calendar one'; return ''; }
    $body = ''; $code = 0;
    if (function_exists('curl_init')) {
        $ch = curl_init($url);
        curl_setopt_array($ch, array(CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 10, CURLOPT_CONNECTTIMEOUT => 5,
            CURLOPT_FOLLOWLOCATION => false, CURLOPT_PROTOCOLS => CURLPROTO_HTTPS, CURLOPT_USERAGENT => 'portal-followups/1.0',
            CURLOPT_ENCODING => ''));
        $body = (string)curl_exec($ch);
        $code = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
        curl_close($ch);
    } else {
        $ctx = stream_context_create(array('http' => array('timeout' => 10, 'follow_location' => 0, 'ignore_errors' => true, 'user_agent' => 'portal-followups/1.0')));
        $body = (string)@file_get_contents($url, false, $ctx, 0, FU_MAX_BYTES + 1);
        foreach (isset($http_response_header) ? (array)$http_response_header : array() as $h) if (preg_match('#^HTTP/\S+\s+(\d{3})#', $h, $m)) $code = (int)$m[1];
    }
    if ($code !== 200) { $err = $code ? 'Google answered ' . $code . ' - the secret address may have been reset' : 'no answer from Google Calendar'; return ''; }
    if (strlen($body) > FU_MAX_BYTES) { $err = 'the calendar feed is too big to read'; return ''; }
    if (strpos($body, 'BEGIN:VCALENDAR') === false) { $err = 'what came back was not a calendar'; return ''; }
    return $body;
}

/* ---------------- reading the calendar (pure functions) ---------------- */
function fu_unesc($v) {
    return preg_replace_callback('/\\\\(.)/s', function ($m) { return ($m[1] === 'n' || $m[1] === 'N') ? "\n" : $m[1]; }, (string)$v);
}
/* A DTSTART / DTEND / EXDATE value -> array(DateTimeImmutable in its own zone, all-day?) or null. */
function fu_dt($params, $val, $tzName = FU_TZ) {
    $val = trim((string)$val);
    try {
        if (preg_match('/^(\d{4})(\d{2})(\d{2})$/', $val, $m)) {
            return array(new DateTimeImmutable($m[1] . '-' . $m[2] . '-' . $m[3] . ' 00:00:00', new DateTimeZone($tzName)), true);
        }
        if (!preg_match('/^(\d{4})(\d{2})(\d{2})T(\d{2})(\d{2})(\d{2})(Z?)$/', $val, $m)) return null;
        $zone = 'UTC';
        if ($m[7] !== 'Z') {
            $zone = $tzName;
            if (preg_match('/TZID="?([^";:]+)"?/i', (string)$params, $z)) $zone = trim($z[1]);
        }
        try { $tz = new DateTimeZone($zone); } catch (Exception $e) { $tz = new DateTimeZone($tzName); }
        return array(new DateTimeImmutable($m[1] . '-' . $m[2] . '-' . $m[3] . ' ' . $m[4] . ':' . $m[5] . ':' . $m[6], $tz), false);
    } catch (Exception $e) { return null; }
}
/* One event's start times inside [$from, $to] (unix), for a repeating event. Daily, weekly (with BYDAY), monthly on the
   same date and yearly are worked out; anything else counts as its first time only. */
function fu_expand(DateTimeImmutable $start, $rrule, $from, $to) {
    $r = array();
    foreach (explode(';', strtoupper((string)$rrule)) as $kv) { $p = explode('=', $kv, 2); if (count($p) === 2) $r[trim($p[0])] = trim($p[1]); }
    $freq = isset($r['FREQ']) ? $r['FREQ'] : '';
    $units = array('DAILY' => 'day', 'WEEKLY' => 'week', 'MONTHLY' => 'month', 'YEARLY' => 'year');
    $s0 = $start->getTimestamp();
    if (!isset($units[$freq]) || ($freq === 'MONTHLY' && isset($r['BYDAY']))) return ($s0 >= $from && $s0 <= $to) ? array($s0) : array();
    $int = max(1, (int)(isset($r['INTERVAL']) ? $r['INTERVAL'] : 1));
    $count = isset($r['COUNT']) ? (int)$r['COUNT'] : 0;
    $until = PHP_INT_MAX;
    if (isset($r['UNTIL'])) { $u = fu_dt('', $r['UNTIL'], $start->getTimezone()->getName()); if ($u) $until = $u[0]->getTimestamp() + ($u[1] ? 86399 : 0); }
    $days = array();
    if ($freq === 'WEEKLY' && isset($r['BYDAY'])) {
        $map = array('MO' => 1, 'TU' => 2, 'WE' => 3, 'TH' => 4, 'FR' => 5, 'SA' => 6, 'SU' => 7);
        foreach (explode(',', $r['BYDAY']) as $d) { $d = substr(trim($d), -2); if (isset($map[$d])) $days[$map[$d]] = 1; }
        ksort($days);
    }
    $out = array(); $made = 0;
    for ($i = 0; $i < 4000; $i++) {
        $base = $i === 0 ? $start : $start->modify('+' . ($i * $int) . ' ' . $units[$freq]);
        $batch = array();
        if ($days) {
            $monday = $base->modify('-' . ((int)$base->format('N') - 1) . ' day');
            foreach ($days as $dn => $one) $batch[] = $monday->modify('+' . ($dn - 1) . ' day');
        } else $batch[] = $base;
        foreach ($batch as $o) {
            $t = $o->getTimestamp();
            if ($t < $s0) continue;
            if ($t > $until || ($count && $made >= $count)) return $out;
            $made++;
            if ($t > $to) return $out;
            if ($t >= $from) $out[] = $t;
        }
        if ($base->getTimestamp() > $to) break;
    }
    return $out;
}
/* The feed's text -> every entry that starts inside [$from, $to]:
   array(uid, start, end, allday, title, desc, recur), oldest first. Private and cancelled entries are left out. */
function fu_parse_ics($ics, $from, $to, $tzName = FU_TZ) {
    $ics = preg_replace("/\r\n?/", "\n", (string)$ics);
    $ics = preg_replace("/\n[ \t]/", '', $ics);
    $evs = array(); $moved = array();
    $pos = 0;
    while (($a = strpos($ics, "BEGIN:VEVENT", $pos)) !== false) {
        $b = strpos($ics, "END:VEVENT", $a);
        if ($b === false) break;
        $chunk = substr($ics, $a + 12, $b - $a - 12); $pos = $b + 10;
        // an alarm inside the event has its own DESCRIPTION - not ours
        $chunk = preg_replace('/BEGIN:VALARM.*?END:VALARM\n?/s', '', $chunk);
        $e = array('ex' => array());
        foreach (explode("\n", $chunk) as $line) {
            if (!preg_match('/^([A-Za-z0-9\-]+)((?:;(?:[^:"]|"[^"]*")*)?):(.*)$/s', $line, $m)) continue;
            $k = strtoupper($m[1]);
            if ($k === 'EXDATE') { foreach (explode(',', $m[3]) as $x) { $d = fu_dt($m[2], $x, $tzName); if ($d) $e['ex'][$d[0]->getTimestamp()] = 1; } }
            elseif (in_array($k, array('UID', 'SUMMARY', 'DESCRIPTION', 'RRULE', 'STATUS', 'CLASS'), true)) $e[$k] = $m[3];
            elseif ($k === 'DTSTART' || $k === 'DTEND' || $k === 'RECURRENCE-ID') $e[$k] = array($m[2], $m[3]);
        }
        if (empty($e['DTSTART'])) continue;
        $s = fu_dt($e['DTSTART'][0], $e['DTSTART'][1], $tzName);
        if (!$s) continue;
        $e['s'] = $s[0]; $e['allday'] = $s[1];
        $en = !empty($e['DTEND']) ? fu_dt($e['DTEND'][0], $e['DTEND'][1], $tzName) : null;
        $e['len'] = $en ? max(0, $en[0]->getTimestamp() - $s[0]->getTimestamp()) : 0;
        $uid = isset($e['UID']) ? $e['UID'] : '';
        if (!empty($e['RECURRENCE-ID'])) {   // one changed (or cancelled) time of a repeating entry: the original time goes
            $rid = fu_dt($e['RECURRENCE-ID'][0], $e['RECURRENCE-ID'][1], $tzName);
            if ($rid) $moved[$uid . '|' . $rid[0]->getTimestamp()] = 1;
            unset($e['RRULE']);
        }
        $evs[] = $e;
    }
    $out = array();
    foreach ($evs as $e) {
        if (strtoupper(trim(isset($e['STATUS']) ? $e['STATUS'] : '')) === 'CANCELLED') continue;
        $cls = strtoupper(trim(isset($e['CLASS']) ? $e['CLASS'] : ''));
        if ($cls === 'PRIVATE' || $cls === 'CONFIDENTIAL') continue;
        $uid = isset($e['UID']) ? $e['UID'] : '';
        $recur = !empty($e['RRULE']);
        $s0 = $e['s']->getTimestamp();
        $times = $recur ? fu_expand($e['s'], $e['RRULE'], $from, $to) : (($s0 >= $from && $s0 <= $to) ? array($s0) : array());
        foreach ($times as $t) {
            if ($recur && (isset($e['ex'][$t]) || isset($moved[$uid . '|' . $t]))) continue;
            $out[] = array('uid' => $uid, 'start' => $t, 'end' => $t + $e['len'], 'allday' => $e['allday'],
                'title' => trim(fu_unesc(isset($e['SUMMARY']) ? $e['SUMMARY'] : '')), 'desc' => fu_unesc(isset($e['DESCRIPTION']) ? $e['DESCRIPTION'] : ''),
                'recur' => $recur || !empty($e['RECURRENCE-ID']));
        }
    }
    usort($out, function ($x, $y) { return $x['start'] === $y['start'] ? strcmp($x['title'], $y['title']) : $x['start'] - $y['start']; });
    return $out;
}

/* ---------------- what HubSpot wrote into each entry ---------------- */
function fu_cut($s, $n) {
    $s = (string)$s;
    $len = function_exists('mb_strlen') ? mb_strlen($s, 'UTF-8') : strlen($s);
    if ($len <= $n) return $s;
    if (function_exists('mb_substr')) return rtrim(mb_substr($s, 0, $n - 1, 'UTF-8')) . "\u{2026}";
    $c = substr($s, 0, $n - 1);
    $c = preg_replace('/[\xC0-\xFF][\x80-\xBF]*$/', '', $c);   // never half a character: the last multi-byte one goes whole
    return rtrim($c) . "\u{2026}";
}
function fu_text($html) {
    $t = preg_replace('#<(br|/p|/div|/li|/h[1-6]|hr)\b[^>]*>#i', "\n", (string)$html);
    $t = html_entity_decode(strip_tags($t), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $t = str_replace("\u{00a0}", ' ', $t);
    $t = preg_replace('/[ \t]+/u', ' ', $t);
    $t = preg_replace('/ ?\n ?/u', "\n", $t);
    return trim(preg_replace('/\n{2,}/u', "\n", $t));
}
/* Only a link into HubSpot is ever passed on (Google wraps some of them in its own redirect: unwrapped here). */
function fu_link($href) {
    $u = html_entity_decode(trim((string)$href), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $p = @parse_url($u);
    if (is_array($p) && isset($p['host'], $p['path'], $p['query']) && strtolower($p['host']) === 'www.google.com' && $p['path'] === '/url') {
        parse_str($p['query'], $q);
        $u = isset($q['q']) ? (string)$q['q'] : '';
        $p = @parse_url($u);
    }
    if (!is_array($p) || !isset($p['scheme'], $p['host']) || strtolower($p['scheme']) !== 'https') return '';
    if (!preg_match('/(^|\.)hubspot\.com$/i', $p['host'])) return '';
    if (preg_match('/[\s"\'<>\\\\]/', $u)) return '';
    return $u;
}
function fu_details($desc) {
    $desc = (string)$desc;
    $out = array('who' => '', 'company' => '', 'task' => '', 'note' => '');
    $lab = function ($label) use ($desc) {
        return preg_match('#' . $label . ':\s*<a\b[^>]*>(.*?)</a>#is', $desc, $m) ? trim(fu_text($m[1])) : '';
    };
    $out['who'] = fu_cut($lab('Contact'), 80);
    $co = $lab('Company');
    $out['company'] = (strtoupper($co) === 'COMPANY') ? '' : fu_cut($co, 80);   // HubSpot's placeholder company
    if (preg_match_all('#<a\b[^>]*\bhref="([^"]+)"[^>]*>(.*?)</a>#is', $desc, $mm, PREG_SET_ORDER)) {
        foreach ($mm as $m) {
            $u = fu_link($m[1]);
            if ($u !== '' && strpos($u, '/tasks/') !== false) { $out['task'] = $u; break; }
        }
    }
    $hasHub = $out['who'] !== '' || $out['task'] !== '';
    $parts = preg_split('#<hr\b[^>]*>#i', $desc, 2);
    $note = fu_text(isset($parts[1]) ? $parts[1] : ($hasHub ? '' : $desc));
    $note = trim(str_replace('A new contact has been created. Please reach out to introduce yourself and understand their needs.', '', $note));
    if (strpos($note, 'Changes made to the title, description or attachments will not be saved') === 0) $note = '';   // a Google Task's own boilerplate
    $out['note'] = fu_cut($note, 700);
    return $out;
}

/* ---------------- a phone number for the contact, when we hold exactly one ---------------- */
/* "💰🎗️Colin Clark (Builders)" -> "colin clark": David's markers and bracketed words do not stop a match. */
function fu_name_key($s) {
    $s = preg_replace('/\([^)]*\)/u', ' ', (string)$s);
    $s = preg_replace('/[^\p{L}\p{N}\' ]+/u', ' ', (string)$s);
    $s = function_exists('mb_strtolower') ? mb_strtolower((string)$s, 'UTF-8') : strtolower((string)$s);
    $s = trim(preg_replace('/\s+/u', ' ', $s));
    return preg_replace('/^(mr|mrs|ms|miss|dr)\s+/u', '', $s);
}
function fu_uk($raw) {   // -> 01202123456 / 07123456789, or ''
    $d = preg_replace('/[^0-9+]/', '', (string)$raw);
    if (strpos($d, '+44') === 0) $d = '0' . substr($d, 3);
    elseif (strpos($d, '0044') === 0) $d = '0' . substr($d, 4);
    return preg_match('/^0[1-9]\d{8,9}$/', $d) ? $d : '';
}
/* $people: the customer book's people; $jobs: the job list. -> name key => number, only where every record of that
   name agrees on who to ring (one person, their mobile first). Two different people with one name get no number. */
function fu_phone_map($people, $jobs) {
    $seen = array();
    $add = function ($name, $nums) use (&$seen) {
        $k = fu_name_key($name);
        if ($k === '' || strpos($k, ' ') === false) return;   // a first name alone is not enough to ring someone
        $got = array();
        foreach ($nums as $n) { $u = fu_uk($n); if ($u !== '') $got[$u] = 1; }
        if (!$got) return;
        if (!isset($seen[$k])) $seen[$k] = array();
        $seen[$k][] = array_keys($got);
    };
    foreach ((array)$people as $p) {
        if (!is_array($p) || !empty($p['merged_into'])) continue;
        $nums = array(isset($p['mobile']) ? $p['mobile'] : '', isset($p['phone']) ? $p['phone'] : '');
        foreach (isset($p['links']['phones']) ? (array)$p['links']['phones'] : array() as $x) $nums[] = $x;
        $add(isset($p['name']) ? $p['name'] : '', $nums);
    }
    foreach ((array)$jobs as $j) {
        if (!is_array($j)) continue;
        $add(isset($j['name']) ? $j['name'] : '', array(isset($j['mobile']) ? $j['mobile'] : '', isset($j['phone']) ? $j['phone'] : ''));
    }
    $out = array();
    foreach ($seen as $k => $sets) {
        $first = $sets[0]; $same = true;
        foreach ($sets as $s) if (!array_intersect($s, $first)) { $same = false; break; }   // a record sharing no number = somebody else
        if ($same) $out[$k] = $first[0];
    }
    return $out;
}

/* ---------------- the list the portal draws ---------------- */
function fu_board($occ, $phones, $tzName = FU_TZ) {
    $tz = new DateTimeZone($tzName);
    $items = array();
    foreach ((array)$occ as $o) {
        $d = fu_details($o['desc']);
        $title = fu_cut(trim(preg_replace('/\s+/u', ' ', (string)$o['title'])), 160);
        if ($title === '' && $d['who'] === '') continue;
        $n = '';
        foreach (array($d['who'], $d['company']) as $nm) { $k = fu_name_key($nm); if ($n === '' && $k !== '' && isset($phones[$k])) $n = $phones[$k]; }
        $at = (new DateTimeImmutable('@' . (int)$o['start']))->setTimezone($tz);
        $items[] = array('id' => substr(sha1($o['uid'] . '|' . $o['start']), 0, 12), 'at' => $at->format('c'), 'day' => $at->format('Y-m-d'),
            'allday' => !empty($o['allday']), 'title' => $title !== '' ? $title : $d['who'], 'who' => $d['who'], 'company' => $d['company'],
            'note' => $d['note'], 'task' => $d['task'], 'n' => $n, 'recur' => !empty($o['recur']));
        if (count($items) >= FU_MAX_ITEMS) break;
    }
    return $items;
}

/* ---------------- read, keep, answer ---------------- */
/* -> array(ok, configured, at, error, today, items). $opt['peek'] (22 Dec 2026): the kept copy as it is, never a read of Google. $opt (tests): file, cfg, now, fetch (callable($url, &$err)), people, jobs. */
function fu_load($fresh = false, $opt = array()) {
    $file = isset($opt['file']) ? $opt['file'] : __DIR__ . '/comms-followups.json';
    $now = isset($opt['now']) ? (int)$opt['now'] : time();
    $tz = new DateTimeZone(FU_TZ);
    $today = (new DateTimeImmutable('@' . $now))->setTimezone($tz)->format('Y-m-d');
    $url = fu_config(isset($opt['cfg']) ? $opt['cfg'] : null);
    if ($url === '') return array('ok' => true, 'configured' => false, 'at' => 0, 'error' => '', 'today' => $today, 'items' => array());
    $c = @json_decode((string)@file_get_contents($file), true);
    if (!is_array($c) || !isset($c['items']) || !is_array($c['items'])) $c = array('at' => 0, 'tried' => 0, 'error' => '', 'items' => array());
    $age = $now - (int)(isset($c['tried']) ? $c['tried'] : 0);
    if (empty($opt['peek']) && ($age < 0 || $age >= ($fresh ? FU_FORCE_SECS : FU_CACHE_SECS))) {
        $err = '';
        $ics = isset($opt['fetch']) ? call_user_func_array($opt['fetch'], array($url, &$err)) : fu_fetch($url, $err);
        $c['tried'] = $now;
        if ($ics === '' || $err !== '') $c['error'] = $err !== '' ? $err : 'no answer from Google Calendar';
        else {
            $mid = (new DateTimeImmutable($today . ' 00:00:00', $tz))->getTimestamp();
            $occ = fu_parse_ics($ics, $mid - FU_BACK_DAYS * 86400, $mid + (FU_AHEAD_DAYS + 1) * 86400);
            if (isset($opt['people'])) { $people = $opt['people']; $jobs = isset($opt['jobs']) ? $opt['jobs'] : array(); }
            else {
                $bk = function_exists('cb_book_read') ? cb_book_read() : array();
                $people = isset($bk['people']) ? $bk['people'] : array();
                $jd = @json_decode((string)@file_get_contents(__DIR__ . '/pcm-jobs.json'), true);
                $jobs = (isset($jd['jobs']) && is_array($jd['jobs'])) ? $jd['jobs'] : array();
            }
            $c['items'] = fu_board($occ, fu_phone_map($people, $jobs));
            $c['at'] = $now; $c['error'] = '';
        }
        $tmp = $file . '.tmp' . getmypid();
        if (@file_put_contents($tmp, json_encode($c, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE), LOCK_EX) !== false) { if (!@rename($tmp, $file)) @unlink($tmp); }
    }
    return array('ok' => true, 'configured' => true, 'at' => (int)$c['at'], 'error' => (string)$c['error'], 'today' => $today, 'items' => $c['items']);
}
