<?php
/*
 * The sales pitch filter (pitch-lib.php, 21 Dec 2026). Run:
 *   C:\tools\php\php.exe -d extension=mbstring api/pitch-test.php
 * Every message below is made up: the pitches are the kinds that arrive, reworded, from invented senders; the customer
 * messages are invented too. The mailbox is a fake, the inbox store a temp file, Slack is never reached.
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
error_reporting(E_ALL);
$TMP = sys_get_temp_dir() . '/pitch-test-' . getmypid();
@mkdir($TMP);
define('COMMS_FILE', $TMP . '/comms-data.json');
define('COMMS_LOCK', $TMP . '/comms-data.json.lock');
require __DIR__ . '/comms-lib.php';

$fails = 0;
function check($ok, $what, $detail = '') { global $fails; echo ($ok ? "  PASS  " : "  FAIL  ") . $what . ($ok ? '' : "  [" . $detail . "]") . "\n"; if (!$ok) $fails++; }

echo "A  messages that are selling to us\n";
$PITCH = array(
    'website redesign from a free mail address' => array('email' => 'maya.dev.example@gmail.com', 'subject' => 'Website Redesign Proposal',
        'body' => "Hello,\nI was looking at your website and I think it could do with a fresh look. I am a web developer and we can redesign your website at an affordable price. Can I send you a quote?\nMaya"),
    'SEO, first page of Google' => array('email' => 'ravi@rankfast.example', 'subject' => 'Quick question',
        'body' => "Hi there, I noticed your website is not ranking on the first page of Google for your main keywords. We offer SEO and link building. Are you interested in a free audit?"),
    'mobile app development' => array('email' => 'appteam.example@outlook.com', 'subject' => 'Mobile App Development',
        'body' => "Hi, we are a team of developers building iOS and Android apps. Do you need a mobile app for your business? Let me know and I can share our portfolio and pricing."),
    'virtual assistant list' => array('email' => 'va.helper.example@hotmail.com', 'subject' => 'Re: Growth Meeting', 're_orphan' => true,
        'body' => "Hi, I have been a Virtual Assistant for over 12 years. Here is how I can assist you: Bookkeeping services, Cold Calling, Email Management, Lead Generation, Data Entry."),
    'vague "how your website performs" with an unsubscribe line' => array('email' => 'zed.example@outlook.com', 'subject' => 'Website Discovery Notes',
        'body' => "Hello, Have you looked into how your website's service pages perform for relevant searches? I can share some observations if helpful. Zed\nClick here to unsubscribe {{ unsubscribe }}"),
    'embed our widget in your article' => array('email' => 'hello@toolmaker.example', 'subject' => '',
        'body' => "Hi - I read your piece on slow Wi-Fi. I built a free speed test your readers can run without leaving the page. It sits in your article as one <iframe src=\"https://tool.example/embed/\"></iframe>. Thanks for the article."),
    'guest post' => array('email' => 'writer.example@gmail.com', 'subject' => 'Guest post contribution',
        'body' => "Hello, I would love to write a guest post for your blog. I can send over some topic ideas. Do you accept sponsored posts, and what is your price for a do-follow link?"),
    'white-label link building (a website form, with a company)' => array('email' => 'sales@linkagency.example', 'company' => 'Link Agency',
        'body' => "Hi 365 team, We're a white-label link building and SEO agency. We have helped 200 agencies grow. Could we schedule a quick call this week?"),
    'explainer video' => array('email' => 'studio.example@gmail.com', 'subject' => 'Explainer video for your business',
        'body' => "We create animated explainer videos that boost your sales. I can share some samples. Affordable prices and quick delivery."),
    'business funding' => array('email' => 'funding@capital.example', 'subject' => 'Business funding approved',
        'body' => "We provide working capital and business loans with no obligation. Are you interested? Reply STOP to opt out."),
);
foreach ($PITCH as $what => $f) { $r = pitch_check($f); check($r['pitch'] === true, $what . ' (' . $r['score'] . ')', json_encode($r)); }

echo "B  messages that must always come through\n";
$REAL = array(
    'a laptop that will not start' => array('email' => 'mary.example@gmail.com', 'subject' => "Laptop won't start", 'body' => "It beeps three times - can you help?\nMary\n07700 900130"),
    'asking whether WE build websites' => array('email' => 'tom.example@btinternet.com', 'subject' => 'Website', 'body' => "Hello, do you do website design? I need a small website for my gardening business. Thanks, Tom"),
    'a quote for a PC' => array('email' => 'joe@example.com', 'subject' => 'Quote for a new PC', 'body' => 'How much for a gaming PC?'),
    'a customer whose message mentions SEO and a call' => array('email' => 'ann.example@outlook.com', 'subject' => 'Help',
        'body' => "My emails stopped working after an SEO company changed something on our website. Can someone ring me for a quick call? 01202 555 0100"),
    'Virgin email move' => array('email' => 'bob.example@virginmedia.com', 'subject' => 'Moving my email', 'body' => "I saw your page about moving a Virgin Media email. I would like to book it. What do I need to do?"),
    'an invoice query from a firm' => array('email' => 'office@harbour.example', 'subject' => 'Invoice query', 'body' => "Is this invoice right? We thought the plan covered both PCs."),
    'our own product' => array('email' => 'sam.example@gmail.com', 'subject' => 'PC Manager', 'body' => "I can share a screenshot if helpful - your website is where I got PC Manager from and it says my key is not valid."),
    'a supplier he has already spoken to' => array('email' => 'rep@rmmvendor.example', 'subject' => 'Overview as requested',
        'body' => "Hi Steve, thanks for taking the time to speak with me earlier. As requested, here is a brief overview and where it fits your remote maintenance."),
    'two words' => array('email' => 'x.example@hotmail.com', 'subject' => 'Yes', 'body' => 'Hi'),
    'the accountant' => array('email' => 'accounts.example@outlook.com', 'subject' => 'Re: verification', 'body' => "Still no email from them? Can you log into your account in case they published the code in the portal."),
    'a printer on EE broadband' => array('email' => 'jan.example@yahoo.co.uk', 'subject' => 'printer', 'body' => "Our printer cannot connect since we changed to EE. I found your article and tried it. Could you help?"),
    'an internal test from the site' => array('email' => 'a@b.example', 'subject' => '', 'body' => "[INTERNAL TEST] we offer SEO and web design, free audit, quick call"),
);
foreach ($REAL as $what => $f) { $r = pitch_check($f); check($r['pitch'] === false, $what . ' (' . $r['score'] . ')', json_encode($r)); }
$r = pitch_check($PITCH['SEO, first page of Google'] + array('known' => true));
check($r['pitch'] === false && $r['score'] === 0, 'a sender we hold is never a pitch, whatever they write');
check(pitch_check(array('body' => ''))['pitch'] === false, 'an empty message is not a pitch');
check(pitch_free_mail('A.B@Gmail.com') && !pitch_free_mail('office@harbour.example') && !pitch_free_mail('nonsense'), 'free mail addresses are told from a firm\'s own');

echo "C  emails: a pitch comes in already done, with no Slack line\n";
function hdr($lines) { return implode("\r\n", $lines) . "\r\n\r\n"; }
function part($type, $sub, $enc, $params = array()) {
    $p = new stdClass; $p->type = $type; $p->subtype = $sub; $p->encoding = $enc; $p->bytes = 100;
    $p->parameters = array_map(function ($k, $v) { $o = new stdClass; $o->attribute = $k; $o->value = $v; return $o; }, array_keys($params), $params);
    $p->ifdisposition = 0; $p->dparameters = array();
    return $p;
}
$MB = array(); $now = strtotime('2026-12-21T10:00:00Z'); $validity = 5001;
$MB[201] = array(hdr(array('From: Old One <old.example@gmail.com>', 'Subject: hello')), part(0, 'PLAIN', 0, array('charset' => 'us-ascii')), array('1' => 'First look, taken in quietly.'), false);
$fake = function () use (&$MB, &$validity) {
    return array(
        'validity' => function () use (&$validity) { return $validity; },
        'search' => function ($since) use (&$MB) { return $MB ? range(1, count($MB)) : array(); },
        'uid' => function ($n) use (&$MB) { $k = array_keys($MB); return $k[$n - 1]; },
        'header' => function ($n) use (&$MB) { $v = array_values($MB); return $v[$n - 1][0]; },
        'structure' => function ($n) use (&$MB) { $v = array_values($MB); return $v[$n - 1][1]; },
        'body' => function ($n, $sec) use (&$MB) { $v = array_values($MB); return $v[$n - 1][2][$sec] ?? ''; },
        'flags' => function ($uids) use (&$MB) { $o = array(); foreach ($uids as $u) $o[$u] = !empty($MB[$u][3]); return $o; },
    );
};
$posts = array();
$announce = function ($item) use (&$posts) { $posts[] = $item; return '1797000000.00' . count($posts); };
$BOX = array('key' => 'info@365techies.co.uk', 'user' => 'info@365techies.co.uk', 'host' => 'h', 'folder' => 'INBOX', 'pass' => 'p');
$known = array('mail:office@harbour.example' => array('name' => 'Harbour Dental', 'src' => 'customer'));
comms_mail_poll_box($BOX, $fake(), $now, $announce, $known, array());
$one = function ($subject, $from, $body, $extra = array()) { return array(hdr(array_merge(array('From: ' . $from, 'Subject: ' . $subject), $extra)), part(0, 'PLAIN', 0, array('charset' => 'us-ascii')), array('1' => $body), false); };
$MB[202] = $one('Website Redesign Proposal', 'Maya <maya.dev.example@gmail.com>', $PITCH['website redesign from a free mail address']['body']);
$MB[203] = $one("Laptop won't start", 'Mary <mary.example@gmail.com>', "It beeps three times - can you help?");
$MB[204] = $one('Re: Growth Meeting', 'VA <va.helper.example@hotmail.com>', $PITCH['virtual assistant list']['body']);
$MB[205] = $one('SEO for the practice site', 'Harbour Dental <office@harbour.example>', "We offer SEO and link building now - free audit, quick call? (joke - but can you look at our site's SEO?)");
$MB[206] = $one('Re: your quote', 'Joe <joe@example.com>', "Thanks, yes please go ahead.", array('In-Reply-To: <abc@365techies.co.uk>'));
$r = comms_mail_poll_box($BOX, $fake(), $now + 900, $announce, $known, array());
$d = json_decode(file_get_contents(COMMS_FILE), true);
$by = array(); foreach ($d['items'] as $x) if ($x['type'] === 'email') $by[$x['mail']['from']] = $x;
check($r['new'] === 3 && $r['left_out'] === array('sales pitches' => 2), 'five new emails: three come in, two are counted as sales pitches', json_encode($r));
check(count($posts) === 3 && !in_array('Website Redesign Proposal', array_map(function ($p) { return $p['mail']['subject']; }, $posts), true), 'Slack hears about the three real ones only', json_encode(array_map(function ($p) { return $p['mail']['subject']; }, $posts)));
$m = $by['maya.dev.example@gmail.com'] ?? null;
check($m && $m['handled'] === true && $m['handled_by'] === 'sales pitch' && $m['handled_at'] !== '' && empty($m['slack_ts']) && ($m['pitch']['score'] ?? 0) >= 5 && in_array('web design', $m['pitch']['why'], true),
    'the redesign pitch is in the inbox, done, marked sales pitch, with why', json_encode($m));
check(($by['va.helper.example@hotmail.com']['handled_by'] ?? '') === 'sales pitch', 'the "Re:" that replies to nothing is held too');
check(($by['mary.example@gmail.com']['handled'] ?? null) === false && ($by['joe@example.com']['handled'] ?? null) === false, 'the customer and the genuine reply are open, as before');
check(($by['office@harbour.example']['handled'] ?? null) === false && !isset($by['office@harbour.example']['pitch']), 'a customer writing in sales words still comes through open');
$st = $d['checkpoints']['mail_status']['info@365techies.co.uk'];
check(($st['left_out']['sales pitches'] ?? 0) === 2, 'the mailbox\'s totals for the day say how many pitches were held', json_encode($st));
list(, $undone) = comms_set_handled($m['id'], false, 'Steve');
$d = json_decode(file_get_contents(COMMS_FILE), true); $again = null; foreach ($d['items'] as $x) if ($x['id'] === $m['id']) $again = $x;
check($again && $again['handled'] === false, 'Undo in the portal reopens a held pitch');

echo "D  website forms: a pitch goes into the inbox done, never to the channel\n";
$form = array('name' => 'Lee Example', 'email' => 'Sales@LinkAgency.example', 'phone' => '', 'company' => 'Link Agency', 'topic' => 'Something else',
    'message' => $PITCH['white-label link building (a website form, with a company)']['body'], 'page' => 'https://365techies.co.uk/contact/?x=1');
$res = pitch_check(array('name' => $form['name'], 'email' => $form['email'], 'company' => $form['company'], 'body' => $form['message']));
$before = count(json_decode(file_get_contents(COMMS_FILE), true)['items']);
check($res['pitch'] && pitch_hold_web($form, $res) === true, 'held and stored');
$d = json_decode(file_get_contents(COMMS_FILE), true); $w = end($d['items']);
check(count($d['items']) === $before + 1 && $w['type'] === 'web' && $w['handled'] === true && $w['handled_by'] === 'sales pitch' && $w['slack_ts'] === ''
    && $w['lead']['email'] === 'sales@linkagency.example' && $w['lead']['page'] === '/contact/' && $w['lead']['label'] === 'Website enquiry' && strpos($w['ext_id'], 'pitch-') === 0,
    'a done website item with who, what and the page; no Slack post linked', json_encode($w));
check(pitch_hold_web(array('message' => 'hello', 'email' => 'bot@example.com') + $form, array(), 'sent by a robot') === true && end(json_decode(file_get_contents(COMMS_FILE), true)['items'])['handled_by'] === 'sent by a robot', 'a form sent too fast is held the same way, marked as a robot');

echo "E  the wiring\n";
$sl = file_get_contents(__DIR__ . '/slack-lead.php'); $fr = file_get_contents(__DIR__ . '/form-relay.php'); $js = file_get_contents(dirname(__DIR__) . '/js/forms.js');
check(strpos($sl, 'pitch_check(') !== false && strpos($sl, "'held' => true") !== false && strpos($sl, 'pitch_check(') < strpos($sl, 'curl_init($HOOK);', strpos($sl, '$isReport = ')), 'slack-lead.php checks before it posts to the channel, and answers ok + held');
check(strpos($sl, "\$page !== 'ServicePass'") !== false, 'a service report from our own tool is never checked');
check(strpos($fr, 'pitch_check(') !== false && strpos($fr, 'pitch_check(') < strpos($fr, '$slackCode = 0;'), 'form-relay.php checks before Slack, the email to help@ and the automatic reply');
check(strpos($js, 't: Date.now() - readyAt') !== false && strpos($js, 'held = !!(d && d.held)') !== false && strpos($js, 'if (held) return false;') !== false, 'forms.js sends the time taken and makes no HubSpot contact for a held message');
check(strpos(file_get_contents(__DIR__ . '/pitch-lib.php'), '?' . '>') === false, 'pitch-lib.php has no closing tag');

array_map('unlink', glob("$TMP/*")); @rmdir($TMP);
echo "\n" . ($fails ? "pitch-test: $fails FAILED\n" : "pitch-test: all passed\n");
exit($fails ? 1 : 0);
