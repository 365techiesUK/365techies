# -*- coding: utf-8 -*-
"""/junara-email-login/ - signing in to a Virgin Media mailbox after it has moved to Junara (19 Dec 2026).

Owner, 19 Dec 2026: "build the sign-in page ... get it in the nav and get it in our sitemap", after the research of the
same day (memory: virgin-research-2026-12-19). Why: Bing Keyword Research, 3 months to 16 Dec 2026, all of Bing:
"junara email login" 11.7K, "junara email sign in" 3.1K, "junara webmail" 3K, "junara webmail login" 2.8K, "junara
login" 815, against "junara email cost" 2.6K. In Search Console (28 days to 17 Dec) our Junara page sat at position 8.4
to 9.9 for the login family with almost no clicks, because it answers cost, not sign-in. Checked against the sitemap
first: no page of ours covered signing in to Junara (same gap /greenby-email-login/ filled for Plusnet, 13 Oct 2026).

Facts, all read on Junara's own help centre (support.junara.com) on 19 Dec 2026:
  - Sign in to Webmail (updated Nov 2026): webmail.junara.com, email address > Continue, password > Submit; full address
    with the @ part; browser autofill can override the password; "Sign in another way" = one-time code by email (only if
    you can read the mail in another application; not for a suspended account); "Reset my password".
  - Sign in to My Account: account.junara.com, email > Continue, password > Submit, authenticator code > Verify; recovery
    codes if the authenticator app is lost.
  - Reset password (18 Sep 2026): account.junara.com > Continue > Forgot your password? > email + mobile number > Request
    password reset > one-time PIN by text (UK mobile only; otherwise contact support) > authenticator code if set up >
    new password; then update the password in every email program, incoming AND outgoing.
  - Password not working: after migration "your current ISP password will continue to work" until you change it;
    changing the password with the ISP afterwards does NOT change the email password.
  - Mail server settings: imap.junara.com 993 SSL/TLS; smtp.junara.com 465 SSL/TLS (587 STARTTLS for older programs);
    username = the email address; IMAP recommended. New/Classic Outlook, iPhone and Android (Gmail app) guides agree.
  - App-specific passwords (9 Nov 2026): My Account > Security > App-specific passwords > Create new; once switched on
    the normal password ONLY works in Webmail; one per email program.
  - FAQ for Virgin Media customers (14 Oct 2026): until the transfer, webmail "as you do today"; afterwards the Sign in
    button at junara.com or webmail.junara.com/login; My Account at account.junara.com; sign-up needs the address,
    contact details, a payment method, a mobile for an SMS code and an authenticator app; email programs "can continue";
    missed deadline = 120 days to sign up; payment notices only from noreply@junara.com.
  - Suspended email account (23 Nov 2026): no webmail, no email programs, no forwarding; My Account > PAY NOW.
  - Contact us / How do I get support?: chat ("Tim") on support.junara.com, support@junara.com, +44 20 3977 0077 8am to
    10pm every day, closed New Year's Day, Good Friday, Easter Monday, Christmas Day, Boxing Day; Junara asks people to
    use chat or email first.
  - Why did I get signed out of Webmail: signed out when inactive, after a 30-second warning.
  - Cannot receive one-time SMS code: number starting 0 or +44; wait 15 minutes after several tries.
NOT claimed, because Junara does not say: whether a Virgin Media app password still works in Outlook after the transfer
(Junara only says email programs "can continue"), and no Techies One Mail box (untested with a Junara mailbox).
Brand-page rule (1 Nov 2026, Netcraft): the "we are not Junara" line is the first thing in the first section.
"""
from new_pages_data import NEW_PAGES

JUNARA_LOGIN_SLUG = "junara-email-login"

_H = 'https://support.junara.com/hc/en-au/articles/'
_SRC = ('<p style="font-size:.85rem;color:var(--muted)">Sources: Junara&rsquo;s help centre, '
        '<a href="' + _H + '14061958593423-Sign-in-to-Webmail" rel="noopener" target="_blank">Sign in to Webmail</a>, '
        '<a href="' + _H + '13985228126863-Sign-in-to-My-Account" rel="noopener" target="_blank">Sign in to My Account</a>, '
        '<a href="' + _H + '14042092617999" rel="noopener" target="_blank">Reset password</a>, '
        '<a href="' + _H + '13878114879759" rel="noopener" target="_blank">Mail server settings</a>, '
        '<a href="' + _H + '17992301363983" rel="noopener" target="_blank">FAQ for Virgin Media customers</a> and '
        '<a href="' + _H + '13939771642511" rel="noopener" target="_blank">Contact us</a>. Read 19 December 2026.</p>')

_TABLE_CSS = ('<style>.jn-set .cmp-table td,.jn-set .cmp-table th{text-align:left;vertical-align:top}'
              '@media (max-width:640px){.jn-set .cmp-table{min-width:0}.jn-set .cmp-table thead{display:none}'
              '.jn-set .cmp-table tr{display:block;padding:.75rem 1rem;border-bottom:1px solid var(--line)}'
              '.jn-set .cmp-table tr:last-child{border-bottom:0}.jn-set .cmp-table td{display:block;border:0;padding:.1rem 0}'
              '.jn-set .cmp-table td:first-child{color:var(--muted);font-weight:600;font-size:.85rem}}.jn-set{margin-bottom:1.1rem}</style>')

NEW_PAGES.append({
 'slug': JUNARA_LOGIN_SLUG,
 'title': 'Junara Email Login: Sign In, Webmail and Settings',
 'metaDesc': 'Virgin Media email moved to Junara? Sign in at webmail.junara.com, fix a login that fails, reset the '
             'password, and the settings for Outlook and phones.',
 'ogTitle': 'Junara email login: Virgin Media email after the move',
 'crumbName': 'Junara Email Login',
 'eyebrow': '// VIRGIN MEDIA EMAIL IS NOW JUNARA',
 'h1': 'Junara email login: <em class="grad grad--cyan">signing in after the move</em>',
 'lede': 'Once your Virgin Media, blueyonder, ntlworld or virgin.net mailbox has moved to Junara, you sign in at '
         '<strong>webmail.junara.com</strong> with your full email address and the same email password as before. '
         'Not moved yet? You still sign in with Virgin Media.',
 'chips': ['Family-run since 1995', 'Rated 4.9 on Google', 'Email sorted remotely, usually &pound;60'],
 'primaryCta': ['Call 01202 775566', 'tel:+441202775566'],
 'secondaryCta': ['Login not working? What to check', '#s3'],
 'ctaHead': 'Still can&rsquo;t get into your email?',
 'ctaSub': 'Ring us and we&rsquo;ll sort it with you, remotely on your Windows PC while you watch: the Junara sign-in, '
           'Outlook or Thunderbird. Usually &pound;60, agreed before we start. Family-run in Bournemouth since 1995.',
 'sections': [
  {'eyebrow': '/01 &mdash; HOW TO SIGN IN', 'h2': 'How to sign in to Junara email',
   'html': '<p style="font-size:.92rem;color:var(--muted)">An independent guide by the <a href="/meet-the-team/">365 Techies '
           'team</a>. We are not Junara or Virgin Media, this page has no sign-in box, and we never ask for your password.</p>'
           '<p>The Junara sign-in is for a mailbox that has <strong>already been transferred</strong>. Junara emails you '
           'when your transfer is complete; until then, carry on signing in with Virgin Media as before.</p>'
           '<ol><li>Type <strong>webmail.junara.com</strong> into your browser&rsquo;s address bar yourself, rather than '
           'clicking a link in an email. The <strong>Sign in</strong> button at junara.com goes to the same place.</li>'
           '<li>Type your <strong>full email address</strong>, including the part after the @ (name@ntlworld.com, say), '
           'then choose <strong>Continue</strong>.</li>'
           '<li>Type your <strong>email password</strong>, then choose <strong>Submit</strong>. Junara says the password '
           'you used with Virgin Media carries on working after the transfer, until you change it.</li>'
           '<li>If it asks for a <strong>verification code</strong>, that is the six-digit code from the authenticator '
           'app you set up when you signed up with Junara.</li></ol>'
           '<p><strong>Not moved yet, or not sure?</strong> Before the transfer your email in a browser is still at '
           '<strong>mail.virginmedia.com</strong>. If you haven&rsquo;t signed up with Junara at all, there is nothing to '
           'sign in to yet: see <a href="#s2">which address you need</a>.</p>'
           + _SRC},
  {'eyebrow': '/02 &mdash; WHICH ADDRESS?', 'h2': 'Webmail, My Account or sign-up: which Junara address you need',
   'html': '<p>Junara has three different front doors, and a lot of failed logins are simply the wrong one.</p>'
           + _TABLE_CSS +
           '<div class="jn-set cmp-wrap" tabindex="0" role="group" aria-label="Junara addresses and what each is for">'
           '<table class="cmp-table"><thead><tr><th scope="col">You want to</th><th scope="col">Type this address</th>'
           '<th scope="col">You need</th></tr></thead><tbody>'
           '<tr><td>Read and send email in a browser</td><td>webmail.junara.com</td><td>Email address and email password</td></tr>'
           '<tr><td>Pay, change plan, change payment card, cancel, make app passwords</td><td>account.junara.com</td>'
           '<td>Email address, password and the code from your authenticator app</td></tr>'
           '<tr><td>Sign up for the first time, to keep a Virgin Media address</td><td>junara.com/virginmedia</td>'
           '<td>Your Virgin email address, contact details, a payment card or PayPal, a mobile phone for a text code, '
           'and an authenticator app</td></tr>'
           '<tr><td>Read email before your mailbox has moved</td><td>mail.virginmedia.com</td>'
           '<td>Email address and your Virgin Media Mail password</td></tr></tbody></table></div>'
           '<p><strong>Signing up, not signing in?</strong> The cost, the free year, your deadline and whether it is '
           'worth keeping the address at all are on <a href="/virgin-media-email-moving-to-junara/">Virgin Media email '
           'moving to Junara</a>.</p>'
           '<p><strong>Use Outlook or the Mail app on a phone?</strong> Junara says you can carry on using it through '
           'the transfer, so you may never need the webmail at all.</p>'},
  {'eyebrow': '/03 &mdash; LOGIN NOT WORKING', 'h2': 'Junara login not working? What to check',
   'html': '<ul><li><strong>Your mailbox hasn&rsquo;t moved yet.</strong> After you sign up and pay, Junara prepares '
           'the transfer and emails you when it is complete. Until that email arrives, use mail.virginmedia.com.</li>'
           '<li><strong>Only part of the address.</strong> Type the whole thing, with the @ and what follows it.</li>'
           '<li><strong>The browser is filling in an old password.</strong> Junara&rsquo;s own advice: check that a saved '
           'password isn&rsquo;t overriding what you type. Delete what the browser filled in and type it by hand.</li>'
           '<li><strong>You changed your Virgin Media password since the move.</strong> That no longer changes your '
           'email password. The email password is the one it had when it moved, or the one you have set at Junara since.</li>'
           '<li><strong>It wants a code you haven&rsquo;t got.</strong> The code comes from the authenticator app on your '
           'phone (Microsoft Authenticator or Google Authenticator, for instance), not by email. Lost the phone or the '
           'app? Use one of the <strong>recovery codes</strong> you were given when you set it up.</li>'
           '<li><strong>The text-message code never arrives.</strong> Check the mobile number, starting with 0 or +44. '
           'After several tries Junara blocks more codes for a while: wait 15 minutes before trying again.</li>'
           '<li><strong>The account is suspended.</strong> A suspended mailbox can&rsquo;t be opened in webmail or in '
           'Outlook, and it stops forwarding. Sign in at account.junara.com and choose <strong>Pay now</strong>. If you '
           'missed your Virgin sign-up date instead, you have 120 days from that date to sign up before the mailbox is '
           'deleted.</li>'
           '<li><strong>It signed you out by itself.</strong> Webmail signs you out when it has been left idle, after a '
           '30-second warning. Sign in again.</li>'
           '<li><strong>Webmail works, but Outlook or the phone keeps asking for the password.</strong> Then the sign-in '
           'is fine and the email program needs its settings or its password checking: <a href="#s5">see the settings</a>.</li></ul>'
           '<p>Still stuck? <a href="#s6">How to reach Junara</a>. Or ring us on <strong>01202 775566</strong> and '
           'we&rsquo;ll sort it on your Windows PC while you watch.</p>'},
  {'eyebrow': '/04 &mdash; FORGOTTEN PASSWORD', 'h2': 'Forgotten your Junara password? How to reset it',
   'html': '<p><strong>If you can still read your email somewhere</strong> (Outlook or your phone is still signed in), '
           'the quick way is a one-time code: at webmail.junara.com choose <strong>Sign in another way</strong>, type your '
           'email address, choose <strong>Send one-time code</strong>, and type in the code that arrives in your inbox.</p>'
           '<p><strong>If you can&rsquo;t read your email anywhere,</strong> reset the password:</p>'
           '<ol><li>Type <strong>account.junara.com</strong> into your browser.</li>'
           '<li>Type your email address and choose <strong>Continue</strong>, then <strong>Forgot your password?</strong></li>'
           '<li>Type your email address and the <strong>mobile number</strong> you gave Junara, and choose '
           '<strong>Request password reset</strong>.</li>'
           '<li>Type in the one-time PIN that arrives by text message, then the code from your authenticator app if it '
           'asks for one.</li>'
           '<li>Type the new password twice and choose <strong>Submit</strong>.</li></ol>'
           '<p><strong>Two catches.</strong> The text-message reset only works with a UK mobile number: if you signed up '
           'without one, or with a number from abroad, Junara says you need to contact its support team. And once the '
           'password is changed, put the new one into <strong>every</strong> email program you use, for both incoming and '
           'outgoing mail, or Outlook and your phone will start asking for it.</p>'},
  {'eyebrow': '/05 &mdash; OUTLOOK AND PHONES', 'h2': 'Junara email settings for Outlook, iPhone and Android',
   'html': '<p>Junara says an email program that already works should carry on after the transfer, so most people '
           'needn&rsquo;t change anything. Setting up a new computer or phone, or the old set-up has stopped? Use these:</p>'
           '<div class="jn-set cmp-wrap" tabindex="0" role="group" aria-label="Junara email settings">'
           '<table class="cmp-table"><thead><tr><th scope="col">Setting</th><th scope="col">What to type</th></tr></thead><tbody>'
           '<tr><td>Account type</td><td>IMAP</td></tr>'
           '<tr><td>Username</td><td>Your full email address</td></tr>'
           '<tr><td>Password</td><td>Your email password, or an app-specific password if you have switched those on</td></tr>'
           '<tr><td>Incoming (IMAP)</td><td>imap.junara.com, port 993, SSL/TLS</td></tr>'
           '<tr><td>Outgoing (SMTP)</td><td>smtp.junara.com, port 465, SSL/TLS (older programs: port 587, STARTTLS)</td></tr>'
           '<tr><td>Outgoing sign-in</td><td>Yes, with the same username and password</td></tr></tbody></table></div>'
           '<ul><li><strong>Classic Outlook:</strong> File, Add Account, type the address, Connect, choose IMAP, type the '
           'settings above, and leave <em>Require logon using Secure Password Authentication (SPA)</em> unticked.</li>'
           '<li><strong>New Outlook:</strong> type the address, Continue, choose IMAP, switch off <em>Use recommended '
           'settings</em>, and type the settings above.</li>'
           '<li><strong>iPhone or iPad:</strong> Settings, Mail (or Apps, then Mail), Accounts, the account, Account '
           'Settings.</li>'
           '<li><strong>Android:</strong> the Gmail app, your picture, Add another account, Other, Personal (IMAP).</li></ul>'
           '<p><strong>App-specific passwords: the trap.</strong> Junara lets you make a separate password for each email '
           'program, in My Account under <strong>Security</strong>, <strong>App-specific passwords</strong>, '
           '<strong>Create new</strong>. Once you switch this on, your normal password <strong>only works in webmail</strong>: '
           'Outlook and every phone then need an app-specific password of their own. Junara shows each one only once, so '
           'write it down at the time.</p>'
           '<p>Outlook refusing the address before the move? That is Virgin&rsquo;s app password, not Junara: see '
           '<a href="/virgin-media-email-wont-add-to-new-outlook/">Virgin Media email won&rsquo;t add to Outlook</a>.</p>'},
  {'eyebrow': '/06 &mdash; CONTACT JUNARA', 'h2': 'Junara contact number, email and chat',
   'html': '<p>We are not Junara, so we can&rsquo;t look at your Junara account. These are Junara&rsquo;s own contact '
           'details, read on its help centre on 19 December 2026:</p>'
           '<ul><li><strong>Chat:</strong> the support assistant on <strong>support.junara.com</strong>. Junara says this '
           'is the best place to start. If you can&rsquo;t see it, your browser may be blocking pop-ups.</li>'
           '<li><strong>Email:</strong> support@junara.com, from the address you need help with if you can, with the '
           'error message in full.</li>'
           '<li><strong>Phone:</strong> <strong>020 3977 0077</strong> (+44 20 3977 0077), 8am to 10pm every day, closed '
           'on New Year&rsquo;s Day, Good Friday, Easter Monday, Christmas Day and Boxing Day. Junara asks people to use '
           'chat or email first, and keeps the phone for when your email isn&rsquo;t working and you can&rsquo;t ask '
           'online.</li></ul>'
           '<p><strong>Not signed up with Junara yet?</strong> Then your mailbox is still Virgin Media&rsquo;s, and '
           'Junara sends sign-in problems back to Virgin. Check any number against junara.com yourself, and never ring a '
           'number given in an email or text about your email closing.</p>'},
  {'eyebrow': '/07 &mdash; FAKE SIGN-IN PAGES', 'h2': 'Fake Junara sign-in pages, and how to tell',
   'html': '<p>A new name that millions of people are suddenly searching for is exactly what scammers copy. A fake '
           'sign-in page looks right and simply keeps the password you type.</p>'
           '<ul><li><strong>Type the address yourself.</strong> webmail.junara.com and account.junara.com are the real '
           'ones. Don&rsquo;t sign in through a link in an email, a text or an advert.</li>'
           '<li><strong>Look at the address bar before you type.</strong> It should end in <strong>junara.com</strong>, '
           'with nothing added after it such as junara.com.something-else.</li>'
           '<li>Junara says genuine payment notices come only from <strong>noreply@junara.com</strong>, and that you '
           'should never pay by phone or through an unexpected email link.</li>'
           '<li>Forward a suspicious email to <strong>report@phishing.gov.uk</strong>, the National Cyber Security '
           'Centre&rsquo;s reporting address.</li>'
           '<li>Already typed your password into a page you&rsquo;re unsure of? Change it straight away at '
           'account.junara.com and see <a href="/i-think-ive-been-hacked/">I think I&rsquo;ve been hacked</a>.</li></ul>'
           '<p>Not sure about a message? Don&rsquo;t click. Ring us on <strong>01202 775566</strong> first.</p>'},
  {'eyebrow': '/08 &mdash; RATHER NOT DEPEND ON IT?', 'h2': 'Tired of it? Move the address to Gmail and keep every email',
   'html': '<p>If the sign-in codes, the yearly bill or one more company to deal with is more than you want, you can '
           'move to a free Gmail address and take every email and folder with you. An address from Google stays yours '
           'whoever supplies your broadband.</p>'
           '<p><a href="/move-my-virgin-email/">We do the whole move for &pound;60 per email address</a>, from any device, '
           'agreed before we start. Or do it yourself with our guide to <a href="/move-virgin-media-email-to-gmail/">moving '
           'Virgin Media email to Gmail</a>, and then <a href="/change-your-email-address-everywhere/">change your email '
           'address everywhere</a> at your own pace.</p>'},
 ],
 'howToName': 'How to sign in to Junara email',
 'howToSteps': [
  {'name': 'Check your mailbox has moved', 'text': 'The Junara sign-in works once Junara has emailed you to say your transfer is complete. Until then, read your email at mail.virginmedia.com.'},
  {'name': 'Go to webmail.junara.com yourself', 'text': 'Type webmail.junara.com into your browser rather than clicking a link in an email. The Sign in button at junara.com goes to the same place.'},
  {'name': 'Type your full email address', 'text': 'Type the whole address, including the part after the @, then choose Continue.'},
  {'name': 'Type your email password', 'text': 'Type the email password you used with Virgin Media, or the one you have set at Junara since, then choose Submit. If it asks for a verification code, use the code from your authenticator app.'},
  {'name': 'Forgotten the password?', 'text': 'Choose Sign in another way for a one-time code by email, or reset the password at account.junara.com with Forgot your password? and a code sent to your UK mobile.'},
 ],
 'faqs': [
  {'q': 'Where do I log in to Junara email?', 'a': 'At webmail.junara.com, or through the Sign in button at junara.com. Type your full email address, choose Continue, then type your email password. It works once your Virgin Media mailbox has been transferred to Junara; before that, your email is still at mail.virginmedia.com.'},
  {'q': 'Do I use my Virgin Media password to sign in to Junara?', 'a': 'Yes, to begin with. Junara says the email password you had with Virgin Media carries on working after the transfer, until you change it. Changing your Virgin Media password after the move does not change your email password.'},
  {'q': 'Why can&rsquo;t I sign in to Junara?', 'a': 'The usual reasons: your mailbox hasn&rsquo;t been transferred yet, you typed only part of the email address, the browser filled in an old password, the code it wants is in your authenticator app rather than your inbox, or the account is suspended. <a href="#s3">What to check, in full</a>.'},
  {'q': 'What is the Junara webmail address?', 'a': 'webmail.junara.com. The address for payments, plans and security settings is different: account.junara.com. Type either one into your browser yourself rather than following a link in an email.'},
  {'q': 'How do I reset my Junara password?', 'a': 'Go to account.junara.com, type your email address, choose Continue, then Forgot your password? Give your email address and the UK mobile number you registered, and type in the PIN Junara texts you. If you can still read your email in Outlook or on a phone, Sign in another way sends a one-time code by email instead. <a href="#s4">The steps in full</a>.'},
  {'q': 'What are the Junara email settings for Outlook?', 'a': 'Incoming: imap.junara.com, port 993, SSL/TLS. Outgoing: smtp.junara.com, port 465, SSL/TLS, or port 587 with STARTTLS in older programs. The username is your full email address, and the password is your email password or an app-specific password. <a href="#s5">All the settings</a>.'},
  {'q': 'Does Junara need an authenticator app?', 'a': 'Yes. Junara asks for an authenticator app, such as Microsoft Authenticator or Google Authenticator, when you sign up, and My Account asks for its code when you sign in. Keep the recovery codes Junara gives you: they are the way back in if you lose the phone.'},
  {'q': 'Is there a Junara app?', 'a': 'Junara&rsquo;s help centre has no app of its own. Its set-up guides are for ordinary email programs: Outlook, Thunderbird, the Mail app on an iPhone, iPad or Mac, and the Gmail app on Android, plus webmail in a browser.'},
  {'q': 'What is Junara&rsquo;s contact number?', 'a': 'Junara&rsquo;s help centre gives 020 3977 0077 (+44 20 3977 0077), open 8am to 10pm every day except five bank holidays. Junara asks people to use the chat on support.junara.com or email support@junara.com first. We are not Junara: check the number on junara.com yourself, and never ring one given in an email or text.'},
  {'q': 'I haven&rsquo;t signed up with Junara. Where do I log in to my Virgin email?', 'a': 'At mail.virginmedia.com, with your full email address and your Virgin Media Mail password, as before. The Junara sign-in is only for mailboxes that have been transferred. <a href="/ntlworld-blueyonder-email-not-working/">Virgin, ntlworld or blueyonder email not working</a> covers that sign-in.'},
  {'q': 'Why does Outlook keep asking for my Junara password?', 'a': 'Usually because the password was changed or reset and Outlook still has the old one, or because app-specific passwords were switched on, after which the normal password only works in webmail. Put the right password into both the incoming and the outgoing settings.'},
  {'q': 'Can you sort out my Junara sign-in for me?', 'a': 'Yes, remotely on a Windows PC while you watch: the sign-in, the password reset, Outlook or Thunderbird, usually &pound;60, agreed before we start. You type your own passwords; we never ask for them. Or we move the mailbox to Gmail for &pound;60 per address, from any device. Ring 01202 775566.'},
 ],
 'crossLinksHtml': '<p><strong>Related guides:</strong> <a href="/virgin-media-email-moving-to-junara/">Virgin Media email moving to Junara: cost and deadline</a> &middot; '
                   '<a href="/ntlworld-blueyonder-email-not-working/">ntlworld or Blueyonder email not working</a> &middot; '
                   '<a href="/virgin-media-email-wont-add-to-new-outlook/">Virgin Media email won&rsquo;t add to Outlook</a> &middot; '
                   '<a href="/move-my-virgin-email/">We move your Virgin email, from any device</a> &middot; '
                   '<a href="/move-virgin-media-email-to-gmail/">Moving Virgin Media email to Gmail</a> &middot; '
                   '<a href="/greenby-email-login/">Plusnet email: logging in to Greenby</a> &middot; '
                   '<a href="/email-support/">Email support</a></p>',
})
