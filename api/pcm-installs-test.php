<?php
/*
 * pcm-geoip-lib.php + pcm-installs-lib.php tests. CLI only:  C:\tools\php\php.exe api/pcm-installs-test.php
 * The country lookups use the REAL tables (api/geoip/*.bin); the install store is a temp file.
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
error_reporting(E_ALL);
$fails = 0;
function check($ok, $what, $detail = '') { global $fails; echo ($ok ? "  PASS  " : "  FAIL  ") . $what . ($ok ? '' : "  [" . $detail . "]") . "\n"; if (!$ok) $fails++; }
$GLOBALS['PCM_INSTALLS_FILE'] = sys_get_temp_dir() . '/pcm-installs-test-' . getmypid() . '.json';
require __DIR__ . '/pcm-installs-lib.php';
$F = $GLOBALS['PCM_INSTALLS_FILE'];
@unlink($F); @unlink($F . '.lock');

echo "A  country lookups on the real tables\n";
check(geo_cc('86.163.78.248') === 'GB', 'a BT broadband address (from the access log) -> GB', geo_cc('86.163.78.248'));
check(geo_cc('8.8.8.8') === 'US', '8.8.8.8 -> US', geo_cc('8.8.8.8'));
check(geo_cc('1.0.0.1') === 'AU', '1.0.0.1 -> AU (the table\'s first real range)', geo_cc('1.0.0.1'));
check(geo_cc('2a00:23c5:1234::1') === 'GB', 'a BT IPv6 address -> GB', geo_cc('2a00:23c5:1234::1'));
check(geo_cc('::ffff:86.163.78.248') === 'GB', 'IPv4 inside IPv6 is looked up as IPv4', geo_cc('::ffff:86.163.78.248'));
check(geo_cc('127.0.0.1') === '' && geo_cc('10.1.2.3') === '' && geo_cc('192.168.0.1') === '', 'loopback and private addresses -> not known', geo_cc('10.1.2.3'));
check(geo_cc('') === '' && geo_cc('not an ip') === '' && geo_cc('999.1.1.1') === '', 'nonsense -> not known');
check(geo_cc('255.255.255.255') === '' && geo_cc('0.0.0.1') === '', 'the very ends of the IPv4 space');
check(geo_cc('8.8.8.8', __DIR__ . '/no-such-dir') === '', 'no tables -> not known, never an error');

echo "B  noting installs\n";
$T = gmmktime(10, 0, 0, 10, 1, 2026); $DAY = '2026-10-01';
check(inst_note('a1b2c3d4e5f6', 30, true, false, false, '86.163.78.248', $T) === 'new', 'a new unlinked install');
check(inst_note('a1b2c3d4e5f6', 30, true, false, false, '86.163.78.248', $T + 3600) === 'same', 'its next check-in the same day: nothing written');
check(inst_note('a1b2c3d4e5f6', 31, true, false, false, '86.163.78.248', $T + 7200) === 'updated', 'a new version the same day: noted');
check(inst_note('ffff0000aaaa', 30, false, true, true, '8.8.8.8', $T) === 'new', 'a plan customer\'s PC in the US');
check(inst_note('0000111122223333', 29, false, true, false, '2a00:23c5:1234::1', $T) === 'new', 'a linked free PC on IPv6');
check(inst_note('xyz', 30, false, false, false, '8.8.8.8', $T) === '' && inst_note('', 30, false, false, false, '', $T) === '', 'no usable machine id: ignored');
$d = json_decode(file_get_contents($F), true);
$e = $d['m'][substr(sha1('365inst|a1b2c3d4e5f6'), 0, 16)];
check($e['f'] === $DAY && $e['l'] === $DAY && $e['v'] === 31 && $e['w'] === 1 && $e['c'] === 'GB' && $e['k'] === 0 && $e['p'] === 0, 'what is kept: first/last day, version, Win10, country, linked, plan', json_encode($e));
check(!isset($d['m']['a1b2c3d4e5f6']) && strpos(file_get_contents($F), '86.163') === false && strpos(file_get_contents($F), 'a1b2c3d4e5f6') === false, 'never the address, never the raw machine id');
check(inst_note('a1b2c3d4e5f6', 31, true, true, false, '86.163.78.248', $T + 86400) === 'updated', 'the next day, linked: updated');
$lk = fopen($F . '.lock', 'c'); flock($lk, LOCK_EX);
check(inst_note('9999aaaa8888', 30, false, false, false, '8.8.8.8', $T) === 'busy', 'another write under way: skipped, not blocked');
flock($lk, LOCK_UN); fclose($lk);
check(count(glob($F . '.*.tmp')) === 0, 'no temp files left');

echo "C  the figures\n";
@unlink($F);
$N = gmmktime(12, 0, 0, 10, 1, 2026);
$plan = array(
    array('aaaa0001', 30, 1, 0, 0, '86.163.78.248', 0), array('aaaa0002', 30, 0, 0, 0, '86.163.78.248', 2), array('aaaa0003', 29, 1, 0, 0, '8.8.8.8', 10),
    array('aaaa0004', 30, 0, 1, 0, '86.163.78.248', 1), array('aaaa0005', 30, 0, 1, 1, '86.163.78.248', 3), array('aaaa0006', 28, 0, 0, 0, '8.8.8.8', 40),
);
foreach ($plan as $x) inst_note($x[0], $x[1], (bool)$x[2], (bool)$x[3], (bool)$x[4], $x[5], $N - $x[6] * 86400);
// aaaa0006 first seen 40 days ago and again 20 days ago (so it is not "new" and not active in 7 days)
inst_note('aaaa0006', 28, false, false, false, '8.8.8.8', $N - 20 * 86400);
$d = json_decode(file_get_contents($F), true);
$s = inst_stats($d, 'free', $N);
check($s['total'] === 5 && $s['plan'] === 1 && $s['linked'] === 1 && $s['unlinked'] === 4, 'free = everyone not on a plan (5); the whole picture still counts the plan PC', json_encode(array($s['total'], $s['plan'], $s['linked'], $s['unlinked'])));
check($s['active7'] === 3 && $s['active30'] === 5 && $s['new7'] === 3 && $s['new30'] === 4 && $s['newToday'] === 1, 'active in 7 / 30 days, new in 7 / 30 days, new today', json_encode(array($s['active7'], $s['active30'], $s['new7'], $s['new30'], $s['newToday'])));
$cc = array(); foreach ($s['countries'] as $c) $cc[$c['k']] = $c;
check($cc['GB']['n'] === 3 && $cc['US']['n'] === 2 && $cc['GB']['a7'] === 3 && $cc['US']['a7'] === 0 && $s['countries'][0]['k'] === 'GB', 'by country, busiest first, with how many were active this week', json_encode($s['countries']));
check($s['w10'] === 2 && $s['versions'][0]['k'] === 30, 'Windows 10 count; newest version first', json_encode($s['versions']));
check(count($s['daily']) === 30 && $s['daily'][29]['d'] === '2026-10-01' && $s['daily'][29]['n'] === 1 && $s['daily'][27]['n'] === 1, '30 days of new installs, today last', json_encode(array_slice($s['daily'], -4)));
check(inst_stats($d, 'unlinked', $N)['total'] === 4 && inst_stats($d, 'plan', $N)['total'] === 1 && inst_stats($d, 'all', $N)['total'] === 6, 'the other views: unlinked 4, plan 1, all 6');
check(inst_stats(array(), 'free', $N)['total'] === 0 && inst_stats(array(), 'free', $N)['since'] === '', 'an empty store answers zeros');
// a year unseen: dropped at the next write
inst_note('bbbb0001', 30, false, false, false, '8.8.8.8', $N - 400 * 86400);
inst_note('bbbb0002', 30, false, false, false, '8.8.8.8', $N);
check(!isset(json_decode(file_get_contents($F), true)['m'][substr(sha1('365inst|bbbb0001'), 0, 16)]), 'an install not seen for a year is dropped');

echo "E  still using it, ran once, too soon to tell (7 Oct 2026)\n";
@unlink($F);
$N = gmmktime(12, 0, 0, 10, 10, 2026);
inst_note('cccc0001', 35, false, false, false, '86.163.78.248', $N - 5 * 86400);   // first seen 5 days ago...
inst_note('cccc0001', 35, false, false, false, '86.163.78.248', $N - 1 * 86400);   // ...and again yesterday: still using it
inst_note('cccc0002', 35, false, false, false, '8.8.8.8', $N - 5 * 86400);         // one day only, 5 days ago: ran once
inst_note('cccc0003', 30, false, false, false, '8.8.8.8', $N - 2 * 86400);         // one day only, exactly 2 days ago: ran once
inst_note('cccc0004', 35, false, false, false, '86.163.78.248', $N - 1 * 86400);   // first seen yesterday: too soon
inst_note('cccc0005', 35, false, false, false, '86.163.78.248', $N);               // first seen today: too soon
inst_note('cccc0006', 35, false, false, false, '86.163.78.248', $N - 3 * 86400);
inst_note('cccc0006', 35, false, false, false, '86.163.78.248', $N - 3 * 86400 + 7200);   // twice the SAME day: still one day
$s = inst_stats(json_decode(file_get_contents($F), true), 'free', $N);
check($s['kept'] === 1 && $s['once'] === 3 && $s['soon'] === 2 && $s['total'] === 6 && $s['stopped'] === 0, 'still using it 1 / ran once 3 / too soon 2 (twice in one day is still one day)', json_encode(array($s['kept'], $s['once'], $s['soon'], $s['total'])));
$cc = array(); foreach ($s['countries'] as $c) $cc[$c['k']] = $c;
check($cc['GB']['kept'] === 1 && $cc['US']['kept'] === 0 && $cc['GB']['n'] === 4 && $cc['US']['n'] === 2, 'by country: how many are still using it', json_encode($s['countries']));
// 8 Oct 2026: still using it needs to have been seen this week; days used are counted
inst_note('cccc0007', 30, false, false, false, '86.163.78.248', $N - 12 * 86400);
inst_note('cccc0007', 30, false, false, false, '86.163.78.248', $N - 10 * 86400);   // two days, then nothing for 10 days: stopped
foreach (array(6, 4, 2, 0) as $ago) inst_note('cccc0008', 35, false, false, false, '86.163.78.248', $N - $ago * 86400);   // four days this week
inst_note('cccc0008', 35, false, false, false, '86.163.78.248', $N + 3600);   // twice today: still four days
$d = json_decode(file_get_contents($F), true);
$s = inst_stats($d, 'free', $N);
check($s['stopped'] === 1 && $s['kept'] === 2 && $s['days3'] === 1 && $s['once'] === 3, 'used on two days then not for a week: stopped, not still using it; four days this week: used on 3+ days', json_encode(array($s['stopped'], $s['kept'], $s['days3'], $s['once'])));
check($d['m'][substr(sha1('365inst|cccc0008'), 0, 16)]['n'] === 4 && $d['m'][substr(sha1('365inst|cccc0001'), 0, 16)]['n'] === 2 && $d['m'][substr(sha1('365inst|cccc0002'), 0, 16)]['n'] === 1, 'days used: counted once a day', json_encode($d['m'][substr(sha1('365inst|cccc0008'), 0, 16)]));
// a copy noted before 8 Oct (no day count): first/last tell whether it was used on one day or more
$d['m']['oldoldoldoldold1'] = array('v' => 30, 'w' => 0, 'k' => 0, 'p' => 0, 'f' => gmdate('Y-m-d', $N - 5 * 86400), 'l' => gmdate('Y-m-d', $N - 3 * 86400), 'c' => 'GB');
file_put_contents($F, json_encode($d));
$s = inst_stats($d, 'free', $N);
check($s['kept'] === 3 && $s['days3'] === 1, 'an older entry with no day count counts as two days', json_encode(array($s['kept'], $s['days3'])));
inst_note('9e9e9e9e9e9e', 30, false, false, false, '86.163.78.248', $N - 3 * 86400);
$d = json_decode(file_get_contents($F), true); $k9 = substr(sha1('365inst|9e9e9e9e9e9e'), 0, 16); unset($d['m'][$k9]['n']); file_put_contents($F, json_encode($d));
inst_note('9e9e9e9e9e9e', 30, false, false, false, '86.163.78.248', $N);
check(json_decode(file_get_contents($F), true)['m'][$k9]['n'] === 2, 'an older entry (one day, no count) used again: two days');

echo "F  our own PCs (7 Oct 2026)\n";
@unlink($F);
$N = gmmktime(12, 0, 0, 10, 10, 2026);
check(inst_net('86.163.78.248') === '86.163.78.248' && inst_net('::ffff:86.163.78.248') === '86.163.78.248' && inst_net('2a00:23c5:1234:5678:aaaa::1') === inst_net('2a00:23c5:1234:5678:bbbb::9')
    && inst_net('2a00:23c5:1234:5678::1') !== inst_net('2a00:23c5:1234:9999::1') && inst_net('nonsense') === '', 'a connection: IPv4 as it is; IPv6 by its /64 (every device in a home shares it)');
inst_note('dddd0001', 35, false, false, false, '81.2.69.160', $N - 3 * 86400);   // Steve's test PC, at home
inst_note('dddd0002', 35, false, false, false, '8.8.8.8', $N - 3 * 86400);       // a stranger
check(inst_mark_ours('81.2.69.160', 'Steve', false, $N) === false, 'unmarking a connection nobody marked: nothing written');
check(inst_mark_ours('81.2.69.160', 'Steve', true, $N - 2 * 86400) === true, 'Steve marks his home connection as ours');
$raw = file_get_contents($F); $d = json_decode($raw, true);
check(strpos($raw, '81.2.69.160') === false && count($d['ours']) === 1 && strlen($d['salt']) === 16 && current($d['ours'])['by'] === 'Steve', 'kept as a salted one-way hash - never the address', $raw);
check(inst_is_ours($d, '81.2.69.160', $N) && !inst_is_ours($d, '81.2.69.161', $N) && !inst_is_ours($d, '8.8.8.8', $N), 'that connection, and only that one, is ours');
inst_note('dddd0001', 35, false, false, false, '81.2.69.160', $N - 2 * 86400 + 3600);   // its next check-in
$d = json_decode(file_get_contents($F), true);
$s = inst_stats($d, 'free', $N);
check($s['ours'] === 1 && $s['total'] === 1 && $s['kept'] === 0 && $s['once'] === 1 && $s['countries'][0]['k'] === 'US', 'from its next check-in, Steve\'s PC is left out of every figure and counted on its own', json_encode(array($s['ours'], $s['total'], $s['kept'], $s['once'])));
check(inst_stats($d, 'all', $N)['ours'] === 1 && inst_stats($d, 'all', $N)['unlinked'] === 1, 'left out of the whole picture too');
check(inst_note('dddd0001', 35, false, false, false, '81.2.69.160', $N - 2 * 86400 + 7200) === 'same', 'its later check-ins that day: nothing written');
inst_note('eeee0001', 30, false, true, false, '81.2.69.160', $N - 1 * 86400);     // a customer's PC on Steve's bench
inst_note('eeee0001', 30, false, true, false, '86.163.78.248', $N);               // ...collected and back home the next day
$s = inst_stats(json_decode(file_get_contents($F), true), 'free', $N);
check($s['ours'] === 1 && $s['total'] === 2 && $s['kept'] === 1, 'a customer\'s PC on our bench counts as ours only while it is here', json_encode(array($s['ours'], $s['total'], $s['kept'])));
$info = inst_ours_info(json_decode(file_get_contents($F), true), '81.2.69.160', $N);
check($info['nets'] === 1 && $info['here'] === true && $info['hereBy'] === 'Steve' && $info['hereSince'] === '2026-10-08' && inst_ours_info(json_decode(file_get_contents($F), true), '8.8.8.8', $N)['here'] === false, 'the card can say this connection is marked, by whom and since when', json_encode($info));
check(inst_mark_ours('81.2.69.160', '', true, $N, true) === true && json_decode(file_get_contents($F), true)['ours'][inst_ours_key(json_decode(file_get_contents($F), true), '81.2.69.160')]['at'] === $N
    && inst_mark_ours('81.2.69.160', '', true, $N + 3600, true) === false && inst_mark_ours('8.8.8.8', '', true, $N, true) === false, 'opening the card from it re-confirms it, at most once a day; never marks a new one');
$d = json_decode(file_get_contents($F), true);
check(!inst_is_ours($d, '81.2.69.160', $N + (INST_OURS_DAYS + 1) * 86400), 'a connection nobody re-confirms for ' . INST_OURS_DAYS . ' days stops counting');
check(inst_mark_ours('81.2.69.160', 'Steve', false, $N) === true && !inst_is_ours(json_decode(file_get_contents($F), true), '81.2.69.160', $N), 'unmarked: it is ours no more');
inst_note('dddd0001', 35, false, false, false, '81.2.69.160', $N);
check(inst_stats(json_decode(file_get_contents($F), true), 'free', $N)['ours'] === 0, '...and Steve\'s PC counts again from its next check-in');
check(inst_mark_ours('nonsense', 'Steve', true, $N) === false, 'no usable address: nothing marked');
file_put_contents($F, '{broken');
check(inst_mark_ours('81.2.69.160', 'Steve', true, $N) === false && file_get_contents($F) === '{broken', 'an unreadable store is never overwritten by a mark');
@unlink($F);

echo "G  one PC, two copies: a plan customer's login and someone else's, not signed in (29 Oct 2026)\n";
@unlink($F);
$Q = gmmktime(9, 0, 0, 10, 29, 2026); $QD = '2026-10-29';
$hid = substr(sha1('365inst|9e0354f4f02b'), 0, 16);
check(inst_note('9e0354f4f02b', 45, false, true, true, '86.163.78.248', $Q) === 'new', 'her copy, signed in to her plan (build 45)');
check(inst_note('9e0354f4f02b', 46, false, false, false, '86.163.78.248', $Q + 600) === 'updated', 'his copy checks in, not signed in (build 46): noted once');
$d = json_decode(file_get_contents($F), true); $e = $d['m'][$hid];
check($e['p'] === 1 && $e['k'] === 1 && $e['v'] === 45 && $e['x'] === $QD && $e['xv'] === 46 && $e['ka'] === $QD, 'the PC stays on her plan, at her version; the other copy is noted (x, xv)', json_encode($e));
$s = inst_stats($d, 'free', $Q + 600);
check($s['total'] === 0 && $s['plan'] === 1 && $s['extra'] === 1, 'so the "not on a plan" figure does not go up; the plan PC is flagged as having someone else on it', json_encode(array($s['total'], $s['plan'], $s['extra'])));
// the hour-by-hour flip that bounced 183/184/183: none of these change anything, and nothing more is written
$writes = 0;
foreach (array(array(45, true), array(46, false), array(45, true), array(46, false)) as $i => $c)
    if (inst_note('9e0354f4f02b', $c[0], false, $c[1], $c[1], '86.163.78.248', $Q + 3600 * ($i + 1)) !== 'same') $writes++;
$d = json_decode(file_get_contents($F), true);
check($writes === 0 && inst_stats($d, 'free', $Q + 5 * 3600)['total'] === 0 && inst_stats($d, 'all', $Q + 5 * 3600)['plan'] === 1, 'her copy and his, taking turns all day: the figures never move and nothing more is written', 'writes=' . $writes);
check(inst_rows($d, 'plan', array(), $Q)[0]['x'] === $QD, 'the plan list carries the day the other copy was seen');
// the next day only his copy runs: still her plan PC (within INST_KEY_DAYS of her last signed-in check-in)
inst_note('9e0354f4f02b', 46, false, false, false, '86.163.78.248', $Q + 86400);
$e = json_decode(file_get_contents($F), true)['m'][$hid];
check($e['p'] === 1 && $e['x'] === '2026-10-30' && $e['n'] === 2, 'a day when only his copy runs: still her plan PC, and it counts as a day used', json_encode($e));
// her plan ends: a KEYED check-in is always believed
inst_note('9e0354f4f02b', 45, false, true, false, '86.163.78.248', $Q + 2 * 86400);
$e = json_decode(file_get_contents($F), true)['m'][$hid];
check($e['p'] === 0 && $e['k'] === 1, 'a signed-in check-in that says the plan has ended is believed at once', json_encode($e));
// nobody signed in for longer than INST_KEY_DAYS: the copy that is left is what the PC is
inst_note('9e0354f4f02b', 46, false, false, false, '86.163.78.248', $Q + (2 + INST_KEY_DAYS + 1) * 86400);
$e = json_decode(file_get_contents($F), true)['m'][$hid];
check($e['k'] === 0 && $e['p'] === 0 && $e['v'] === 46, 'no signed-in check-in for over ' . INST_KEY_DAYS . ' days: the PC counts as not signed in', json_encode($e));
// an ordinary free PC, never signed in, is unaffected
inst_note('aaaa5555bbbb', 45, false, false, false, '8.8.8.8', $Q); inst_note('aaaa5555bbbb', 46, false, false, false, '8.8.8.8', $Q + 3600);
$e = json_decode(file_get_contents($F), true)['m'][substr(sha1('365inst|aaaa5555bbbb'), 0, 16)];
check($e['v'] === 46 && !isset($e['x']) && $e['ka'] === '', 'a free PC that updates: just a new version, never "someone else"', json_encode($e));
// rows written before 29 Oct (no ka): a linked one starts from its last day seen
@unlink($F);
file_put_contents($F, json_encode(array('v' => 1, 'since' => '2026-10-01', 'm' => array($hid => array('v' => 45, 'w' => 0, 'k' => 1, 'p' => 1, 'o' => 0, 'f' => '2026-10-05', 'l' => '2026-10-28', 'c' => 'GB', 'n' => 9)))));
inst_note('9e0354f4f02b', 46, false, false, false, '86.163.78.248', $Q);
$e = json_decode(file_get_contents($F), true)['m'][$hid];
check($e['p'] === 1 && $e['ka'] === '2026-10-28' && $e['x'] === $QD, 'an older plan row (no ka yet) keeps its plan through the other copy', json_encode($e));
// the staff list names the PC from the customer records
$db = array('customers' => array('K1' => array('name' => 'Example Customer', 'tier' => 'pro', 'machines' => array('9e0354f4f02b' => array('name' => 'DESKTOP-EXAMPLE')))));
$x = inst_extra_people(json_decode(file_get_contents($F), true), $db, $Q);
check(count($x) === 1 && $x[0]['cust'] === 'Example Customer' && $x[0]['pc'] === 'DESKTOP-EXAMPLE' && $x[0]['plan'] === true && $x[0]['x'] === $QD, 'the staff list: customer, PC name, on a plan, the day the other copy was seen', json_encode($x));
check(inst_extra_people(json_decode(file_get_contents($F), true), $db, $Q + 8 * 86400) === array(), '...and it drops off after a week with no sign of the other copy');
@unlink($F);

echo "H  how the free months are going (29 Oct 2026)\n";
$N = gmmktime(12, 0, 0, 11, 20, 2026); $DY = function ($s) use ($N) { return gmdate('Y-m-d', $N + $s * 86400); };
$TD = array('m' => array(
    'aaaaaaaaaaaaaaa1' => array('c' => 'GB', 'f' => $DY(-20), 'l' => $DY(0)),                    // in its month, ends in 5 days
    'aaaaaaaaaaaaaaa2' => array('c' => 'GB', 'f' => $DY(-40), 'l' => $DY(-1)),                   // ended 5 days ago, still using it
    'aaaaaaaaaaaaaaa3' => array('c' => 'JE', 'f' => $DY(-40), 'l' => $DY(-16)),                  // ended, not seen since (Jersey = UK)
    'aaaaaaaaaaaaaaa4' => array('c' => 'GB', 'f' => $DY(-20), 'l' => $DY(0), 'k' => 1),          // linked to a customer mid-month
    'aaaaaaaaaaaaaaa5' => array('c' => 'US', 'f' => $DY(-40), 'l' => $DY(0)),                    // bought an Unlock key
    'aaaaaaaaaaaaaaa6' => array('c' => 'US', 'f' => $DY(-3), 'l' => $DY(-3)),                    // never reached the PC
    'aaaaaaaaaaaaaaa7' => array('c' => 'DE', 'f' => $DY(-40), 'l' => $DY(0), 'o' => 1),          // one of ours
    'aaaaaaaaaaaaaaa8' => array('c' => 'GB', 'f' => $DY(-40), 'l' => $DY(-1), 'p' => 1),         // on a plan, month over
    'aaaaaaaaaaaaaaa9' => array('c' => 'FR', 'f' => $DY(-20), 'l' => $DY(-1)),                   // switched off by staff
));
$tr = function ($until, $got = 1, $state = 'has_it') use ($N) { return array('state' => $state, 'until' => $N + $until * 86400, 'got' => $got ? $N - 9 * 86400 : 0); };
$TT = array('aaaaaaaaaaaaaaa1' => $tr(5) + array('ext' => $N - 2 * 86400), 'aaaaaaaaaaaaaaa2' => $tr(-5, 1, 'ended') + array('ext' => $N - 13 * 86400), 'aaaaaaaaaaaaaaa3' => $tr(-15, 1, 'ended') + array('ctl' => $N - 16 * 86400),
    'aaaaaaaaaaaaaaa4' => $tr(9), 'aaaaaaaaaaaaaaa5' => $tr(-2, 1, 'ended'), 'aaaaaaaaaaaaaaa6' => $tr(27, 0, 'waiting'),
    'aaaaaaaaaaaaaaa7' => $tr(-1, 1, 'ended'), 'aaaaaaaaaaaaaaa8' => $tr(-3, 1, 'ended'), 'aaaaaaaaaaaaaaa9' => $tr(12, 1, 'off'),
    'aaaaaaaaaaaaaaaa' => $tr(-1, 1, 'ended'));   // its install has dropped out of the store: counted abroad (country unknown)
$TS = inst_trial_summary($TD, $TT, array('aaaaaaaaaaaaaaa5' => array('provider' => 'paypal', 'at' => $N)), $N);
check($TS['given'] === 9 && $TS['not_reached'] === 1, 'given 9 (our own PC left out); 1 never reached its PC', json_encode($TS));
$A = $TS['all'];
check($A['had'] === 8 && $A['plan'] === 2 && $A['bought'] === 1 && $A['running'] === 1, 'had it 8: 2 went on a plan or linked (one mid-month), 1 bought, 1 still in its month', json_encode($A));
check($A['ended'] === 6 && $A['free'] === 1 && $A['stopped'] === 3, 'ended 6 (staff switching one off counts as ended): 1 kept the free version, 3 stopped', json_encode($A));
check($A['decided'] === 7 && $A['rate'] === 43, 'decided = ended + paid early = 7; paid 3 of 7 = 43%', json_encode($A));
check($TS['uk']['had'] === 5 && $TS['uk']['plan'] === 2 && $TS['uk']['free'] === 1 && $TS['uk']['stopped'] === 1 && $TS['uk']['rate'] === 50, 'UK (Jersey too): 5 had it, 2 of 4 decided paid = 50%', json_encode($TS['uk']));
check($TS['abroad']['had'] === 3 && $TS['abroad']['bought'] === 1 && $TS['abroad']['stopped'] === 2 && $TS['abroad']['rate'] === 33, 'abroad: 3 had it, 1 bought of 3 = 33%', json_encode($TS['abroad']));
check($TS['next_end'] === $N + 5 * 86400 && $TS['ends7'] === 1, 'the next to end, and how many end in the coming week (a PC that already paid is not waiting to end)');
check($TS['test'] === array('ext' => 2, 'ext_paid' => 0, 'ext_open' => 1, 'ctl' => 1, 'ctl_paid' => 0, 'ctl_open' => 0), 'the extra-week test: 2 given a week (1 still in it), 1 comparison', json_encode($TS['test']));
// 16 Dec 2026: who ran the full service in their month, and the month-end answers
$TT2 = $TT; $TT2['aaaaaaaaaaaaaaa1']['runs'] = 2; $TT2['aaaaaaaaaaaaaaa3']['runs'] = 1; $TT2['aaaaaaaaaaaaaaa3']['why'] = 'price'; $TT2['aaaaaaaaaaaaaaa8']['why'] = 'price'; $TT2['aaaaaaaaaaaaaaaa']['why'] = 'need';
$TW = inst_trial_summary($TD, $TT2, array(), $N);
check($TW['all']['ran'] === 2 && $TS['all']['ran'] === 0 && $TW['all']['ended_ran'] === 1, 'ran a full service: 2 of those who had the month (none before); 1 of them ended unpaid', json_encode($TW['all']));
check($TW['uk']['ran'] + $TW['abroad']['ran'] === 2, 'split UK and abroad');
check($TW['why'] === array('price' => 2, 'need' => 1) && $TS['why'] === array(), 'the answers are counted: price 2, need 1', json_encode($TW['why']));
// 16 Dec 2026: kept free where the key isn't sold - counted apart, not as "in their month"; a PC since linked stays paid
$TT3 = $TT; $TT3['aaaaaaaaaaaaaaa1']['free'] = $N - 86400; $TT3['aaaaaaaaaaaaaaa4']['free'] = $N - 86400;
$TF = inst_trial_summary($TD, $TT3, array(), $N);
check($TF['kept_free'] === 1 && $TF['all']['running'] === 0 && $TF['all']['plan'] === $TS['all']['plan'] && $TS['kept_free'] === 0, 'kept free: 1, no longer "in their month"; the linked one still counts as paid', json_encode($TF));
// 21 Dec 2026: a PC we set up for a customer is not a free month that "went on a plan". Made-up records only.
$G = $N - 9 * 86400;   // when $tr() says each month reached its PC
$mk = function ($iid) { return 'mid-' . $iid; };
$LDB = array('customers' => array(
    'K1' => array('name' => 'Pat Example', 'created' => gmdate('Y-m-d H:i', $G + 6 * 86400), 'machines' => array('m4' => array('activated' => gmdate('Y-m-d H:i', $G + 6 * 86400)))),
    'K2' => array('name' => 'Sam Sample', 'created' => gmdate('Y-m-d', $G - 300 * 86400), 'machines' => array('m8' => array('activated' => (string)($G + 20 * 86400)))),
    'K3' => 'not a record'));
$LT = inst_link_times($LDB);
$i4 = substr(sha1('365inst|m4'), 0, 16); $i8 = substr(sha1('365inst|m8'), 0, 16);
check(count($LT) === 2 && $LT[$i4]['a'] === strtotime(gmdate('Y-m-d H:i', $G + 6 * 86400) . ' UTC') && $LT[$i8]['a'] === $G + 20 * 86400 && $LT[$i8]['n'] === 'Sam Sample', 'sign-in times are read from the customer records (text or a number), keyed like an install', json_encode($LT));
check(inst_when('2026-11-23') === gmmktime(0, 0, 0, 11, 23, 2026) && inst_when('') === 0 && inst_when(7) === 0 && inst_when(null) === 0, 'a date alone is its midnight; nothing or nonsense is "not known"');
// install 4: a stranger first, signed in on day 7 of its month = won. install 8: its customer's record is older than the month = ours
$LK = array('aaaaaaaaaaaaaaa4' => $LT[$i4], 'aaaaaaaaaaaaaaa8' => $LT[$i8]);
$TO = inst_trial_summary($TD, $TT, array('aaaaaaaaaaaaaaa5' => array('provider' => 'paypal', 'at' => $N)), $N, $LK);
check($TO['own'] === 1 && $TO['all']['plan'] === 1 && $TO['all']['had'] === 7 && $TO['uk']['had'] === 4 && $TS['own'] === 0, 'a customer\'s own PC is counted apart and left out of the rest; without the records nothing changes', json_encode($TO));
check($TO['all']['decided'] === 6 && $TO['all']['rate'] === 33 && $TO['won'] === array(array('n' => 'Pat Example', 'd' => 7)), 'the rate is over the PCs that were strangers: 2 of 6; the one that counts is named with its day', json_encode($TO['all']) . json_encode($TO['won']));
// signed in within the first days of the month = we were setting it up, even on a brand-new record
$LK2 = $LK; $LK2['aaaaaaaaaaaaaaa4'] = array('a' => $G + 3600, 'c' => $G + 3600, 'n' => 'Pat Example');
$TO2 = inst_trial_summary($TD, $TT, array(), $N, $LK2);
check($TO2['own'] === 2 && $TO2['all']['plan'] === 0 && $TO2['won'] === array(), 'signed in an hour after the month began: ours, not a conversion', json_encode($TO2));
// signed in, but no record says when: still counted, with no day
$TO3 = inst_trial_summary($TD, $TT, array(), $N, array());
check($TO3['own'] === 0 && $TO3['all']['plan'] === 2 && $TO3['won'][0]['d'] === null, 'no record of the sign-in: it still counts, the day is left blank', json_encode($TO3['won']));
$T0 = inst_trial_summary($TD, array(), array(), $N);
check($T0['given'] === 0 && $T0['all']['rate'] === null && $T0['next_end'] === 0, 'no free months at all: zeros, no rate');

echo "D  the wiring, at source level\n";
$P = (string)file_get_contents(__DIR__ . '/pcm.php');
$i1 = strpos($P, "if (\$action === 'checkin') {"); $i2 = strpos($P, 'inst_note($machine', $i1); $i3 = strpos($P, "if (\$key === '' || !isset(\$db['customers'][\$key])) out(", $i1);
check($i1 !== false && $i2 !== false && $i3 !== false && $i2 < $i3, 'pcm.php notes the install before answering a keyless check-in');
check(strpos($P, "require_once __DIR__ . '/pcm-installs-lib.php';") !== false && strpos($P, 'catch (Throwable $e) { }') !== false, 'included at top level; a failure never stops the check-in');
$H = (string)file_get_contents(__DIR__ . '/../.htaccess');
check(preg_match('/pcm-installs\\\\\.json/', $H) && preg_match('/geoip/', $H) && preg_match('/pcm-installs-lib/', $H), '.htaccess denies the store, the tables and the library');
$E = (string)file_get_contents(__DIR__ . '/pcm-installs.php');
$pA = strpos($E, 'if (!vis_staff_ok($in, __DIR__))'); $pM = strpos($E, "inst_mark_ours(\$ip, \$by !== '' ? \$by : 'Staff', \$do === 'ours')");
check($pA !== false && $pM !== false && $pA < $pM && strpos($E, "'ours_info'") !== false && strpos($E, '$_SERVER[\'REMOTE_ADDR\']') !== false, 'pcm-installs.php: marking needs a staff session; the card is told about this connection, never its address');

echo "what the PCs have done (inst_activity)\n";
$AN = 1766300000;
$AD = array('m' => array(
    'a1' => array('f' => '2026-12-01', 'l' => '2026-12-20', 'mm' => 'f', 'ms' => '2026-12-18', 'mf' => '2026-12-19'),   // free: 2 services + a finished move
    'a2' => array('f' => '2026-12-01', 'l' => '2026-12-20'),                                                             // free: 1 service, 20 days ago
    'a3' => array('f' => '2026-12-01', 'l' => '2026-12-20', 'mm' => 'm', 'ms' => '2026-12-20'),                          // free: a move, no service
    'a4' => array('f' => '2026-12-01', 'l' => '2026-12-20', 'mm' => 'c'),                                                // free: only looked
    'a5' => array('f' => '2026-12-01', 'l' => '2026-12-20', 'p' => 1, 'k' => 1),                                         // on a plan
    'a6' => array('f' => '2026-12-01', 'l' => '2026-12-20', 'o' => 1)));                                                 // ours
$AT = array('a1' => array('runs' => 2, 'last_run' => $AN - 86400), 'a2' => array('runs' => 1, 'last_run' => $AN - 20 * 86400),
    'a5' => array('runs' => 4, 'last_run' => $AN - 3600), 'a6' => array('runs' => 9, 'last_run' => $AN - 3600));
$A = inst_activity($AD, 'free', $AT, $AN);
check($A === array('pcs' => 4, 'svc_pcs' => 2, 'svc_runs' => 3, 'svc7' => 1, 'svc30' => 2, 'both' => 1, 'either' => 3), 'free PCs: services, this week, both and either; plan and our own PCs left out', json_encode($A));
$A = inst_activity($AD, 'plan', $AT, $AN);
check($A['pcs'] === 1 && $A['svc_runs'] === 4 && $A['svc7'] === 1, 'the plan view counts only plan PCs', json_encode($A));
check(inst_activity(array(), 'free') === array('pcs' => 0, 'svc_pcs' => 0, 'svc_runs' => 0, 'svc7' => 0, 'svc30' => 0, 'both' => 0, 'either' => 0), 'nothing yet: all noughts');
// 22 Dec 2026: email moves for everyone, free and plan side by side
$MN = strtotime('2026-12-20 12:00:00 UTC');
$MD = $AD;
$MD['m']['b1'] = array('f' => '2026-12-01', 'l' => '2026-12-20', 'p' => 1, 'k' => 1, 'mm' => 'f', 'ms' => '2026-12-01', 'mf' => '2026-12-02');   // plan: finished, not this week
$MD['m']['b2'] = array('f' => '2026-12-01', 'l' => '2026-12-20', 'p' => 1, 'k' => 1, 'mm' => 'm', 'ms' => '2026-12-19');                         // plan: going
$MD['m']['b3'] = array('f' => '2026-12-01', 'l' => '2026-12-20', 'k' => 1, 'mm' => 'm', 'ms' => '2026-12-19');                                  // linked, no plan = free
$MD['m']['b4'] = array('f' => '2026-12-01', 'l' => '2026-12-20', 'o' => 1, 'mm' => 'f', 'ms' => '2026-12-19', 'mf' => '2026-12-20');            // ours
$B = inst_moves_by($MD, $MN); $all = inst_stats($MD, 'all', $MN)['mm'];
check($B['free']['started'] === 3 && $B['free']['finished'] === 1 && $B['free']['going'] === 2 && $B['free']['start7'] === 3, 'moves: free users, linked ones included', json_encode($B));
check($B['plan']['started'] === 2 && $B['plan']['finished'] === 1 && $B['plan']['going'] === 1 && $B['plan']['start7'] === 1 && $B['plan']['fin7'] === 0, 'moves: plan customers', json_encode($B));
$same = true; foreach ($all as $k => $v) if ($B['free'][$k] + $B['plan'][$k] !== $v) $same = false;
check($same && inst_moves_by(array())['plan']['started'] === 0, 'free and plan add up to everyone, our own PCs left out; an empty store answers noughts');
$AR = inst_rows($AD, 'free', $AT, $AN);
$a1 = null; foreach ($AR as $r) if ($r['id'] === 'a1') $a1 = $r;
check($a1 && $a1['mm'] === 'f' && $a1['mf'] === '2026-12-19' && $a1['trial']['runs'] === 2 && $a1['trial']['last_run'] === $AN - 86400, 'each row carries its move and its services', json_encode($a1));

@unlink($F); @unlink($F . '.lock');
echo "\n" . ($fails ? "pcm-installs-test: $fails FAILED\n" : "pcm-installs-test: all passed\n");
exit($fails ? 1 : 0);
