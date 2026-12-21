<?php
/*
 * Sales pitch filter (21 Dec 2026). Owner: "we have all these emails coming in ... people asking to see if we want our
 * website redesigned or mobile apps ... all we really want is just jobs and proper inquiries coming in."
 *
 * WHAT IT DOES. Reads one message (an email to the company mailboxes, or a website form) and says whether it is somebody
 * SELLING to us: web design, SEO and link building, app development, lead generation, virtual assistants, guest posts,
 * "embed our widget" and the like. A pitch is never deleted: the callers bring it into the staff inbox ALREADY DONE,
 * marked 'sales pitch', with no Slack post, no reminder and no automatic reply. Undo in the portal reopens one. The
 * mailbox itself is never touched, so Outlook still has every email.
 *
 * HOW IT DECIDES. Points, each rule counted once:
 *   - a TOPIC we get sold (3 points per topic)
 *   - the way a seller writes: "I came across your website", "free audit", "quick call", unsubscribe lines (2 points)
 *   - hints that only add to the above: a mail-merge leftover, a "Re:" that replies to nothing, a free mail address
 * A pitch is 5 points with at least one topic, or 6 points of seller wording alone.
 *
 * WHAT ALWAYS GETS THROUGH. Anyone we hold (the callers pass 'known'), and any message that reads like a customer:
 * "my laptop", "won't print", Virgin or BT email, a booking, an invoice, our own products. One such line and it is not
 * a pitch, whatever else it says. Somebody ASKING whether we build websites scores one topic and comes through.
 *
 * Library only - no top-level side effects. NO closing tag in this file.
 */

function pitch_free_mail($email) {
    $at = strrchr(strtolower(trim((string)$email)), '@');
    if ($at === false) return false;
    return in_array(substr($at, 1), array('gmail.com', 'googlemail.com', 'outlook.com', 'outlook.co.uk', 'hotmail.com', 'hotmail.co.uk',
        'live.com', 'live.co.uk', 'msn.com', 'yahoo.com', 'yahoo.co.uk', 'ymail.com', 'icloud.com', 'aol.com', 'proton.me', 'protonmail.com',
        'gmx.com', 'mail.com', 'zoho.com', 'yandex.com'), true);
}

/* The topics people sell us. name => pattern. */
function pitch_topics() {
    return array(
        'web design' => '/\b(re-?design|revamp|re-?build|re-?develop|moderni[sz]e|refresh)\w*\b[^.\n]{0,40}\b(web-?site|web ?page|site)\b|\bweb(site)?[ -]?(design|development|designer|developer)s?\b|\b(wordpress|shopify|wix|webflow|magento)\b[^.\n]{0,30}\b(develop|design|expert|speciali)/i',
        'seo' => '/\bS\.?E\.?O\b|search engine optimi[sz]|\b(first|1st|top) page of google\b|\brank(ing|ings|s)?\b[^.\n]{0,30}\b(google|higher|keywords?|#1|search)|\bback-?links?\b|\blink[- ]building\b|\bdomain authority\b|\borganic traffic\b|\bkeyword research\b|\bdo-?follow\b|\bgoogle (my business|maps) (ranking|optimi)/i',
        'site performance' => '/\byour (web-?site|site)(\'s|s)?\b[^.\n]{0,60}\b(perform|ranks?|ranking|searches|search results|visibility|traffic|conversion|load(s|ing)? (slow|speed)|speed)\b/i',
        'guest posts' => '/\bguest[- ](post|posts|posting|article|blog|contribution)\b|\bsponsored (post|article|content)\b|\b(link|article) (insertion|placement)\b|\bwrite for (you|your (site|blog))\b/i',
        'apps' => '/\bmobile apps?\b|\bapp developm|\b(ios|iphone) (and|&|\/|or) android\b|\bandroid apps?\b|\b(custom|bespoke) software develop|\bsoftware development (company|team|services)\b/i',
        'marketing' => '/\blead[- ]generation\b|\bdigital marketing\b|\bsocial media (marketing|management|manager)\b|\b(google|facebook|meta) ads\b|\bPPC\b|\bemail marketing\b|\bb2b (leads|data|contacts)\b|\b(email|contact) (list|lists|database)s?\b[^.\n]{0,30}\b(of|for|verified|targeted)|\bappointment[- ]setting\b|\bcold[- ]calling\b/i',
        'outsourcing' => '/\bvirtual assistants?\b|\bwhite[- ]label\b|\boutsourc(e|ing)\b|\b(dedicated|offshore|remote) (developers?|team|staff)\b|\bdata entry\b|\bbook-?keeping\b[^.\n]{0,40}\b(services?|assist|outsourc)|\bhire (a |our )?(developer|designer|va)\b/i',
        'creative' => '/\b(explainer|animated|promo(tional)?) videos?\b|\bvideo (animation|editing services)\b|\blogo design\b|\bgraphic design\b|\bcontent (writing|writer|writers)\b|\bcopywrit(er|ing) services\b/i',
        'finance' => '/\bbusiness (loan|loans|funding|financing)\b|\bmerchant cash\b|\bworking capital\b|\bline of credit\b/i',
        'embed' => '/<\s*iframe\b|\bembed (it|this|our|the|code)\b|\byour readers\b/i',
    );
}

/* The way a seller writes. */
function pitch_offers() {
    return array(
        'found your site' => '/\bI (came across|stumbled (up)?on|was (looking at|browsing|reviewing|going through|checking)|visited|noticed|found|reviewed|read) your (web-?site|site|business|company|page|piece|article|post|blog)\b/i',
        'your content' => '/\byour (article|blog|post|piece|content|audience)\b/i',
        'your website is' => '/\byour (web-?site|site)(\'s)?\b[^.\n]{0,25}\b(is|has|could|needs|lacks|isn\'t|is not|does not|doesn\'t|looks)\b/i',
        'i can help' => '/\b(I|we) (can|could|would love to|\'d love to|would like to|am able to|are able to) (help|assist|share|send|show|provide|offer|build|create|design|improve|boost)\b/i',
        'we offer' => '/\bwe (offer|provide|speciali[sz]e|are an? [a-z -]{0,30}(team|company|agency|firm)|have (helped|worked with))\b|\bI(\'m| am) an? [a-z -]{0,40}(developer|designer|freelancer|consultant|expert|specialist|assistant)\b|\bI(\'ve| have) been an? /i',
        'our services' => '/\bour (agency|services|portfolio|packages|pricing|price list|past work|previous work|expert team|team of)\b/i',
        'free something' => '/\bfree (audit|quote|proposal|mock-?up|consultation|sample|trial|analysis|report|demo|review|strategy)\b|\bno[- ]obligation\b/i',
        'share ideas' => '/\b(share|send)( you)? (some|a few|my|our|the|over) (observations|ideas|samples|portfolio|proposal|pricing|packages|details|suggestions|findings|examples)\b/i',
        'quick call' => '/\b(quick|short|brief|\d\d?[- ]?min(ute)?s?) (call|chat|meeting|zoom|discussion|conversation)\b|\b(schedule|book|arrange|set up|hop on|jump on) a (call|meeting|chat|demo)\b/i',
        'right person' => '/\bare you (the right person|interested|open to)\b|\bright person to (speak|talk)\b|\b(may|can|shall|should) I send\b|\blet me know if (you are|you\'re|this is of) interest/i',
        'grow' => '/\b(increase|boost|grow|improve|double|skyrocket)( your)? (sales|traffic|revenue|leads|rankings|conversions|online presence|business|visibility)\b/i',
        'price talk' => '/\baffordable (price|prices|rates|cost|pricing)\b|\bcompetitive (price|prices|rates|pricing)\b|\bwithin (your )?budget\b|\bcost[- ]effective\b/i',
        'experience' => '/\b\d\d?\+? years( of)? experience\b|\bfor over \d\d? years\b|\bhigh[- ]quality results\b/i',
        'unsubscribe' => '/\bunsubscribe\b|\bopt[- ]?out\b|\breply (with )?(stop|"?no"?|remove)\b|\bif you(\'re| are) not interested\b|\bnot the right (time|person)\b/i',
        'partnership' => '/\bcollaborat(e|ion)\b|\bpartnership opportunit|\bbusiness proposal\b|\bmutually beneficial\b/i',
    );
}

/* A customer talking about their own kit, our work or our products. Any one of these and it is never a pitch. */
function pitch_customer_signs() {
    return array(
        '/\b(my|our|mum\'s|dad\'s|his|her) (old |new |work |home )?(pc|computer|laptop|desktop|printer|e-?mails?|outlook|wi-?fi|internet|broadband|router|screen|monitor|keyboard|mouse|phone|ipad|tablet|passwords?|hard drive|files|photos|backup|husband|wife|mother|father|mum|dad|son|daughter)\b/i',
        '/\b(won\'t|wont|will not|doesn\'t|doesnt|does not|can\'t|cant|cannot|unable to|not able to|stopped|keeps?) (turn(ing)? on|start(ing)?|boot(ing)?|print(ing)?|connect(ing)?|log(ging)? ?(in|on)|sign(ing)? in|send(ing)?|receiv(e|ing)|work(ing)?|open(ing)?|load(ing)?|charg(e|ing)|crash(ing)?|freez(e|ing))\b/i',
        '/\b(virgin ?media|virginmedia|ntlworld|blueyonder|btinternet|bt (e-?mail|mail)|sky (e-?mail|mail)|talktalk)\b/i',
        '/\b(book|booking|booked|rebook|cancel|reschedule)\b[^.\n]{0,30}\b(visit|appointment|service|collection|slot|call-?out|engineer)\b/i',
        '/\b(my|our|the|your) (invoice|direct debit|plan|subscription|appointment|booking|service report|licen[cs]e key|key|order)\b|\bgocardless\b/i',
        '/\b(pc manager|techies one|mail mover|365 games|service pass)\b/i',
        '/\b(windows (10|11|update)|blue screen|virus|malware|been scammed|been hacked|data recovery|won\'t boot)\b/i',
        '/\b(please )?(call|ring|phone) me\b|\bcan (you|someone) (call|ring|come|visit|collect|look at|fix|repair)\b|\bhow much (do you|would|is it|does it|to)\b/i',
        '/\[INTERNAL TEST\]/',
    );
}

/* $f: name, email, company, subject, body, known (bool: someone we hold), re_orphan (bool: "Re:" with no In-Reply-To).
   Returns {pitch: bool, score: int, topics: [names], why: [names]}. */
function pitch_check($f) {
    $out = array('pitch' => false, 'score' => 0, 'topics' => array(), 'why' => array());
    if (!empty($f['known'])) return $out;
    $get = function ($k) use ($f) { return isset($f[$k]) ? (string)$f[$k] : ''; };
    $text = trim($get('subject') . "\n" . $get('company') . "\n" . $get('body'));
    if ($text === '') return $out;
    if (strlen($text) > 12000) $text = substr($text, 0, 12000);
    foreach (pitch_customer_signs() as $re) if (preg_match($re, $text)) { $out['why'][] = 'reads like a customer'; return $out; }
    $score = 0;
    foreach (pitch_topics() as $name => $re) if (preg_match($re, $text)) { $score += 3; $out['topics'][] = $name; $out['why'][] = $name; }
    foreach (pitch_offers() as $name => $re) if (preg_match($re, $text)) { $score += 2; $out['why'][] = $name; }
    if ($score > 0) {   // hints: they only ever add to a message that already reads like selling
        if (preg_match('/\{\{[^}]{0,40}\}\}|%7B%7B|\[(first ?name|name|company)\]|\{(first_?name|name|company)\}/i', $text)) { $score += 3; $out['why'][] = 'mail-merge leftover'; }
        if (!empty($f['re_orphan'])) { $score += 2; $out['why'][] = 'a reply to nothing'; }
        if ($out['topics'] && pitch_free_mail($get('email'))) { $score += 1; $out['why'][] = 'free mail address'; }
    }
    $out['score'] = $score;
    $out['pitch'] = ($out['topics'] && $score >= 5) || $score >= 6;
    return $out;
}

/* Website forms: a pitch typed (or posted) into a contact form goes straight into the staff inbox as a done item, with
   no Slack post. Returns true when it is stored; false means the caller must carry on as for any other enquiry. */
function pitch_hold_web($in, $res, $reason = 'sales pitch') {
    try {
        require_once __DIR__ . '/comms-lib.php';
        if (!function_exists('comms_add_item')) return false;
        $cut = function ($s, $n) { $s = trim((string)$s); return function_exists('mb_substr') ? mb_substr($s, 0, $n) : substr($s, 0, $n); };
        $email = preg_match('/[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}/', isset($in['email']) ? (string)$in['email'] : '', $mm) ? strtolower($mm[0]) : '';
        $page = isset($in['page']) ? (string)$in['page'] : '';
        if (preg_match('~^https?://[^/]+(/[^\s?#]*)~i', $page, $pu)) $page = $pu[1];
        $body = isset($in['message']) ? (string)$in['message'] : '';
        $now = time();
        $item = array('type' => 'web', 'ext_id' => 'pitch-' . $now . '-' . substr(sha1($email . '|' . $body), 0, 10), 'at' => gmdate('c', $now), 'number' => '',
            'body' => $cut($body, 2500), 'audio' => '', 'duration' => '',
            'match' => array('status' => 'NOT_CHECKED', 'name' => '', 'cid' => '', 'why' => 'held by the sales pitch filter'),
            'handled' => true, 'handled_by' => $reason, 'handled_at' => gmdate('c', $now), 'slack_ts' => '', 'slack_rc' => 0,
            'pitch' => array('score' => (int)(isset($res['score']) ? $res['score'] : 0), 'why' => array_slice((array)(isset($res['why']) ? $res['why'] : array()), 0, 8)),
            'lead' => array('kind' => 'web', 'label' => 'Website enquiry', 'name' => $cut(isset($in['name']) ? $in['name'] : '', 90), 'email' => $cut($email, 160),
                'phone' => $cut(isset($in['phone']) ? $in['phone'] : '', 40), 'company' => $cut(isset($in['company']) ? $in['company'] : '', 120),
                'topic' => $cut(isset($in['topic']) ? $in['topic'] : '', 160), 'page' => $cut($page, 200)));
        list($ok, $r) = comms_add_item($item);
        return $ok && is_array($r) && !empty($r['id']);
    } catch (Throwable $e) { return false; }
}
