<?php
/*
 * The "move finished" email and the Virgin move counts (365 PC Manager build 54) - test suite. 21 Dec 2026.
 * Run:  php api/pcm-mailmove-done-test.php      CLI only. Made-up details throughout (example.com addresses).
 * The end-to-end part copies the endpoint and its libraries into a throwaway folder and serves them with PHP's
 * built-in server, with a file standing in for the mail server. Nothing is sent and no live store is touched.
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
error_reporting(E_ALL);
$fails = 0;
function ok($c, $what, $got = '') { global $fails; if ($c) echo "  PASS  $what\n"; else { $fails++; echo "  FAIL  $what" . ($got !== '' ? "  [got: $got]" : '') . "\n"; } }
function rrm($d) { if (!is_dir($d)) return; foreach (scandir($d) as $f) { if ($f === '.' || $f === '..') continue; $p = $d . DIRECTORY_SEPARATOR . $f; is_dir($p) ? rrm($p) : @unlink($p); } @rmdir($d); }

$TMP = sys_get_temp_dir() . DIRECTORY_SEPARATOR . 'mmdone-' . getmypid() . '-' . mt_rand(1000, 9999);
@mkdir($TMP);
$GLOBALS['PCM_INSTALLS_FILE'] = $TMP . DIRECTORY_SEPARATOR . 'installs.json';
require __DIR__ . '/pcm-mailmove-lib.php';
require __DIR__ . '/pcm-installs-lib.php';
$N = gmmktime(12, 0, 0, 12, 21, 2026);

echo "A  the move counts (pcm-installs-lib.php)\n";
ok(inst_mm_code('finished') === 'f' && inst_mm_code('export') === 'm' && inst_mm_code('upload') === 'm' && inst_mm_code('check') === 'c' && inst_mm_code('checked') === 'c', 'phases map to checked / started / finished');
ok(inst_mm_code('stopped') === '' && inst_mm_code('') === '' && inst_mm_code(array('x')) === '' && inst_mm_code('<b>') === '', 'stopped, empty and junk say nothing');
$a = inst_mm_apply(null, 'c', '2026-12-01');
ok($a === array('mm' => 'c'), 'a check: marked, no start day', json_encode($a));
$a = inst_mm_apply($a, 'm', '2026-12-02');
ok($a === array('mm' => 'm', 'ms' => '2026-12-02'), 'a move started: the day is kept', json_encode($a));
$a2 = inst_mm_apply($a, 'm', '2026-12-05');
ok($a2 === $a, 'still moving days later: the start day does not move');
$a3 = inst_mm_apply($a, 'f', '2026-12-09', $N - 12 * 86400 - 3600, $N);
ok($a3['mm'] === 'f' && $a3['ms'] === '2026-12-02' && $a3['mf'] === '2026-12-09', 'finished: dated by the earlier of the check-in day and the app\'s own time; the start day stays', json_encode($a3));
$a4 = inst_mm_apply($a3, 'c', '2026-12-20');
ok($a4 === $a3, 'a later check of another address never undoes a finished move');
$old = inst_mm_apply(null, 'f', '2026-12-21', $N - 10 * 86400, $N);
ok($old['mf'] === '2026-12-11' && $old['ms'] === '2026-12-11', 'a move that finished before counting began: dated by its own time', json_encode($old));
$odd = inst_mm_apply(null, 'f', '2026-12-21', 5, $N);
ok($odd['mf'] === '2026-12-21', 'a silly time from the app is ignored: today', json_encode($odd));
ok(inst_mm_apply(array('mm' => 'm', 'ms' => '2026-12-02'), 'zzz', '2026-12-21') === array('mm' => 'm', 'ms' => '2026-12-02'), 'an unknown code changes nothing');

$M1 = 'aaaa11112222'; $M2 = 'bbbb11112222'; $M3 = 'cccc11112222'; $M4 = 'dddd11112222';
ok(inst_note($M1, 53, false, false, false, '127.0.0.1', $N - 5 * 86400) === 'new', 'install 1 seen (no move)');
ok(inst_note($M1, 53, false, false, false, '127.0.0.1', $N - 5 * 86400) === 'same', '...same again costs nothing');
ok(inst_note($M1, 53, false, false, false, '127.0.0.1', $N - 5 * 86400, 'm', $N - 5 * 86400) === 'updated', '...the same day, now moving: written');
ok(inst_note($M1, 53, false, false, false, '127.0.0.1', $N - 5 * 86400, 'm', $N - 5 * 86400) === 'same', '...and the same again costs nothing');
ok(inst_note($M1, 53, false, false, false, '127.0.0.1', $N, 'f', $N - 3600) === 'updated', 'install 1 finishes today');
ok(inst_note($M2, 53, false, false, false, '127.0.0.1', $N - 40 * 86400, 'm', $N - 40 * 86400) === 'new', 'install 2 started 40 days ago');
ok(inst_note($M3, 53, false, false, false, '127.0.0.1', $N, 'c', $N) === 'new', 'install 3 only checked');
ok(inst_note($M4, 53, false, false, false, '127.0.0.1', $N - 86400, 'm', $N - 86400) === 'new', 'install 4 started yesterday');
ok(inst_note($M4, 53, false, false, false, '127.0.0.1', $N, 'm', $N) === 'updated', '...and is still going today');
$D = json_decode((string)file_get_contents(inst_file()), true);
$S = inst_stats($D, 'all', $N);
ok($S['mm'] === array('checked' => 4, 'started' => 3, 'finished' => 1, 'going' => 1, 'start7' => 2, 'start30' => 2, 'fin7' => 1, 'fin30' => 1), 'the card figures', json_encode($S['mm']));
$txt = (string)file_get_contents(inst_file());
ok(strpos($txt, '@') === false && !preg_match('/"(done|total|note)"/', $txt), 'the store holds no address and none of the move\'s numbers');
ok(inst_known($M1) && !inst_known('eeee11112222') && !inst_known('') && !inst_known('zz'), 'inst_known: only an app id that has checked in');

echo "B  the never-twice store\n";
$F = mm_done_file($TMP);
ok(preg_match('~[/\\\\][a-f0-9]{40}\.json$~', $F) === 1 && basename($F) !== basename(mm_rate_file($TMP)), 'sha1-named, apart from the rate counter');
$k1 = mm_done_key('Jean.Example@Example.com'); $k2 = mm_done_key('  jean.example@example.com ');
ok($k1 === $k2 && strlen($k1) === 24 && strpos($k1, 'jean') === false, 'one code per address, whatever the capitals; the address is not in it');
ok(mm_done_claim($F, $k1, $N) === true, 'first time: claimed');
ok(mm_done_claim($F, $k1, $N + 86400) === false, 'second time: refused');
ok(mm_done_count($F) === 1, 'one counted');
ok(mm_done_release($F, $k1) === true && mm_done_count($F) === 0 && mm_done_claim($F, $k1, $N) === true, 'a failed send is unmarked, and can go again');
ok(mm_done_claim($F, mm_done_key('old@example.com'), $N - 800 * 86400) === true && mm_done_claim($F, mm_done_key('new@example.com'), $N) === true, 'two more');
$st = json_decode((string)file_get_contents($F), true);
ok(!isset($st['s'][mm_done_key('old@example.com')]) && isset($st['s'][$k1]) && $st['n'] === 3, 'codes over two years old are dropped; the count of emails stays', json_encode($st));
ok(strpos((string)file_get_contents($F), '@') === false, 'no address in the store');
file_put_contents($F, '{not json');
ok(mm_done_claim($F, 'abc', $N) === 'busy' && (string)file_get_contents($F) === '{not json', 'an unreadable store is never started again from empty');
@unlink($F);

echo "B2 the tips-and-offers list (the second box)\n";
$NF = mm_news_file($TMP);
ok(preg_match('~[/\\\\][a-f0-9]{40}\.json$~', $NF) === 1 && basename($NF) !== basename($F) && basename($NF) !== basename(mm_rate_file($TMP)), 'sha1-named, a store of its own');
ok(mm_news_add($NF, 'Jean.Example@Example.com', 'gb', $N) === true && mm_news_add($NF, 'jean.example@example.com', 'GB', $N + 5) === false, 'added once, whatever the capitals');
ok(mm_news_add($NF, 'not an address', 'GB', $N) === false && mm_news_add($NF, 'older@example.com', 'US<', $N - 86400) === true && mm_news_add($NF, 'stop@example.com', '', $N) === true, 'junk refused; two more');
$L = mm_news_list($NF);
ok(count($L) === 3 && $L[0]['e'] === 'jean.example@example.com' && $L[0]['d'] === '2026-12-21' && $L[0]['c'] === 'GB' && $L[2]['e'] === 'older@example.com' && $L[2]['c'] === 'US', 'the list: newest first, the day and the country', json_encode($L));
$OO = array(sha1('stop@example.com') => 1);
ok(count(mm_news_list($NF, $OO)) === 2 && strpos(json_encode(mm_news_list($NF, $OO)), 'stop@') === false, 'someone who said no thanks is never listed');
ok(mm_news_purge($NF, $OO) === 1 && strpos((string)file_get_contents($NF), 'stop@') === false && count(mm_news_list($NF)) === 2 && mm_news_purge($NF, $OO) === 0, '...and is dropped from the store itself');
ok(mm_news_list($TMP . '/nothing.json') === array() && mm_news_purge($TMP . '/nothing.json', $OO) === 0 && !file_exists($TMP . '/nothing.json'), 'no store yet: an empty list, nothing made');
@unlink($NF);

$RVS = (string)file_get_contents(__DIR__ . '/pcm-review.php');
$u1 = strpos($RVS, "\$q['optout'][\$uh] = time();"); $u2 = strpos($RVS, "mm_news_purge(mm_news_file(__DIR__), array(\$uh => 1))");
ok($u1 !== false && $u2 !== false && $u2 > $u1 && $u2 - $u1 < 1200, 'the unsubscribe link deletes them from the list there and then (pcm-review.php)');

echo "C  the words\n";
$f = mm_done_facts(array('emails' => '12345', 'folders' => 14, 'bad' => 99, 'x' => 'y'));
ok($f === array('emails' => 12345, 'folders' => 14, 'bad' => 14), 'numbers only, bounded', json_encode($f));
ok(mm_done_facts('junk') === array('emails' => 0, 'folders' => 0, 'bad' => 0) && mm_done_facts(array('emails' => -5, 'folders' => '<b>')) === array('emails' => 0, 'folders' => 0, 'bad' => 0), 'junk is zeros');
$R = 'https://365techies.co.uk/api/pcm-review.php?rate=1';
$t = mm_done_text(array('emails' => 12345, 'folders' => 14, 'bad' => 0), $R, 'https://365techies.co.uk/api/pcm-review.php?u=x&t=y');
$flat = preg_replace('/\s+/', ' ', $t);
ok(strpos($flat, '12,345 emails in 14 folders are now in your Gmail, under the label "Virgin Media"') !== false, 'says what arrived', substr($flat, 0, 160));
ok(strpos($t, $R) !== false && strpos($flat, 'honest review on the Microsoft Store') !== false && strpos($flat, 'Good or bad') !== false, 'one review ask, with the link');
ok(!preg_match('/five|5[- ]star|\bstars?\b|reward|voucher|discount|prize|free month|small/i', $flat), 'no star count asked for, no reward, never "small"');
ok(strpos($flat, 'We are not connected with Virgin Media or Google') !== false && strpos($flat, 'It is the only one, and we have not kept your address') !== false && strpos($flat, 'tips and offers') === false && strpos($flat, 'never email this address again') !== false, 'not connected, address not kept, a way to stop');
ok(strpos($flat, 'never use a link in an email') !== false && strpos($flat, 'Nothing was deleted from Virgin') !== false, 'the next steps');
ok(!preg_match('/[^\x00-\x7F]/', $t) && strpos($t, 'fewer emails') === false, 'plain ASCII; no "fewer" line when every folder arrived');
foreach (explode("\r\n", $t) as $ln) if (strlen($ln) > 78 && strpos($ln, 'http') !== 0) { ok(false, 'lines stay short', $ln); break; }
$tn = preg_replace('/\s+/', ' ', mm_done_text(array('emails' => 5, 'folders' => 2, 'bad' => 0, 'news' => true), $R, 'https://365techies.co.uk/api/pcm-review.php?u=x&t=y'));
ok(strpos($tn, 'You also asked for occasional PC tips and offers from us') !== false && strpos($tn, 'we have kept this address for that, until you tell us to stop') !== false && strpos($tn, 'have not kept') === false, 'ticked the second box too: the email says the address IS kept, and never says it is not');
$tb = preg_replace('/\s+/', ' ', mm_done_text(array('emails' => 1, 'folders' => 1, 'bad' => 1), $R));
ok(strpos($tb, '1 email is now in your Gmail') !== false && strpos($tb, 'One folder has fewer emails') !== false, 'one email, one folder short');
$t0 = preg_replace('/\s+/', ' ', mm_done_text(array('emails' => 0, 'folders' => 0, 'bad' => 0), $R));
ok(strpos($t0, 'Your Virgin email is now in your Gmail, under the label') !== false, 'no count: still reads properly');
ok(mm_done_html(array('emails' => 5, 'folders' => 2, 'bad' => 0), $R) === '', 'no HTML without the house shell loaded');
if (!defined('RV_LIB')) define('RV_LIB', 1);
ob_start(); include_once __DIR__ . '/pcm-review.php'; ob_end_clean();
$h = mm_done_html(array('emails' => 12345, 'folders' => 14, 'bad' => 2), $R, 'https://365techies.co.uk/api/pcm-review.php?u=x&t=y');
ok(strpos($h, '12,345 emails in 14 folders') !== false && substr_count($h, 'href="' . $R . '"') === 1 && strpos($h, '2 folders have fewer') !== false, 'HTML twin: the same words, one button', (string)strlen($h));
ok(strpos($h, 'You are getting this email because you ticked') !== false && strpos($h, 'it is about the service you pay for') === false && strpos($h, 'Never email this address again') !== false, 'HTML: its own legal line, not the customer one');
ok(strpos($h, '&quot;Virgin Media&quot;') !== false && strpos($h, '<script') === false, 'HTML: escaped');

echo "D  .htaccess\n";
$ht = (string)@file_get_contents(dirname(__DIR__) . '/.htaccess');
preg_match_all('#<FilesMatch "([^"]+)">\s*Require all denied#', $ht, $fm);
$denied = function ($name) use ($fm) { foreach ($fm[1] as $re) if (@preg_match('~' . $re . '~', $name)) return true; return false; };
foreach (array(basename($F), basename($NF), 'pcm-mailmove-lib.php', 'pcm-mailmove-done-test.php', 'pcm-installs-lib.php') as $n) ok($denied($n), $n . ' is refused over HTTP');
ok(!$denied('pcm-mailmove-done.php'), 'pcm-mailmove-done.php stays served');
$gi = (string)@file_get_contents(dirname(__DIR__) . '/.gitignore');
ok(strpos($gi, 'api/' . basename($F)) !== false && strpos($gi, 'api/' . basename($NF)) !== false, 'both stores are gitignored');

echo "E  end to end (PHP's built-in server, a file for the mail server)\n";
$API = $TMP . DIRECTORY_SEPARATOR . 'api'; @mkdir($API);
foreach (array('pcm-mailmove-done.php', 'pcm-mailmove-lib.php', 'pcm-installs-lib.php', 'pcm-geoip-lib.php', 'pcm-vname-lib.php') as $c) copy(__DIR__ . '/' . $c, $API . '/' . $c);
copy(inst_file(), $API . '/pcm-installs.json');
file_put_contents($API . '/pcm-reviewq.json', json_encode(array('optout' => array(sha1('nothanks@example.com') => 1))));
$MAIL = $TMP . DIRECTORY_SEPARATOR . 'mail.log';
function freeport() { for ($i = 0; $i < 50; $i++) { $p = mt_rand(8600, 8990); $s = @fsockopen('127.0.0.1', $p, $e, $es, 0.2); if (!$s) return $p; fclose($s); } return 8778; }
$PORT = freeport();
$proc = proc_open(array(PHP_BINARY, '-S', '127.0.0.1:' . $PORT, '-t', $API), array(0 => array('pipe', 'r'), 1 => array('file', 'NUL', 'w'), 2 => array('file', 'NUL', 'w')), $pipes, null, getenv() + array('MM_FAKE_MAIL' => $MAIL));
$up = false; for ($i = 0; $i < 50; $i++) { $s = @fsockopen('127.0.0.1', $PORT, $e, $es, 0.2); if ($s) { fclose($s); $up = true; break; } usleep(100000); }
ok($up, 'api up');
function req($body, $method = 'POST', $hdr = '') {
    global $PORT;
    $ctx = stream_context_create(array('http' => array('method' => $method, 'header' => "Content-Type: application/json\r\n" . $hdr, 'content' => $method === 'POST' ? (is_string($body) ? $body : json_encode($body)) : '', 'ignore_errors' => true, 'timeout' => 15)));
    $r = @file_get_contents('http://127.0.0.1:' . $PORT . '/pcm-mailmove-done.php', false, $ctx);
    return json_decode((string)$r, true);
}
$mails = function () use ($MAIL) { $o = array(); foreach (array_filter(explode("\n", (string)@file_get_contents($MAIL))) as $l) $o[] = json_decode($l, true); return $o; };
$good = array('machine' => $M1, 'ver' => 54, 'gmail' => 'Jean.Example@example.com', 'emails' => 2500, 'folders' => 6, 'bad' => 0);
$r = req('', 'GET'); ok(($r['error'] ?? '') === 'method', 'GET refused');
$r = req($good, 'POST', "Origin: https://evil.example\r\n"); ok(($r['error'] ?? '') === 'bad request', 'another site\'s page refused');
$r = req('nope'); ok(($r['error'] ?? '') === 'bad request', 'not JSON refused');
$r = req(array('machine' => 'eeee11112222') + $good); ok(($r['error'] ?? '') === 'machine', 'an app id that never checked in: refused');
$r = req(array('gmail' => 'not an address') + $good); ok(($r['error'] ?? '') === 'email', 'a bad address refused');
$r = req(array('website' => 'x') + $good); ok(!empty($r['ok']) && count($mails()) === 0, 'honeypot: ok, nothing sent');
$r = req(array('gmail' => 'nothanks@example.com') + $good); ok(!empty($r['ok']) && count($mails()) === 0, 'an address on the no-thanks list: ok, nothing sent');
touch($MAIL . '.fail');
$r = req($good); ok(($r['error'] ?? '') === 'send' && count($mails()) === 0, 'the mail server says no: "send"');
@unlink($MAIL . '.fail');
$r = req($good); $m = $mails();
ok(!empty($r['ok']) && empty($r['already']) && count($m) === 1, '...and the next try goes', json_encode($r));
ok(($m[0]['to'] ?? '') === 'jean.example@example.com' && ($m[0]['subject'] ?? '') === 'Your Virgin email is all in Gmail' && strpos(preg_replace('/\s+/', ' ', (string)($m[0]['text'] ?? '')), '2,500 emails in 6 folders') !== false, 'the email: to them, with their numbers');
$r = req(array('machine' => $M2) + $good); ok(!empty($r['ok']) && !empty($r['already']) && count($mails()) === 1, 'the same address again, from another PC: ok, not sent twice');
$r = req(array('gmail' => 'two@example.com') + $good);   // the PC's 3rd counted try today
$r = req(array('gmail' => 'three@example.com') + $good);
ok(($r['error'] ?? '') === 'rate' && count($mails()) === 2, 'three a day per PC, then "rate"', json_encode($r) . ' ' . count($mails()));
$all = '';
foreach (scandir($API) as $c) if (substr($c, -5) === '.json' && $c !== 'pcm-reviewq.json') $all .= (string)file_get_contents($API . '/' . $c);
ok(strpos($all, '@') === false && stripos($all, 'jean') === false && !file_exists(mm_news_file($API)), 'nobody ticked the second box: no address is kept in any store, and there is no list');
// the second box, from another PC (its own daily allowance)
$g4 = array('machine' => $M4, 'ver' => 54, 'emails' => 10, 'folders' => 1, 'bad' => 0);
$r = req(array('gmail' => 'quiet@example.com', 'tell' => 0, 'news' => 0) + $g4); ok(!empty($r['ok']) && count($mails()) === 2 && !file_exists(mm_news_file($API)), 'neither box: ok, nothing sent, nothing kept');
$r = req(array('gmail' => 'Tips.Only@example.com', 'tell' => 0, 'news' => 1) + $g4);
$nl = mm_news_list(mm_news_file($API));
ok(!empty($r['ok']) && count($mails()) === 2 && count($nl) === 1 && $nl[0]['e'] === 'tips.only@example.com', 'the second box only: on the list, no finish email', json_encode($nl));
$r = req(array('gmail' => 'both@example.com', 'tell' => 1, 'news' => 1) + $g4); $m = $mails();
ok(!empty($r['ok']) && count($m) === 3 && count(mm_news_list(mm_news_file($API))) === 2 && strpos(preg_replace('/\s+/', ' ', (string)$m[2]['text']), 'we have kept this address for that') !== false, 'both boxes: the email goes, says the address is kept, and they are on the list');
$r = req(array('gmail' => 'nothanks@example.com', 'tell' => 0, 'news' => 1) + array('machine' => $M3) + $g4);
ok(!empty($r['ok']) && count(mm_news_list(mm_news_file($API))) === 2, 'someone on the no-thanks list is never added');
$all2 = '';
foreach (scandir($API) as $c) if (substr($c, -5) === '.json' && $c !== 'pcm-reviewq.json' && $c !== basename(mm_news_file($API))) $all2 .= (string)file_get_contents($API . '/' . $c);
ok(strpos($all2, '@') === false, 'the addresses are in the list store and nowhere else');
ok(mm_done_count(mm_done_file($API)) === 3, 'three emails counted for the portal');
@proc_terminate($proc); @proc_close($proc);

rrm($TMP);
echo "\n" . ($fails ? "pcm-mailmove-done-test: $fails FAILED\n" : "pcm-mailmove-done-test: all passed\n");
exit($fails ? 1 : 0);
