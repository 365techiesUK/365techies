<?php
/*
 * The paid app abroad - "Unlock everything" (pcm-plus-lib.php, 8 Oct 2026). CLI only:
 *   C:\tools\php\php.exe -d extension=mbstring api/pcm-plus-test.php
 * The key store, the switch and the config are temp files; the country lookups use the real tables (api/geoip).
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
error_reporting(E_ALL);
$TMP = sys_get_temp_dir() . '/pcm-plus-test-' . getmypid();
@mkdir($TMP);
define('PLUS_FILE', $TMP . '/pcm-plus.json');
define('PLUS_OFF', $TMP . '/pcm-buy.off');
define('PLUS_CONFIG', $TMP . '/pcm-buy-config.php');
define('PLUS_FX_FILE', $TMP . '/pcm-fx.json');   // the exchange rates: a temp file, and never fetched from the ECB here
define('PLUS_FX_NOFETCH', true);
require __DIR__ . '/pcm-plus-lib.php';
function TMP_SECRET_FILE() { return sys_get_temp_dir() . '/pcm-plus-test-secret-' . getmypid() . '.php'; }
$fails = 0;
function check($ok, $what, $detail = '') { global $fails; echo ($ok ? "  PASS  " : "  FAIL  ") . $what . ($ok ? '' : "  [" . $detail . "]") . "\n"; if (!$ok) $fails++; }

echo "A  switched off until the owner says go\n";
check(plus_offer_out('US', 'abc') === array(), 'no config: a check-in\'s answer gains nothing (the app behaves as before)');
copy(__DIR__ . '/pcm-buy-config.php', PLUS_CONFIG);
// 29 Oct 2026 (owner: "move the prices off GitHub"): the shipped config names no price - the prices are server-only
// (api/pcm-buy-prices.php, beside the config). Without that file nothing is on sale: never a Buy button with no price.
check(plus_config()['on'] && plus_config()['price'] === '' && plus_offer_out('US', 'abc') === array(), 'the config as shipped, alone: switched on, but no price - nothing on sale');
file_put_contents(plus_prices_file(), "<?php\n\$BUY_PRICE = 'US\$12.34 for 1 year - does not renew';\n\$BUY_USD = '12.34';\n");
// 12 Oct 2026 (owner: "go ahead and put it live"): switched ON - PayPal in its countries, FastSpring still on its TEST checkout
check(plus_config()['on'] && (plus_offer_out('US', 'abc')['offer'] ?? '') === 'buy' && plus_offer_out('DE', 'abc') === array(), 'the config as shipped + its prices file (12 Oct 2026): ON - the US is offered Buy; Germany not until FastSpring is live');
@unlink(plus_prices_file());
file_put_contents(PLUS_CONFIG, "<?php\n\$BUY_ON = true;\n\$BUY_URL = '';\n");
check(plus_offer_out('US', 'abc') === array(), 'switched on, but no checkout link: still nothing');
file_put_contents(PLUS_CONFIG, "<?php\n\$BUY_ON = false;\n\$BUY_URL = 'https://pay.example.com/checkout?id={id}';\n\$BUY_PRICE = '\$29 a year';\n\$BUY_PROVIDER = 'Paddle';\n");
check(plus_offer_out('US', 'abc') === array(), 'a checkout link, but switched off: nothing');
file_put_contents(PLUS_CONFIG, "<?php\n\$BUY_ON = true;\n\$BUY_URL = 'https://pay.example.com/checkout?id={id}';\n\$BUY_PRICE = '\$29 a year';\n\$BUY_PROVIDER = 'Paddle';\n");
check(plus_enabled(), 'switched on with a checkout link: on');
file_put_contents(PLUS_OFF, '');
check(!plus_enabled() && plus_offer_out('US', 'abc') === array(), 'api/pcm-buy.off on the server: stopped at once, no deploy');
@unlink(PLUS_OFF);

echo "B  who is offered what\n";
$o = plus_offer_out('US', 'a1b2 c3');
check($o === array('offer' => 'buy', 'buy_url' => 'https://pay.example.com/checkout?id=a1b2%20c3', 'buy_price' => '$29 a year'), 'the US: buy, with the checkout link (its install id filled in) and the price as written', json_encode($o));
check(plus_offer_out('ng', 'x')['offer'] === 'buy' && plus_offer_out('CZ', 'x')['offer'] === 'buy', 'anywhere else abroad: buy');
foreach (array('GB', 'IM', 'JE', 'GG', '') as $c) check(plus_offer_out($c, 'x') === array('offer' => 'plan'), 'country "' . $c . '": our support plans, as now');
// 11 Oct 2026: the countries Lemon Squeezy won't sell to - no offer at all (the free app)
foreach (array('RU', 'ru', 'IR', 'KP', 'CU', 'SY', 'YE', 'SD', 'SS') as $c) check(plus_offer_out($c, 'x') === array(), 'country "' . $c . '": Lemon Squeezy won\'t sell there - no Buy offer');
check(count(explode(',', PLUS_NO_SALE)) === 17 && plus_no_sale(' ru ') && !plus_no_sale('NG') && !plus_no_sale('US') && !plus_no_sale(''), '17 countries; Nigeria, the US and "not known" are not on it');
check(plus_offer_out('NG', 'x')['offer'] === 'buy' && plus_offer_out('IN', 'x')['offer'] === 'buy', 'Nigeria and India are still offered it');
check(plus_config()['provider'] === 'paddle' && plus_config()['price'] === '$29 a year', 'the config read as data, never run');
file_put_contents(PLUS_CONFIG, "<?php \$BUY_ON = true; \$BUY_URL = 'http://not-secure.example.com/'; \$BUY_PRICE = '\$5';");
check(!plus_enabled() && plus_offer_out('US', 'x') === array(), 'a checkout link that is not https: off');
file_put_contents(PLUS_CONFIG, "<?php\n\$BUY_ON = true;\n\$BUY_URL = 'https://pay.example.com/checkout?id={id}';\n\$BUY_PRICE = '\$29 a year';\n");

echo "C  keys\n";
$T = gmmktime(12, 0, 0, 10, 8, 2026);
check(plus_issue('not an email', 1, 'Steve', 'staff', '', '', $T) === null && !file_exists(PLUS_FILE), 'no email: no key');
list($k1, $id1) = plus_issue('Buyer@Example.com ', 1, 'Steve', 'staff', '', 'a test', $T);
check(plus_is_key($k1) && preg_match('/^UNLK-[2-9A-HJKMNP-Z]{4}-[2-9A-HJKMNP-Z]{4}-[2-9A-HJKMNP-Z]{4}$/', $k1) && strlen($id1) === 10, 'a key "UNLK-XXXX-XXXX-XXXX" (no 0/O/1/I/L), and an id for the portal', $k1);
$raw = file_get_contents(PLUS_FILE);
check(strpos($raw, $k1) === false && strpos($raw, substr($k1, 5, 9)) === false && strpos($raw, 'buyer@example.com') !== false, 'kept as a one-way hash, never the key; the email kept to find a buyer\'s key', $raw);
check(!plus_is_key('AUDT-HOME-0001') && !plus_is_key('SB1234567890') && !plus_is_key('UNLK-AAAA-AAAA') && !plus_is_key('UNLK-AAAA-AAAA-AAA0') && plus_is_key(strtolower($k1)), 'never mistaken for a customer key; typed in lower case is fine');
$r = plus_check($k1, 'aaaa1111bbbb2222', true, $T + 60);
check($r['ok'] === true && $r['expires'] === strtotime('+1 year', $T), 'activated on a PC: good for a year', json_encode($r));
check(plus_check($k1, 'aaaa1111bbbb2222', false, $T + 3600)['ok'] === true, 'that PC\'s next check-in: still good');
check(plus_check($k1, 'cccc3333dddd4444', false, $T)['error'] === 'not_this_pc', 'another PC checking in with it (never activated there): not this PC');
check(plus_check($k1, 'cccc3333dddd4444', true, $T)['ok'] && plus_check($k1, 'eeee5555ffff6666', true, $T)['ok'], 'second and third PCs activated');
check(plus_check($k1, '9999000011112222', true, $T)['error'] === 'too_many_pcs', 'a fourth PC: refused (' . PLUS_MAX_PCS . ' PCs a key)');
check(plus_check($k1, 'aaaa1111bbbb2222', false, strtotime('+1 year', $T) + 60)['error'] === 'expired', 'a year on: expired');
check(plus_check('UNLK-2345-6789-ABCD', 'aaaa1111bbbb2222', true, $T)['error'] === 'unknown' && plus_check('nonsense', 'aaaa1111bbbb2222', true, $T)['error'] === 'unknown', 'a key we never issued: unknown');
check(plus_check($k1, 'zz', true, $T)['error'] === 'not_this_pc', 'no usable machine id: refused');
list($k2, $id2) = plus_issue('life@example.com', 0, 'David', 'staff', '', '', $T + 10);
check(plus_check($k2, 'aaaa1111bbbb2222', true, $T + 50 * 365 * 86400)['ok'] === true, 'a lifetime key: good fifty years on');

echo "D  staff\n";
check(plus_set_status($id1, 'revoked') && plus_check($k1, 'aaaa1111bbbb2222', false, $T)['error'] === 'revoked', 'revoked (a refund): the key stops working at the next check-in');
check(!plus_set_status($id1, 'revoked') && !plus_set_status('nope', 'revoked') && !plus_set_status($id1, 'nonsense'), 'nothing to change: nothing written');
check(plus_set_status($id1, 'active') && plus_check($k1, 'aaaa1111bbbb2222', false, $T)['ok'], 'and back on');
check(plus_free_pcs($id1) && plus_check($k1, '9999000011112222', true, $T)['ok'], 'free its PC slots: a new PC can be activated');
check(plus_note_run($k1, $T + 100) && plus_note_run($k1, $T + 200) && !plus_note_run('UNLK-2345-6789-ABCD', $T) && !plus_note_run('nonsense', $T), 'full services served are counted on the key (never on an unknown one)');
$L = plus_list();
$r1 = null; foreach ($L as $x) if ($x['id'] === $id1) $r1 = $x;
check($r1['runs'] === 2 && $r1['last_run'] === $T + 200, 'the staff card sees how many and when', json_encode($r1));
check(count($L) === 2 && $L[0]['email'] === 'life@example.com' && $L[1]['last4'] === substr($k1, -4) && $L[1]['pcs'] === 1 && !isset($L[0]['key']) && strpos(json_encode($L), $k1) === false, 'the list: newest first, last four only, never the key', json_encode($L));
file_put_contents(PLUS_FILE, '{broken');
check(plus_issue('a@b.co', 1, 'Steve') === null && file_get_contents(PLUS_FILE) === '{broken' && plus_check($k1, 'aaaa1111bbbb2222', false)['error'] === 'busy', 'an unreadable store is never overwritten; keys answer "busy", not "unknown"');

echo "E  Lemon Squeezy's webhook (8 Oct 2026)\n";
@unlink(PLUS_FILE);
file_put_contents(PLUS_CONFIG, "<?php\n\$BUY_ON = false;\n\$LS_VARIANTS = '777:life, 555:year';\n");
$SECRET = 'test-signing-secret-1234';
$mails = array();
$mailer = function ($to, $key, $exp) use (&$mails) { $mails[] = array($to, $key, $exp); return true; };
$ev = function ($name, $type, $id, $attrs, $custom = array(), $test = false) {
    return json_encode(array('meta' => array('event_name' => $name, 'test_mode' => $test, 'custom_data' => (object)$custom), 'data' => array('type' => $type, 'id' => (string)$id, 'attributes' => $attrs)));
};
$sign = function ($raw) use ($SECRET) { return hash_hmac('sha256', $raw, $SECRET); };
$T = gmmktime(12, 0, 0, 10, 8, 2026);
$order = array('status' => 'paid', 'user_email' => 'Buyer@Example.com', 'order_number' => 1001, 'currency' => 'USD', 'total' => 2900, 'refunded' => false, 'first_order_item' => array('variant_id' => 999, 'product_id' => 1));
$raw = $ev('order_created', 'orders', 5001, $order, array('install' => 'a1b2c3d4e5f60718'));
check(plus_ls_handle($raw, $sign($raw), '', $mailer, $T)[0] === 503, 'no signing secret on the server yet: 503 (Lemon Squeezy tries again later)');
check(plus_ls_handle($raw, 'deadbeef', $SECRET, $mailer, $T)[0] === 401 && plus_ls_handle($raw, '', $SECRET, $mailer, $T)[0] === 401 && plus_ls_handle($raw . ' ', $sign($raw), $SECRET, $mailer, $T)[0] === 401 && !$mails && !file_exists(PLUS_FILE),
    'a wrong, missing or stale signature: 401, nothing made');
$r = plus_ls_handle($raw, strtoupper($sign($raw)), $SECRET, $mailer, $T);
check($r[0] === 200 && preg_match('/^key [a-f0-9]{10} made and emailed$/', $r[1]) && count($mails) === 1 && $mails[0][0] === 'buyer@example.com' && plus_is_key($mails[0][1]) && $mails[0][2] === strtotime('+1 year', $T),
    'a paid order: a key for a year (variant not listed), emailed to the buyer', json_encode(array($r, $mails)));
$k = plus_list()[0];
check($k['provider'] === 'lemonsqueezy' && $k['note'] === 'Lemon Squeezy order #1001 USD 29.00, variant 999 (a year)' && $k['by'] === 'checkout' && !$k['test'], 'listed for the staff card: the order number, what was paid, the variant (for LS_VARIANTS)', json_encode($k));
$st = json_decode(file_get_contents(PLUS_FILE), true); $e1 = current($st['keys']);
check($e1['install'] === 'a1b2c3d4e5f60718' && $e1['order'] === '5001' && strpos(file_get_contents(PLUS_FILE), $mails[0][1]) === false, 'the install it came from and the order kept; the key itself never');
check(plus_check($mails[0][1], 'aaaa1111bbbb2222', true, $T)['ok'], 'the emailed key activates');
$r = plus_ls_handle($raw, $sign($raw), $SECRET, $mailer, $T + 60);
check($r[0] === 200 && $r[1] === 'order already has its key' && count($mails) === 1 && count(plus_list()) === 1, 'the same delivery again (a retry): nothing new, no second email');
$raw2 = $ev('order_created', 'orders', 5002, array('status' => 'pending') + $order);
check(plus_ls_handle($raw2, $sign($raw2), $SECRET, $mailer, $T)[1] === 'order not paid (pending)' && count(plus_list()) === 1, 'an order not paid yet: nothing');
$raw3 = $ev('order_created', 'orders', 5003, array('first_order_item' => array('variant_id' => 777), 'order_number' => 1003) + $order, array(), true);
$r = plus_ls_handle($raw3, $sign($raw3), $SECRET, $mailer, $T);
$byId = function ($id) { foreach (plus_list() as $x) if ($x['id'] === $id) return $x; return null; };
$k3 = $byId(plus_find_order('lemonsqueezy', '5003'));
check($r[0] === 200 && $mails[1][2] === 0 && $k3['expires'] === 0 && $k3['test'] && strpos($k3['note'], '(TEST)') !== false && substr($k3['note'], -24) === ', variant 777 (lifetime)', 'a variant listed as "life": a lifetime key; a test-mode order is marked TEST', json_encode($k3));
// subscriptions
$sub = function ($status, $orderId, $renews, $ends = null) { return array('order_id' => $orderId, 'status' => $status, 'renews_at' => $renews ? gmdate('Y-m-d\TH:i:s.000000\Z', $renews) : null, 'ends_at' => $ends ? gmdate('Y-m-d\TH:i:s.000000\Z', $ends) : null, 'user_email' => 'buyer@example.com'); };
$raw4 = $ev('subscription_created', 'subscriptions', 9001, $sub('active', 7777, $T + 365 * 86400));
check(plus_ls_handle($raw4, $sign($raw4), $SECRET, $mailer, $T)[0] === 409, 'a subscription that arrives before its order: 409, so Lemon Squeezy tries again');
$ren = $T + 365 * 86400;
$raw5 = $ev('subscription_created', 'subscriptions', 9002, $sub('active', 5001, $ren));
$r = plus_ls_handle($raw5, $sign($raw5), $SECRET, $mailer, $T);
$e = $byId(plus_find_order('lemonsqueezy', '5001'));
check($r[0] === 200 && $e['expires'] === $ren + 7 * 86400, 'the subscription: the key runs to its renewal date + a week\'s grace', json_encode(array($r, $e['expires'])));
$raw6 = $ev('subscription_updated', 'subscriptions', 9002, $sub('active', 5001, $ren + 365 * 86400));
plus_ls_handle($raw6, $sign($raw6), $SECRET, $mailer, $T + 360 * 86400);
$e = $byId(plus_find_order('lemonsqueezy', '5001'));
check($e['expires'] === $ren + 365 * 86400 + 7 * 86400, 'renewed a year on: another year');
$endsAt = $ren + 365 * 86400;
$raw7 = $ev('subscription_cancelled', 'subscriptions', 9002, $sub('cancelled', 5001, null, $endsAt));
plus_ls_handle($raw7, $sign($raw7), $SECRET, $mailer, $T + 400 * 86400);
$e = $byId(plus_find_order('lemonsqueezy', '5001'));
check($e['expires'] === $endsAt, 'cancelled: the key runs to the end of what was paid for');
$raw8 = $ev('subscription_expired', 'subscriptions', 9002, $sub('expired', 5001, null, $endsAt));
plus_ls_handle($raw8, $sign($raw8), $SECRET, $mailer, $endsAt + 60);
check(plus_check($mails[0][1], 'aaaa1111bbbb2222', false, $endsAt + 120)['error'] === 'expired', 'expired: the key stops working');
// refunds
$raw9 = $ev('order_refunded', 'orders', 5003, array('status' => 'partial_refund', 'refunded' => false) + $order);
check(plus_ls_handle($raw9, $sign($raw9), $SECRET, $mailer, $T)[1] === 'partial refund - key kept' && plus_check($mails[1][1], 'aaaa1111bbbb2222', true, $T)['ok'], 'a partial refund: the key keeps working');
$raw10 = $ev('order_refunded', 'orders', 5003, array('status' => 'refunded', 'refunded' => true) + $order);
$r = plus_ls_handle($raw10, $sign($raw10), $SECRET, $mailer, $T);
check($r[0] === 200 && plus_check($mails[1][1], 'aaaa1111bbbb2222', false, $T)['error'] === 'revoked', 'a full refund: the key is switched off', $r[1]);
$raw11 = $ev('order_refunded', 'orders', 4444, array('refunded' => true) + $order);
check(plus_ls_handle($raw11, $sign($raw11), $SECRET, $mailer, $T)[1] === 'refund for an order with no key', 'a refund for an order we never keyed: nothing');
// the email fails
$failMail = function () { return false; };
$raw12 = $ev('order_created', 'orders', 5004, $order);
$r = plus_ls_handle($raw12, $sign($raw12), $SECRET, $failMail, $T);
check($r[0] === 200 && strpos($r[1], 'EMAIL FAILED') !== false, 'the email did not go: the key is still made (no duplicate on a retry) and the log says to send a new one', $r[1]);
check(plus_ls_handle($ev('license_key_created', 'license-keys', 1, array()), $sign($ev('license_key_created', 'license-keys', 1, array())), $SECRET, $mailer, $T)[1] === 'event license_key_created - nothing to do', 'other events: nothing');
check(plus_ls_handle('not json', $sign('not json'), $SECRET, $mailer, $T)[0] === 200, 'a signed delivery we cannot read: answered, nothing done');
// a new key for a buyer who lost the email
$id4 = plus_find_order('lemonsqueezy', '5004');
$nk = plus_reissue($id4, 'Steve', $T + 100);
check($nk && plus_is_key($nk[0]) && plus_find_order('lemonsqueezy', '5004') === $nk[1] && plus_check($nk[0], 'aaaa1111bbbb2222', true, $T + 200)['ok'], 'a new key: it works, and the order now belongs to it');
$old = null; foreach (plus_list() as $x) if ($x['id'] === $id4) $old = $x;
check($old['status'] === 'revoked' && plus_ls_handle($raw12, $sign($raw12), $SECRET, $mailer, $T + 300)[1] === 'order already has its key', 'the old key is switched off; a late retry of the order still makes nothing');
list($subj, $body) = plus_key_email('UNLK-ABCD-EFGH-JK7M', 0);
check($subj === 'Your 365 PC Manager key: Unlock everything' && strpos($body, 'UNLK-ABCD-EFGH-JK7M') !== false && strpos($body, 'up to 3 PCs') !== false && strpos($body, 'It never runs out.') !== false
    && strpos(plus_key_email('UNLK-ABCD-EFGH-JK7M', gmmktime(0, 0, 0, 10, 8, 2027))[1], 'It works until 8 October 2027.') !== false, 'the email: the key, how to use it, 3 PCs, until when');
check(plus_ls_secret(TMP_SECRET_FILE()) === '', 'no secret file: no secret');
file_put_contents(TMP_SECRET_FILE(), "<?php\n// the owner's\n\$LS_WEBHOOK_SECRET = 'abc123XYZ';\n");
check(plus_ls_secret(TMP_SECRET_FILE()) === 'abc123XYZ', 'the secret read from api/pcm-ls-secret.php as data');
file_put_contents(TMP_SECRET_FILE(), "<?php \$LS_WEBHOOK_SECRET = 'abc123XYZ';");
check(plus_ls_secret(TMP_SECRET_FILE()) === 'abc123XYZ', 'the secret read from the one-line form the owner\'s steps show');
file_put_contents(TMP_SECRET_FILE(), "\xEF\xBB\xBF<?php \$LS_WEBHOOK_SECRET = \"abc123XYZ\" ;\r\n");
check(plus_ls_secret(TMP_SECRET_FILE()) === 'abc123XYZ', 'the secret read with a BOM, double quotes and Windows line ends');
file_put_contents(TMP_SECRET_FILE(), "<?php // \$LS_WEBHOOK_SECRET = 'abc123XYZ';\n");
check(plus_ls_secret(TMP_SECRET_FILE()) === '', 'a commented-out secret is not read');
@unlink(TMP_SECRET_FILE());
// the checkout link the owner will paste: Lemon Squeezy's own way of carrying the install id into the order (meta.custom_data)
file_put_contents(PLUS_CONFIG, "<?php
\$BUY_ON = true;
\$BUY_URL = 'https://365techies.lemonsqueezy.com/buy/0a1b2c3d-aaaa-bbbb-cccc-0123456789ab?checkout[custom][install]={id}';
\$BUY_PRICE = '$29 a year';
");
@unlink(PLUS_OFF);
$o = plus_offer_out('US', 'a1b2c3d4e5f60718');
check(($o['buy_url'] ?? '') === 'https://365techies.lemonsqueezy.com/buy/0a1b2c3d-aaaa-bbbb-cccc-0123456789ab?checkout[custom][install]=a1b2c3d4e5f60718' && $o['buy_price'] === '$29 a year',
    'a Lemon Squeezy checkout link (square brackets and all) reaches the app with the install id in it', json_encode($o));
file_put_contents(PLUS_CONFIG, "<?php
\$BUY_ON = false;
");
$W = (string)file_get_contents(__DIR__ . '/pcm-plus-ls.php');
$iSig = strpos($W, 'if (plus_ls_signed($raw, $sig, $secret)) {'); $iRev = strpos($W, "require_once __DIR__ . '/pcm-review.php'");
check($iSig !== false && $iRev !== false && $iSig < $iRev && strpos($W, 'http_response_code($code);') !== false && strpos($W, "\$_SERVER['HTTP_X_SIGNATURE']") !== false,
    'pcm-plus-ls.php: the mail code is loaded only for a signed delivery; the answer\'s status is the handler\'s');

echo "F  the wiring\n";
$P = (string)file_get_contents(__DIR__ . '/pcm.php');
$iA = strpos($P, "if (\$action === 'activate') {"); $iPA = strpos($P, 'plus_check($key, $machine, true)', $iA); $iU = strpos($P, "out(array('ok'=>false,'error'=>'unknown_key'))", $iA);
check($iA !== false && $iPA !== false && $iU !== false && $iPA < $iU, 'activate: an Unlock key is tried before "unknown key"');
$iC = strpos($P, "if (\$action === 'checkin') {"); $iPC = strpos($P, 'plus_check($key, $machine, false)', $iC); $iK = strpos($P, "out(array('ok'=>true,'tier'=>'free') + \$upd", $iC);
check($iC !== false && $iPC !== false && $iK !== false && $iPC < $iK && strpos(substr($P, $iK, 700), 'plus_offer_out(') !== false, 'check-in: an Unlock key is checked; only a KEYLESS answer carries the offer');   // (700: 9 Oct 2026 the free-month hand-over sits in that answer too)
check(substr_count($P, "!isset(\$db['customers'][\$key]) && function_exists('plus_is_key') && plus_is_key(\$key)") === 4, 'a customer key always wins over an Unlock key (activate, check-in, report, report notice)');
check(strpos($P, "if (is_readable(__DIR__ . '/pcm-plus-lib.php')) require_once __DIR__ . '/pcm-plus-lib.php';") !== false && strpos($P, "function_exists('plus_offer_out') ? plus_offer_out(") !== false, 'guarded: a missing library can never stop a check-in');
// 18 Oct 2026: a free month still running is sent the offer too (its last-days reminder names the key and price); a bought
// key that is still good is not, and the app never sells while a key is good (Buy.Offered needs !IsPlus)
check(strpos($P, "\$offer = (\$pr['ok'] && !\$tri) ? array() : plus_offer_out(") !== false && strpos($P, "array('plus_error'=>\$pr['error']) + \$offer") !== false, 'a key that has run out is offered Unlock again (to renew); a running free month is sent the offer for its reminder');
// 9 Oct 2026: a free month that has ended - UK PCs are offered our plans even while the paid app is switched off
check(strpos($P, "if (\$tri && !\$pr['ok'] && !isset(\$offer['offer']) && \$trOut['region'] === 'uk') \$offer = array('offer'=>'plan');") !== false, 'a free month over, in the UK: our plans are offered (even with the paid app off)');
// (17 Oct 2026, 36.4.2: never while the PC is being handed its customer key back - pcm_relink_key, $rk)
check(strpos($P, "\$trHand = (\$key === '' && \$rk === '' && function_exists('plus_trial_handover'))") !== false && strpos($P, "array('trial_key'=>\$trHand['key']") !== false, 'a keyless check-in hands over a waiting free month (not while it is re-linked)');
foreach (array('reportup' => "out(array('ok'=>true,'kept'=>false))", 'reportnote' => "out(array('ok'=>true,'posted'=>false))") as $act => $ans) {
    $i0 = strpos($P, "if (\$action === '" . $act . "') {"); $iP = strpos($P, $ans, $i0); $iU = strpos($P, "out(array('ok'=>false,'error'=>'unknown_key'))", $i0);
    check($i0 !== false && $iP !== false && $iU !== false && $iP < $iU, $act . ': an Unlock key\'s report is taken and NOT kept or posted (stays on the PC; stops the Slack fallback)');
}
$S = (string)file_get_contents(__DIR__ . '/pcm-service.php');
$iS = strpos($S, 'if (plus_is_key($key)) {'); $iN = strpos($S, "if (!isset(\$db['customers'][\$key])) deny('not on support');");
check($iS !== false && $iN !== false && $iS < $iN && strpos($S, "plus_check(\$key, \$machine, false)") !== false && strpos($S, "header('X-365-SelfRun: 1');") !== false && strpos($S, 'plus_note_run($key);') !== false,
    'pcm-service.php: an Unlock key activated on this PC gets the full service - always a self-run, counted, never written to the customer file');
check(substr_count($S, 'readfile($payload);') === 2 && strpos($S, "deny('update the app first')") !== false, '...signed payload only (an app older than v29 is told to update)');
$HT = (string)file_get_contents(__DIR__ . '/../.htaccess');
foreach (array('pcm-plus-lib.php', 'pcm-plus-test.php', 'pcm-plus.json', 'pcm-plus.json.lock', 'pcm-buy-config.php', 'pcm-buy.off', 'pcm-ls-secret.php', 'pcm-plus-ls.log') as $f) {
    $denied = false;
    if (preg_match_all('/<FilesMatch "([^"]+)">\s*Require all denied/', $HT, $fm)) foreach ($fm[1] as $re) if (@preg_match('#' . $re . '#', $f)) $denied = true;
    check($denied, 'denied over HTTP: ' . $f);
}
foreach (array('pcm-plus-admin.php', 'pcm.php', 'pcm-plus-ls.php') as $f) {
    $denied = false;
    if (preg_match_all('/<FilesMatch "([^"]+)">\s*Require all denied/', $HT, $fm)) foreach ($fm[1] as $re) if (@preg_match('#' . $re . '#', $f)) $denied = true;
    check(!$denied, 'still served: ' . $f);
}
$GI = (string)file_get_contents(__DIR__ . '/../.gitignore');
foreach (array('api/pcm-plus.json', 'api/pcm-buy.off', 'api/pcm-ls-secret.php', 'api/pcm-plus-ls.log') as $f) check(preg_match('#^' . preg_quote($f, '#') . '\r?$#m', $GI) === 1, 'never committed: ' . $f);
check(preg_match('#^api/pcm-buy-config\.php\r?$#m', $GI) === 0, 'the config IS in git (nothing secret in it)');

echo "G  a free month (9 Oct 2026: staff give it in the installs card; the PC is handed the key at its next check-in)\n";
$now = 1791000000; $mhA = plus_mhash('aaaaaaaa11111111'); $mhB = plus_mhash('bbbbbbbb22222222');
check(plus_trial_give('not-an-id', 'Steve', $now) === array('ok' => false, 'error' => 'bad'), 'a made-up install id is refused');
$g = plus_trial_give($mhA, 'Steve', $now);
check(!empty($g['ok']) && $g['until'] === $now + 30 * 86400, 'given: 30 days from now');
$g2 = plus_trial_give($mhA, 'David', $now + 3600);
check($g2['ok'] === false && $g2['error'] === 'already', 'never twice for the same PC');
check(plus_trial_handover($mhA, 36, $now) === null, 'a copy older than 36.1 (build 36) is not handed it - it updates itself first');
check(plus_trial_handover($mhB, 37, $now) === null, 'a PC that was not given one gets nothing');
$hv = plus_trial_handover($mhA, 37, $now + 60);
check(is_array($hv) && plus_is_key($hv['key']) && $hv['until'] === $now + 30 * 86400 && $hv['days'] === 30, 'build 37 (36.1): handed a key of its own and the end date');
$trialKey = $hv['key'];
$st = plus_trial_states($now + 120);
check($st[$mhA]['state'] === 'waiting' && $st[$mhA]['by'] === 'Steve' && $st[$mhA]['sent'] > 0, 'the portal sees it: given by Steve, handed over, not yet back');
$pc = plus_check($trialKey, 'aaaaaaaa11111111', false, $now + 200);
check(!empty($pc['ok']), 'the key already works on that PC (no activation step)');
check(plus_check($trialKey, 'cccccccc33333333', true, $now + 200)['error'] === 'too_many_pcs', 'and on no other PC (one PC only)');
$to = plus_trial_of($trialKey, $now + 300);
check(is_array($to) && $to['until'] === $now + 30 * 86400 && $to['install'] === $mhA, 'a check-in with it: known as a free month');
check(plus_trial_states($now + 400)[$mhA]['state'] === 'has_it', 'the portal sees it: has it');
$st = plus_trial_states($now + 400);
check($st[$mhA]['got'] > 0, 'first check-in with it noted');
check(plus_trial_handover($mhA, 37, $now + 86400 * 2) !== null, 'reinstalled during the month (no key on the PC): handed it again');
$ex = plus_check($trialKey, 'aaaaaaaa11111111', false, $now + 31 * 86400);
check($ex['ok'] === false && $ex['error'] === 'expired', 'after 30 days: expired');
check(plus_trial_handover($mhA, 37, $now + 31 * 86400) === null, 'and not handed over again');
check(plus_trial_states($now + 31 * 86400)[$mhA]['state'] === 'ended', 'the portal sees it: ended');
// 16 Dec 2026: the month-end question (plus_trial_why) and the runs the installs card counts
check(plus_trial_states($now + 400)[$mhA]['runs'] === 0 && plus_trial_states($now + 400)[$mhA]['why'] === '', 'no full service yet, no answer yet');
check(plus_note_run($trialKey, $now + 500) === true && plus_trial_states($now + 600)[$mhA]['runs'] === 1, 'a full service with the free-month key is counted on its month');
check(plus_trial_why($trialKey, 'price', $now + 31 * 86400) === true && plus_trial_states($now + 31 * 86400)[$mhA]['why'] === 'price', 'the answer is kept on the month, after it has ended too');
check(plus_trial_why($trialKey, 'cantbuy', $now + 31 * 86400) === true && plus_trial_states($now + 31 * 86400)[$mhA]['why'] === 'cantbuy', 'a second answer replaces the first (one per PC)');
check(plus_trial_why($trialKey, 'free text <b>', $now) === false && plus_trial_why('UNLK-2222-2222-2222', 'price', $now) === false && plus_trial_why('nonsense', 'price', $now) === false, 'refused: an answer not on the list, an unknown key, not a key');
check(plus_trial_tidy($now + 32 * 86400) === true, 'tidy: the key itself is no longer kept once the month is over');
$raw = (string)file_get_contents(PLUS_FILE);
check(strpos($raw, $trialKey) === false, 'the key is gone from the store (only its hash and last four stay)');
check(plus_trial_give($mhA, 'Steve', $now + 40 * 86400)['error'] === 'already', 'one free month per PC, ever - even after it ended');
check(plus_trial_of('UNLK-2222-3333-4444', $now) === null, 'a key that is not a free month: not treated as one');
$bought = plus_issue('buyer@example.com', 1, 'Steve', 'staff', '', 'hand sale', $now);
check(plus_trial_of($bought[0], $now) === null, 'a bought Unlock key is not a free month');
$keys = plus_list();
$tk = null; foreach ($keys as $k) if ($k['trial']) $tk = $k;
check($tk !== null && $tk['email'] === '' && $tk['provider'] === 'trial' && $tk['pcs'] === 1, 'the staff key list marks it a free month (no email; its one PC)');
plus_set_status($tk['id'], 'revoked');
$mhC = plus_mhash('dddddddd44444444'); plus_trial_give($mhC, 'Steve', $now);
check(plus_trial_handover($mhC, 37, $now) !== null, '(a second PC given one)');
foreach (plus_list() as $k) if ($k['trial'] && strpos($k['note'], $mhC) !== false) plus_set_status($k['id'], 'revoked');
check(plus_trial_handover($mhC, 37, $now) === null && plus_trial_states($now)[$mhC]['state'] === 'off', 'switched off by staff: not handed over, shown as off');
// 29 Oct 2026: which PCs a bought key covers (the installs card's free-month count)
$mhE = plus_mhash('eeeeeeee55555555');
check(!empty(plus_check($bought[0], 'eeeeeeee55555555', true, $now + 500)['ok']), '(the hand-sold key is used on a PC)');
$bi = plus_bought_installs();
check(isset($bi[$mhE]) && $bi[$mhE]['provider'] === 'staff' && !isset($bi[$mhA]) && !isset($bi[$mhC]), 'bought PCs: the PC a bought key is used on - never a free month\'s PC', json_encode($bi));
foreach (plus_list() as $k) if (!$k['trial'] && $k['email'] === 'buyer@example.com') plus_set_status($k['id'], 'revoked');
check(!isset(plus_bought_installs()[$mhE]), 'a refunded (revoked) key no longer counts as bought');
// 29 Oct 2026: the extra-week test - half the keen users about to end get 7 more days, the other half are the comparison
$xn = 1792000000; $XK = array();
foreach (array('abcdefabcdef0010', 'abcdefabcdef0011', 'abcdefabcdef0012', 'abcdefabcdef0014', 'abcdefabcdef0016', 'abcdefabcdef0018') as $xm) {
    plus_trial_give($xm, 'auto (UK)', $xn); $XK[$xm] = plus_trial_handover($xm, 45, $xn + 60)['key']; plus_trial_of($XK[$xm], $xn + 120);
}
$xday = function ($s) use ($xn) { return gmdate('Y-m-d', $xn + $s * 86400); };
$XI = array('m' => array(
    'abcdefabcdef0010' => array('c' => 'GB', 'n' => 9, 'l' => $xday(29)),           // keen, even: extended
    'abcdefabcdef0011' => array('c' => 'DE', 'n' => 6, 'l' => $xday(28)),           // keen, odd: the comparison
    'abcdefabcdef0012' => array('c' => 'GB', 'n' => 9, 'l' => $xday(29), 'k' => 1), // a customer now: never
    'abcdefabcdef0014' => array('c' => 'GB', 'n' => 2, 'l' => $xday(29)),           // used on 2 days only: not keen
    'abcdefabcdef0016' => array('c' => 'GB', 'n' => 9, 'l' => $xday(20)),           // not seen for 9 days: not keen
    'abcdefabcdef0018' => array('c' => 'GB', 'n' => 9, 'l' => $xday(29), 'o' => 1), // one of ours: never
));
$xr = plus_trial_extra_week($XI, $xn + 25 * 86400);
check($xr === array('extended' => 0, 'control' => 0), 'five days before the end: too early, nothing yet', json_encode($xr));
$xr = plus_trial_extra_week($XI, $xn + 29 * 86400);
check($xr === array('extended' => 1, 'control' => 1), 'a day before the end: one keen PC given 7 more days, one keen PC noted for comparison', json_encode($xr));
$xs = plus_trial_states($xn + 29 * 86400);
check($xs['abcdefabcdef0010']['until'] === $xn + 37 * 86400 && $xs['abcdefabcdef0010']['ext'] > 0 && $xs['abcdefabcdef0011']['ctl'] > 0 && $xs['abcdefabcdef0011']['until'] === $xn + 30 * 86400, 'the extended month now ends 7 days later; the comparison PC\'s end is unchanged', json_encode(array($xs['abcdefabcdef0010'], $xs['abcdefabcdef0011'])));
check(!$xs['abcdefabcdef0012']['ext'] && !$xs['abcdefabcdef0014']['ext'] && !$xs['abcdefabcdef0016']['ext'] && !$xs['abcdefabcdef0018']['ext'] && !$xs['abcdefabcdef0012']['ctl'] && !$xs['abcdefabcdef0018']['ctl'], 'never a customer, a light user, one who has gone quiet, or one of ours');
check(!empty(plus_check($XK['abcdefabcdef0010'], 'x', false, $xn + 33 * 86400)['ok']) || plus_check($XK['abcdefabcdef0010'], 'x', false, $xn + 33 * 86400)['error'] !== 'expired', 'the key itself runs on into the extra week (the PC is told at its next check-in)');
check(plus_check($XK['abcdefabcdef0011'], 'x', false, $xn + 33 * 86400)['error'] === 'expired', 'the comparison PC\'s key ends on time');
check(plus_trial_extra_week($XI, $xn + 29 * 86400 + 3600) === array('extended' => 0, 'control' => 0), 'once per PC: the next run changes nothing');

echo "L  11 Oct 2026: US\$9.99 in lower-income countries, and \"about \u{20AC}17\" in the buyer's own money\n";
$LSURL = 'https://365techies.lemonsqueezy.com/checkout/buy/fba7bdf3-7140-4601-84ab-94621a072a7b?checkout[custom][install]={id}';
$cfgLow = "<?php\n\$BUY_ON = true;\n\$BUY_URL = '$LSURL';\n\$BUY_PRICE = 'US\$19.99 for 1 year - does not renew';\n\$BUY_USD = '19.99';\n"
    . "\$BUY_LOW_USD = '9.99';\n\$BUY_LOW_PRICE = 'US\$9.99 for 1 year - does not renew';\n\$BUY_LOW_CODE = 'FAIRPRICE';\n";
file_put_contents(PLUS_CONFIG, $cfgLow);
@unlink(PLUS_FX_FILE);
$o = plus_offer_out('US', 'abc');
check($o['buy_url'] === str_replace('{id}', 'abc', $LSURL) && $o['buy_price'] === 'US$19.99 for 1 year - does not renew', 'the US: the full price, no discount code, no "about"');
$o = plus_offer_out('IN', 'abc');
check($o['buy_url'] === str_replace('{id}', 'abc', $LSURL) . '&checkout[discount_code]=FAIRPRICE' && $o['buy_price'] === 'US$9.99 for 1 year - does not renew', 'India: the checkout link carries the discount code; US$9.99 (no rates yet: no "about")');
check(strpos(plus_offer_out('ng', 'x')['buy_url'], 'discount_code]=FAIRPRICE') !== false && strpos(plus_offer_out('PH', 'x')['buy_url'], 'FAIRPRICE') !== false && strpos(plus_offer_out('ID', 'x')['buy_url'], 'FAIRPRICE') !== false, 'Nigeria, the Philippines and Indonesia (named by the owner): the lower price');
foreach (array('DE', 'FR', 'CA', 'AU', 'JP', 'BR', 'ZA', 'MX', 'CN', 'TR', 'MY', 'TH', 'LK', 'VN', 'UA') as $c) check(strpos(plus_offer_out($c, 'x')['buy_url'], 'discount') === false, "country $c: the full price");
$bad = array(); foreach (explode(',', PLUS_LOW_PRICE) as $c) if (!preg_match('/^[A-Z]{2}$/', $c) || plus_no_sale($c)) $bad[] = $c;
check(!$bad && count(explode(',', PLUS_LOW_PRICE)) === 62 && count(array_unique(explode(',', PLUS_LOW_PRICE))) === 62, '62 countries (World Bank low 14 + lower-middle 46 that Lemon Squeezy sells to, + ID, PH), none a no-sale country', implode(',', $bad));
check(plus_offer_out('YE', 'x') === array() && plus_offer_out('LB', 'x') === array(), 'a no-sale country on the World Bank list still gets nothing');
file_put_contents(PLUS_CONFIG, str_replace("\$BUY_LOW_CODE = 'FAIRPRICE';\n", '', $cfgLow));
check(strpos(plus_offer_out('IN', 'x')['buy_url'], 'discount') === false && plus_offer_out('IN', 'x')['buy_price'] === 'US$19.99 for 1 year - does not renew', 'no discount code set: no lower price anywhere (never promise a price the checkout won\'t show)');
file_put_contents(PLUS_CONFIG, str_replace("\$BUY_LOW_CODE = 'FAIRPRICE';", "\$BUY_LOW_CODE = 'FAIR PRICE\"><';", $cfgLow));
check(strpos(plus_offer_out('IN', 'x')['buy_url'], 'discount') === false, 'a discount code with odd characters is ignored');
file_put_contents(PLUS_CONFIG, $cfgLow);
// the ECB's daily file, as it looks (rates per euro); the fetch is a fixture - nothing goes to the network
$ecb = "<?xml version=\"1.0\" encoding=\"UTF-8\"?><gesmes:Envelope><Cube><Cube time='2026-10-09'>"
    . "<Cube currency='USD' rate='1.1600'/><Cube currency='JPY' rate='172.50'/><Cube currency='CZK' rate='24.300'/><Cube currency='DKK' rate='7.4600'/>"
    . "<Cube currency='HUF' rate='390.00'/><Cube currency='PLN' rate='4.2500'/><Cube currency='RON' rate='5.0800'/><Cube currency='SEK' rate='10.950'/>"
    . "<Cube currency='CHF' rate='0.9350'/><Cube currency='ISK' rate='143.50'/><Cube currency='NOK' rate='11.600'/><Cube currency='TRY' rate='48.500'/>"
    . "<Cube currency='AUD' rate='1.7600'/><Cube currency='BRL' rate='6.2500'/><Cube currency='CAD' rate='1.6200'/><Cube currency='CNY' rate='8.2600'/>"
    . "<Cube currency='HKD' rate='9.0200'/><Cube currency='IDR' rate='19200'/><Cube currency='ILS' rate='3.8800'/><Cube currency='INR' rate='102.30'/>"
    . "<Cube currency='KRW' rate='1640.0'/><Cube currency='MXN' rate='21.300'/><Cube currency='MYR' rate='4.9000'/><Cube currency='NZD' rate='2.0100'/>"
    . "<Cube currency='PHP' rate='66.500'/><Cube currency='SGD' rate='1.5000'/><Cube currency='THB' rate='37.800'/><Cube currency='ZAR' rate='20.300'/>"
    . "</Cube></Cube></gesmes:Envelope>";
$T0 = time() - 60;   // the offers below read the rates at the real time: as if kept a minute ago
check(plus_fx($T0) === array(), 'no rates kept, and fetching is off in the tests: no "about" anywhere');
$fx = plus_fx($T0, function () use ($ecb) { return $ecb; });
check(abs($fx['EUR'] - 0.862069) < 0.00001 && abs($fx['INR'] - 88.189655) < 0.0001 && !isset($fx['USD']), 'the ECB\'s rates (per euro) become per US dollar, the euro included');
$p = function ($c) use ($T0) { return plus_offer_out($c, 'x')['buy_price']; };
check($p('DE') === "US\$19.99 (about \u{20AC}17) a year, no renewal", 'Germany: ' . $p('DE'));
check($p('IN') === "US\$9.99 (about \u{20B9}880) a year, no renewal", 'India: ' . $p('IN'));
check($p('ID') === "US\$9.99/yr (about Rp165,000), no renewal", 'Indonesia (too long for the first wording): ' . $p('ID'));
check($p('JP') === "US\$19.99/yr (about \u{00A5}3,000), no renewal", 'Japan: ' . $p('JP'));
check($p('HU') === "US\$19.99/yr (about 6,700 Ft), no renewal", 'Hungary: ' . $p('HU'));
check($p('CZ') === "US\$19.99/yr (about 420 K\u{010D}), no renewal" && $p('CA') === 'US$19.99 (about C$28) a year, no renewal', 'Czechia and Canada: ' . $p('CZ') . ' / ' . $p('CA'));
check($p('PK') === 'US$9.99 for 1 year - does not renew' && $p('US') === 'US$19.99 for 1 year - does not renew', 'no ECB rate (Pakistan) and the US: the price as written');
$long = array(); foreach (array_merge(explode(',', PLUS_LOW_PRICE), explode(',', 'AT,BE,BG,HR,FR,DE,IE,IT,NL,ES,CA,AU,NZ,JP,CH,NO,SE,DK,IS,CZ,PL,HU,RO,TR,BR,CN,HK,IL,KR,MX,MY,SG,TH,ZA,US')) as $c) { $s = $p($c); if (preg_match_all('/./us', $s) > 40) $long[] = "$c: $s"; }
check(!$long, 'every price line fits the app\'s 40 characters', implode(' | ', $long));
check(plus_about(17.23) === '17' && plus_about(881.0) === '880' && plus_about(2972.7) === '3,000' && plus_about(165352) === '165,000' && plus_about(28262) === '28,000', 'rounded the way a person says it');
// kept for the day; a failed try keeps the last rates and waits an hour; stale rates are dropped
check(plus_fx($T0 + 3600, function () { return 'NOT CALLED'; })['EUR'] > 0, 'an hour on: the kept rates, no new fetch');
$calls = 0; $fail = function () use (&$calls) { $calls++; return '<html>maintenance</html>'; };
check(plus_fx($T0 + 21 * 3600, $fail)['EUR'] > 0 && $calls === 1, '21 hours on, the ECB fails: the last rates are kept');
plus_fx($T0 + 21 * 3600 + 600, $fail);
check($calls === 1, '...and it does not try again within the hour');
check(plus_fx($T0 + 11 * 86400, $fail) === array(), 'rates more than 10 days old are not used: no "about" rather than a wrong one');
check(plus_fx_parse('<Cube time=\'2026-10-09\'><Cube currency=\'USD\' rate=\'9.9\'/></Cube>') === null && plus_fx_parse('') === null, 'a broken or odd ECB answer is refused');
// the shipped config + the server-only prices file (29 Oct 2026; made-up prices here): the switches from one, the prices
// from the other
copy(__DIR__ . '/pcm-buy-config.php', PLUS_CONFIG);
file_put_contents(plus_prices_file(), "<?php\n\$BUY_PRICE = 'US\$12.34 for 1 year - does not renew';\n\$BUY_USD = '12.34';\n\$BUY_LOW_USD = '5.67';\n\$BUY_LOW_PRICE = 'US\$5.67 for 1 year - does not renew';\n");
$sc = plus_config();
check($sc['on'] && $sc['usd'] === '12.34' && $sc['low_usd'] === '5.67' && $sc['low_price'] === 'US$5.67 for 1 year - does not renew' && $sc['fs_product'] === 'unlock-everything' && $sc['fs_product_low'] === 'unlock-everything-low', 'the shipped config + its prices file: the prices from the file, switched on, the two FastSpring products');
file_put_contents(PLUS_CONFIG, (string)file_get_contents(PLUS_CONFIG) . "\$BUY_USD = '99.99';\n");
check(plus_config()['usd'] === '12.34', 'a price in both files: the server-only prices file wins');
@unlink(plus_prices_file());
check(plus_config()['usd'] === '99.99', '...and without it, the config\'s own line is read (how the tests\' fixtures work)');

echo "Z  free where the key isn't sold (16 Dec 2026)\n";
copy(__DIR__ . '/pcm-buy-config.php', PLUS_CONFIG);
file_put_contents(plus_prices_file(), "<?php\n\$BUY_PRICE = 'US\$12.34 for 1 year - does not renew';\n\$BUY_USD = '12.34';\n");
check(plus_config()['free_unsold'] === true, 'the config as shipped: switched on');
check(plus_free_country('DE') && plus_free_country('in') && plus_free_country('FR'), 'Germany, India, France: nothing to buy there, so free');
check(!plus_free_country('US') && !plus_free_country('AU'), 'the US and Australia: the key is on sale, so not free');
check(!plus_free_country('GB') && !plus_free_country('JE') && !plus_free_country(''), 'never the UK, never a country we could not tell');
check(!plus_free_country('RU') && !plus_free_country('IR'), 'never a no-sale country');
@unlink(plus_prices_file());
check(!plus_free_country('DE'), 'no prices file (nothing on sale anywhere): nobody is made free by accident');
file_put_contents(plus_prices_file(), "<?php\n\$BUY_PRICE = 'US\$12.34 for 1 year - does not renew';\n\$BUY_USD = '12.34';\n");
file_put_contents(PLUS_CONFIG, str_replace('$FREE_WHERE_NOT_SOLD = true;', '$FREE_WHERE_NOT_SOLD = false;', (string)file_get_contents(PLUS_CONFIG)));
check(!plus_free_country('DE'), 'the owner sets it to false: stopped');
copy(__DIR__ . '/pcm-buy-config.php', PLUS_CONFIG);
$zn = 1795000000; $zm = plus_mhash('9d9d9d9d53535301');
$zg = plus_trial_give($zm, 'auto (abroad)', $zn);
$zk = plus_trial_handover($zm, 53, $zn)['key'];
check(plus_trial_of($zk, $zn + 60) !== null, 'a free month abroad, received');
check(plus_trial_keep_free($zk, $zn + 86400) === $zn + 86400 + 60 * 86400, 'day 2 in a free country: 29 days left is under 30, so topped up to 60 days ahead');
$zs = plus_trial_states($zn + 86400)[$zm];
check($zs['free'] > 0 && $zs['until'] === $zn + 61 * 86400 && $zs['state'] === 'has_it', 'the record is marked free and its end date moved with the key');
$zr = (string)file_get_contents(PLUS_FILE);
check(plus_trial_keep_free($zk, $zn + 10 * 86400) === $zn + 61 * 86400 && (string)file_get_contents(PLUS_FILE) === $zr, 'plenty left: nothing written');
check(plus_trial_keep_free($zk, $zn + 40 * 86400) === $zn + 100 * 86400, 'under 30 days left again: topped up again');
check(plus_check($zk, '9d9d9d9d53535301', false, $zn + 200 * 86400)['error'] === 'expired', 'left alone for months: it runs out like any key');
check(plus_trial_keep_free($zk, $zn + 200 * 86400) === $zn + 260 * 86400 && !empty(plus_check($zk, '9d9d9d9d53535301', false, $zn + 200 * 86400)['ok']), 'a month that had ended comes back at the next check-in');
$zid = plus_trial_states($zn)[$zm]['id'];
plus_set_status($zid, 'revoked');
check(plus_trial_keep_free($zk, $zn + 300 * 86400) === 0, 'switched off by staff: never kept going');
check(plus_trial_keep_free('UNLK-2222-2222-2222', $zn) === 0 && plus_trial_keep_free('nonsense', $zn) === 0, 'an unknown key, not a key: nothing');
$zb = plus_issue('buyer@example.com', 1, 'test', 'paypal', 'ZTEST-1', '', $zn);
check(is_array($zb) && plus_is_key($zb[0]) && plus_trial_keep_free($zb[0], $zn + 360 * 86400) === 0, 'a BOUGHT key is never touched');
$zi = array('f' => '2026-09-01');
check(plus_trial_auto_abroad(plus_mhash('9e9e9e9e53535302'), 'DE', 53, $zi, $zn) === null, 'an install from before the start date: no automatic month...');
check(is_array(plus_trial_auto_abroad(plus_mhash('9e9e9e9e53535302'), 'DE', 53, $zi, $zn, null, null, true)), '...unless its country is free');
@unlink(plus_prices_file());

array_map('unlink', glob("$TMP/*")); @rmdir($TMP);
echo "\n" . ($fails ? "pcm-plus-test: $fails FAILED\n" : "pcm-plus-test: all passed\n");
exit($fails ? 1 : 0);
