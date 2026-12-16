<?php
/*
 * PC Manager's free month: the one optional question when it ends - "what stopped you?" (16 Dec 2026).
 *
 * WHY (owner, 16 Dec 2026: "research what we have to do ... so people pay for the 365 PC Manager", then "build the 1 to 3").
 * About 300 free months had ended and nobody had bought; we hold no email for those people, so the app is the only place to
 * ask. POST from the app {key (the PC's own free-month key), why (one of PLUS_WHY)} -> {ok}. Nothing typed, no name, no
 * machine id: the answer is kept on that free month's record (pcm-plus-lib.php plus_trial_why) and the staff installs card
 * counts them. Only a real free-month key can answer, so there is nothing here to flood.
 * NO closing tag in this file.
 */
error_reporting(0);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');
require_once __DIR__ . '/pcm-plus-lib.php';
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { http_response_code(405); echo '{"ok":false,"error":"method"}'; exit; }
$in = json_decode((string)file_get_contents('php://input', false, null, 0, 2000), true);
if (!is_array($in)) { echo '{"ok":false,"error":"bad request"}'; exit; }
$ok = plus_trial_why(strtoupper(trim((string)($in['key'] ?? ''))), (string)($in['why'] ?? ''));
echo json_encode(array('ok' => $ok));
