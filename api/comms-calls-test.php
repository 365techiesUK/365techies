<?php
/*
 * Calls to make (comms-calls-lib.php, 22 Dec 2026). Run: C:\tools\php\php.exe api/comms-calls-test.php
 * A temp store and invented people only. Nothing is fetched or sent.
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
error_reporting(E_ALL);
$TMP = sys_get_temp_dir() . '/calls-test-' . getmypid() . '.json';
define('COMMS_FILE', $TMP); define('COMMS_LOCK', $TMP . '.lock');
require __DIR__ . '/comms-lib.php';
require __DIR__ . '/comms-followups-lib.php';
require __DIR__ . '/comms-calls-lib.php';
$fails = 0;
function check($ok, $what, $d = '') { global $fails; echo ($ok ? '  PASS  ' : '  FAIL  ') . $what . ($ok ? '' : '  [' . json_encode($d) . ']') . "\n"; if (!$ok) $fails++; }
$NOW = strtotime('2026-12-22T11:00:00Z');
$ago = function ($h) use ($NOW) { return gmdate('c', $NOW - (int)($h * 3600)); };
$web = function ($id, $h, $name, $n, $mail = '', $extra = array()) use ($ago) { return $extra + array('id' => $id, 'type' => 'web', 'ext_id' => $id, 'at' => $ago($h), 'number' => $n, 'body' => 'Please ring me about my printer', 'match' => array(), 'handled' => false, 'slack_ts' => '', 'lead' => array('label' => 'Website enquiry', 'name' => $name, 'email' => $mail)); };
$vm = function ($id, $h, $n) use ($ago) { return array('id' => $id, 'type' => 'voicemail', 'ext_id' => $id, 'at' => $ago($h), 'number' => $n, 'body' => '', 'audio' => '', 'duration' => '0:20', 'match' => array(), 'handled' => false); };
$fuI = function ($c, $at, $who, $n = '', $allday = false) { return array('id' => str_repeat($c, 12), 'at' => $at, 'day' => substr($at, 0, 10), 'allday' => $allday, 'title' => 'Ring ' . $who, 'who' => $who, 'company' => '', 'note' => '', 'task' => '', 'n' => $n, 'recur' => false); };
$items = array(
    $web('CM-A1', 70, 'Ada Testcase', '+447700900101', 'ada@example.com'), $vm('CM-A2', 20, '+447700900101'),
    $web('CM-B1', 2, 'Bob Sample', '+447700900102'),
    $vm('CM-C1', 24 * 30, '+447700900103'),
    $web('CM-D1', 50, 'Dee Mail', '', 'dee@example.com'), $web('CM-D2', 3, 'Dee Mail', '+447700900104', 'DEE@example.com'),
    $web('CM-E1', 5, 'Done Already', '+447700900105', '', array('handled' => true)),
    $web('CM-G1', 5, 'Sam Same', '+447700900106'), $web('CM-G2', 6, 'Sam Same', '+447700900107'),
);
$fu = array(
    $fuI('a', '2026-12-22T09:30:00+00:00', 'Ada Testcase'),               // no number: joins Ada by name
    $fuI('b', '2026-12-29T10:00:00+00:00', 'Bob Sample', '07700900102'),  // later: its own row
    $fuI('c', '2026-12-18T10:00:00+00:00', 'Past Only', '07700900110'),
    $fuI('d', '2026-12-22T15:00:00+00:00', 'Sam Same'),                   // two different Sams: joins neither
    $fuI('e', '2026-12-17T10:00:00+00:00', 'Bob Sample', '07700900102'),  // past: rides along with Bob
);
$reset = function () use ($items, $TMP) { file_put_contents($TMP, json_encode(array('items' => $items, 'checkpoints' => array('names' => array('keep' => 1))))); };
$list = function ($now = null) use ($NOW, $fu) { $d = json_decode(file_get_contents(COMMS_FILE), true); return calls_payload(array('items' => $d['items'], 'calls' => $d['checkpoints']['calls'] ?? array()), array(), 'k', array('configured' => true, 'at' => 0, 'error' => '', 'items' => $GLOBALS['fuNow'] ?? $fu), $now ?? $NOW); };
$who = function ($r, $id) { foreach ($r['people'] as $p) if (in_array($id, $p['ids'], true)) return $p; return null; };
$reset(); $r = $list();
$A = $who($r, 'CM-A1'); $B = $who($r, 'CM-B1');
check($A && in_array('CM-A2', $A['ids'], true) && in_array('fu:aaaaaaaaaaaa', $A['ids'], true), 'an enquiry, a voicemail and a follow-up from one person are one row', $A);
check($A['bucket'] === 'over', 'three days waiting is overdue', $A['bucket']);
check($r['people'][0]['key'] === 'CM-A1', 'the longest wait is first', $r['people'][0]['key']);
check($B['bucket'] === 'today' && $B['later'] === '2026-12-29', 'an enquiry from this morning is due today, and says about the later appointment', $B);
check(!in_array('fu:bbbbbbbbbbbb', $B['ids'], true) && $who($r, 'fu:bbbbbbbbbbbb')['bucket'] === 'next', 'a later appointment keeps its own row');
check(in_array('fu:eeeeeeeeeeee', $B['ids'], true), 'a past follow-up rides along with someone on the list');
check($who($r, 'CM-C1')['bucket'] === 'old', 'a month old goes in the older pile');
check($who($r, 'fu:cccccccccccc')['bucket'] === 'check', 'a past follow-up on its own is not called overdue');
check($who($r, 'CM-D1') === $who($r, 'CM-D2') && $who($r, 'CM-D1')['n'] === '+447700900104', 'the same email address is one person, with the number they gave');
check($who($r, 'CM-E1') === null, 'one already done is not on the list');
check($who($r, 'CM-G1') !== $who($r, 'CM-G2') && count($who($r, 'fu:dddddddddddd')['ids']) === 1, 'two people with one name are never joined');
check($r['n']['over'] + $r['n']['today'] + $r['n']['next'] + $r['n']['old'] + $r['n']['check'] === count($r['people']), 'the counts add up', $r['n']);

$x = calls_act('noans', $A['ids'], '', 'David', $fu, $NOW); $r = $list(); $A = $who($r, 'CM-A1');
check($x['ok'] && $x['due'] === '2026-12-23' && $A['bucket'] === 'next' && $A['tries'] === 1 && $A['last_by'] === 'David', 'no answer: back tomorrow, one try noted', $A);
$u = calls_undo($x['token'], $NOW + 5); check($u['ok'] && $who($list(), 'CM-A1')['bucket'] === 'over' && $who($list(), 'CM-A1')['tries'] === 0, 'undo puts it back');
check(!calls_undo($x['token'], $NOW + 6)['ok'], 'an undo works once');
calls_act('noans', $A['ids'], '', 'David', $fu, $NOW); $r = $list($NOW + 86400);
check($who($r, 'CM-A1')['bucket'] === 'today', 'and it is due the next day');
check($who($list($NOW + 2 * 86400), 'CM-A1')['bucket'] === 'over', 'and overdue the day after that');

$reset(); $x = calls_act('later', array('fu:aaaaaaaaaaaa'), '2027-01-20', 'David', $fu, $NOW);
$GLOBALS['fuNow'] = array(); $r = $list(strtotime('2027-01-20T10:00:00Z')); $p = $who($r, 'fu:aaaaaaaaaaaa');
check($p && $p['who'] === 'Ada Testcase', 'a follow-up put off for weeks is still there after the calendar has moved on', $p);
$GLOBALS['fuNow'] = $fu;
$reset(); $r = $list(); calls_act('noans', array('CM-B1'), '', 'David', $fu, $NOW);
$d = json_decode(file_get_contents($TMP), true); $d['items'][] = $vm('CM-B9', 0.5, '+447700900102'); file_put_contents($TMP, json_encode($d));
$p = $who($list(), 'CM-B9'); check($p['bucket'] === 'today' && in_array('CM-B1', $p['ids'], true), 'someone put off who rings again is due today, still one row', $p);

$reset(); $B = $who($list(), 'CM-B1'); $x = calls_act('spoke', $B['ids'], '', 'David', $fu, $NOW); $r = $list();
$d = json_decode(file_get_contents($TMP), true); $h = null; foreach ($d['items'] as $it) if ($it['id'] === 'CM-B1') $h = $it;
check($x['ok'] && $h['handled'] && $h['handled_by'] === 'portal' && $who($r, 'CM-B1') === null, 'spoke: the enquiry is marked done');
check($who($r, 'fu:eeeeeeeeeeee') === null && $who($r, 'fu:bbbbbbbbbbbb') !== null, 'spoke: past follow-up goes, next week\'s appointment stays');
check($d['checkpoints']['names'] === array('keep' => 1), 'nothing else in the store is touched');
check(!calls_act('spoke', array('CM-B1'), '', 'Steve', $fu, $NOW)['ok'], 'a second press on somebody already dealt with says so');
check(calls_undo($x['token'], $NOW + 60)['ok'] && $who($list(), 'CM-B1') !== null && $who($list(), 'fu:eeeeeeeeeeee') !== null, 'undo brings both back');
$x = calls_act('skip', array('CM-B1'), '', 'David', $fu, $NOW); check(!calls_undo($x['token'], $NOW + 700)['ok'], 'no undo after ten minutes');

check(!calls_act('later', array('CM-A1'), '2026-12-22', 'D', $fu, $NOW)['ok'] && !calls_act('later', array('CM-A1'), '2026-02-30', 'D', $fu, $NOW)['ok'] && !calls_act('later', array('CM-A1'), '2029-01-01', 'D', $fu, $NOW)['ok'], 'today, a made-up date and years away are refused');
check(!calls_act('delete', array('CM-A1'), '', 'D', $fu, $NOW)['ok'] && !calls_act('spoke', array('../x', 5, null), '', 'D', $fu, $NOW)['ok'], 'an unknown button or id is refused');
check(calls_next_workday('2026-12-24') === '2026-12-29', 'Christmas Eve -> Tuesday 29 December', calls_next_workday('2026-12-24'));
check(calls_next_workday('2026-12-31') === '2027-01-04', 'New Year\'s Eve -> Monday 4 January', calls_next_workday('2026-12-31'));
check(calls_next_workday('2027-03-25') === '2027-03-30', 'the Thursday before Easter -> Tuesday', calls_next_workday('2027-03-25'));
check(count(calls_bank_holidays(2026)) === 8 && count(calls_bank_holidays(2027)) === 8, 'eight bank holidays a year', calls_bank_holidays(2027));

// notes
$F = 'fu:aaaaaaaaaaaa';
$fn = function ($p) use ($F) { foreach ($p['src'] as $s) if ($s['id'] === $F) return $s['notes']; return null; };
$reset(); $x = calls_note($F, '', '  Wants a price  ', 'David', $fu, $NOW); $A = $who($list(), 'CM-A1'); $nt = $fn($A);
check($x['ok'] && count($nt) === 1 && $nt[0]['text'] === 'Wants a price' && $nt[0]['id'] === $F, 'a calendar follow-up takes a note', $nt);
check($A['bucket'] === 'over', 'a note alone does not move anybody', $A['bucket']);
calls_note($F, $nt[0]['k'], 'Wants two prices', 'Steve', $fu, $NOW); $n2 = $fn($who($list(), 'CM-A1'));
check($n2[0]['text'] === 'Wants two prices' && $n2[0]['edited'], 'and it can be changed', $n2);
check(!calls_note($F, 'nope', 'x', 'D', $fu, $NOW)['ok'] && !calls_note('fu:ffffffffffff', '', 'x', 'D', $fu, $NOW)['ok'] && !calls_note('CM-A1', '', 'x', 'D', $fu, $NOW)['ok'] && !calls_note($F, '', '  ', 'D', $fu, $NOW)['ok'], 'an unknown note, an unknown follow-up and an empty note are refused');
$x = calls_act('spoke', $A['ids'], '', 'David', $fu, $NOW); $dn = $list()['done']; $f0 = null; foreach ($dn as $q) if ($q['who'] === 'Ada Testcase') $f0 = $q;
check($f0 && $f0['how'] === 'spoke' && $f0['by'] === 'David' && $f0['notes'][0]['text'] === 'Wants two prices', 'finished lately: the person, what happened and the note', $dn);
calls_note($F, '', 'Second thought', 'David', $fu, $NOW + 5);
check(calls_undo($x['token'], $NOW + 9)['ok'] && count($fn($who($list(), 'CM-A1'))) === 2, 'undo keeps a note written since');
$GLOBALS['fuNow'] = array(); check($who($list(), $F) === null, 'a note does not keep a follow-up on the list once it has left the calendar'); $GLOBALS['fuNow'] = $fu;
calls_note($F, $n2[0]['k'], null, 'D', $fu, $NOW + 10); check(count($fn($who($list(), 'CM-A1'))) === 1, 'and it can be deleted');
$reset(); $d = json_decode(file_get_contents($TMP), true);
foreach ($d['items'] as $i => $it) if ($it['id'] === 'CM-B1') { $d['items'][$i]['handled'] = true; $d['items'][$i]['handled_at'] = $ago(1); $d['items'][$i]['notes'] = array(array('by' => 'David', 'src' => 'portal', 'at' => $ago(1), 'text' => 'Ring after four', 'nid' => 'n1')); }
$d['items'][] = $vm('CM-B8', 0.2, '+447700900102'); file_put_contents($TMP, json_encode($d));
$p = $who($list(), 'CM-B8'); check($p && $p['before'] && $p['before'][0]['text'] === 'Ring after four', 'someone who rings again shows what was noted last time', $p['before'] ?? null);
@unlink($TMP); @unlink($TMP . '.lock');
echo $fails ? "\n$fails FAILED\n" : "\nALL PASSED\n"; exit($fails ? 1 : 0);
