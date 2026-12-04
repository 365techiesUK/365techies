<?php
/*
 * David's follow-ups (comms-followups-lib.php, 4 Dec 2026). Run:
 *   C:\tools\php\php.exe api/comms-followups-test.php
 * Pure checks: a made-up calendar feed, a made-up customer book, a temp store. Nothing is fetched from Google.
 * Every name, number and address in here is invented.
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
error_reporting(E_ALL);
require __DIR__ . '/comms-followups-lib.php';

$fails = 0;
function check($ok, $what, $detail = '') { global $fails; echo ($ok ? "  PASS  " : "  FAIL  ") . $what . ($ok ? '' : "  [" . (is_string($detail) ? $detail : json_encode($detail)) . "]") . "\n"; if (!$ok) $fails++; }
function by_title($items, $needle) { $o = array(); foreach ($items as $x) if (strpos($x['title'], $needle) !== false) $o[] = $x; return $o; }

$HUB = 'https://app-eu1.hubspot.com';
function ev($uid, $start, $end, $summary, $desc = '', $extra = '') {
    $esc = function ($s) { return str_replace(array('\\', "\n", ',', ';'), array('\\\\', '\\n', '\\,', '\\;'), $s); };
    $l = "BEGIN:VEVENT\r\nDTSTART" . $start . "\r\nDTEND" . $end . "\r\nUID:" . $uid . "\r\n" . $extra . "SUMMARY:" . $esc($summary) . "\r\n";
    $d = "DESCRIPTION:" . $esc($desc);
    $l .= rtrim(chunk_split($d, 70, "\r\n "), " \r\n") . "\r\n";   // folded lines, as Google sends them (ASCII only here)
    return $l . "BEGIN:VALARM\r\nACTION:DISPLAY\r\nDESCRIPTION:This is an event reminder\r\nTRIGGER:-P0DT0H30M0S\r\nEND:VALARM\r\nEND:VEVENT\r\n";
}
$hub = function ($contact, $company, $task, $note) use ($HUB) {
    return '<html><head></head><body>Contact: <a href="' . $HUB . '/contacts/1/contact/2?engagement=' . $task . '">' . $contact . '</a><br>'
        . ($company !== '' ? 'Company: <a href="' . $HUB . '/contacts/1/company/3?engagement=' . $task . '">' . $company . '</a><br>' : '')
        . '<a href="' . $HUB . '/tasks/1/view/all/task/' . $task . '">View Task</a><hr>' . $note . '</hr></body></html>';
};
$ics = "BEGIN:VCALENDAR\r\nVERSION:2.0\r\nX-WR-TIMEZONE:Europe/London\r\n"
    . ev('a1', ':20261204T103000Z', ':20261204T111500Z', 'Ring back about the email move', $hub("\u{1F4B0}Ada Testcase", '', '501', '<div><p>email transfer &amp; a new password</p></div>'))
    . ev('a2', ';TZID=Europe/London:20261204T120000', ';TZID=Europe/London:20261204T121500', 'Price for a memory upgrade', $hub('Bob Sample (Builders)', 'Sample Builders', '502', '<p>Hi guys,</p><p>What would it cost?</p>'))
    . ev('a3', ':20261205T090000Z', ':20261205T091500Z', 'Follow up with new contact', $hub('Cara Example', 'COMPANY', '503', 'A new contact has been created. Please reach out to introduce yourself and understand their needs.'))
    . ev('a4', ':20261201T140000Z', ':20261201T143000Z', 'Send the quote', $hub('Dan Madeup', '', '504', '<ul><li>first</li><li>second</li></ul>'))
    . ev('a5', ':20261110T140000Z', ':20261110T143000Z', 'Long ago', $hub('Eve Old', '', '505', 'x'))
    . ev('a6', ':20270301T140000Z', ':20270301T143000Z', 'Far ahead', $hub('Fay Later', '', '506', 'x'))
    . ev('p1', ';TZID=America/New_York:20260514T130000', ';TZID=America/New_York:20260514T140000', 'Lunch', 'Daily lunch break', "RRULE:FREQ=DAILY\r\nCLASS:PRIVATE\r\n")
    . ev('c1', ':20261204T150000Z', ':20261204T153000Z', 'Cancelled one', '', "STATUS:CANCELLED\r\n")
    . ev('r1', ';TZID=Europe/London:20261120T164500', ';TZID=Europe/London:20261120T173000', 'Weekly invoice chase', $hub('Gil Repeat', '', '507', 'Get ready to invoice.'), "RRULE:FREQ=WEEKLY;BYDAY=FR\r\nEXDATE;TZID=Europe/London:20261211T164500\r\n")
    . ev('r2', ';TZID=Europe/London:20261130T100000', ';TZID=Europe/London:20261130T103000', 'Daily until Wednesday', '', "RRULE:FREQ=DAILY;UNTIL=20261202T235959Z\r\n")
    . ev('r3', ';TZID=Europe/London:20261201T090000', ';TZID=Europe/London:20261201T093000', 'Three times', '', "RRULE:FREQ=DAILY;INTERVAL=2;COUNT=3\r\n")
    . ev('r4', ';TZID=Europe/London:20261203T110000', ';TZID=Europe/London:20261203T113000', 'Moved series', '', "RRULE:FREQ=DAILY;COUNT=3\r\n")
    . ev('r4', ';TZID=Europe/London:20261204T150000', ';TZID=Europe/London:20261204T153000', 'Moved series (moved)', '', "RECURRENCE-ID;TZID=Europe/London:20261204T110000\r\n")
    . ev('d1', ';VALUE=DATE:20261206', ';VALUE=DATE:20261207', 'All day pick-up', 'plain words, no HubSpot')
    . ev('g1', ':20261207T140000Z', ':20261207T150000Z', 'Wrapped link', '<div>Contact: <a href="https://www.google.com/url?q=' . $HUB . '/contacts/1/contact/9?engagement%3D508&amp;sa=D&amp;usg=x" target="_blank">Hal Wrapped</a><br><a href="https://www.google.com/url?q=' . $HUB . '/tasks/1/view/all/task/508&amp;sa=D&amp;usg=y" target="_blank">View Task</a><hr><div><p>Hi</p></div></div>')
    . ev('x1', ':20261207T160000Z', ':20261207T163000Z', 'Bad link', 'Contact: <a href="https://evil.example/tasks/1">Ivy Phish</a><br><a href="javascript:alert(1)//hubspot.com/tasks/">View Task</a><hr><script>alert(1)</script>note')
    . "END:VCALENDAR\r\n";

$tz = new DateTimeZone('Europe/London');
$now = (new DateTimeImmutable('2026-12-04 13:00:00', $tz))->getTimestamp();
$mid = (new DateTimeImmutable('2026-12-04 00:00:00', $tz))->getTimestamp();

echo "A  the setting\n";
check(fu_url_ok('https://calendar.google.com/calendar/ical/abc%40group.calendar.google.com/private-0123abcd/basic.ics'), 'a Google secret address is accepted');
check(!fu_url_ok('http://calendar.google.com/calendar/ical/a/private-b/basic.ics'), 'plain http is refused');
check(!fu_url_ok('https://calendar.google.com.evil.example/calendar/ical/a/private-b/basic.ics'), 'another host is refused');
check(!fu_url_ok('https://calendar.google.com/calendar/ical/a/private-b/basic.ics?x=http://127.0.0.1/'), 'a query string is refused');
check(!fu_url_ok('PASTE-THE-SECRET-ADDRESS-HERE'), 'the example file\'s placeholder is refused');
$tmp = sys_get_temp_dir() . '/fu-test-' . getmypid();
@mkdir($tmp);
file_put_contents($tmp . '/cfg.php', "<?php\n\$FU_ICAL_URL = 'https://calendar.google.com/calendar/ical/abc%40group.calendar.google.com/private-0123abcd/basic.ics';\n");
file_put_contents($tmp . '/bad.php', "<?php\n\$FU_ICAL_URL = 'PASTE-THE-SECRET-ADDRESS-HERE';\n");
check(fu_config($tmp . '/cfg.php') !== '', 'the address is read from the file');
check(fu_config($tmp . '/bad.php') === '' && fu_config($tmp . '/none.php') === '', 'an unedited or missing file = not set up');
check(fu_config(__DIR__ . '/followups-ical.php.example') === '', 'the shipped example is not a working setting');

echo "B  reading the calendar\n";
$occ = fu_parse_ics($ics, $mid - 7 * 86400, $mid + 15 * 86400);
$t = array(); foreach ($occ as $o) $t[] = $o['title'];
check(!in_array('Lunch', $t, true), 'the private lunch is left out', $t);
check(!in_array('Cancelled one', $t, true), 'a cancelled entry is left out');
check(!in_array('Long ago', $t, true) && !in_array('Far ahead', $t, true), 'outside the window is left out');
check(in_array('Ring back about the email move', $t, true) && in_array('Send the quote', $t, true), 'today and earlier this week are in');
$fr = array(); foreach ($occ as $o) if ($o['title'] === 'Weekly invoice chase') $fr[] = (new DateTimeImmutable('@' . $o['start']))->setTimezone($tz)->format('Y-m-d H:i');
check($fr === array('2026-11-27 16:45', '2026-12-04 16:45', '2026-12-18 16:45'), 'weekly on Fridays from a week back, without the excluded 11th (20 Nov is before the window)', $fr);
$dl = array(); foreach ($occ as $o) if ($o['title'] === 'Daily until Wednesday') $dl[] = (new DateTimeImmutable('@' . $o['start']))->setTimezone($tz)->format('m-d');
check($dl === array('11-30', '12-01', '12-02'), 'a daily one stops at its UNTIL', $dl);
$th = array(); foreach ($occ as $o) if ($o['title'] === 'Three times') $th[] = (new DateTimeImmutable('@' . $o['start']))->setTimezone($tz)->format('m-d');
check($th === array('12-01', '12-03', '12-05'), 'every other day, three times', $th);
$mv = array(); foreach ($occ as $o) if (strpos($o['title'], 'Moved series') === 0) $mv[] = (new DateTimeImmutable('@' . $o['start']))->setTimezone($tz)->format('m-d H:i') . ($o['title'] === 'Moved series (moved)' ? '*' : '');
sort($mv);
check($mv === array('12-03 11:00', '12-04 15:00*', '12-05 11:00'), 'one moved time replaces its original', $mv);
$ad = array_values(array_filter($occ, function ($o) { return $o['title'] === 'All day pick-up'; }));
check(count($ad) === 1 && $ad[0]['allday'] === true, 'an all-day entry is marked all day');
$first = array_values(array_filter($occ, function ($o) { return $o['title'] === 'Ring back about the email move'; }));
check(strpos($first[0]['desc'], 'event reminder') === false && strpos($first[0]['desc'], 'View Task') !== false, 'folded lines joined; the alarm\'s own text is not the note');
$sorted = true; for ($i = 1; $i < count($occ); $i++) if ($occ[$i]['start'] < $occ[$i - 1]['start']) $sorted = false;
check($sorted, 'oldest first');

echo "C  what HubSpot wrote\n";
$d = fu_details($first[0]['desc']);
check($d['who'] === "\u{1F4B0}Ada Testcase", 'the contact, with David\'s marker kept', $d['who']);
check($d['task'] === $HUB . '/tasks/1/view/all/task/501', 'the task link', $d['task']);
check($d['note'] === 'email transfer & a new password', 'the note as plain text', $d['note']);
$d3 = fu_details($occ[array_search('Follow up with new contact', $t)]['desc']);
check($d3['company'] === '' && $d3['note'] === '', 'HubSpot\'s placeholder company and stock sentence are dropped', $d3);
$d4 = fu_details($occ[array_search('Send the quote', $t)]['desc']);
check($d4['note'] === "first\nsecond", 'a list becomes lines', $d4['note']);
$dg = fu_details($occ[array_search('Wrapped link', $t)]['desc']);
check($dg['task'] === $HUB . '/tasks/1/view/all/task/508' && $dg['who'] === 'Hal Wrapped', 'a link Google wrapped is unwrapped', $dg);
$dx = fu_details($occ[array_search('Bad link', $t)]['desc']);
check($dx['task'] === '', 'a link that is not HubSpot is never passed on', $dx['task']);
check(strpos($dx['note'], '<') === false && strpos($dx['note'], 'note') !== false, 'no HTML survives in a note', $dx['note']);
check(fu_link('http://app.hubspot.com/tasks/1') === '' && fu_link('https://hubspot.com.evil.example/tasks/1') === '' && fu_link('https://app.hubspot.com/tasks/1') !== '', 'https and a real hubspot.com host only');
$dp = fu_details('plain words, no HubSpot');
check($dp['note'] === 'plain words, no HubSpot' && $dp['who'] === '', 'an entry he typed by hand keeps its words');
check(fu_details('Changes made to the title, description or attachments will not be saved. To make edits, please go to: https://tasks.google.com/task/x')['note'] === '', 'a Google Task\'s boilerplate is dropped');
$long = fu_cut(str_repeat("\u{00e9}", 50), 10);
check(preg_match('//u', $long) === 1 && strlen($long) < 40, 'a cut never splits a character');

echo "D  a number to ring\n";
check(fu_name_key("\u{1F4B0}\u{1F397}\u{FE0F}Bob Sample (Builders)") === 'bob sample', 'markers and brackets do not stop a match', fu_name_key("\u{1F4B0}\u{1F397}\u{FE0F}Bob Sample (Builders)"));
check(fu_name_key('Mr. Dan  MADEUP') === 'dan madeup', 'title, case and spacing ignored', fu_name_key('Mr. Dan  MADEUP'));
check(fu_uk('+44 7700 900111') === '07700900111' && fu_uk('01632 960222') === '01632960222' && fu_uk('12345') === '', 'UK numbers only');
$people = array(
    array('name' => 'Ada Testcase', 'mobile' => '07700 900111', 'phone' => '01632 960001'),
    array('name' => 'Bob Sample', 'phone' => '01632 960222', 'links' => array('phones' => array('+447700900333'))),
    array('name' => 'Twin Name', 'mobile' => '07700 900444'),
    array('name' => 'Twin Name', 'mobile' => '07700 900555'),
    array('name' => 'Gone Person', 'mobile' => '07700 900666', 'merged_into' => 'x'),
    array('name' => 'Madonna', 'mobile' => '07700 900777'),
);
$jobs = array(array('name' => 'Ada Testcase', 'mobile' => '07700900111'), array('name' => 'Dan Madeup', 'phone' => '01632 960888'));
$pm = fu_phone_map($people, $jobs);
check(isset($pm['ada testcase']) && $pm['ada testcase'] === '07700900111', 'the mobile first, and the job list agreeing is fine', $pm);
check(isset($pm['dan madeup']) && $pm['dan madeup'] === '01632960888', 'a name only the job list has');
check(!isset($pm['twin name']), 'two different people with one name: no number offered');
check(!isset($pm['gone person']) && !isset($pm['madonna']), 'merged records and single names are not used');

echo "E  the list for the portal\n";
$items = fu_board($occ, $pm);
$a = by_title($items, 'Ring back about the email move');
check(count($a) === 1 && $a[0]['n'] === '07700900111' && $a[0]['day'] === '2026-12-04' && substr($a[0]['at'], 0, 16) === '2026-12-04T10:30', 'today\'s call-back, with the number and London time', $a);
$b = by_title($items, 'Price for a memory upgrade');
check($b[0]['n'] === '01632960222' && $b[0]['company'] === 'Sample Builders', 'matched through the bracketed name', $b);
check(by_title($items, 'Follow up with new contact')[0]['n'] === '', 'nobody we hold: no number');
$ids = array(); foreach ($items as $x) $ids[$x['id']] = 1;
check(count($ids) === count($items), 'every row has its own id');
check(strpos(json_encode($items), 'private-') === false, 'the feed address is nowhere in the list');

echo "F  kept, refreshed, and honest when Google is down\n";
$calls = 0;
$opt = array('file' => $tmp . '/store.json', 'cfg' => $tmp . '/cfg.php', 'now' => $now, 'people' => $people, 'jobs' => $jobs,
    'fetch' => function ($url, &$err) use (&$calls, $ics) { $calls++; return $ics; });
$r = fu_load(false, $opt);
check($r['ok'] && $r['configured'] && $r['error'] === '' && $r['today'] === '2026-12-04' && count($r['items']) === count($items), 'first look reads the feed', array($r['error'], count($r['items'])));
fu_load(false, array('now' => $now + 300) + $opt);
check($calls === 1, 'five minutes later: the kept copy, no second read');
fu_load(true, array('now' => $now + 310) + $opt);
check($calls === 2, 'Check now reads it again');
fu_load(true, array('now' => $now + 320) + $opt);
check($calls === 2, '... but not twice in a minute');
$down = array('now' => $now + 2000, 'fetch' => function ($url, &$err) { $err = 'no answer from Google Calendar'; return ''; }) + $opt;
$r2 = fu_load(false, $down);
check($r2['error'] === 'no answer from Google Calendar' && count($r2['items']) === count($items) && $r2['at'] === $now + 310, 'Google down: the last good list stays, with the error and its real age', array($r2['error'], $r2['at']));
$r3 = fu_load(false, array('cfg' => $tmp . '/none.php') + $opt);
check($r3['configured'] === false && $r3['items'] === array(), 'no setting file: says not set up, shows nothing');
$raw = (string)file_get_contents($tmp . '/store.json');
check(strpos($raw, 'private-0123abcd') === false, 'the feed address is not in the kept file');
$err = ''; $got = fu_fetch('https://example.com/a.ics', $err);
check($got === '' && $err !== '' && strpos($err, 'example.com') === false, 'a non-Google address is never fetched', $err);

foreach (glob($tmp . '/*') as $f) @unlink($f);
@rmdir($tmp);
echo $fails ? "\n$fails FAILED\n" : "\nall passed\n";
exit($fails ? 1 : 0);
