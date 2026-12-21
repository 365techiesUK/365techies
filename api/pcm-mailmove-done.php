<?php
/*
 * 365 PC Manager build 54 - the "move finished" email in the free Virgin email tools. 21 Dec 2026.
 *
 * Only for people who ticked "Email me when my move has finished, and ask me how it went" on the form where they
 * type their Gmail address. When their move finishes the app POSTs JSON {machine, ver, gmail, emails, folders, bad}:
 * the Gmail address the email went into, and three numbers. We send ONE email to that address (pcm-mailmove-lib.php
 * mm_done_text / mm_done_html): it has finished, what to do next, and one line asking for an honest Microsoft Store
 * review. No reward, no star count asked for.
 * A SECOND box, also off unless ticked - "Also send me occasional PC tips and offers from 365 Techies" - arrives in
 * the same post as "news":1 ("tell":0 when the first box was left alone). Only then is the address kept, on the
 * mailing list (mm_news_add), with the day and the country; the finish email then says so.
 * Reply: {"ok":true} (sent, or that address has had it already) or {"ok":false,"error":"<code>"} - codes: method,
 * bad request, machine, email, rate, busy, unavailable, send. The app tries again later on rate, busy and send.
 *
 * KEEPS NO ADDRESS unless they ticked the second box. Otherwise the address is used to send the one email. What is written: the day's rate counter (3 per PC,
 * 8 per caller IP as a daily hash, 400 in all per UTC day) and a one-way scramble of the address so it is never
 * emailed twice (mm_done_claim). Only a copy of the app that has checked in before is answered, an address on our
 * "no thanks" list gets nothing, and the words are fixed: nothing the caller sends is printed in the email but the
 * three numbers. A filled-in honeypot field ("website") gets {"ok":true} and nothing else happens.
 * NO closing tag in this file.
 */
@ini_set('display_errors', '0');
error_reporting(0);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

function mmd_out($a) { echo json_encode($a, JSON_UNESCAPED_SLASHES); exit; }
function mmd_fail($e) { mmd_out(array('ok' => false, 'error' => $e)); }

if (!isset($_SERVER['REQUEST_METHOD']) || $_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); mmd_fail('method'); }
// the app sends no Origin; a browser that does must be on our own site
$src = isset($_SERVER['HTTP_ORIGIN']) ? $_SERVER['HTTP_ORIGIN'] : (isset($_SERVER['HTTP_REFERER']) ? $_SERVER['HTTP_REFERER'] : '');
if ($src !== '' && strpos($src, '365techies.co.uk') === false) { http_response_code(403); mmd_fail('bad request'); }

require __DIR__ . '/pcm-mailmove-lib.php';       // top-level scope on purpose (functions only)
require_once __DIR__ . '/pcm-installs-lib.php';  // inst_known

$raw = (string)file_get_contents('php://input', false, null, 0, 4096);
$in = json_decode($raw, true);
if (!is_array($in)) mmd_fail('bad request');
if (!empty($in['website'])) mmd_out(array('ok' => true));   // honeypot: a person never fills it

$machine = mm_machine(isset($in['machine']) ? $in['machine'] : '');
if ($machine === '' || !inst_known($machine)) mmd_fail('machine');
$to = strtolower(mm_clean(isset($in['gmail']) ? $in['gmail'] : ''));
if (!mm_email_ok($to)) mmd_fail('email');
$facts = mm_done_facts($in);
$tell = !isset($in['tell']) || !empty($in['tell']);   // the first box: the one email
$news = !empty($in['news']);                          // the second box: tips and offers, until they say stop
if (!$tell && !$news) mmd_out(array('ok' => true));
$facts['news'] = $news;

// an address that has said "no thanks" to us (pcm-review.php's opt-out list, keyed by sha1 of the address): nothing goes
$rq = @json_decode((string)@file_get_contents(__DIR__ . '/pcm-reviewq.json'), true);
if (is_array($rq) && isset($rq['optout'][sha1($to)])) mmd_out(array('ok' => true));
unset($rq);

// the test suite's stand-in for the mail server: ONLY under PHP's built-in test server, as mm_hook does for Slack
$fake = (PHP_SAPI === 'cli-server' && getenv('MM_FAKE_MAIL')) ? (string)getenv('MM_FAKE_MAIL') : '';
if ($fake === '') {
    if (!defined('RV_LIB')) define('RV_LIB', 1);
    @include_once __DIR__ . '/pcm-review.php';   // the mail sender and the house email shell; top-level scope on purpose
    if (!function_exists('rv_send_raw')) mmd_fail('unavailable');
}

$rt = mm_rate_take(mm_rate_file(__DIR__), array(array('d:' . $machine, 3), array('di:' . mm_ip_key(), 8), array('dn', 400)));
if ($rt === 'busy') mmd_fail('busy');
if ($rt !== true) mmd_fail('rate');

if ($news) {
    $cc = function_exists('geo_cc') ? (string)geo_cc(isset($_SERVER['REMOTE_ADDR']) ? (string)$_SERVER['REMOTE_ADDR'] : '') : '';
    if (mm_news_add(mm_news_file(__DIR__), $to, $cc) === 'busy') mmd_fail('busy');   // the app tries again later
}
if (!$tell) mmd_out(array('ok' => true));

$store = mm_done_file(__DIR__);
$key = mm_done_key($to);
$claim = mm_done_claim($store, $key);
if ($claim === 'busy') mmd_fail('busy');
if ($claim !== true) mmd_out(array('ok' => true, 'already' => 1));   // one email per address, ever

$rate = function_exists('msr_rate_url') ? msr_rate_url() : 'https://365techies.co.uk/api/pcm-review.php?rate=1';
$unsub = (function_exists('rv_unsub_url') && function_exists('rv_salt')) ? rv_unsub_url($to, rv_salt()) : '';
$text = mm_done_text($facts, $rate, $unsub);
if ($fake !== '') {
    $sent = !file_exists($fake . '.fail')
        && @file_put_contents($fake, json_encode(array('to' => $to, 'subject' => mm_done_subject(), 'text' => $text)) . "\n", FILE_APPEND) !== false;
} else {
    $sent = (bool)rv_send_raw($to, mm_done_subject(), $text, '', '', mm_done_html($facts, $rate, $unsub));
}
if (!$sent) { mm_done_release($store, $key); mmd_fail('send'); }
mmd_out(array('ok' => true));
