<?php
/*
 * "Calls to make" on the staff portal's Today tab (22 Dec 2026). Owner: "have it that it's easier for David to see
 * basically which people are due a call". One list in place of three cards: Call these back (website enquiries),
 * David's follow-ups (his calendar) and Voicemails.
 *
 * ONE ROW PER PERSON. A caller's open enquiries, voicemails and follow-ups are joined when they share a phone number or
 * an email address. A follow-up with no number of its own joins on an exact full name, and only when that name belongs
 * to one person on the list. A follow-up booked for a later day always keeps its own row, so ringing someone today never
 * ticks off next week's appointment.
 *
 * WHEN SOMEONE IS DUE. An enquiry or voicemail is due the day it arrives; a follow-up on its day in the calendar; anything
 * staff put off, on the day they chose. Buckets:
 *   over  - due before today            today - due today            next - due later
 *   old   - an enquiry or voicemail nobody has touched for CALLS_OLD_DAYS days (to clear once, apart from the live list)
 *   check - only past follow-ups: the calendar cannot say what was ticked off in HubSpot, so these are not called overdue
 *
 * WHAT IS KEPT. In the inbox's own store (comms-data.json, locked by comms_locked), under checkpoints:
 *   calls      {source id: {due, tries, last, by, at, done?, snap?, notes?}} - source id = the inbox item's id, or
 *              'fu:<id>'; notes = notes on a calendar follow-up, kept here only (an enquiry's or voicemail's notes stay on
 *              the inbox item, with a copy in its Slack thread as always)
 *   calls_undo {token: {at, before: {source id: old state}, items: [ids marked handled]}} - ten minutes, the last 20
 * "Spoke to them" and "Not needed" mark the inbox items handled exactly as Done always has. Nothing here is sent to a
 * customer, and nothing is written to Google or HubSpot.
 *
 * Library only - needs comms-lib.php (and comms-followups-lib.php for the kept calendar). NO closing tag in this file.
 */

define('CALLS_TZ', 'Europe/London');
define('CALLS_OLD_DAYS', 14);
define('CALLS_KEEP_DAYS', 150);
define('CALLS_MAX_AHEAD', 366);

/* ---------------- days ---------------- */
function calls_day($ts) { return (new DateTimeImmutable('@' . (int)$ts))->setTimezone(new DateTimeZone(CALLS_TZ))->format('Y-m-d'); }
function calls_add_days($day, $n) { return (new DateTimeImmutable($day . ' 12:00:00', new DateTimeZone('UTC')))->modify(($n < 0 ? '-' : '+') . abs((int)$n) . ' day')->format('Y-m-d'); }
function calls_day_ok($day) { return is_string($day) && preg_match('/^(\d{4})-(\d{2})-(\d{2})$/', $day, $m) && checkdate((int)$m[2], (int)$m[3], (int)$m[1]); }
/* England's bank holidays for a year, worked out (substitute days included); a one-off extra one is not known here. */
function calls_bank_holidays($y) {
    $y = (int)$y;
    $a = $y % 19; $b = intdiv($y, 100); $c = $y % 100; $d = intdiv($b, 4); $e = $b % 4; $g = intdiv(8 * $b + 13, 25);
    $h = (19 * $a + $b - $d - $g + 15) % 30; $i = intdiv($c, 4); $k = $c % 4; $l = (32 + 2 * $e + 2 * $i - $h - $k) % 7;
    $m = intdiv($a + 11 * $h + 19 * $l, 433); $mo = intdiv($h + $l - 7 * $m + 90, 25); $da = ($h + $l - 7 * $m + 33 * $mo + 19) % 32;
    $easter = sprintf('%04d-%02d-%02d', $y, $mo, $da);
    $dow = function ($day) { return (int)(new DateTimeImmutable($day . ' 12:00:00', new DateTimeZone('UTC')))->format('N'); };
    $first = function ($mm) use ($y, $dow) { $x = sprintf('%04d-%02d-01', $y, $mm); return calls_add_days($x, (8 - $dow($x)) % 7); };
    $last = function ($mm) use ($y, $dow) { $x = sprintf('%04d-%02d-31', $y, $mm); return calls_add_days($x, 1 - $dow($x)); };
    $out = array(calls_add_days($easter, -2), calls_add_days($easter, 1), $first(5), $last(5), $last(8));
    $ny = $y . '-01-01'; while ($dow($ny) > 5) $ny = calls_add_days($ny, 1); $out[] = $ny;
    foreach (array($y . '-12-25', $y . '-12-26') as $x) { while ($dow($x) > 5 || in_array($x, $out, true)) $x = calls_add_days($x, 1); $out[] = $x; }
    return $out;
}
function calls_next_workday($day) {
    for ($i = 0; $i < 14; $i++) {
        $day = calls_add_days($day, 1);
        $n = (int)(new DateTimeImmutable($day . ' 12:00:00', new DateTimeZone('UTC')))->format('N');
        if ($n <= 5 && !in_array($day, calls_bank_holidays((int)substr($day, 0, 4)), true)) return $day;
    }
    return $day;
}

/* ---------------- who is who ---------------- */
function calls_phone_key($n) { $d = preg_replace('/\D/', '', (string)$n); return strlen($d) >= 9 ? substr($d, -10) : ''; }
function calls_id_ok($id) { return is_string($id) && (bool)preg_match('/^(CM-[A-Z0-9]{1,24}|fu:[a-f0-9]{12})$/', $id); }

/* ---------------- the list (pure) ----------------
   $webs, $vms, $texts: comms_board()'s own rows; $fu: fu_load()'s items; $state: checkpoints.calls. */
function calls_build($webs, $vms, $texts, $fu, $state, $now) {
    $today = calls_day($now); $state = is_array($state) ? $state : array();
    $src = array();
    $add = function ($type, $id, $x, $at, $natural, $pk, $mail, $name) use (&$src, $state, $today) {
        $st = (isset($state[$id]) && is_array($state[$id])) ? $state[$id] : array();
        if (!empty($st['done'])) return;
        $put = (isset($st['due']) && calls_day_ok($st['due'])) ? $st['due'] : '';
        $src[] = array('type' => $type, 'id' => $id, 'x' => $x, 'at' => $at, 'natural' => $natural, 'put' => $put, 'due' => $put !== '' ? $put : $natural,
            'st' => $st, 'pk' => $pk, 'mail' => strtolower(trim((string)$mail)), 'name' => fu_name_key($name),
            // a calendar entry for a later day, as the calendar has it: always its own row
            'alone' => $type === 'fu' && $put === '' && $natural > $today);
    };
    foreach ((array)$webs as $w) if (empty($w['done'])) { $t = strtotime((string)$w['at']); $add('web', (string)$w['id'], $w, (int)$t, calls_day($t ?: $now), calls_phone_key($w['n']), $w['email'] ?? '', $w['who'] ?? ''); }
    foreach ((array)$vms as $v) if (empty($v['done'])) { $t = strtotime((string)$v['at']); $add('vm', (string)$v['id'], $v, (int)$t, calls_day($t ?: $now), calls_phone_key($v['n']), '', $v['who'] ?? ''); }
    $have = array();
    foreach ((array)$fu as $f) { $id = 'fu:' . $f['id']; $have[$id] = 1; $add('fu', $id, $f, (int)strtotime((string)$f['at']), (string)$f['day'], calls_phone_key($f['n'] ?? ''), '', $f['who'] ?? ''); }
    // one we put off, after the calendar's own window has moved past it: the copy taken when it was put off
    foreach ($state as $id => $st) if (strpos((string)$id, 'fu:') === 0 && !isset($have[$id]) && empty($st['done']) && !empty($st['due']) && !empty($st['snap']) && is_array($st['snap'])) {
        $f = $st['snap']; $add('fu', (string)$id, $f, (int)strtotime((string)($f['at'] ?? '')), (string)($f['day'] ?? $today), calls_phone_key($f['n'] ?? ''), '', $f['who'] ?? '');
    }

    // join
    $par = array_keys($src);
    $find = function ($i) use (&$par) { while ($par[$i] !== $i) $i = $par[$i]; return $i; };
    $join = function ($a, $b) use (&$par, $find) { $a = $find($a); $b = $find($b); if ($a !== $b) $par[max($a, $b)] = min($a, $b); };
    $by = array();
    foreach ($src as $i => $s) if (!$s['alone']) foreach (array('p' . $s['pk'], 'm' . $s['mail']) as $k) if (strlen($k) > 1) { if (isset($by[$k])) $join($by[$k], $i); else $by[$k] = $i; }
    $names = array();
    foreach ($src as $i => $s) if (!$s['alone'] && $s['pk'] !== '' && strpos($s['name'], ' ') !== false) $names[$s['name']][$find($i)] = 1;
    $nameOnly = array();
    foreach ($src as $i => $s) if (!$s['alone'] && $s['type'] === 'fu' && $s['pk'] === '' && strpos($s['name'], ' ') !== false) {
        if (isset($names[$s['name']])) { if (count($names[$s['name']]) === 1) $join((int)key($names[$s['name']]), $i); }
        elseif (isset($nameOnly[$s['name']])) $join($nameOnly[$s['name']], $i);
        else $nameOnly[$s['name']] = $i;
    }
    $groups = array();
    foreach ($src as $i => $s) $groups[$find($i)][] = $s;

    $textBy = array();
    foreach ((array)$texts as $t) if (!empty($t['open'])) { $k = calls_phone_key($t['n']); if ($k !== '') $textBy[$k] = (int)$t['open']; }
    $laterBy = array();   // "also in the diary for ..."
    foreach ($src as $s) if ($s['alone']) foreach (array($s['pk'] !== '' ? 'p' . $s['pk'] : '', $s['pk'] === '' && strpos($s['name'], ' ') !== false ? 'n' . $s['name'] : '') as $k) if ($k !== '' && (!isset($laterBy[$k]) || $s['natural'] < $laterBy[$k])) $laterBy[$k] = $s['natural'];

    $cut = $now - CALLS_OLD_DAYS * 86400; $out = array();
    foreach ($groups as $g) {
        usort($g, function ($a, $b) { return $a['at'] - $b['at']; });
        $due = ''; $since = 0; $newest = 0; $touched = false; $tries = 0; $last = ''; $lastBy = ''; $n = ''; $email = ''; $who = ''; $whoRank = 9; $time = '';
        foreach ($g as $s) {
            $past = $s['type'] === 'fu' && $s['put'] === '' && $s['natural'] < $today;
            if (!$past && ($due === '' || $s['due'] < $due)) $due = $s['due'];
            if (!$past && ($since === 0 || $s['at'] < $since)) $since = $s['at'];
            if ($s['type'] !== 'fu') $newest = max($newest, $s['at']);
            if ($s['put'] !== '' || ($s['type'] === 'fu' && !$past)) $touched = true;
            $tries = max($tries, (int)($s['st']['tries'] ?? 0));
            if ((string)($s['st']['last'] ?? '') > $last) { $last = (string)$s['st']['last']; $lastBy = (string)($s['st']['by'] ?? ''); }
            if ($s['type'] === 'fu' && $s['put'] === '' && $s['natural'] === $today && empty($s['x']['allday']) && $time === '') $time = substr((string)$s['x']['at'], 11, 5);
            $x = $s['x'];
            if ($n === '' && !empty($x['n'])) $n = $s['type'] === 'fu' ? '+44' . substr((string)$x['n'], 1) : (string)$x['n'];
            if ($email === '' && $s['mail'] !== '') $email = (string)$x['email'];
            $rank = (string)($x['who'] ?? '') === '' ? 9 : ($s['type'] === 'web' ? 0 : ($s['type'] === 'fu' ? 1 : 2));
            if ($rank < $whoRank) { $whoRank = $rank; $who = (string)$x['who']; }
        }
        if ($due === '') $bucket = 'check';
        elseif ($due > $today) $bucket = 'next';
        elseif (!$touched && $newest > 0 && $newest < $cut) $bucket = 'old';
        else $bucket = $due < $today ? 'over' : 'today';
        if ($bucket === 'check') { $since = $g[count($g) - 1]['at']; $due = $g[count($g) - 1]['natural']; }
        $pk = calls_phone_key($n);
        $rows = array(); $cust = ''; $custSrc = ''; $urgent = false;
        foreach ($g as $s) {
            $x = $s['x']; $r = array('type' => $s['type'], 'id' => $s['id'], 'at' => (string)$x['at']);
            if ($s['type'] === 'web') {
                foreach (array('label', 'topic', 'page', 'company', 'body', 'brief', 'notes', 'email', 'block_dom') as $f) $r[$f] = $x[$f] ?? '';
                if (!empty($x['cust'])) { $cust = $x['cust']; $custSrc = $x['cust_src']; }
                if (!empty($x['brief']['urgent'])) $urgent = true;
            } elseif ($s['type'] === 'vm') {
                foreach (array('dur', 'audio', 'why', 'notes') as $f) $r[$f] = $x[$f] ?? '';
                if ($cust === '' && in_array($x['src'] ?? '', array('customer', 'job'), true)) { $cust = $x['who']; $custSrc = $x['src']; }
            } else {
                foreach (array('day', 'allday', 'title', 'company', 'note', 'task', 'recur') as $f) $r[$f] = $x[$f] ?? '';
                $r['notes'] = comms_notes_out((array)($s['st']['notes'] ?? array()), $s['id']);
                $r['past'] = $s['put'] === '' && $s['natural'] < $today;
            }
            $rows[] = $r;
        }
        $nk = 'n' . fu_name_key($who);
        $out[] = array('key' => $g[0]['id'], 'ids' => array_map(function ($s) { return $s['id']; }, $g), 'bucket' => $bucket, 'due' => $due, 'time' => $time,
            'since' => gmdate('c', $since), 'who' => $who, 'n' => $n, 'mobile' => (bool)preg_match('/^\+447\d{9}$/', $n), 'email' => $email,
            'cust' => $cust, 'cust_src' => $custSrc, 'urgent' => $urgent, 'tries' => $tries, 'last' => $last, 'last_by' => $lastBy, 'put' => $touched && $g[0]['put'] !== '',
            'texts' => $pk !== '' && isset($textBy[$pk]) ? $textBy[$pk] : 0,
            'later' => $bucket === 'next' ? '' : (string)($laterBy['p' . $pk] ?? $laterBy[$nk] ?? ''), 'src' => $rows);
    }
    $order = array('over' => 0, 'today' => 1, 'next' => 2, 'old' => 3, 'check' => 4);
    usort($out, function ($a, $b) use ($order) {
        if ($a['bucket'] !== $b['bucket']) return $order[$a['bucket']] - $order[$b['bucket']];
        if ($a['bucket'] === 'next' && $a['due'] !== $b['due']) return strcmp($a['due'], $b['due']);
        $s = strcmp($a['since'], $b['since']);          // the longest wait first ...
        if ($a['bucket'] === 'check') $s = -$s;         // ... except past follow-ups: yesterday's before last week's
        return $s !== 0 ? $s : strcmp($a['key'], $b['key']);
    });
    $n = array('over' => 0, 'today' => 0, 'next' => 0, 'old' => 0, 'check' => 0);
    foreach ($out as $p) $n[$p['bucket']]++;
    return array('today' => $today, 'try' => calls_next_workday($today), 'people' => $out, 'n' => $n);
}

/* ---------------- after a call ----------------
   $what: spoke | skip (both finish it) | noans (the next working day) | later ($day).
   -> array(ok, error, token, closed: Slack timestamps to tick, due) */
function calls_act($what, $ids, $day, $by, $fu, $now) {
    $bad = function ($e) { return array('ok' => false, 'error' => $e, 'token' => '', 'closed' => array(), 'due' => ''); };
    $ids = array_values(array_unique(array_filter((array)$ids, 'calls_id_ok')));
    if (!$ids || count($ids) > 400) return $bad('Which person? Reload and try again.');
    if (!in_array($what, array('spoke', 'skip', 'noans', 'later'), true)) return $bad('That button is not known here. Reload and try again.');
    $today = calls_day($now); $due = '';
    if ($what === 'noans') $due = calls_next_workday($today);
    if ($what === 'later') {
        if (!calls_day_ok($day) || $day <= $today) return $bad('Pick a day after today.');
        if ($day > calls_add_days($today, CALLS_MAX_AHEAD)) return $bad('Pick a day within the next year.');
        $due = $day;
    }
    $fuBy = array(); foreach ((array)$fu as $f) $fuBy['fu:' . $f['id']] = $f;
    $token = bin2hex(random_bytes(8));
    list($ok, $res) = comms_locked(function ($d) use ($what, $ids, $due, $by, $fuBy, $now, $token) {
        $st = isset($d['checkpoints']['calls']) && is_array($d['checkpoints']['calls']) ? $d['checkpoints']['calls'] : array();
        $un = isset($d['checkpoints']['calls_undo']) && is_array($d['checkpoints']['calls_undo']) ? $d['checkpoints']['calls_undo'] : array();
        $at = array(); foreach ($d['items'] as $i => $it) if (in_array($it['type'] ?? '', array('web', 'voicemail'), true)) $at[(string)$it['id']] = $i;
        $before = array(); $handled = array(); $ticks = array(); $finish = $what === 'spoke' || $what === 'skip';
        foreach ($ids as $id) {
            $isFu = strpos($id, 'fu:') === 0;
            if ($isFu ? (!isset($fuBy[$id]) && !isset($st[$id])) : (!isset($at[$id]) || !empty($d['items'][$at[$id]]['handled']))) continue;   // gone, or dealt with elsewhere
            $before[$id] = isset($st[$id]) ? $st[$id] : null;
            if ($finish) {
                if ($isFu) {
                    $o = isset($st[$id]) && is_array($st[$id]) ? $st[$id] : array();   // its notes and who it was stay, for "Finished lately"
                    $st[$id] = array_filter(array('done' => $what, 'by' => $by, 'at' => $now, 'notes' => $o['notes'] ?? null, 'snap' => $fuBy[$id] ?? ($o['snap'] ?? null)));
                } else {
                    $i = $at[$id]; unset($st[$id]);
                    $d['items'][$i]['handled'] = true; $d['items'][$i]['handled_by'] = 'portal'; $d['items'][$i]['handled_at'] = gmdate('c', $now);
                    $handled[] = $id; if (!empty($d['items'][$i]['slack_ts'])) $ticks[] = (string)$d['items'][$i]['slack_ts'];
                }
                continue;
            }
            $s = isset($st[$id]) && is_array($st[$id]) ? $st[$id] : array();
            $s['due'] = $due; $s['by'] = $by; $s['at'] = $now;
            if ($what === 'noans') { $s['tries'] = (int)($s['tries'] ?? 0) + 1; $s['last'] = gmdate('c', $now); }
            if ($isFu && isset($fuBy[$id])) $s['snap'] = $fuBy[$id];
            $st[$id] = $s;
        }
        if (!$before) return array('__result' => array('n' => 0));
        foreach ($st as $k => $s) if ((int)($s['at'] ?? 0) < $now - CALLS_KEEP_DAYS * 86400 && (!isset($s['due']) || $s['due'] < calls_day($now - CALLS_KEEP_DAYS * 86400))) unset($st[$k]);
        foreach ($un as $k => $u) if ((int)($u['at'] ?? 0) < $now - 600) unset($un[$k]);
        $un = array_slice($un, -19, null, true);
        $un['u' . $token] = array('at' => $now, 'before' => $before, 'items' => $handled);
        $d['checkpoints']['calls'] = $st; $d['checkpoints']['calls_undo'] = $un;
        return array('__data' => $d, '__result' => array('n' => count($before), 'ticks' => $ticks));
    });
    if (!$ok) return $bad('The list was busy - press it again.');
    if (empty($res['n'])) return $bad('Somebody has already dealt with that one.');
    return array('ok' => true, 'error' => '', 'token' => $token, 'closed' => $res['ticks'], 'due' => $due);
}
/* -> array(ok, error, opened: Slack timestamps to untick) */
function calls_undo($token, $now) {
    $token = preg_replace('/[^a-f0-9]/', '', (string)$token);
    list($ok, $res) = comms_locked(function ($d) use ($token, $now) {
        $u = $d['checkpoints']['calls_undo']['u' . $token] ?? null;
        if (!is_array($u) || (int)$u['at'] < $now - 600) return array('__result' => null);
        foreach ((array)$u['before'] as $id => $s) {
            $cur = $d['checkpoints']['calls'][$id] ?? array();
            if (!empty($cur['notes'])) { $s = is_array($s) ? $s : array('at' => $now, 'snap' => $cur['snap'] ?? null); $s['notes'] = $cur['notes']; }   // a note written since is kept
            if ($s === null) unset($d['checkpoints']['calls'][$id]); else $d['checkpoints']['calls'][$id] = $s; }
        $ts = array();
        foreach ($d['items'] as $i => $it) if (in_array($it['id'], (array)$u['items'], true) && ($it['handled_by'] ?? '') === 'portal') {
            $d['items'][$i]['handled'] = false; $d['items'][$i]['handled_by'] = ''; $d['items'][$i]['handled_at'] = '';
            if (!empty($it['slack_ts'])) $ts[] = (string)$it['slack_ts'];
        }
        unset($d['checkpoints']['calls_undo']['u' . $token]);
        return array('__data' => $d, '__result' => $ts);
    });
    if (!$ok) return array('ok' => false, 'error' => 'The list was busy - press Undo again.', 'opened' => array());
    if ($res === null) return array('ok' => false, 'error' => 'Too late to undo that one.', 'opened' => array());
    return array('ok' => true, 'error' => '', 'opened' => $res);
}

/* ---------------- notes on a calendar follow-up ----------------
   $key '' = add $text; else change that note, or remove it ($text === null). -> array(ok, error, say) */
function calls_note($id, $key, $text, $by, $fu, $now) {
    $bad = function ($e) { return array('ok' => false, 'error' => $e, 'say' => ''); };
    if (!calls_id_ok($id) || strpos($id, 'fu:') !== 0) return $bad('Which follow-up? Reload and try again.');
    if ($text !== null) {
        $text = mb_substr(trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', '', (string)$text)), 0, 1000);
        if ($text === '') return $bad('Type the note first.');
    } elseif ($key === '') return $bad('Which note? Reload and try again.');
    $snap = null;
    foreach ((array)$fu as $f) if ('fu:' . $f['id'] === $id) $snap = $f;
    list($ok, $res) = comms_locked(function ($d) use ($id, $key, $text, $by, $snap, $now) {
        $s = $d['checkpoints']['calls'][$id] ?? null;
        if (!is_array($s)) { if (!$snap) return array('__result' => 'gone'); $s = array(); }
        $n = isset($s['notes']) && is_array($s['notes']) ? array_values($s['notes']) : array();
        $hit = $key === '';
        if ($hit) $n[] = array('by' => (string)$by, 'src' => 'portal', 'at' => gmdate('c', $now), 'text' => $text, 'nid' => comms_note_nid());
        else foreach ($n as $j => $nt) if (comms_note_key($nt) === $key) {
            $hit = true;
            if ($text === null) array_splice($n, $j, 1);
            else { $n[$j]['text'] = $text; $n[$j]['edited'] = gmdate('c', $now); $n[$j]['edited_by'] = (string)$by; }
            break;
        }
        if (!$hit) return array('__result' => 'gone');
        $s['notes'] = array_slice($n, -30);
        if (empty($s['done'])) $s['at'] = $now;
        if ($snap) $s['snap'] = $snap;
        $d['checkpoints']['calls'][$id] = $s;
        return array('__data' => $d, '__result' => 'ok');
    });
    if (!$ok) return $bad('The list was busy - try again.');
    if ($res !== 'ok') return $bad('That note has gone - reload.');
    return array('ok' => true, 'error' => '', 'say' => $key === '' ? 'Note saved.' : ($text === null ? 'Note deleted.' : 'Note changed.'));
}

/* ---------------- what was said before ----------------
   Every note in the store by who it is about: 'p<number>' | 'm<address>' => list of array(source id, note). Somebody who
   rings again shows what was noted last time. */
function calls_note_index($items, $state) {
    $ix = array();
    $put = function ($id, $n, $mail, $notes) use (&$ix) {
        $pk = calls_phone_key($n); $mail = strtolower(trim((string)$mail));
        foreach ((array)$notes as $nt) {
            if ($pk !== '') $ix['p' . $pk][] = array($id, $nt);
            if ($mail !== '') $ix['m' . $mail][] = array($id, $nt);
        }
    };
    foreach ((array)$items as $it) if (is_array($it) && !empty($it['notes'])) $put((string)$it['id'], $it['number'] ?? '', $it['lead']['email'] ?? ($it['mail']['from'] ?? ''), $it['notes']);
    foreach ((array)$state as $id => $s) if (is_array($s) && !empty($s['notes'])) $put((string)$id, $s['snap']['n'] ?? '', '', $s['notes']);
    return $ix;
}

/* ---------------- finished lately ----------------
   Who came off the list in the last CALLS_OLD_DAYS days, newest first, one row per person, with the notes - so a note
   written while ringing somebody can still be found. */
function calls_finished($items, $names, $key, $state, $now, $max = 60) {
    $cut = $now - CALLS_OLD_DAYS * 86400; $raw = array(); $rows = array();
    foreach ((array)$items as $it) {
        if (!is_array($it) || !in_array($it['type'] ?? '', array('web', 'voicemail'), true) || empty($it['handled'])) continue;
        if (in_array($it['handled_by'] ?? '', array('blocked', 'sales pitch'), true) || (int)strtotime((string)($it['handled_at'] ?? '')) < $cut) continue;
        $raw[(string)$it['id']] = $it;
    }
    $b = $raw ? comms_board(array_values($raw), $names, $key, $now, COMMS_MAX_ITEMS) : array('webs' => array(), 'vms' => array());
    foreach (array('webs', 'vms') as $g) foreach ($b[$g] as $x) if (isset($raw[$x['id']])) {
        $need = $g === 'vms' ? 'Left a voicemail' : (string)(($x['brief']['need'] ?? '') ?: (($x['topic'] ?? '') ?: ($x['label'] ?? '')));
        $rows[] = array('at' => (int)strtotime((string)$raw[$x['id']]['handled_at']), 'who' => (string)($x['who'] ?? ''), 'n' => (string)$x['n'], 'email' => (string)($x['email'] ?? ''),
            'need' => $need, 'how' => '', 'by' => '', 'notes' => $x['notes']);
    }
    foreach ((array)$state as $id => $s) if (is_array($s) && !empty($s['done']) && !empty($s['snap']) && (int)($s['at'] ?? 0) >= $cut)
        $rows[] = array('at' => (int)$s['at'], 'who' => (string)($s['snap']['who'] ?? ''), 'n' => !empty($s['snap']['n']) ? '+44' . substr((string)$s['snap']['n'], 1) : '', 'email' => '',
            'need' => (string)($s['snap']['title'] ?? ''), 'how' => (string)$s['done'], 'by' => (string)($s['by'] ?? ''), 'notes' => comms_notes_out((array)($s['notes'] ?? array()), (string)$id));
    usort($rows, function ($a, $b) { return $b['at'] - $a['at']; });
    $out = array(); $seen = array();
    foreach ($rows as $r) {
        $pk = calls_phone_key($r['n']); $k = $pk !== '' ? 'p' . $pk : ($r['email'] !== '' ? 'm' . strtolower($r['email']) : '');
        if ($k !== '' && isset($seen[$k])) {
            $i = $seen[$k]; $out[$i]['notes'] = array_merge($out[$i]['notes'], $r['notes']);
            foreach (array('who', 'how', 'by', 'email') as $f) if ($out[$i][$f] === '') $out[$i][$f] = $r[$f];
            continue;
        }
        if (count($out) >= $max) continue;
        if ($k !== '') $seen[$k] = count($out);
        $out[] = $r;
    }
    foreach ($out as $i => $r) {
        usort($r['notes'], function ($a, $b) { return strcmp($a['at'], $b['at']); });
        $out[$i]['notes'] = array_slice($r['notes'], -6); $out[$i]['at'] = gmdate('c', $r['at']);
    }
    return $out;
}

/* ---------------- everything the card needs ----------------
   $snap: the inbox as comms-api.php read it (items, calls); $names: the same name map the inbox uses; $f: fu_load()'s answer. */
function calls_payload($snap, $names, $key, $f, $now = null) {
    $now = $now === null ? time() : (int)$now;
    $open = array(); $texts = array();
    foreach ((array)$snap['items'] as $it) {
        if (!is_array($it)) continue;
        $t = $it['type'] ?? '';
        if (($t === 'web' || $t === 'voicemail') && empty($it['handled'])) $open[] = $it;
        elseif ($t === 'sms_in') $texts[] = $it;
    }
    $b = comms_board(array_merge($open, $texts), $names, $key, $now, COMMS_MAX_ITEMS);
    $r = calls_build($b['webs'], $b['vms'], $b['texts'], $f['items'], $snap['calls'] ?? array(), $now);
    $ix = calls_note_index($snap['items'], $snap['calls'] ?? array());
    foreach ($r['people'] as $i => $p) {
        $e = array(); $pk = calls_phone_key($p['n']);
        foreach (array($pk !== '' ? 'p' . $pk : '', $p['email'] !== '' ? 'm' . strtolower($p['email']) : '') as $k) foreach ($ix[$k] ?? array() as $x)
            if (!in_array($x[0], $p['ids'], true)) $e[$x[0] . '|' . comms_note_key($x[1])] = array('by' => (string)($x[1]['by'] ?? ''), 'src' => (string)($x[1]['src'] ?? ''), 'at' => (string)($x[1]['at'] ?? ''), 'text' => mb_substr((string)($x[1]['text'] ?? ''), 0, 1000));
        usort($e, function ($a, $b) { return strcmp($a['at'], $b['at']); });
        $r['people'][$i]['before'] = array_slice($e, -4);
    }
    $r['done'] = calls_finished($snap['items'], $names, $key, $snap['calls'] ?? array(), $now);
    $r['cal'] = array('configured' => !empty($f['configured']), 'at' => (int)$f['at'], 'error' => (string)$f['error']);
    return $r;
}
