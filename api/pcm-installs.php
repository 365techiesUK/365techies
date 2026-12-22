<?php
/*
 * 365 PC Manager installs - the staff portal's figures. 1 Oct 2026.
 * POST {stoken, machine, who} (a valid 12h portal staff session, as visitors.php) -> inst_stats() over
 * api/pcm-installs.json (see pcm-installs-lib.php), plus the download clicks the live view counted
 * (visitors-stats.json, page /~dl/pcm/) for the same 7 and 30 days, so the two sit side by side.
 * who: free (the default - everyone not on a plan) | unlinked | plan | all. NO closing tag in this file.
 * 7 Oct 2026: do=ours marks the internet connection the staff member is on as ours (our own PCs on it are left out of the
 * figures from their next hourly check-in), do=notours unmarks it; otherwise read-only, except that opening the card from
 * a marked connection re-confirms it (at most once a day) so it does not lapse. The answer carries ours: {nets, here,
 * hereBy, hereSince} - never an address.
 * 9 Oct 2026 (owner: "people that have got the free version ... a 30-day trial ... fully featured"): the answer also carries
 * rows: each install in the chosen group (newest seen first, up to 400) - its anonymous id, country, version, Windows 10,
 * first / last seen, days used, how it's doing (using | once | stopped | soon) and its free month (pcm-plus-lib.php
 * plus_trial_states). do=newslist (21 Dec 2026) adds news_rows: the tips-and-offers mailing list, for staff only.
 * do=trial {ids: [...]} gives each a free month: only installs never linked to us (a customer's PC is
 * looked after through their record), not our own, and never twice.
 */
error_reporting(0);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');
require_once __DIR__ . '/visitors-tally-lib.php';   // the staff check (vis_staff_ok); top-level scope on purpose
require_once __DIR__ . '/pcm-installs-lib.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo json_encode(array('ok' => false, 'error' => 'method')); exit; }
$in = json_decode((string)file_get_contents('php://input'), true);
if (!is_array($in)) $in = $_POST;
if (!vis_staff_ok($in, __DIR__)) { http_response_code(403); echo json_encode(array('ok' => false, 'error' => 'auth')); exit; }

$who = (string)(isset($in['who']) ? $in['who'] : 'free');
if (!in_array($who, array('free', 'unlinked', 'plan', 'all'), true)) $who = 'free';
$ip = (string)(isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '');
$do = (string)(isset($in['do']) ? $in['do'] : '');
$note = '';
require_once __DIR__ . '/pcm-plus-lib.php';   // 9 Oct 2026: free months (top-level scope on purpose)
require_once __DIR__ . '/pcm-vname-lib.php';   // the version as people see it ("36.1")
// who pressed it: the staff session's own sign-in name ("steve@..." -> "Steve")
$tok = preg_replace('/[^a-f0-9]/', '', (string)(isset($in['stoken']) ? $in['stoken'] : ''));
$sdb = $tok !== '' ? @json_decode((string)@file_get_contents(__DIR__ . '/pcm-data.json'), true) : null;
$srec = (is_array($sdb) && isset($sdb['staff'][$tok]) && is_array($sdb['staff'][$tok])) ? $sdb['staff'][$tok] : array();
$slogin = (string)(isset($srec['login']) ? $srec['login'] : (isset($srec['email']) ? $srec['email'] : ''));
$by = ucfirst(strtolower(preg_replace('/[^A-Za-z]/', '', (string)strstr($slogin . '@', '@', true))));
$given = array();
if ($do === 'trial') {
    $d0 = @json_decode((string)@file_get_contents(inst_file()), true);
    $ids = isset($in['ids']) && is_array($in['ids']) ? array_slice($in['ids'], 0, 200) : array();
    $n = 0; $skip = 0; $busy = 0; $nosale = 0;
    foreach ($ids as $iid) {
        $iid = (string)$iid;
        $e = (is_array($d0) && plus_is_mhash($iid) && isset($d0['m'][$iid]) && is_array($d0['m'][$iid])) ? $d0['m'][$iid] : null;
        if (!$e || !empty($e['k']) || !empty($e['p']) || !empty($e['o'])) { $skip++; continue; }   // linked, on a plan, ours, or unknown
        if (plus_no_sale($e['c'] ?? '')) { $nosale++; continue; }   // 11 Oct 2026: a country Lemon Squeezy won't sell to (pcm-plus-lib PLUS_NO_SALE)
        $r = plus_trial_give($iid, $by !== '' ? $by : 'Staff');
        if (!empty($r['ok'])) { $n++; $given[] = $iid; } elseif (($r['error'] ?? '') === 'busy') $busy++; else $skip++;
    }
    $note = $n ? ($n === 1 ? 'Given: 30 days free.' : 'Given to ' . $n . ' PCs: 30 days free each.') . ' Each PC is told within the hour, once it is on 36.1 (older copies update themselves first).'
        : ($busy ? 'That did not save - try again.' : 'Nothing given - those PCs have had a free month already, or are linked to a customer.');
    if ($n && $skip) $note .= ' ' . $skip . ' left out (had one already, or linked to a customer).';
    if ($nosale) $note .= ' ' . $nosale . ($nosale === 1 ? ' PC is' : ' PCs are') . ' in a country our payment company won\'t sell to, so no free month there.';
} elseif ($do === 'ours' || $do === 'notours') {
    $okM = inst_mark_ours($ip, $by !== '' ? $by : 'Staff', $do === 'ours');
    $note = $do === 'ours' ? ($okM ? 'Done - PCs on this connection are left out from their next check-in (within the hour).' : 'That did not save - try again.')
        : ($okM ? 'Done - PCs on this connection count again from their next check-in.' : 'This connection was not marked.');
} else {
    inst_mark_ours($ip, '', true, null, true);   // opened from a marked connection: keep it from lapsing (once a day)
}
$d = @json_decode((string)@file_get_contents(inst_file()), true);
$out = inst_stats(is_array($d) ? $d : array(), $who);
$out['mm_by'] = inst_moves_by(is_array($d) ? $d : array());   // 22 Dec 2026: email moves, free and plan, for the top row
$out['ours_info'] = inst_ours_info(is_array($d) ? $d : array(), $ip);
// 29 Oct 2026: customers' PCs where someone else (another Windows login) runs PC Manager, not signed in - named from the
// customer records, for staff only (each person is their own plan)
$out['extra_people'] = inst_extra_people(is_array($d) ? $d : array(), $sdb);
$links = inst_link_times($sdb);   // 21 Dec 2026: when each PC was signed in as a customer, for the free-month count
unset($sdb);
$out['note'] = $note;
$out['given'] = $given;
// 9 Oct 2026: the installs themselves (for "Give 30 days free"), with each one's free month
plus_trial_tidy();
$tstates = plus_trial_states();
$out['rows'] = inst_rows(is_array($d) ? $d : array(), $who, $tstates);
$out['act'] = inst_activity(is_array($d) ? $d : array(), $who, $tstates);   // 21 Dec 2026: what these PCs have done
// 29 Oct 2026 (owner: "build the trial count on the installs card"): how many free months turned into a plan or a sale
$out['trial_sum'] = inst_trial_summary(is_array($d) ? $d : array(), $tstates, plus_bought_installs(), null, $links);
$out['trial_days'] = PLUS_TRIAL_DAYS;
$out['trial_min_ver'] = PLUS_TRIAL_MIN_VER;
// 13 Oct 2026: the newest build (the self-updater's version.json), so the list can say which PCs still in use haven't updated yet
$vj = @json_decode((string)@file_get_contents(dirname(__DIR__) . '/downloads/pcm/version.json'), true);
$out['latest'] = is_array($vj) ? (int)($vj['ver'] ?? 0) : 0;
$out['latest_vn'] = $out['latest'] && function_exists('pcm_vname') ? pcm_vname($out['latest']) : '';

// download clicks (the live view's tally): each visitor once a day, by country - and (11 Oct 2026) the page each came
// from (vis_dl_tally, visitors-tally-lib.php)
$vs = @json_decode((string)@file_get_contents(__DIR__ . '/visitors-stats.json'), true);
$out['downloads'] = vis_dl_tally($vs, 'pcm');
// 14 Oct 2026: on a phone, tablet or Mac the download opens "Send it to your computer" - the links they sent themselves
$out['sends'] = vis_dl_tally($vs, 'pcm', 8, 'send');
// 28 Oct 2026: our other Store programs for the Computers banner. Techies PDF and Techies Move don't report installs, so
// the site's download clicks; 365 Games = visits to /games/ (the Store app opens there)
$out['others'] = array('tpdf' => vis_dl_tally($vs, 'tpdf', 0), 'tmove' => vis_dl_tally($vs, 'tmove', 0), 'games' => vis_page_tally($vs, '/games/'));
// 29 Oct 2026 (build 47): what people sent with Suggest an idea in the app (pcm-ideas-lib.php), newest first
require_once __DIR__ . '/pcm-ideas-lib.php';
$out['ideas'] = ideas_recent(60);
// 21 Dec 2026: how many "move finished" emails have gone to people who ticked the box asking for one (a count only)
require_once __DIR__ . '/pcm-mailmove-lib.php';
$out['mm_emails'] = mm_done_count(mm_done_file(__DIR__));
// ...and the tips-and-offers mailing list: people who ticked the SECOND box. The card shows the count; do=newslist (the
// card's Download button) sends the addresses to the signed-in staff member, each with its own unsubscribe link, after
// dropping anyone who has said no thanks. Never anyone else's address: only those who ticked.
$rvq = @json_decode((string)@file_get_contents(__DIR__ . '/pcm-reviewq.json'), true);
$optout = (is_array($rvq) && isset($rvq['optout']) && is_array($rvq['optout'])) ? $rvq['optout'] : array();
unset($rvq);
if ($do === 'newslist') {
    mm_news_purge(mm_news_file(__DIR__), $optout);
    $rows = mm_news_list(mm_news_file(__DIR__), $optout);
    if (!defined('RV_LIB')) define('RV_LIB', 1);
    @include_once __DIR__ . '/pcm-review.php';   // rv_unsub_url; top-level scope on purpose
    $salt = function_exists('rv_salt') ? (string)rv_salt() : '';
    foreach ($rows as $i => $r) $rows[$i]['u'] = ($salt !== '' && function_exists('rv_unsub_url')) ? rv_unsub_url($r['e'], $salt) : '';
    $out['news_rows'] = $rows;
}
$out['mm_news'] = count(mm_news_list(mm_news_file(__DIR__), $optout));
echo json_encode($out);
