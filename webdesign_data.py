# Auto-assembled 2026-07-17 (audited): web-design cluster - rescue + education + story + trades.
# 22 Dec 2026: these guides said we quote every job and publish no prices. We publish them now (web_prices.py).
# The hosting is ours: a customer owns their domain and Google accounts and gets a full copy of the site.
import web_prices as _wp

WEBDESIGN_PAGES = [
 {
  "slug": "web-designer-disappeared",
  "title": "Web Designer Disappeared? How to Get Your Website Back | 365 Techies",
  "metaDesc": "Ghosted by your web designer, or has the firm gone bust? A calm, step-by-step UK guide to recovering your domain, hosting, email and website - from a family-run Dorset firm, est. 1995.",
  "ogTitle": "Web Designer Disappeared? How to Get Your Website Back - Step by Step",
  "eyebrow": "Website Rescue",
  "h1": "Your web designer has disappeared. Here&rsquo;s how to get your website back.",
  "lede": "Retired, gone bust, or simply stopped answering emails &mdash; it happens far more often than you&rsquo;d think, and in most cases your website, domain and email are recoverable. This is the calm, step-by-step UK playbook we use ourselves. Work through it in order, and if you&rsquo;d rather hand the whole thing to a local firm that answers the phone, we&rsquo;re in Bournemouth and we do this regularly.",
  "chips": [
   "Same-day response",
   "Everything registered in your name",
   "Family-run since 1995"
  ],
  "ctaHead": "Want us to handle the recovery for you?",
  "ctaSub": "Tell us what&rsquo;s happened and what&rsquo;s still working. We&rsquo;ll map out what you control, what needs reclaiming and what it&rsquo;ll take &mdash; quoted per job, no pressure, and everything ends up registered in your name.",
  "sections": [
   {
    "eyebrow": "Take a breath",
    "h2": "First: this is common, and your site is usually recoverable",
    "html": "<p>Web designers retire, change careers, wind up companies or just quietly stop replying. Whatever the reason, the practical situation is the same: your website, your domain name, your hosting and possibly your email are sitting in accounts you may not control &mdash; yet. Almost all of it can be recovered or reclaimed; it just has to be done in the right order, and some of it is time-sensitive.</p><p>Before assuming the worst, allow a reasonable contact window. Try email, phone and &mdash; if they traded as a company &mdash; a letter. <strong>Document every attempt with dates.</strong> That paper trail matters later: domain registries, hosting companies and (if it ever comes to it) a solicitor will all want to see that you made genuine efforts to make contact.</p><p>While you wait, find out what&rsquo;s actually still live. Our free <a href=\"/website-checker/\">website checker</a> will show you in a couple of minutes whether the site loads, whether the SSL certificate is valid and when things are due to expire &mdash; a quick snapshot of how urgent this really is.</p>"
   },
   {
    "eyebrow": "Step 1",
    "h2": "Capture everything today &mdash; before anything else goes offline",
    "html": "<p>If your designer has stopped paying attention, they may also have stopped paying bills. Hosting that lapses gets suspended, then deleted. So before you chase anyone, preserve what exists right now:</p><ul><li><strong>Screenshot every page of your live site</strong> &mdash; text, images, prices, contact details. If the site vanishes next week, these are your blueprint.</li><li><strong>Pull a copy from the Wayback Machine</strong> (web.archive.org). Enter your address and browse the archived snapshots. Simple brochure sites can often be substantially rebuilt from these captures, even after the original goes dark.</li><li><strong>Gather your paperwork:</strong> the original contract or proposal, invoices, receipts, any logins you were ever given, and old emails. Anything showing <em>you</em> paid for the domain or hosting is evidence of who the real customer is.</li></ul><p>None of this needs the designer&rsquo;s cooperation, and all of it makes every later step easier.</p>"
   },
   {
    "eyebrow": "Step 2",
    "h2": "Find out who actually controls your domain",
    "html": "<p>Your domain name is the crown jewel. Your email, your Google history and every link ever pointed at your business hang off it &mdash; a website can be rebuilt, but a lost domain is genuinely painful. So establish who holds it.</p><p>Run a WHOIS lookup: Nominet&rsquo;s WHOIS tool for .uk and .co.uk domains, or ICANN&rsquo;s lookup for .com and similar. You&rsquo;re looking for the <strong>registrant</strong> (the legal holder) and the <strong>registrar</strong> (the company it&rsquo;s registered through). Three outcomes:</p><ul><li><strong>Registered in your name.</strong> Best case. You&rsquo;re entitled to manage it &mdash; you may just need the registrar&rsquo;s help regaining account access, with ID and your paper trail.</li><li><strong>Registered in the designer&rsquo;s name.</strong> Very common, and fixable &mdash; see the next step.</li><li><strong>Hidden behind a privacy service or unclear.</strong> Note the registrar shown and contact them; your invoices showing you paid for the domain are your strongest card.</li></ul>"
   },
   {
    "eyebrow": "Step 3",
    "h2": "Getting back a domain that&rsquo;s in the designer&rsquo;s name",
    "html": "<p>For <strong>.uk and .co.uk domains</strong>, Nominet (the UK registry) runs a registrant transfer process to move a domain into the correct name. At the time of writing, Nominet&rsquo;s published fee schedule lists the transfer of registrant at <strong>&pound;10 per domain</strong> (plus VAT), and the new registrant has a short window &mdash; five days &mdash; to accept the transfer or it times out and must be restarted. Nominet&rsquo;s customer service team is on <strong>01865 332244</strong> and deals with exactly this situation daily; check nominet.uk for the current fee and process before you start.</p><p>If your designer traded as a <strong>limited company</strong>, look them up free on Companies House. You&rsquo;ll see whether the company is still active, its registered office address, and the directors&rsquo; names. A short, polite, formal letter to the registered address &mdash; stating what you need released and by when &mdash; often gets movement where emails were ignored, and it strengthens your paper trail either way.</p><p><strong>One honest caveat:</strong> everything on this page is practical guidance, not legal advice. If there&rsquo;s a genuine dispute &mdash; over money owed, ownership or a dissolved company&rsquo;s assets &mdash; speak to a solicitor before escalating.</p>"
   },
   {
    "eyebrow": "Step 4",
    "h2": "Hosting, files and email: act before the data is deleted",
    "html": "<p>If your site currently shows an <strong>&ldquo;Account Suspended&rdquo;</strong> page, that almost always means an unpaid hosting bill &mdash; and hosts don&rsquo;t keep suspended data forever. After a grace period, it&rsquo;s deleted. This is the most time-critical part of a rescue:</p><ul><li><strong>Contact the hosting company directly.</strong> Explain the situation, prove you&rsquo;re the business the site belongs to (your paperwork again), and offer to take over the account or billing. Most hosts would far rather transfer a paying customer than delete a site.</li><li><strong>Ask for a full backup</strong> of the site files and any databases while you sort out the account &mdash; get the data safe first, argue about accounts second.</li><li><strong>Email is the highest-urgency item.</strong> If your business email ran through the designer&rsquo;s hosting, it can stop dead when their account lapses. Get it moved to a provider in your own name on your own domain &mdash; Microsoft 365 is our usual recommendation &mdash; before anything expires, so you don&rsquo;t miss customer enquiries mid-rescue.</li></ul>"
   },
   {
    "eyebrow": "Fix or rebuild",
    "h2": "When recovery beats rebuilding &mdash; and when it doesn&rsquo;t",
    "html": "<p>Once you know what you&rsquo;ve got back, there&rsquo;s an honest fork in the road:</p><ul><li><strong>If the files and domain are recovered and the site was decent,</strong> simply rehost it on an account in your own name and carry on. That&rsquo;s the cheapest outcome, and if that&rsquo;s all you need, do exactly that.</li><li><strong>If the site was elderly, an abandoned WordPress install, or only survives as screenshots and Wayback captures,</strong> it&rsquo;s often quicker and cheaper to rebuild fresh on your own accounts than to resuscitate the old one &mdash; and you can keep your Google rankings while doing it. We&rsquo;ve written up how an SEO-safe migration works on our <a href=\"/website-rebuild/\">website rebuild</a> page rather than repeating it here.</li></ul><p>We&rsquo;ve been through this ourselves: in June 2026 we replaced our own ageing WordPress site with a hand-built static one, and our mobile performance score went from roughly 65 to the high 80s in Lighthouse (our own measurements). You can test any site &mdash; recovered or rebuilt &mdash; with our <a href=\"/free-tools/\">free website tools</a>.</p>"
   },
   {
    "eyebrow": "Bournemouth, Poole &amp; Dorset",
    "h2": "The anti-disappearing act: a local firm that answers the phone",
    "html": '<p>If you&rsquo;d rather not fight through registrars and hosting support desks yourself, this is work we do regularly for businesses across Bournemouth, Poole and Dorset &mdash; usually remotely, with on-site visits where they help (priced before we come).</p><p>We&rsquo;re a family-run firm and we&rsquo;ve been going since 1995 &mdash; longer than most of the designers who&rsquo;ve since vanished. The way we work is the direct answer to how you got here: <strong>your domain name is registered to you, and if we host your website you can have a full copy of it any time you ask</strong>, so no one &mdash; including us &mdash; can ever hold it over you. One firm covers <a href="/web-design-hosting/">web design and hosting</a>, email, Microsoft 365 and day-to-day IT, so nothing falls between suppliers; many rescue clients stay on for <a href="/business-it-support-plans/">business IT support</a>, where every job ends with a written Service Report so you can always see what was done and why.</p><p>We respond same-day, we hold a 4.9-star Google rating, and we&rsquo;re on <strong>01202 775566</strong> (Mon&ndash;Fri, 9&ndash;5) or by text on <strong>07520 615332</strong>. Tell us what&rsquo;s happened and we&rsquo;ll tell you, honestly, what&rsquo;s recoverable.</p>'
   }
  ],
  "faqs": [
   {
    "q": "My web designer has gone bust and my website is down. Can I get it back?",
    "a": "Usually, yes &mdash; at least in part. Act quickly: capture screenshots and a Wayback Machine copy today, then find out who holds the domain via a WHOIS lookup and contact the hosting company about taking over the account before suspended data is deleted. If the designer traded as a limited company, Companies House shows its status and registered address. For .uk domains, Nominet&rsquo;s registrant transfer process can move the domain into your name; for disputes over a dissolved company&rsquo;s assets, seek legal advice."
   },
   {
    "q": "How long should I wait before assuming my designer has disappeared?",
    "a": "There&rsquo;s no official rule, but a reasonable window is a few weeks of genuine attempts across email, phone and post &mdash; people do get ill, travel or miss messages. Document every attempt with dates. If your site or email is already down, don&rsquo;t wait at all: start the preservation steps (screenshots, Wayback copy, contacting the host) immediately, since those don&rsquo;t need the designer&rsquo;s cooperation and the clock may be running on data deletion."
   },
   {
    "q": "Who legally owns my domain name &mdash; me or the designer?",
    "a": "Whoever is listed as the registrant in the WHOIS record holds it. Ideally that&rsquo;s you; in practice many designers registered client domains in their own name for convenience. If that&rsquo;s happened, it&rsquo;s fixable &mdash; for .uk domains via Nominet&rsquo;s registrant transfer, and for .com and similar via the registrar with evidence you paid for it. If ownership is genuinely disputed, seek legal advice rather than relying on any guide, including this one."
   },
   {
    "q": "How does the Nominet transfer work for .uk domains, and what does it cost?",
    "a": "Nominet, the UK domain registry, runs a registrant transfer process for .uk and .co.uk domains. At the time of writing its published fee schedule lists the transfer of registrant at &pound;10 per domain (plus VAT), and the incoming registrant has five days to accept the transfer before it times out and has to be restarted. Nominet&rsquo;s customer service team is on 01865 332244 &mdash; check nominet.uk for the current fee and process before starting."
   },
   {
    "q": "I can&rsquo;t edit my own website &mdash; the designer had all the logins. What now?",
    "a": "Work out which login you&rsquo;re missing: the domain registrar, the hosting control panel, or the website admin (such as WordPress). Registrars and hosts can restore access to the rightful account holder with ID and proof of payment. If the site is WordPress and you can reach the hosting control panel, an admin password can be reset from there. If you were never given any credentials at all, that&rsquo;s exactly the situation the step-by-step guide above works through &mdash; and it&rsquo;s a routine job for us."
   },
   {
    "q": "My website shows &ldquo;Account Suspended&rdquo;. What does that mean?",
    "a": "Almost always an unpaid hosting bill &mdash; typically because the designer stopped paying, not because of anything you did. It&rsquo;s serious but recoverable: hosts usually hold suspended data for a grace period before deleting it. Contact the hosting company straight away, explain the situation, prove the site belongs to your business, and offer to take over the account or settle the balance. Ask them for a full backup as a first step so the data is safe whatever happens next."
   },
   {
    "q": "Can my website be rebuilt from the Wayback Machine?",
    "a": "Often, for simple brochure-style sites &mdash; the archived snapshots at web.archive.org preserve text, page structure and many images, which is enough to reconstruct the content. What they don&rsquo;t preserve is anything behind the scenes: databases, forms, ecommerce and member areas need rebuilding properly. It&rsquo;s a rescue route, not a perfect copy, and in many cases a fresh rebuild on accounts you own is the faster, cleaner outcome."
   },
   {
    "q": "My email address was set up by my designer. Have I lost it?",
    "a": "Not necessarily, but treat it as urgent. If the email runs on your own domain, you keep the address once you control the domain &mdash; the mailboxes just need moving to a provider in your own name, such as Microsoft 365, ideally before the old hosting lapses. If the designer set you up on their domain or a generic address, the address itself can&rsquo;t follow you, so set up mail on your own domain and start redirecting contacts now."
   },
   {
    "q": "How much does website rescue cost?",
    "a": "The hard costs are usually small &mdash; Nominet lists its .uk registrant transfer at &pound;10 plus VAT, and hosting arrears are whatever the host is owed. Labour varies with how tangled things are: as market context, one local freelancer (Steven Litton, stevenlitton.com) advertises website recovery from &pound;199. We quote per job once we&rsquo;ve seen what&rsquo;s actually recoverable, so you know the full picture before committing to anything."
   },
   {
    "q": "What happens to my domain if the designer&rsquo;s limited company is dissolved?",
    "a": "Check the company&rsquo;s status free on Companies House. If it&rsquo;s still active, a formal letter to the registered address is the next step. If it has been dissolved, assets registered to it &mdash; potentially including domains &mdash; can be caught up in the winding-up process, which is legal territory: Nominet can advise on the registry side (01865 332244), but for anything contested involving a dissolved company, take proper legal advice."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Website Rescue and Recovery",
  "howToName": "How to recover your website when your web designer disappears",
  "howToSteps": [
   {
    "name": "Document your contact attempts",
    "text": "Allow a reasonable window and try email, phone and post, recording every attempt with dates. This paper trail supports later steps with registrars, hosts and, if needed, a solicitor."
   },
   {
    "name": "Capture the site and gather paperwork",
    "text": "Screenshot every page of the live site, pull an archived copy from the Wayback Machine, and collect contracts, invoices, logins and emails that show you paid for the domain and hosting."
   },
   {
    "name": "Check who controls the domain",
    "text": "Run a WHOIS lookup (Nominet for .uk, ICANN for .com) to see the registrant and registrar. If the domain is in the designer&rsquo;s name, use the registry transfer route to reclaim it."
   },
   {
    "name": "Move everything into your own name",
    "text": "Transfer the domain, take over or replace the hosting before suspended data is deleted, and move email to a provider in your own name. Then decide whether to rehost the recovered site or rebuild fresh."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/website-held-hostage/\">Website held hostage?</a> &mdash; when the designer is still around but using access as leverage.</li><li><a href=\"/website-hacked-what-to-do/\">Website hacked?</a> &mdash; the calm first-hour checklist for UK small businesses.</li><li><a href=\"/slow-wordpress-site-fix-or-rebuild/\">Slow WordPress site</a> &mdash; when to fix it, when to rebuild.</li><li><a href=\"/website-rebuild/\">Website rebuild</a> &mdash; how an SEO-safe migration to your own accounts works.</li><li><a href=\"/website-checker/\">Free website checker</a> &mdash; see what&rsquo;s still live in two minutes.</li></ul>",
  "crumbName": "Designer Disappeared",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "website-held-hostage",
  "title": "Website Held Hostage by Your Web Designer? Your UK Escalation Path",
  "metaDesc": "Web designer holding your website, domain or logins hostage? The calm UK escalation path &mdash; Nominet transfers, copyright reality, and how to take back control.",
  "ogTitle": "Is Your Web Designer Holding Your Website Hostage? The UK Escalation Path",
  "eyebrow": "Website Rescue",
  "h1": "Is your web designer holding your website hostage?",
  "lede": "Your designer is still around &mdash; they answer the phone, they just won&rsquo;t hand over the domain, the logins or the files. It feels personal, and it&rsquo;s horribly common. The good news: there is a proper UK escalation path, most of it costs almost nothing, and most cases never get near a solicitor. Here it is, step by step.",
  "chips": [
   "Family-run since 1995",
   "4.9 on Google",
   "Plain-English, no scare tactics"
  ],
  "ctaHead": "Locked out of your own website?",
  "ctaSub": "Talk it through with a Dorset firm that&rsquo;s been answering the same phone number since 1995. We&rsquo;ll tell you honestly what you can reclaim, what it&rsquo;ll take, and whether you even need us. Mon&ndash;Fri 9&ndash;5 on 01202 775566, or text 07520 615332.",
  "sections": [
   {
    "eyebrow": "First things first",
    "h2": "Held hostage or just gone quiet? They&rsquo;re different problems",
    "html": '<p>This page is for one specific situation: your web designer or developer is <strong>still there</strong> &mdash; replying to emails, taking calls &mdash; but using their control of your domain, hosting or logins as leverage. Perhaps there&rsquo;s a fee dispute. Perhaps you told them you&rsquo;re moving on and the drawbridge went up. Perhaps they&rsquo;ve simply always kept everything in their name and now you&rsquo;ve noticed.</p><p>If your designer has actually <strong>vanished</strong> &mdash; not responding at all, gone bust, retired, email bouncing &mdash; that&rsquo;s a different recovery playbook with different steps. We&rsquo;ve written that one separately: <a href="/web-designer-disappeared/">your web designer has disappeared &mdash; how to get your website back</a>.</p><p>Two things worth saying straight away. First, don&rsquo;t panic-click anything: no angry emails, no DIY domain transfers you don&rsquo;t understand yet. Second, in our experience many of these situations resolve with a couple of firm, polite, written requests &mdash; once the other side realises you know the process. That&rsquo;s what the rest of this page gives you.</p>'
   },
   {
    "eyebrow": "Know your position",
    "h2": "What they control &mdash; and what you can take back",
    "html": "<p>&ldquo;My website&rdquo; is really five separate things, and your designer may control some, all or none of them. Work out which before you do anything else.</p><div class=\"table-wrap\"><table><thead><tr><th>Asset</th><th>What it is</th><th>Can you reclaim it?</th></tr></thead><tbody><tr><td><strong>Domain name</strong></td><td>Your web address (yourbusiness.co.uk). Check who the registrant is with a WHOIS lookup &mdash; for .uk domains, Nominet&rsquo;s own WHOIS tool shows this free.</td><td><strong>Usually yes.</strong> If you&rsquo;re the registrant, it&rsquo;s already yours. If the designer registered it in their own name, see the Nominet and ICANN routes below.</td></tr><tr><td><strong>Hosting account</strong></td><td>The server the site sits on. Often in the designer&rsquo;s reseller account, paid by you indirectly.</td><td><strong>Not always &mdash; but you can move.</strong> You can&rsquo;t force your way into their account, but a copy of the site can be migrated to hosting in your own name.</td></tr><tr><td><strong>CMS / admin login</strong></td><td>WordPress admin, site editor, control panel.</td><td><strong>Request it in writing.</strong> If refused, it becomes part of the escalation ladder below &mdash; and a rebuild remains the fallback.</td></tr><tr><td><strong>Email</strong></td><td>If your @yourbusiness.co.uk email runs on the designer&rsquo;s hosting, it&rsquo;s at risk too.</td><td><strong>Yes &mdash; prioritise this.</strong> Email can be moved to your own Microsoft 365 or similar account independently of the website, once you control the domain.</td></tr><tr><td><strong>Content &amp; source files</strong></td><td>The design, code, text and images.</td><td><strong>Partly.</strong> Text, photos and logos you supplied or created are yours. The designer&rsquo;s own code and design work is where copyright gets complicated &mdash; see below.</td></tr></tbody></table></div><p>One practical job to do <em>today</em>, whatever else happens: screenshot every page of the live site and download anything you still have access to. If relations sour further, you&rsquo;ll be glad of the record.</p>"
   },
   {
    "eyebrow": "Getting the domain back",
    "h2": "Domain first: the Nominet and ICANN routes",
    "html": '<p>The domain is the asset that matters most &mdash; it carries your email, your Google rankings and your identity. Everything else can be rebuilt; the domain can&rsquo;t. If a WHOIS lookup shows the designer (or their company) as the registrant, here are the official routes.</p><h3>.uk domains &mdash; the Nominet registrant transfer</h3><p><a href="https://www.nominet.uk/transferring-your-domain-name/" rel="noopener">Nominet</a> is the official registry for every .uk domain, and it runs a straightforward online process for transferring a domain to a new registrant. At the time of writing, Nominet&rsquo;s published process works like this:</p><ul><li>The transfer can be started through the registrar, or directly in a Nominet Online Services account if the registrar can&rsquo;t or won&rsquo;t help.</li><li>The fee is <strong>&pound;10 plus VAT</strong>, and either the current or the new registrant can pay it.</li><li>The new registrant receives an email and must <strong>accept the transfer within 5 days</strong>, or it times out and the process starts again.</li><li>Nominet&rsquo;s support line is <strong>0330 236 9470</strong> &mdash; they&rsquo;re genuinely helpful to ordinary business owners, not just registrars.</li></ul><p>Check Nominet&rsquo;s site for the current fee and process before you start &mdash; details can change. The key point: the current registrant has to agree to the transfer. Nominet won&rsquo;t seize a domain from your designer just because you feel it&rsquo;s morally yours &mdash; but knowing the mechanism exists, and referencing it in writing, concentrates minds wonderfully. For genuinely contested ownership, Nominet also operates a Dispute Resolution Service &mdash; and at that point you should take legal advice.</p><h3>.com and other global domains &mdash; the ICANN route</h3><p>For .com, .net and most other global domains, transfers between registrars are governed by <a href="https://www.icann.org/resources/pages/name-holder-faqs-2017-10-10-en" rel="noopener">ICANN&rsquo;s Transfer Policy</a>. If you&rsquo;re the listed registrant, you&rsquo;re entitled to the transfer authorisation code, and a registrar who obstructs a legitimate transfer can be reported through ICANN&rsquo;s complaint process. If the designer is the listed registrant, you&rsquo;re back to negotiation or the escalation ladder below &mdash; and again, seek legal advice for a genuine dispute.</p>'
   },
   {
    "eyebrow": "The awkward truth",
    "h2": "Who actually owns the website? The copyright reality",
    "html": "<p>Here&rsquo;s the part most people find hardest to hear, so we&rsquo;ll say it plainly and carefully.</p><p>As a general principle of UK copyright law (the Copyright, Designs and Patents Act 1988), the person who <em>creates</em> a piece of work is usually the first owner of the copyright in it &mdash; <strong>even when someone else paid for it</strong> &mdash; unless a written agreement transfers ownership. Commissioning and fully paying for a website does not, by itself, automatically make the designer&rsquo;s code and design your property; in many cases what you get by default is a licence to use it. Your own contribution &mdash; your text, your photos, your logo &mdash; remains yours.</p><p>This is general information, not legal advice, and the position always depends on the actual contract, the emails exchanged, and the facts. If real money or a genuine ownership dispute is at stake, <strong>speak to a solicitor</strong> &mdash; a one-hour consultation is cheap compared with guessing wrong.</p><p>The practical takeaways are simpler than the law:</p><ul><li><strong>Dig out the paperwork.</strong> Contract, proposal, invoices, emails. Any line about ownership, IP or &ldquo;on full payment&rdquo; changes your position significantly.</li><li><strong>Your domain is not their copyright.</strong> Whatever the position on the design and code, a domain name registered for your business is a separate question &mdash; which is why the Nominet route above matters so much.</li><li><strong>Sometimes the smart move is to stop fighting for the files.</strong> If the site is a few years old anyway, reclaiming the domain and rebuilding fresh &mdash; on accounts in your own name &mdash; is often faster and cheaper than a war over copyright. We&rsquo;ve set out how to do that without losing your Google rankings on our <a href=\"/website-rebuild/\">website rebuild</a> page.</li></ul>"
   },
   {
    "eyebrow": "Be honest with yourself",
    "h2": "If you owe them money, that comes first",
    "html": "<p>An honest section you won&rsquo;t find on many pages like this: sometimes the &ldquo;hostage taker&rdquo; has a point.</p><p>If there&rsquo;s an unpaid invoice sitting between you and your designer, that is not a hostage situation &mdash; it&rsquo;s a payment dispute, and a designer declining to do <em>more</em> work or hand over <em>new</em> deliverables until they&rsquo;re paid is behaving like most businesses would. Settle what you genuinely owe, or agree a payment plan in writing, before you escalate anything. Turning up to Nominet or a solicitor with an unpaid bill in the background weakens every other argument you have.</p><p>Where the line gets crossed is <strong>asset-withholding after full payment</strong>: you&rsquo;ve paid everything you agreed, and they still won&rsquo;t transfer the domain, share the logins, or let you leave. Holding a business&rsquo;s domain or email to ransom over a disputed extra, or simply to stop you moving to another provider, is a different thing entirely &mdash; and that&rsquo;s what the escalation ladder is for.</p><p>If the two are tangled together &mdash; part-disputed invoice, part-withheld assets &mdash; separate them in writing: &ldquo;We dispute invoice 123 for these reasons; separately, please confirm transfer of the domain, which is not conditional on it.&rdquo; Clear separation makes every later step easier.</p>"
   },
   {
    "eyebrow": "Step by step",
    "h2": "The escalation ladder &mdash; calmest option first",
    "html": '<p>Work through these in order. Many disputes end at step one or two.</p><ol><li><strong>The polite written request.</strong> Email (not phone &mdash; you want a record) with a specific, reasonable list: transfer of the domain to your name, admin logins, a copy of the site files, and a date. Assume good faith; many designers keep everything in their name out of habit, not malice. Give 14 days.</li><li><strong>The formal letter.</strong> If ignored or refused, send a firmer letter &mdash; post and email &mdash; setting out what you&rsquo;ve paid, what you&rsquo;re asking for, and the steps you&rsquo;ll take next (Nominet registrant transfer or DRS for a .uk domain, ICANN complaint for a .com, small claims for anything you&rsquo;ve paid for and not received). If the designer trades as a limited company, Companies House will give you the registered office address to write to. Naming the actual mechanisms &mdash; accurately &mdash; is usually the moment things unstick.</li><li><strong>The official processes.</strong> Start the Nominet transfer or dispute route for .uk domains, or the ICANN route for global ones, as described above. These are designed to be used by ordinary registrants, not just lawyers.</li><li><strong>Small claims or a solicitor.</strong> For sums you&rsquo;ve paid without receiving what was agreed, the small claims track of the county court exists precisely for this, and you don&rsquo;t need a solicitor to use it. For anything involving contested ownership, defamation-adjacent nastiness, or serious money &mdash; get proper legal advice before acting. We&rsquo;re an IT firm, not a law firm, and we&rsquo;ll tell you the same on the phone.</li></ol><p>And in parallel with all of it: <strong>quietly prepare your exit</strong>. Screenshot the site, save your content, note what the site does, and check what&rsquo;s actually live and working with our free <a href="/website-checker/">website checker</a>. Whatever happens with the old designer, you want to be ready to stand the site up somewhere you control.</p>'
   },
   {
    "eyebrow": "How we do it",
    "h2": "Our promise: you own everything, in writing",
    "html": "<p>We&rsquo;ve been a family-run IT firm in Bournemouth since 1995, and we&rsquo;ve helped untangle enough of these situations to have built the opposite arrangement into how we work:</p><ul><li><strong>Your domain is registered to you</strong> &mdash; your name or your company as registrant, verifiable by anyone with a WHOIS lookup. Not us, not a reseller alias.</li><li><strong>Your website and your email can leave with you.</strong> If we host them, ask any time and you get a full copy of the site, ready for any ordinary web host, and we&rsquo;ll help move the mailboxes. No ransom possible &mdash; by design.</li><li><strong>One accountable firm</strong> for website, hosting, email, Microsoft 365 and day-to-day IT support &mdash; so there&rsquo;s no gap between providers for your assets to fall into. Most of our work is done remotely, and we answer the phone Mon&ndash;Fri, 9&ndash;5.</li></ul><p>If you&rsquo;re mid-hostage-situation right now, we&rsquo;re happy to be the calm second opinion: what&rsquo;s reclaimable, what&rsquo;s not worth the fight, and what it would take to rebuild cleanly on accounts in your own name. Once you&rsquo;ve got the domain back, our <a href=\"/website-rebuild/\">website rebuild</a> page explains how to replace the site itself without losing your Google rankings &mdash; and our <a href=\"/web-design-hosting/\">web design &amp; hosting</a> page covers how the ongoing arrangement works. No pressure, no scare tactics, quoted per job.</p>"
   }
  ],
  "faqs": [
   {
    "q": "Can my web designer legally keep my domain name?",
    "a": "If the designer registered the domain in their own name, they are the legal registrant &mdash; even if you paid for it &mdash; and the registry won&rsquo;t simply hand it to you. For .uk domains, Nominet&rsquo;s registrant transfer process (&pound;10 plus VAT at the time of writing) moves it to your name once the current registrant agrees, and Nominet runs a Dispute Resolution Service for contested cases. For a genuine ownership dispute, seek legal advice."
   },
   {
    "q": "How do I find out who actually owns my domain?",
    "a": "Run a WHOIS lookup. For .uk domains, Nominet&rsquo;s free WHOIS tool shows the registrant name. If it shows you or your company, you already control the most important asset. If it shows your designer or their company, start with a polite written request to transfer it, and use the Nominet or ICANN routes if that fails."
   },
   {
    "q": "How much does a Nominet registrant transfer cost?",
    "a": 'At the time of writing, Nominet charges &pound;10 plus VAT to transfer a .uk domain to a new registrant, payable by either party. The new registrant must accept the transfer within 5 days or it times out. Check nominet.uk for current details, or call Nominet&rsquo;s support line on 0330 236 9470.'
   },
   {
    "q": "I paid in full &mdash; surely I own the website?",
    "a": "Not automatically. As a general principle of UK copyright law, the creator is usually the first owner of copyright in what they build unless a written agreement transfers it &mdash; even after full payment. Your own text, photos and logo remain yours. Check your contract for any ownership or IP clause, and speak to a solicitor if real money turns on the answer. This is general information, not legal advice."
   },
   {
    "q": "My designer won&rsquo;t hand over the WordPress login. What can I do?",
    "a": "Ask in writing with a deadline, then escalate with a formal letter. You can&rsquo;t force access to systems in their control, but you can reclaim the domain through Nominet or ICANN routes, and a fresh site can be built on accounts you own. Often the credible, written prospect of you leaving with the domain is what produces the login."
   },
   {
    "q": "Should I just give up on the old site and rebuild?",
    "a": "Sometimes, honestly, yes. If the site is dated anyway, fighting over its files can cost more than replacing it. The one asset worth fighting for is the domain, because it carries your email and your Google rankings. Reclaim that, then rebuild with the domain in your own name &mdash; done properly, with redirects preserved, you keep your search visibility."
   },
   {
    "q": "What&rsquo;s the difference between a designer holding my site hostage and one who&rsquo;s disappeared?",
    "a": "A hostage situation means the designer is reachable but withholding access as leverage &mdash; the escalation ladder on this page applies. A disappeared designer &mdash; unreachable, retired or gone bust &mdash; needs a different recovery playbook: documenting contact attempts, Wayback Machine copies, Companies House checks and more. We cover that on our web designer disappeared page."
   },
   {
    "q": "Do I have to keep paying their hosting invoices while we argue?",
    "a": "Be careful here. If your site and email live on the designer&rsquo;s hosting, stopping payment can get the site suspended and, eventually, data deleted &mdash; which hurts you more than them. It&rsquo;s usually wiser to keep essential services alive while you reclaim the domain and prepare a migration, then leave on your own timetable."
   },
   {
    "q": "What if I genuinely owe the designer money?",
    "a": "Settle it, or agree a written payment plan, before escalating. A designer pausing work over an unpaid invoice isn&rsquo;t taking hostages &mdash; that&rsquo;s a normal payment dispute. The line is crossed when assets you&rsquo;ve fully paid for are withheld to stop you leaving. If both are tangled together, separate them explicitly in writing."
   },
   {
    "q": "Can 365 Techies handle the takeover for me?",
    "a": "Yes &mdash; that&rsquo;s a normal job for us. We&rsquo;ll check what&rsquo;s reclaimable, help you through the Nominet or registrar process, move email safely, and host or rebuild the site with the domain in your name and a full copy yours any time you ask, so this can never happen to you again. We work remotely across Bournemouth, Poole and Dorset, quote per job, and we&rsquo;re on 01202 775566, Mon&ndash;Fri 9&ndash;5."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Website &amp; Domain Takeover Help",
  "howToName": "How to get your website back from a designer withholding access",
  "howToSteps": [
   {
    "name": "Establish what they control",
    "text": "Run a WHOIS lookup on your domain, list who holds the hosting, CMS logins, email and files, and screenshot the live site today. Gather your contract, invoices and emails &mdash; any ownership clause changes your position."
   },
   {
    "name": "Make a polite written request",
    "text": "Email a specific list &mdash; domain transfer to your name, admin logins, a copy of the site files &mdash; with a reasonable deadline of around 14 days. Keep everything in writing and assume good faith first."
   },
   {
    "name": "Escalate through the official routes",
    "text": "If refused, send a formal letter naming the mechanisms: for .uk domains, Nominet&rsquo;s registrant transfer (&pound;10 plus VAT at the time of writing, accepted within 5 days) or its Dispute Resolution Service; for .com domains, ICANN&rsquo;s transfer complaint process."
   },
   {
    "name": "Rebuild on accounts you own",
    "text": "Reclaim the domain, move email to your own account, then host or rebuild the site with everything registered in your name. For serious disputes or contested ownership, take legal advice &mdash; and use the small claims court for paid-but-undelivered work."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/web-designer-disappeared/\">Web designer disappeared?</a> &mdash; the recovery playbook when they&rsquo;re not responding at all</li><li><a href=\"/website-rebuild/\">Website rebuild</a> &mdash; how to replace the site without losing your Google rankings once you&rsquo;ve got it back</li><li><a href=\"/website-checker/\">Free website checker</a> &mdash; see what&rsquo;s actually live and working on your site right now</li><li><a href=\"/web-design-hosting/\">Web design &amp; hosting</a> &mdash; how we do it, with the domain in your name and a full copy of the site whenever you ask</li><li><a href=\"/free-tools/\">Free tools</a> &mdash; 39 free checkers and utilities, no sign-up</li></ul>",
  "crumbName": "Website Held Hostage",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "website-hacked-what-to-do",
  "title": "Website Hacked? What to Do &mdash; A Calm First-Hour Checklist (UK)",
  "metaDesc": "Website hacked? A calm first-hour checklist for UK small businesses: take it offline, change every password, assess your ICO duty, then decide honestly &mdash; clean it or rebuild it.",
  "ogTitle": "Website Hacked? A Calm First-Hour Checklist for UK Small Businesses",
  "eyebrow": "Website Rescue",
  "h1": "Website hacked? A calm first-hour checklist",
  "lede": "A hacked website feels personal. It almost never is &mdash; most attacks are automated bots exploiting an out-of-date plugin, and most small-business sites are fully recoverable. What matters is doing the right things in the right order in the first hour. Here they are, in plain English, from a family-run Dorset IT firm that&rsquo;s been calming this exact panic since 1995.",
  "chips": [
   "Same-day response",
   "Family-run since 1995",
   "4.9 on Google"
  ],
  "ctaHead": "Hacked and want it handled today?",
  "ctaSub": "Call 01202 775566 (Mon&ndash;Fri, 9&ndash;5) and a real local engineer looks at it the same day &mdash; honest advice on whether to clean or rebuild, no jargon, no scare tactics. Every job is quoted before we start.",
  "sections": [
   {
    "eyebrow": "Stay calm",
    "h2": "First: it&rsquo;s recoverable, and it&rsquo;s not personal",
    "html": "<p>You usually find out one of four ways: your homepage has been defaced; Google shows a red &ldquo;this site may be hacked&rdquo; or &ldquo;deceptive site ahead&rdquo; warning; customers tell you your site is redirecting somewhere odd; or you spot strange pages under your own domain in search results &mdash; pharmacy spam, gambling links, pages you never wrote.</p><p>Take a breath. The overwhelming majority of small-business hacks are automated: a bot scanned thousands of sites for a known weakness &mdash; typically an out-of-date WordPress plugin, theme or a weak password &mdash; and yours happened to match. Nobody sat down and targeted your business, and almost every site in this position can be recovered.</p><p>Two things before you touch anything. First, take screenshots of what you can see &mdash; the defacement, the warning, the odd search results. You may need them for your host, your insurer or the ICO. Second, don&rsquo;t start deleting files in a panic; you can destroy the evidence of how they got in, which is the one thing you need to know to stop it happening again.</p><p>If you&rsquo;d rather talk it through with a human first, call us on <a href=\"tel:+441202775566\">01202 775566</a> &mdash; we respond the same day.</p>"
   },
   {
    "eyebrow": "The first hour",
    "h2": "The first-hour checklist, in order",
    "html": "<ol><li><p><strong>Take the site offline or into maintenance mode.</strong> Log in to your hosting control panel and switch on maintenance mode, or ask your hosting company to suspend the site temporarily &mdash; they deal with this daily and can usually do it in minutes. A plain holding page is far better than serving malware to your customers, and it stops the damage to your Google standing getting worse while you work. (If you&rsquo;re already looking at an &ldquo;Account Suspended&rdquo; page, your host has done this step for you &mdash; ring them before anything else, because that page can also mean unpaid hosting and data at risk of deletion.)</p></li><li><p><strong>Change every password &mdash; all of them, in this order.</strong> Start with the hosting control panel account, because it controls everything else. Then FTP/SFTP, then every CMS admin user (check the user list for admin accounts you don&rsquo;t recognise and remove them), then the database password, then any email accounts that live on the same hosting. Do this from a computer you trust, make every password unique, and switch on two-factor authentication wherever it&rsquo;s offered. If you reused the old password anywhere else &mdash; and most people have &mdash; change it there too.</p></li><li><p><strong>Scope the damage before you fix anything.</strong> Is it just defacement? Are there injected spam pages (search Google for <em>site:yourdomain.co.uk</em> and look for pages you didn&rsquo;t write)? Is malware being served to visitors? And the question that matters most legally: what personal data does the site hold or connect to &mdash; contact-form submissions, customer accounts, order history, a mailing list? Write down what you find. It drives everything in the next step.</p></li></ol>"
   },
   {
    "eyebrow": "Legal duties",
    "h2": "The ICO, your customers, and reporting it properly",
    "html": "<p>If the site holds or processes personal data &mdash; even just names and email addresses from a contact form &mdash; you need to assess whether this is a reportable data breach. Under UK GDPR, a breach that is likely to pose a risk to people&rsquo;s rights and freedoms must be reported to the Information Commissioner&rsquo;s Office within <strong>72 hours of you becoming aware of it</strong>. Not every hack qualifies &mdash; a defaced brochure site that stores no customer data often doesn&rsquo;t &mdash; but you must make the assessment and keep a record of your reasoning either way. The ICO&rsquo;s own guidance and self-assessment tool at <a href=\"https://ico.org.uk/for-organisations/report-a-breach/\" rel=\"noopener\">ico.org.uk</a> walk you through it in plain language.</p><p><strong>Tell affected customers honestly and early.</strong> If their data may have been exposed, a short, plain email &mdash; what happened, what you&rsquo;ve done, what they should do &mdash; protects them and your reputation far better than silence. People forgive a hack; they don&rsquo;t forgive a cover-up.</p><p>You can also report the attack to Report Fraud (formerly Action Fraud) on 0300 123 2040. And for a proper plan rather than a panic, the NCSC&rsquo;s <a href=\"https://www.ncsc.gov.uk/collection/small-business-guidance--response-and-recovery\" rel=\"noopener\">Small Business Guide: Response &amp; Recovery</a> is the national authority on handling a cyber incident &mdash; it&rsquo;s free and written for firms exactly your size.</p><p>Two honest caveats. If payment-card data may have been accessed, involve a specialist forensics firm &mdash; that&rsquo;s a regulated area and beyond what a general IT firm should handle alone, and we&rsquo;ll tell you so if it applies. And if the breach raises questions of liability or a dispute, seek proper legal advice &mdash; nothing on this page is a legal opinion.</p>"
   },
   {
    "eyebrow": "The honest fork",
    "h2": "Clean it, or rebuild it clean?",
    "html": "<p>Once the site is offline and the passwords are changed, you face the decision most guides skip: disinfect the existing site, or rebuild it clean. Here&rsquo;s the honest version of both.</p><p><strong>Cleaning</strong> means scanning for and removing injected files, reinstalling the CMS core, updating every plugin and theme, and checking the database for planted admin users and spam content. It can absolutely work &mdash; and if your site is recent, well-maintained and you have a clean backup from before the infection, it&rsquo;s usually the right call. The catch: if nobody ever finds the door the attacker used, reinfection is common. Cleaning the same site twice costs more than doing it properly once.</p><p><strong>Rebuilding</strong> is often the cheaper, calmer option when the site is an ageing WordPress install with abandoned plugins, when it&rsquo;s been infected before, or when there&rsquo;s no clean backup to restore from. You keep your content, your domain and your Google standing, and start from a clean, modern foundation &mdash; done properly, without losing rankings. We&rsquo;ve set out exactly how that works on our <a href=\"/website-rebuild/\">website rebuild</a> page, so we won&rsquo;t repeat it here.</p><p>We speak from experience: in June 2026 we replaced our own WordPress site with a hand-built static one. There are no plugins and no database to attack &mdash; a far smaller attack surface &mdash; and in our own Lighthouse measurements mobile performance went from roughly 65 to the high 80s. We&rsquo;re not saying every business should do the same; we are saying the clean-vs-rebuild question deserves an honest answer, not a default invoice for cleaning.</p>"
   },
   {
    "eyebrow": "Aftercare",
    "h2": "Hardening, backups, and getting the Google warning removed",
    "html": "<p>Once the site is clean (or rebuilt), a few habits stop the sequel:</p><ul><li><strong>Backups with a tested restore.</strong> A backup you&rsquo;ve never restored is a hope, not a backup. Keep copies going back weeks, keep at least one copy away from the hosting account itself, and test a restore once in a while.</li><li><strong>Update everything, on a schedule.</strong> Out-of-date plugins and themes are the number-one way in. Remove any plugin or theme you don&rsquo;t actually use &mdash; deactivated isn&rsquo;t deleted.</li><li><strong>Tighten the accounts.</strong> Two-factor authentication on hosting and CMS logins, unique passwords, and no shared &ldquo;admin&rdquo; account that half the office knows.</li><li><strong>Clear the Google warning.</strong> In Google Search Console, the Security Issues report shows what Google found; once the site is genuinely clean you request a review from the same screen, and the red warning is normally lifted after Google re-checks. Don&rsquo;t request the review before the cleanup is finished &mdash; failed reviews slow the next one down.</li><li><strong>Check your own front door.</strong> Run your site through our free <a href=\"/website-checker/\">website checker</a> &mdash; it flags basics like missing HTTPS &mdash; and there are SSL and domain checks in our <a href=\"/free-tools/\">free tools</a> suite. All free, no sign-up.</li></ul><p>If you&rsquo;d rather someone kept an eye on updates, backups and monitoring for you as a matter of routine, that&rsquo;s part of what our <a href=\"/business-it-support-plans/\">business IT support plans</a> cover &mdash; and every piece of work we do comes with a written Service Report, so you can see exactly what was done and why.</p>"
   },
   {
    "eyebrow": "Local help",
    "h2": "Hacked and want a human? Bournemouth, Poole &amp; Dorset",
    "html": "<p>If you&rsquo;d rather hand this to someone, here&rsquo;s how we work. Call <a href=\"tel:+441202775566\">01202 775566</a> Monday to Friday, 9&ndash;5, and we respond the same day &mdash; when your site is serving malware to customers, waiting until next Tuesday isn&rsquo;t an option. You can also text us on <a href=\"sms:+447520615332\">07520 615332</a>. Almost all cleanup and recovery work is done remotely, so it starts fast; we visit on site when a job genuinely needs it.</p><p>We&rsquo;re a family-run IT firm, going since 1995, with a 4.9 rating on Google. Because we look after websites, hosting, email and day-to-day IT under one roof, a hacked site doesn&rsquo;t get bounced between three suppliers each blaming the other &mdash; one firm owns the problem end to end, including the awkward conversation with your hosting company.</p><p>And the honest bit: we&rsquo;re an experienced IT support firm, not a certified security consultancy or a forensics lab. For the everyday reality of small-business hacks &mdash; compromised WordPress sites, injected spam, defacements, hijacked email &mdash; that&rsquo;s exactly what you need. For serious breaches involving payment-card data or likely legal action, you need specialists, and we&rsquo;ll say so on the first call rather than sell you something we shouldn&rsquo;t. Every job is quoted up front &mdash; no hourly meter quietly running while you panic.</p>"
   }
  ],
  "faqs": [
   {
    "q": "Google says &ldquo;this site may be hacked&rdquo; &mdash; what do I do?",
    "a": "That warning means Google has detected spam pages, malware or suspicious redirects on your site. Follow the first-hour checklist above: take the site into maintenance mode, change every password, then get the site properly cleaned. Once it&rsquo;s genuinely clean, use the Security Issues report in Google Search Console to request a review &mdash; the warning is normally removed after Google re-checks the site."
   },
   {
    "q": "Do I have to report a hacked website to the ICO?",
    "a": "Only if personal data is involved and the breach is likely to pose a risk to people&rsquo;s rights and freedoms. If it is, UK GDPR requires you to report it to the ICO within 72 hours of becoming aware. A defaced brochure site holding no customer data often isn&rsquo;t reportable &mdash; but you must assess it and record your reasoning either way. The ICO&rsquo;s self-assessment tool at ico.org.uk walks you through the decision, and for disputes or liability questions you should seek legal advice."
   },
   {
    "q": "How did hackers get into my small-business website?",
    "a": "Almost always automatically, not personally. The usual doors are an out-of-date WordPress plugin or theme, a weak or reused password, or an old admin account nobody remembered. Bots scan thousands of sites a day for these known weaknesses. That&rsquo;s actually good news: close those doors and you&rsquo;ve dealt with the realistic threat."
   },
   {
    "q": "My website shows &ldquo;Account Suspended&rdquo; &mdash; is that a hack?",
    "a": "Not always. Hosting companies suspend accounts both for malware and for unpaid bills &mdash; and in either case your files can be at risk of deletion if it&rsquo;s left unresolved. Ring the hosting company first to find out which it is, then act accordingly. If you can&rsquo;t reach whoever manages the hosting, our guide for when a web designer has disappeared covers how to take back control."
   },
   {
    "q": "Should I pay if the hacker demands money?",
    "a": "UK law enforcement and the NCSC do not encourage paying &mdash; payment funds crime and there&rsquo;s no guarantee you&rsquo;ll get anything back, or that they won&rsquo;t return. For a website (as opposed to ransomed office computers) it&rsquo;s rarely even relevant: the site can almost always be restored from backups or rebuilt without paying anyone. Report demands to Report Fraud (formerly Action Fraud) on 0300 123 2040."
   },
   {
    "q": "Can a hacked WordPress site be fixed remotely?",
    "a": "Usually, yes. Cleanup, password rotation, malware removal and hardening are all done through hosting and CMS access, so most of our recovery work happens remotely the same day you call &mdash; no waiting for a visit. We come out on site when a job genuinely needs it."
   },
   {
    "q": "How much does hacked website cleanup cost?",
    "a": "We quote each job individually after a quick look, because a defaced homepage and a deeply infected site with a compromised database are very different jobs &mdash; and sometimes the honest answer is that a clean rebuild costs less than repeated disinfection. You&rsquo;ll get a plain-English quote before any work starts, and a written Service Report after it."
   },
   {
    "q": "Is it better to clean a hacked site or rebuild it?",
    "a": "If the site is recent, well-maintained and you have a clean backup from before the infection, cleaning is usually right. If it&rsquo;s an ageing install with abandoned plugins, has been infected before, or has no trustworthy backup, rebuilding on a clean foundation is often cheaper over two years and ends the reinfection cycle. Our website rebuild page explains how that&rsquo;s done without losing your Google rankings."
   },
   {
    "q": "Do I need to tell my customers my website was hacked?",
    "a": "If their personal data may have been exposed &mdash; email addresses, accounts, order details &mdash; yes, and quickly. A short honest note explaining what happened, what you&rsquo;ve done and what they should do (usually: change their password if they had one) protects them and preserves trust. If no customer data was involved, a notification usually isn&rsquo;t required, but honesty if anyone asks always is."
   },
   {
    "q": "How do I stop my website being hacked again?",
    "a": "Four habits cover most of it: keep the CMS, plugins and themes updated and delete the ones you don&rsquo;t use; use unique passwords with two-factor authentication on hosting and admin logins; keep backups you&rsquo;ve actually test-restored, with a copy held away from the hosting account; and check the site occasionally with a scanner or our free website checker. A well-built lightweight site also simply has less to attack &mdash; which is one reason we rebuilt our own without plugins or a database."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Hacked Website Cleanup &amp; Recovery",
  "howToName": "What to do in the first hour after your website is hacked",
  "howToSteps": [
   {
    "name": "Take the site offline",
    "text": "Switch the site into maintenance mode from your hosting control panel, or ask your hosting company to suspend it temporarily. A holding page is better than serving malware to customers, and it stops the damage to your Google standing getting worse."
   },
   {
    "name": "Change every password",
    "text": "In order: hosting control panel, FTP/SFTP, all CMS admin users (removing any you don&rsquo;t recognise), the database, and any email on the same hosting. Use a trusted computer, unique passwords, and two-factor authentication wherever offered."
   },
   {
    "name": "Scope the damage and check your ICO duty",
    "text": "Record what you find: defacement, injected spam pages, malware &mdash; and what personal data the site holds. If a breach of personal data is likely to pose a risk to individuals, UK GDPR requires reporting it to the ICO within 72 hours of becoming aware. Notify affected customers honestly."
   },
   {
    "name": "Clean or rebuild, then harden",
    "text": "Disinfect a well-maintained site from a clean backup, or rebuild an ageing, repeatedly infected one on a clean foundation. Afterwards: tested backups, scheduled updates, two-factor authentication, and a Google Search Console review to clear any warning."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/web-designer-disappeared/\">Web designer disappeared? How to get your website back</a> &mdash; when the person with the keys has vanished</li><li><a href=\"/website-held-hostage/\">Is your web designer holding your website hostage?</a> &mdash; when they&rsquo;re present but withholding access</li><li><a href=\"/slow-wordpress-site-fix-or-rebuild/\">Slow WordPress site: fix it or rebuild it?</a> &mdash; the other reason old sites reach breaking point</li><li><a href=\"/website-rebuild/\">Website rebuild without losing rankings</a> &mdash; the clean-foundation exit path</li><li><a href=\"/website-checker/\">Free website checker</a> &mdash; see what state your site is in right now</li></ul>",
  "crumbName": "Website Hacked",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "slow-wordpress-site-fix-or-rebuild",
  "title": "Slow WordPress Site: Fix or Rebuild? An Honest Guide | 365 Techies",
  "metaDesc": "Slow WordPress site even with caching? A 20-minute triage, the cheap fixes that genuinely work, and an honest test for when a rebuild beats another plugin &mdash; from a Dorset firm with nothing to upsell.",
  "ogTitle": "Slow WordPress site: when to fix it &mdash; and when to rebuild",
  "eyebrow": "Website Rescue",
  "h1": "Slow WordPress site: when to fix it &mdash; and when to rebuild",
  "lede": 'Most slow WordPress sites can be sped up cheaply, and some genuinely should be rebuilt. The trouble is that almost everyone offering advice sells hosting, caching plugins or maintenance plans. We don&rsquo;t sell caching plugins, WordPress hosting or maintenance retainers &mdash; so here is the honest version, including the fixes you can do yourself this afternoon.',
  "chips": [
   "Family-run since 1995",
   "4.9 on Google",
   "No plugins or WP hosting to sell you"
  ],
  "ctaHead": "Not sure which side of the line your site falls on?",
  "ctaSub": "Send us your web address and we&rsquo;ll tell you plainly whether it&rsquo;s a &pound;0 afternoon of fixes or a candidate for a rebuild &mdash; no pressure either way. Family-run in Bournemouth since 1995, Mon&ndash;Fri 9&ndash;5.",
  "sections": [
   {
    "eyebrow": "Start here",
    "h2": "The 20-minute triage",
    "html": "<p>Before you spend a penny &mdash; on a plugin, a retainer or a rebuild quote &mdash; run five checks. They take about 20 minutes and they tell you which kind of slow you have.</p><ol><li><strong>Run a speed test.</strong> Put your address into our <a href=\"/website-checker/\">free website speed test</a> and look at the <em>mobile</em> result, because that is how most of your visitors arrive. Note the score down.</li><li><strong>Read the TTFB (time to first byte).</strong> This is how long your server takes to start responding, before your design even matters. Google&rsquo;s own guidance on <a href=\"https://web.dev/articles/ttfb\" rel=\"noopener\">web.dev</a> calls 0.8 seconds or less good and anything over 1.8 seconds poor. A high TTFB points at your hosting or a bloated database &mdash; no image tweak will rescue it.</li><li><strong>Count your active plugins.</strong> Log in to WordPress and count them honestly. Every one adds code, and struggling small-business sites routinely carry 30 or more, half of them forgotten.</li><li><strong>Check your hosting tier.</strong> If you are on the cheapest shared plan a host offers, your site shares a server with hundreds of strangers. That is often the whole story.</li><li><strong>Weigh your images.</strong> Photos uploaded straight from a phone can be 4&ndash;8&nbsp;MB each. A handful of those on the homepage will sink any theme.</li></ol><p>Now read the results together. Bad score but healthy TTFB and huge images? That is a cheap fix &mdash; start with the next section. Poor TTFB on decent hosting with a modest plugin list? The problem is structural, and the later sections matter more.</p>"
   },
   {
    "eyebrow": "Try these first",
    "h2": "Fixes that genuinely work and cost little or nothing",
    "html": "<p>These are the fixes we actually apply, in the order that usually pays off. None of them requires buying anything from us.</p><ul><li><strong>Compress and resize images.</strong> The single biggest win on most small-business sites. Resize photos to the size they display at and compress them before upload; add an optimisation plugin to sweep the existing library.</li><li><strong>Prune your plugins.</strong> Deactivate anything you do not recognise or use &mdash; then delete it, because deactivated plugins still pose a security risk. One good plugin often replaces three overlapping ones.</li><li><strong>Set up caching properly.</strong> A caching plugin serves ready-made pages instead of rebuilding each one from the database. If you already have one and the site is still slow, the cache may not actually be firing &mdash; test a page as a logged-out visitor.</li><li><strong>Update your PHP version.</strong> Hosts let old sites idle on outdated PHP for years. Moving to a current version in your hosting control panel is free and often noticeably faster &mdash; take a backup first.</li><li><strong>Clean the database.</strong> Years of post revisions, spam comments and orphaned tables slow every query. A tidy-up plugin handles this safely.</li><li><strong>Move up one hosting tier.</strong> If TTFB is your problem, this beats every plugin on this list.</li></ul><p>Do these before anyone quotes you for anything. If your site is quick afterwards &mdash; excellent, you are done, and we are genuinely pleased for you. If it is still slow, keep reading.</p>"
   },
   {
    "eyebrow": "The pattern to watch",
    "h2": "The WordPress tax: paying forever to keep a slow thing slow",
    "html": "<p>Here is the pattern we see again and again when a business brings us a tired WordPress site. There is a monthly maintenance fee. There are annual renewals for a premium theme, a page builder, a security plugin, a backup plugin. Every so often something breaks after an update and there is an invoice for putting it right. And after all of that&hellip; the site is still slow.</p><p>That happens because the weight is structural. A heavyweight theme, a page builder layered on top, a stack of plugins and a database round-trip for every visit add up to a site that no caching plugin can fully rescue &mdash; especially on shared hosting. You are not paying to make the site fast; you are paying to stop the complexity falling over.</p><p>At that point the question quietly changes. It stops being <em>&ldquo;how do I speed this up?&rdquo;</em> and becomes <em>&ldquo;why am I maintaining complexity I never use?&rdquo;</em> If your site is really ten pages that change twice a year, a great deal of what you are paying to patch, update and monitor exists only to support an editing system you rarely open.</p><p>If the slowness arrived suddenly rather than gradually &mdash; strange pages, spam links, a warning in Google &mdash; that is a different problem entirely: start with our <a href=\"/website-hacked-what-to-do/\">website hacked checklist</a>. And if you cannot even get into your own site to try the fixes above, see <a href=\"/web-designer-disappeared/\">what to do when your web designer disappears</a> or <a href=\"/website-held-hostage/\">when access is being withheld</a>.</p>"
   },
   {
    "eyebrow": "The honest fork",
    "h2": "Some slow sites should stay on WordPress",
    "html": "<p>This is the part most guides skip, because the people writing them sell one answer or the other. Rebuilding away from WordPress is the wrong move if any of these describe you:</p><ul><li><strong>You edit content yourself, often.</strong> If you publish news, update prices or change pages weekly, WordPress&rsquo;s editor is precisely what you are paying the overhead for. Keep it.</li><li><strong>You run an online shop.</strong> WooCommerce sites need their database and plugins. Speed work here means better hosting and plugin discipline, not a platform change.</li><li><strong>Members log in.</strong> Membership areas, courses and customer logins are dynamic by nature.</li><li><strong>Multiple people write for the site.</strong> A multi-author blog with drafts, roles and scheduling is WordPress&rsquo;s home turf.</li><li><strong>A key plugin runs your business.</strong> Booking systems, directories and event calendars can be deeply wired in. Moving them is a project in itself &mdash; sometimes worth it, often not.</li></ul><p>If that is you, the right path is fixing <em>within</em> WordPress: the cheap fixes above, a lighter theme, fewer and better plugins, and hosting that matches your traffic. We will happily say so, because we do not sell WordPress plugins, WordPress hosting or maintenance retainers &mdash; we have no stake in which answer you land on.</p><p>The rebuild case is the mirror image: a brochure site that changes a few times a year, edited by whoever built it anyway, carrying a plugin stack and monthly fees purely out of habit. For those sites, simpler is faster, safer and cheaper to live with.</p>"
   },
   {
    "eyebrow": "First-party proof",
    "h2": "We faced this exact decision with our own website",
    "html": "<p>This is not theory to us. Our own site ran on WordPress for years. We did the optimisation properly &mdash; caching, image work, plugin pruning, decent hosting &mdash; and it helped, but only so far. The weight was structural, exactly as described above.</p><p>So in June 2026 we rebuilt it as a hand-built static site: no page builder, no plugin stack, no database between the visitor and the page. In our own Lighthouse and PageSpeed measurements, our mobile performance score went from roughly 65 to the high 80s. Scores vary a little run to run and every site is different, so we state that only as what happened to ours &mdash; but the direction of travel was unmistakable, and nothing has needed patching since. And it is no longer just our site: we have since done the same swap for a client and measured it the day before switchover &mdash; time to first byte fell from 1,320ms to 97ms and page requests from 111 to 15. Every number is in <a href=\"/website-rebuild-seo-case-study/\">what a website rebuild actually changes</a>.</p><p>We wrote the whole thing up honestly &mdash; what we kept, what broke along the way and what it did not fix &mdash; in <a href=\"/how-we-rebuilt-our-website/\">how we rebuilt our own website</a>. The process we used, including keeping Google rankings intact through the move, is the same one we now offer clients: see <a href=\"/website-rebuild/\">our website rebuild service</a> for how an SEO-safe migration actually works.</p>"
   },
   {
    "eyebrow": "Local help",
    "h2": "WordPress help in Bournemouth, Poole &amp; Dorset",
    "html": "<p>Around here, WordPress help mostly means capable one-person operations &mdash; which is fine until your one person is on holiday, fully booked or has moved on. We are a family-run firm, going since 1995, and you deal with the same faces every time.</p><p>Most WordPress speed work happens over a secure remote session, so it makes no difference whether you are in Boscombe or Bridport &mdash; we work with businesses across Bournemouth, Christchurch, Poole and the rest of Dorset, and further afield. We visit on site when that genuinely helps, and we can meet by appointment at Kinson Community Centre. There is no walk-in shop; we come to the problem rather than the other way round.</p><p>Whether it is a one-off speed sort-out, untangling a plugin conflict, or a straight answer on the fix-or-rebuild question, call <a href=\"tel:+441202775566\">01202 775566</a> (Mon&ndash;Fri, 9&ndash;5) or text <a href=\"sms:+447520615332\">07520 615332</a> and we will call you back. We hold a 4.9 rating on Google, and we would like to keep it &mdash; so if the honest answer is &ldquo;do these three free things and keep your money&rdquo;, that is the answer you will get.</p>"
   },
   {
    "eyebrow": "Two doors",
    "h2": "Where to go from here",
    "html": "<p>You should now know which kind of slow you have. There are two honest ways forward, and only one of them involves us.</p><p><strong>Door one: fix it yourself.</strong> Work through the triage and the cheap fixes above &mdash; images, plugins, caching, PHP, database, hosting tier &mdash; and re-test with the <a href=\"/website-checker/\">free speed test</a> after each change so you can see what actually moved the needle. Our <a href=\"/website-checker/\">website checker</a> will flag anything else amiss while you are at it, and the rest of our <a href=\"/free-tools/\">free tools</a> are there whenever you need them. No sign-up, no catch.</p><p><strong>Door two: have it rebuilt.</strong> If your site fits the rebuild profile &mdash; slow for structural reasons, rarely edited, costing you money to stand still &mdash; read how an <a href=\"/website-rebuild/\">SEO-safe rebuild</a> works. It&rsquo;s " + _wp.REVAMP_LINE + " for up to 10 pages, and bigger sites we price in writing first. If a rebuild is the wrong answer for you, we will say so and point you back at door one.</p><p>And if what you really need is ongoing help with the site rather than a one-off decision, our broader <a href=\"/web-design-hosting/\">web design &amp; hosting service</a> covers the lot &mdash; site, hosting and email under one roof.</p>"
   }
  ],
  "faqs": [
   {
    "q": "Why is my WordPress site still slow even with caching?",
    "a": "Caching only helps with work the server repeats. If the slowness comes from multi-megabyte images, a heavyweight theme or page builder, too many plugins loading on every page, or a slow shared server (high TTFB), a cache cannot fix it. Test a page as a logged-out visitor too &mdash; many caches silently fail or exclude the pages that matter."
   },
   {
    "q": "What is TTFB and what should mine be?",
    "a": "TTFB (time to first byte) is how long your server takes to begin responding, before any design loads. Google&rsquo;s guidance on web.dev treats 0.8 seconds or less as good and over 1.8 seconds as poor. A high TTFB points at hosting or database problems rather than your theme or images."
   },
   {
    "q": "How many WordPress plugins is too many?",
    "a": "There is no magic number &mdash; one badly written plugin can outweigh ten good ones. But if you count 30-plus and cannot say what half of them do, that is a red flag. Deactivate and delete anything unused; deactivated plugins still sit on your server as a security risk."
   },
   {
    "q": "Is it worth fixing a slow WordPress site, or should I just rebuild?",
    "a": "Fix it if you edit content often, run a shop or memberships, or the triage points at cheap causes like oversized images and plugin bloat. Consider a rebuild if the site is a rarely edited brochure site, the slowness is structural, and you are paying monthly to keep it standing still. The 20-minute triage on this page tells you which side you are on."
   },
   {
    "q": "Will rebuilding my website hurt my Google rankings?",
    "a": "Not if the migration is done properly &mdash; keeping your addresses where possible and putting a full 301-redirect map in place where they change, so Google follows every old page to its new home. That process is exactly what our website rebuild service covers, and it is how we moved our own site without losing rankings."
   },
   {
    "q": "Do I have to leave WordPress to get a fast site?",
    "a": "No. Plenty of WordPress sites are quick &mdash; good hosting, a light theme and plugin discipline get most sites a long way. Leaving WordPress makes sense mainly when you are paying for editing and plugin complexity you never actually use."
   },
   {
    "q": "My WordPress site keeps breaking as well as being slow. Is that connected?",
    "a": "Usually, yes &mdash; both come from the same place: a large stack of plugins and themes that all update on their own schedules and occasionally conflict. The bigger the stack, the more often something snaps. Pruning it helps both problems; if the site broke suddenly alongside strange content or warnings, check our website hacked checklist instead."
   },
   {
    "q": "My site went slow suddenly rather than gradually. What does that mean?",
    "a": "Sudden slowness has a specific cause: a bad update, a hosting problem, or a compromise &mdash; hacked sites often slow down because they are quietly serving spam pages or malware. Check with your host first, and if you see unfamiliar pages, links or a browser warning, follow our website hacked checklist straight away."
   },
   {
    "q": "Do you offer WordPress help near Bournemouth and Poole?",
    "a": "Yes &mdash; we are family-run in Bournemouth, going since 1995, and help businesses across Bournemouth, Christchurch, Poole and wider Dorset. Most speed work is done over a secure remote session; we visit on site when it helps and can meet by appointment at Kinson Community Centre. Call 01202 775566 or text 07520 615332."
   },
   {
    "q": "How much does a website rebuild cost?",
    "a": "With us it&rsquo;s " + _wp.REVAMP_LINE + " for up to 10 pages, then " + _wp.P_MONTHLY + " a month for hosting, changes and Google work. Bigger sites, shops and booking systems we price in writing before you agree to anything. If a rebuild is the wrong answer for your site, we will tell you so."
   }
  ],
  "schemaKind": "service",
  "serviceName": "WordPress Speed Help &amp; Fix-or-Rebuild Advice",
  "howToName": "How to triage a slow WordPress site in 20 minutes",
  "howToSteps": [
   {
    "name": "Run a mobile speed test",
    "text": "Put your address into a free speed test and record the mobile performance score &mdash; mobile is how most visitors arrive."
   },
   {
    "name": "Read the TTFB and check your hosting",
    "text": "Compare your time to first byte against Google&rsquo;s guidance (0.8 seconds or less is good, over 1.8 seconds is poor). A high TTFB points at your hosting tier or database, not your design."
   },
   {
    "name": "Count plugins and weigh images",
    "text": "Count active plugins honestly and check whether homepage photos are multi-megabyte uploads straight from a phone &mdash; the two most common cheap-to-fix causes."
   },
   {
    "name": "Decide: fix or rebuild",
    "text": "Healthy TTFB with heavy images and plugin bloat means cheap fixes will work. Structural slowness on a rarely edited brochure site with ongoing fees is the profile where a rebuild pays off."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/website-rebuild/\">Website rebuilds without losing your rankings</a> &mdash; how an SEO-safe migration works, step by step</li><li><a href=\"/how-we-rebuilt-our-website/\">How we rebuilt our own website</a> &mdash; the full warts-and-all write-up behind our before-and-after numbers</li><li><a href=\"/website-hacked-what-to-do/\">Website hacked? A calm first-hour checklist</a> &mdash; if the slowness arrived suddenly with strange pages or warnings</li><li><a href=\"/web-designer-disappeared/\">Your web designer has disappeared</a> &mdash; how to get your website back, step by step</li><li><a href=\"/website-held-hostage/\">Is your website being held hostage?</a> &mdash; your escalation path when access is withheld</li><li><a href=\"/website-checker/\">Free website speed test</a> &mdash; measure your site before and after every fix</li></ul>",
  "crumbName": "Slow WordPress Site",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "outgrown-wix-squarespace",
  "title": "Outgrown Wix or Squarespace? An Honest Checklist &amp; When to Stay",
  "metaDesc": "Have you outgrown Wix or Squarespace? An honest checklist from a family-run Dorset firm &mdash; including when staying is the right call, what actually exports, and what a proper rebuild buys.",
  "ogTitle": "Have you outgrown Wix or Squarespace? An honest checklist",
  "eyebrow": "Website builders &mdash; an honest look",
  "h1": "Have you outgrown Wix or Squarespace? An honest checklist &mdash; including when to stay",
  "lede": "Let&rsquo;s start with the thing most web design companies won&rsquo;t say: <strong>if your Wix or Squarespace site is doing its job, keep it.</strong> Builders are genuinely good at what they were designed for, and moving a working website out of loyalty to nothing in particular is a waste of your money. But there is a real point at which a growing business outgrows a website builder &mdash; and because the platforms make leaving harder than joining, it pays to recognise that point early. Here&rsquo;s the honest checklist we&rsquo;d give a friend, what actually exports when you leave (less than you&rsquo;d think &mdash; in Wix&rsquo;s own words), and what a proper rebuild bought us on our own website.",
  "chips": [
   "If your builder site is working, we&rsquo;ll tell you to stay",
   "Family-run since 1995 &mdash; 4.9 on Google",
   "Free website check before any decision"
  ],
  "ctaHead": "Not sure whether you&rsquo;ve outgrown your website builder?",
  "ctaSub": 'Call 01202 775566 or text 07520 615332, Mon&ndash;Fri 9&ndash;5. Send us your web address and we&rsquo;ll give you a plain-English verdict &mdash; and if that verdict is &ldquo;stay on Wix, it&rsquo;s fine&rdquo;, that&rsquo;s exactly what we&rsquo;ll say. Most of this is a conversation, not a visit: we work remotely across Bournemouth, Christchurch, Poole &amp; Dorset, come to you when it helps (priced before we come), or meet at the Kinson Community Centre by appointment.',
  "sections": [
   {
    "eyebrow": "The honest bit first",
    "h2": "When staying on Wix or Squarespace is the right call",
    "html": "<p>Website builders exist for a good reason. For a lot of small businesses they are the sensible choice, and we&rsquo;re not going to pretend otherwise. <strong>Stay where you are</strong> if most of these are true:</p><ul><li>Your site is essentially a brochure &mdash; a handful of pages that rarely change &mdash; and it looks presentable on a phone.</li><li>You already show up on Google for the searches that matter to you, and enquiries arrive.</li><li>You enjoy editing it yourself, and actually do.</li><li>You rely daily on a built-in feature that works well for you &mdash; bookings, a small shop, member areas.</li><li>The monthly fee sits comfortably inside your budget and hasn&rsquo;t crept.</li></ul><p>Now the other column. You&rsquo;ve probably <strong>outgrown your builder</strong> if several of these ring true:</p><ul><li>The site feels slow on a phone, and nothing you change in the editor fixes it.</li><li>An SEO audit keeps flagging things you cannot actually change from the dashboard.</li><li>The base plan has grown extra app subscriptions, add-ons and transaction fees, and the true monthly total has quietly doubled.</li><li>You need something the platform can&rsquo;t do &mdash; a specific integration, a customer portal, content at a scale the editor fights you on.</li><li>You&rsquo;ve stopped updating the site because editing it is a chore.</li><li>Competitors with faster, better-structured sites are moving above you in the results.</li></ul><p>If you&rsquo;re mostly in the first column, close this tab with our blessing. If you&rsquo;re mostly in the second, the rest of this page is for you &mdash; starting with the part the platforms don&rsquo;t advertise.</p>"
   },
   {
    "eyebrow": "The bit they don&rsquo;t advertise",
    "h2": "What actually exports when you leave? Less than you&rsquo;d think",
    "html": "<p>This is the single most important fact on this page, so we&rsquo;ll cite the source directly. Wix&rsquo;s own help centre states that a Wix site cannot be moved to another host: because Wix is a software-as-a-service platform, &ldquo;your site must run on Wix&rsquo;s servers&rdquo;. You can export pieces of <em>content</em> &mdash; CMS collections as spreadsheet files, product lists, blog posts, and your images from the Media Manager &mdash; but the site itself, its design and its pages, stays on Wix. Leaving means a rebuild, not a removal van.</p><p>Squarespace is similar. Its export tool produces a WordPress-format file covering standard pages and one blog, but Squarespace&rsquo;s own documentation lists what&rsquo;s left behind: style settings, custom CSS, store pages, and several other page and block types don&rsquo;t export at all.</p><p>To be fair to both platforms, this isn&rsquo;t a trick &mdash; it&rsquo;s simply how all-in-one builders work, and it&rsquo;s in their terms from day one. Your <em>content</em> is yours; the <em>site</em> is theirs. But it changes the arithmetic of the decision: the longer you build on a platform you can&rsquo;t take with you, the bigger the eventual rebuild becomes. That&rsquo;s not a reason to panic-move. It is a reason to make the stay-or-go decision deliberately rather than by default.</p><p>One genuine reassurance: your <strong>domain name is portable</strong>. Even if it was registered through Wix or Squarespace, it can be transferred to another registrar or pointed at a new site &mdash; so your web address, and the reputation attached to it, comes with you. Just check where your email is hosted before cancelling anything.</p>"
   },
   {
    "eyebrow": "Speed &amp; search",
    "h2": "The performance and SEO ceilings &mdash; what&rsquo;s fair to say",
    "html": "<p>Let&rsquo;s be fair before we&rsquo;re critical. Modern builders have improved a lot: Wix and Squarespace both let you edit page titles and descriptions, set 301 redirects, and add basic structured data. For a small brochure site, that&rsquo;s often enough.</p><p>The ceiling is about <em>control</em>. On a builder you don&rsquo;t control the server, the code the platform wraps around your content, or the hosting stack &mdash; so when a speed report points at render-blocking scripts or heavy platform code, there&rsquo;s frequently no dial you can turn. On a site you own, every one of those dials exists.</p><p>Third-party SEO firms go further than we would. Net Trackers, a UK SEO agency, argues that growing businesses tend to hit the technical limits of builder platforms within roughly 18&ndash;24 months of serious SEO work &mdash; their claim, not our benchmark, but it matches the pattern we see: builder sites do fine on easy terms, then plateau when the remaining gains are technical ones the dashboard can&rsquo;t reach.</p><p>Our own honest version is narrower and verifiable: page speed is a confirmed Google ranking signal, builders give you limited means to improve it, and you can measure your own site&rsquo;s score in about a minute &mdash; which we&rsquo;ll get to below.</p>"
   },
   {
    "eyebrow": "The arithmetic",
    "h2": "Renting a website vs owning one",
    "html": "<p>A builder subscription is rent. It&rsquo;s predictable, it includes the roof repairs, and rent is the right answer for plenty of situations &mdash; that&rsquo;s not a criticism. But it never ends, and it tends to creep: the plan itself, then an app for reviews, an add-on for bookings, a fee per transaction. Businesses are often surprised when they total what the &ldquo;cheap&rdquo; option actually costs per year.</p><p>A professionally built site you own is a purchase. There&rsquo;s a real cost up front &mdash; market guides quote wide ranges depending on size and complexity &mdash; and then you pay for hosting, a domain and whatever upkeep you want done. The files are yours. If you ever fall out with your hosting company, or your web designer, you pick the site up and move it. After a rebuild like ours (below), there&rsquo;s no platform fee, no plugin subscriptions, and nothing that breaks when a third party changes their pricing.</p><p>Our own prices: rebuilding your site is <strong>" + _wp.REVAMP_LINE + "</strong> for up to 10 pages, then " + _wp.P_MONTHLY + " a month. That&rsquo;s more each month than most builder subscriptions, because it pays for somebody to do the work: the hosting, your changes, an improvement every month and a report. If you&rsquo;re happy doing all that yourself, a builder is the cheaper choice. If your site&rsquo;s gone stale because nobody has the time, that&rsquo;s the comparison to make. <a href=\"/web-care/\">See what&rsquo;s included</a>.</p>"
   },
   {
    "eyebrow": "Don&rsquo;t take our word for it",
    "h2": "Test your builder site right now &mdash; free, no sign-up",
    "html": "<p>Everything above is words. Here&rsquo;s the evidence, and it takes about a minute: run your Wix or Squarespace site through our <a href=\"/website-checker/\">free website checker</a>. It uses Google&rsquo;s own PageSpeed engine to score your site&rsquo;s performance, SEO basics, accessibility and best practice &mdash; the same measurements Google itself uses &mdash; and it works on any site, whoever built it.</p><p>Read the result honestly, both ways. <strong>If your mobile performance score is healthy and the SEO checks pass, that&rsquo;s a real vote for staying put</strong> &mdash; screenshot it and stop worrying. If the score is low and the report keeps pointing at things your builder dashboard has no setting for, that&rsquo;s the ceiling we described above, measured on your own site rather than asserted by us.</p><p>There&rsquo;s a whole suite of <a href=\"/free-tools/\">free checkers and tools</a> on the same principle: no sign-up, no email capture, no strings. We built them because showing is more honest than telling.</p>"
   },
   {
    "eyebrow": "Our own receipts",
    "h2": "What leaving a platform bought us &mdash; measured on our own site",
    "html": "<p>We&rsquo;re not asking you to do anything we haven&rsquo;t done ourselves. In June 2026 we replaced our own WordPress website with a hand-built static site &mdash; no platform, no page builder, no plugins, just fast clean pages we fully control. On our own measurements, our mobile performance score in Google&rsquo;s Lighthouse went from roughly <strong>65 to the high 80s</strong>.</p><p>The full story &mdash; what we changed, what we measured, what surprised us &mdash; is written up honestly at <a href=\"/how-we-rebuilt-our-website/\">how we rebuilt our own website</a>. Those are our numbers on our site, not a promise of yours; every site starts from a different place. For a second data point: we have since rebuilt a client&rsquo;s WordPress site the same way and measured it the day before the swap &mdash; time to first byte fell from 1,320ms to 97ms and requests from 111 to 15. The full figures are in <a href=\"/website-rebuild-seo-case-study/\">what a website rebuild actually changes</a>. But the principle transfers directly to builder exits, because it&rsquo;s the same move: leaving a platform whose performance you can&rsquo;t tune, for a site where you control every part of what loads.</p><p>If you&rsquo;re weighing up where a builder exit should land &mdash; WordPress for easy self-editing, or a hand-built static site for outright speed &mdash; we&rsquo;ve written a straight comparison at <a href=\"/static-site-vs-wordpress-small-business/\">static site vs WordPress for a small business</a>. There&rsquo;s no universal winner; there&rsquo;s a right answer for how you work.</p>"
   },
   {
    "eyebrow": "Doing it properly",
    "h2": "If you do leave: the migration path that protects your Google rankings",
    "html": "<p>Because a builder exit is a rebuild rather than a transfer, the order of operations matters. Done carelessly, you can lose the search rankings you&rsquo;ve spent years earning. Done properly, it&rsquo;s methodical: export every scrap of content the platform allows, map every old page address to its new home with 301 redirects, keep your domain and email untouched, rebuild, test, and only then switch over &mdash; with the old site still live until the new one is proven. We&rsquo;ve set out the whole SEO-safe process on our <a href=\"/website-rebuild/\">website rebuild</a> page, and it applies to Wix and Squarespace exits just as much as to old WordPress sites.</p><p>If you&rsquo;d rather just talk it through, that&rsquo;s what our <a href=\"/web-design-hosting/\">web design &amp; hosting</a> service is for &mdash; a family-run firm that&rsquo;s been fixing Dorset&rsquo;s technology since 1995, rated 4.9 on Google, and happy to start with a free, no-obligation look at what you&rsquo;ve got. We&rsquo;ll tell you plainly which column of the checklist you&rsquo;re in &mdash; including, genuinely, when the answer is &ldquo;stay where you are&rdquo;.</p>"
   }
  ],
  "faqs": [
   {
    "q": "Can I export my Wix site to another host?",
    "a": "No &mdash; and that&rsquo;s Wix&rsquo;s own position, not ours. Wix&rsquo;s help centre explains that because Wix is a software-as-a-service platform, your site must run on Wix&rsquo;s servers and can&rsquo;t be moved elsewhere. You can export content &mdash; CMS collections, product lists, blog posts and your images &mdash; but the site design and pages stay on Wix. Leaving means rebuilding the site on the new platform."
   },
   {
    "q": "Can I export a Squarespace site?",
    "a": "Partially. Squarespace offers an export to a WordPress-format file that covers standard pages and one blog with its posts. But Squarespace&rsquo;s own documentation lists what doesn&rsquo;t export: style settings, custom CSS, store pages and several other page and block types. So in practice a Squarespace exit is also a rebuild, with the export file saving some of the copy-and-paste work."
   },
   {
    "q": "Will I lose my Google rankings if I leave Wix or Squarespace?",
    "a": "Not if the migration is done properly. The key steps are mapping every old page address to its new equivalent with 301 redirects, keeping your domain unchanged, and preserving your page titles and content structure. Done carelessly &mdash; new addresses, no redirects &mdash; rankings genuinely can be lost. Our website rebuild page sets out the SEO-safe process step by step."
   },
   {
    "q": "Can I keep my domain name and email if I move?",
    "a": "Yes. Your domain is portable even if it was registered through Wix or Squarespace &mdash; it can be transferred to another registrar or simply pointed at the new site, so your web address stays the same. Email needs one check before you cancel anything: find out where your mailboxes are actually hosted (for example Google Workspace bought through the builder) so the mail service is moved or kept before the subscription ends."
   },
   {
    "q": "When is staying on Wix or Squarespace the right decision?",
    "a": "When the site is doing its job: it&rsquo;s essentially a brochure, it looks fine on a phone, you show up on Google for the searches that matter, you actually enjoy editing it, and the monthly cost hasn&rsquo;t crept. In that position, moving buys you little. We say this on the page and we mean it &mdash; if you ask us and that&rsquo;s the honest answer, it&rsquo;s the answer you&rsquo;ll get."
   },
   {
    "q": "How do I know if my builder site is slow?",
    "a": "Measure it rather than guessing. Run it through our free website checker &mdash; it uses Google&rsquo;s own PageSpeed engine and scores performance, SEO basics, accessibility and best practice in about a minute, no sign-up. A healthy mobile score is a real vote for staying put. A low score, with recommendations your builder dashboard has no setting for, is the platform ceiling measured on your own site."
   },
   {
    "q": "Should I move to WordPress or a hand-built static site?",
    "a": "It depends on how you work. WordPress suits businesses that edit their own content weekly and want a familiar dashboard. A hand-built static site &mdash; what we chose for our own website &mdash; is faster, cheaper to run and has far less to hack or maintain, but suits sites where a developer handles changes. We&rsquo;ve written an honest comparison at static site vs WordPress for a small business, and we build both."
   },
   {
    "q": "How long does a migration from Wix or Squarespace take?",
    "a": "It varies too much for an honest blanket answer &mdash; a five-page brochure site is a very different job from a fifty-product shop with years of blog posts. What we can promise is a specific timescale in your quote, and a switchover method where the old site stays live until the new one is tested and proven, so there&rsquo;s no gap where customers find nothing."
   },
   {
    "q": "What does it cost to move off a website builder?",
    "a": "With us it&rsquo;s " + _wp.REVAMP_LINE + " for up to 10 pages, then " + _wp.P_MONTHLY + " a month for hosting, changes and Google work. Shops, booking systems and bigger sites we price in writing first, free and with no obligation. If staying put is better value for you, we&rsquo;ll say so."
   },
   {
    "q": "Will you tell me if I don&rsquo;t need to move?",
    "a": "Yes &mdash; that&rsquo;s the whole point of the checklist above. A good chunk of the people who ask us this question get told their builder site is fine and the money is better spent elsewhere. We&rsquo;re a family-run firm that&rsquo;s been doing this since 1995; the 4.9 rating comes from honest verdicts, not from selling rebuilds to people who don&rsquo;t need them."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Wix and Squarespace Migration Advice, Dorset",
  "howToName": "How to decide whether you have outgrown Wix or Squarespace",
  "howToSteps": [
   {
    "name": "Measure your site for free",
    "text": "Run your builder site through our free website checker at /website-checker/. It uses Google&rsquo;s own PageSpeed engine &mdash; about a minute, no sign-up. A healthy mobile score is a genuine vote for staying; a low score with fixes your dashboard can&rsquo;t reach is the platform ceiling, measured."
   },
   {
    "name": "Work through the stay-or-go checklist",
    "text": "Be honest about both columns: does the site load well on a phone, do enquiries arrive, has the true monthly cost crept with apps and add-ons, and is there anything you need that the platform can&rsquo;t do? Mostly the first column &mdash; stay. Mostly the second &mdash; plan an exit deliberately rather than by default."
   },
   {
    "name": "Get an honest second opinion",
    "text": "Call 01202 775566 or text 07520 615332, Mon&ndash;Fri 9&ndash;5, and send us your web address. We&rsquo;ll give a plain-English verdict for free &mdash; and &ldquo;stay on your builder, it&rsquo;s fine&rdquo; is a real answer we regularly give. Most of this happens remotely; no visit needed."
   },
   {
    "name": "If leaving, migrate the SEO-safe way",
    "text": "Export every scrap of content the platform allows, keep your domain and email, rebuild on a platform you own, map every old page to its new home with 301 redirects, and switch over only once the new site is tested &mdash; the process on our website rebuild page, which protects the rankings you&rsquo;ve earned."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/website-checker/\">Free website checker</a> &mdash; score your builder site with Google&rsquo;s own PageSpeed engine in about a minute.</li><li><a href=\"/website-rebuild/\">Website rebuild, the SEO-safe way</a> &mdash; the full migration process that protects your Google rankings.</li><li><a href=\"/web-design-hosting/\">Web design &amp; hosting</a> &mdash; what we build, how we host it, and why you own the result.</li><li><a href=\"/static-site-vs-wordpress-small-business/\">Static site vs WordPress for a small business</a> &mdash; an honest comparison of the two places a builder exit usually lands.</li><li><a href=\"/how-we-rebuilt-our-website/\">How we rebuilt our own website</a> &mdash; the June 2026 rebuild that took our mobile score from ~65 to the high 80s, with receipts.</li><li><a href=\"/free-tools/\">All our free tools</a> &mdash; speed, SSL, domain and security checkers, no sign-up, no strings.</li></ul>",
  "crumbName": "Outgrown Wix/Squarespace",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "static-site-vs-wordpress-small-business",
  "title": "Static Site vs WordPress for Small Business &mdash; An Honest Comparison | 365 Techies",
  "metaDesc": "Static site or WordPress for your small business? An honest comparison from a Dorset firm that ran WordPress for years, then rebuilt its own site static &mdash; with real before-and-after numbers.",
  "ogTitle": "Static Site vs WordPress &mdash; An Honest Comparison From a Firm That Switched",
  "eyebrow": "Honest Comparison",
  "h1": "Static site vs WordPress for a small business: an honest comparison",
  "lede": "Most articles comparing static sites with WordPress are written by people selling one or the other. We ran WordPress for years, then replaced our own site with a hand-built static one in June 2026 &mdash; so this is the comparison we can back with our own numbers, including the cases where WordPress is still the right answer.",
  "chips": [
   "Family-run since 1995",
   "4.9 on Google",
   "We made the switch ourselves"
  ],
  "ctaHead": "Not sure which way to go?",
  "ctaSub": "Run your current site through our free speed test, then talk it through with us &mdash; no pressure, no jargon, and an honest answer even if that answer is &ldquo;stay where you are&rdquo;. Mon&ndash;Fri 9&ndash;5, or text 07520 615332 any time.",
  "sections": [
   {
    "eyebrow": "First-hand, not theory",
    "h2": "We ran WordPress for years &mdash; then replaced our own site",
    "html": "<p>For years, 365techies.co.uk ran on WordPress. It did the job, but keeping it doing the job took real effort: plugin updates, theme updates, core updates, caching tweaks, and the low-level worry that any one of those could break something on a Tuesday morning.</p><p>In June 2026 we replaced it with a hand-built static site &mdash; plain, fast HTML pages generated by our own build process, with no CMS, no plugins and no database behind them. We did it to our own site first, deliberately, before ever suggesting it to a client. The full warts-and-all write-up, including what broke along the way, is at <a href=\"/how-we-rebuilt-our-website/\">how we rebuilt our website</a>.</p><p>So when we compare static sites with WordPress below, it is not a sales pitch for either. It is what we measured on our own site, plus an honest list of the situations where we would still put a business on WordPress today.</p>"
   },
   {
    "eyebrow": "Speed",
    "h2": "What the change did to our speed scores",
    "html": "<p>A static page is just a file. There is no PHP to run, no database to query and no plugin stack to wade through before the page appears &mdash; the server simply hands the file over. That is why static sites are usually quicker, especially on a phone on a patchy mobile signal.</p><p>On our own site, the difference was measurable. Before the rebuild, our mobile performance score in Google&rsquo;s Lighthouse tool sat at roughly 65. After it, the same tests came back in the high&nbsp;80s. Those are our own measurements on our own site &mdash; scores vary a little from run to run, and your mileage will depend on your content and hosting; for a second, measured data point on a client&rsquo;s site &mdash; not ours &mdash; see <a href=\"/website-rebuild-seo-case-study/\">what a website rebuild actually changes</a>, where time to first byte fell from 1,320ms to 97ms &mdash; but the direction and the size of the jump were consistent.</p><p>Does speed matter for Google? Google&rsquo;s own Search Central documentation includes page experience &mdash; of which speed is a part &mdash; among the signals it looks at for normal search results, and its published Core Web Vitals guidance (on web.dev) sets out the thresholds it considers good: for example, main content loading within 2.5&nbsp;seconds. More importantly, speed matters for people: visitors give up on slow pages, and a visitor who has left cannot ring you.</p><p>The quickest way to see where you stand is to <a href=\"/website-checker/\">run your site through our free speed test</a> &mdash; it takes about a minute and does not ask for your email.</p>"
   },
   {
    "eyebrow": "Security &amp; upkeep",
    "h2": "Plugins, patches and the maintenance surface",
    "html": "<p>Every WordPress site carries a maintenance surface: the WordPress core, the theme, each plugin, the database and the wp-admin login page. All of it needs updating, and the login page and out-of-date plugins are the two doors attackers try first. None of that makes WordPress bad &mdash; it makes it a system that needs looking after, which is exactly why maintenance plans exist.</p><p>A static site removes most of that surface. On our site today there are no plugins to update, no database for anyone to inject anything into, and no CMS login page to brute-force &mdash; because there is no CMS. That same static setup now serves more than 40 <a href=\"/free-tools/\">free online tools</a> without a content management system anywhere in sight.</p><p>Honesty requires the flip side: static does not mean invincible. Your hosting account, domain registration, email and any contact forms still need protecting and renewing, whichever way you build. It shrinks the attack surface; it does not abolish it.</p><p>If you are not sure what state your current site is in, our <a href=\"/website-checker/\">free website checker</a> will give you a plain-English readout.</p>"
   },
   {
    "eyebrow": "The honest trade-off",
    "h2": "When WordPress is still the right answer",
    "html": "<p>Here is the section most static-site articles leave out. The big trade-off with a static site is self-editing: changing a page generally means going through whoever built it, or through a build process, rather than logging in and typing. For some businesses that is a deal-breaker, and pretending otherwise would be selling you the wrong thing.</p><p>We would still recommend WordPress (or something like it) if:</p><ul><li><strong>You edit content weekly or daily yourself</strong> &mdash; news, offers, price lists, menus. A CMS earns its keep when you genuinely use it.</li><li><strong>You run an online shop</strong> &mdash; baskets, stock and payments need a dynamic platform such as WooCommerce or a dedicated ecommerce system.</li><li><strong>You have member logins or gated content</strong> &mdash; user accounts need a database by definition.</li><li><strong>Several people publish to a blog</strong> &mdash; multi-author workflows, drafts and scheduling are what a CMS is for.</li><li><strong>Your catalogue changes constantly</strong> &mdash; hundreds of frequently-updated product or listing pages are easier to manage in a CMS.</li></ul><p>If that is you and your WordPress site is simply slow or flaky, the answer is usually to fix it rather than flee it &mdash; our guide to <a href=\"/slow-wordpress-site-fix-or-rebuild/\">when to fix a slow WordPress site and when to rebuild</a> walks through that decision honestly.</p>"
   },
   {
    "eyebrow": "The real question",
    "h2": "Do I need WordPress for my business website?",
    "html": "<p>No &mdash; and it is worth saying plainly, because a lot of small businesses assume WordPress is simply &ldquo;what websites are made of&rdquo;. WordPress is one way to build a website, not the way.</p><p>If your site is a brochure &mdash; who you are, what you do, where you cover, how to get in touch, perhaps a dozen service pages &mdash; and it changes a handful of times a year, you do not need a CMS at all. You are carrying the update burden, the plugin risk and the speed cost of a publishing system you barely publish with.</p><p>What your business website actually needs is simpler: to be found, to load fast on a phone, to say clearly what you do and where, and to make contacting you effortless. Static handles all of that beautifully for sites that do not change daily.</p><p>The same logic applies to website builders: if you are on Wix or Squarespace and bumping against their limits, we have written an honest checklist &mdash; including when to stay put &mdash; at <a href=\"/outgrown-wix-squarespace/\">have you outgrown Wix or Squarespace?</a></p>"
   },
   {
    "eyebrow": "Money",
    "h2": "Cost over time &mdash; the honest version",
    "html": "<p>Some static-site articles imply that going static makes your website nearly free to run. Our own experience says: not quite. When we rebuilt, our hosting stayed exactly where it was, on the same SiteGround account, at the same cost. The domain still renews. Email still runs. None of that changed.</p><p>What did change is what falls away. There are no plugin licences to renew, no CMS updates to apply, and far less scope for the &ldquo;something broke after an update&rdquo; emergency call-out. A well-built lightweight site simply needs less looking after &mdash; and if you are currently paying a monthly retainer, it is fair to ask what that fee is actually covering. Our guide to <a href=\"/website-maintenance-cost-uk/\">what website maintenance should cost in the UK</a> breaks that down with named sources.</p><p>We will not invent comparison figures here, because every site is different &mdash; a five-page brochure site and a fifty-page site with forms and integrations are not the same job. Our own prices for up to 10 pages are fixed. A new site is " + _wp.P_NEW + ", and rebuilding an old one is " + _wp.REVAMP_LINE + ". Then it&rsquo;s " + _wp.P_MONTHLY + " a month for hosting, changes and Google work. Anything bigger we price in writing before any work starts.</p>"
   },
   {
    "eyebrow": "Verdict",
    "h2": "Which should your business choose?",
    "html": "<p>Here is the framework we use ourselves, by business type:</p><table><thead><tr><th>Your situation</th><th>Our honest steer</th></tr></thead><tbody><tr><td>Brochure site for a trade or local service; changes a few times a year</td><td>Static &mdash; faster, safer, less to maintain</td></tr><tr><td>Online shop with baskets and payments</td><td>WordPress + WooCommerce, or a dedicated ecommerce platform</td></tr><tr><td>You publish articles or offers every week yourself</td><td>WordPress (kept healthy), or a static site with an editing workflow &mdash; talk it through first</td></tr><tr><td>Member logins, courses or gated content</td><td>WordPress or a specialist platform &mdash; static will not do this</td></tr><tr><td>Site rarely changes and speed, security and low upkeep matter most</td><td>Static, without hesitation</td></tr></tbody></table><p>Whichever column you land in, we can help. For a new site built the right way from the start, see our <a href=\"/web-design-hosting/\">web design &amp; hosting service</a>. If you have an existing site that needs replacing without losing your Google rankings, that is exactly what our <a href=\"/website-rebuild/\">website rebuild service</a> is for &mdash; the same process we used on our own site, productised.</p><p>We are a family-run Dorset firm, going since 1995, and we work remote-first across Bournemouth, Poole and the rest of Dorset &mdash; with on-site visits where they help and meetings by appointment. Call 01202 775566 (Mon&ndash;Fri 9&ndash;5) or text 07520 615332, and you will get a straight answer either way.</p>"
   }
  ],
  "faqs": [
   {
    "q": "Is a static site better than WordPress for SEO?",
    "a": "Neither wins automatically &mdash; Google ranks pages, not platforms. What a static site gives you is an easier route to the things Google does reward: fast loading, clean code and no plugin bloat. On our own site, moving from WordPress to static took our mobile Lighthouse performance score from roughly 65 into the high 80s (our own measurements, June 2026). Good content and sound structure still matter most on either platform."
   },
   {
    "q": "Do I need WordPress for my business website?",
    "a": "No. WordPress is one way to build a website, not a requirement. If your site is a brochure that changes a handful of times a year, a static site will be faster, more secure and cheaper to look after. WordPress earns its place when you self-edit frequently, sell online, or need logins and member areas."
   },
   {
    "q": "Can I edit a static website myself?",
    "a": "Usually not through a login-and-type editor, and that is the honest trade-off. Changes typically go through whoever built the site or through a build process. For sites that change a few times a year that is rarely a problem &mdash; small text changes are quick jobs &mdash; but if you edit weekly, tell us, because that changes our recommendation."
   },
   {
    "q": "Are static sites more secure than WordPress?",
    "a": "They have a much smaller attack surface. There are no plugins to fall out of date, no database to attack and no CMS login page to brute-force &mdash; the routes used in most WordPress compromises. But no site is invincible: your hosting account, domain and email still need protecting whichever way you build."
   },
   {
    "q": "Is a static site cheaper to run than WordPress?",
    "a": "Cheaper to maintain, not free to run. When we rebuilt our own site, hosting stayed on the same SiteGround account at the same cost, and the domain and email carried on as before. What falls away is plugin licences, CMS updates and most emergency fixes. Our own prices for sites of up to 10 pages are on our website prices page at /web-care/."
   },
   {
    "q": "How much faster is a static site than WordPress?",
    "a": "It depends on the site, so we will only quote our own numbers: our mobile Lighthouse performance score went from roughly 65 before the rebuild to the high 80s after, on the same hosting. Scores vary run to run, but the jump was consistent. Run your own site through our free speed test at /website-checker/ to see your starting point."
   },
   {
    "q": "Can a static site have contact forms and bookings?",
    "a": "Yes. Forms can submit to an external service rather than a database on the site itself &mdash; our own static site does exactly that &mdash; and booking widgets embed the same way they would anywhere else. What a static site cannot do is anything needing user accounts on the site, such as customer logins or a members&rsquo; area."
   },
   {
    "q": "Should I move my existing WordPress site to a static site?",
    "a": "Only if the sums add up for your situation. If you rarely self-edit and the site is slow or costly to maintain, a rebuild is well worth pricing up &mdash; done properly, with every old address redirected, your Google rankings can be preserved. If you edit constantly or sell online, staying on WordPress and keeping it healthy is usually the better move. Our fix-or-rebuild guide walks through the decision."
   },
   {
    "q": "What is a static website in plain English?",
    "a": "A website made of ready-built pages. When someone visits, the server hands over a finished file instead of assembling the page from a database on the spot, which is what WordPress does. Fewer moving parts means faster loading and less to break, update or attack."
   },
   {
    "q": "Do you build both static sites and WordPress sites?",
    "a": "We advise on both and build to fit the business, not the other way round &mdash; we have no plugins, themes or WordPress hosting upsells to sell you, so we have no stake in steering you either way. We are family-run since 1995, rated 4.9 on Google, working remote-first across Bournemouth, Poole and Dorset with visits and by-appointment meetings where they help."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Static Site vs WordPress Advice for Small Businesses",
  "howToName": "How to choose between a static site and WordPress",
  "howToSteps": [
   {
    "name": "Measure what you have",
    "text": "Run your current site through a free speed test and website checker to get an honest baseline for mobile speed and basic health before deciding anything."
   },
   {
    "name": "Count how often you actually edit",
    "text": "Check your own history: if you change content weekly, a CMS like WordPress earns its keep; if the site changes a few times a year, a static site is the stronger candidate."
   },
   {
    "name": "List the features you genuinely need",
    "text": "Online shops, member logins, gated content and multi-author blogs point to WordPress or a specialist platform; brochure sites, service pages and contact forms work beautifully as static pages."
   },
   {
    "name": "Compare upkeep, then get a written quote",
    "text": "Weigh ongoing plugin updates, maintenance and emergency fixes against a near-zero maintenance surface, then get an itemised written quote for each route before committing."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/how-we-rebuilt-our-website/\">How we rebuilt our own website &mdash; the full story with real numbers</a></li><li><a href=\"/website-rebuild/\">Website rebuild service &mdash; replace your site without losing rankings</a></li><li><a href=\"/web-design-hosting/\">Web design &amp; hosting &mdash; new sites built the right way</a></li><li><a href=\"/slow-wordpress-site-fix-or-rebuild/\">Slow WordPress site: when to fix it, when to rebuild</a></li><li><a href=\"/outgrown-wix-squarespace/\">Have you outgrown Wix or Squarespace? An honest checklist</a></li><li><a href=\"/free-tools/\">Free website tools &mdash; speed test, website checker and more</a></li></ul>",
  "crumbName": "Static vs WordPress",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "how-we-rebuilt-our-website",
  "title": "WordPress to Static Site Case Study: How We Rebuilt Our Website | 365 Techies",
  "metaDesc": "We replaced our WordPress site with a hand-built static site in June 2026. Real before-and-after PageSpeed numbers, what broke on the way, and what it actually costs to run.",
  "ogTitle": "How We Rebuilt Our Website: WordPress to Static, With Real Numbers",
  "eyebrow": "Case study &mdash; our own site",
  "h1": "How we rebuilt our own website &mdash; WordPress to static, warts and all",
  "lede": "In June 2026 we switched off the WordPress site we&rsquo;d run for years and replaced it with a hand-built static site. This is the full teardown: why we did it, what we kept, what broke, the before-and-after numbers from our own PageSpeed runs, and what it honestly costs to run now. No affiliate links, no &ldquo;10x your traffic&rdquo; claims &mdash; just what happened.",
  "chips": [
   "Our own site, our own numbers",
   "WordPress to static, June 2026",
   "Family-run since 1995"
  ],
  "ctaHead": "Thinking about doing the same to your site?",
  "ctaSub": "We&rsquo;ll tell you straight whether a rebuild is worth it &mdash; sometimes it isn&rsquo;t. Family-run since 1995, 4.9 on Google, Mon&ndash;Fri 9&ndash;5. Call 01202 775566 or text 07520 615332.",
  "sections": [
   {
    "eyebrow": "The decision",
    "h2": "Why we left WordPress after years of using it",
    "html": "<p>Our old site was WordPress on SiteGround, and to be fair to WordPress, it worked. But three things wore us down.</p><ul><li><strong>The update treadmill.</strong> Core updates, theme updates, plugin updates &mdash; every week, something wanted attention, and every update carried a small chance of breaking the site.</li><li><strong>The security surface.</strong> Every plugin is code someone else wrote, running on our server, with an admin login bolted on the front. As an IT firm we spend enough time thinking about other people&rsquo;s attack surfaces; we didn&rsquo;t want one of our own that we couldn&rsquo;t fully see into.</li><li><strong>The speed ceiling.</strong> However much we tuned it, mobile scores sat in the mid-60s. The database, the theme framework and the plugin stack all sat between the visitor and the page.</li></ul><p>One honest caveat: we write code for a living, so a hand-built site costs us time rather than money. That maths is different for most businesses &mdash; we&rsquo;ve set out the balanced version in <a href=\"/static-site-vs-wordpress-small-business/\">static site vs WordPress for a small business</a>. WordPress wasn&rsquo;t broken. It just wasn&rsquo;t the right tool for us any more.</p>"
   },
   {
    "eyebrow": "Continuity",
    "h2": "What we kept: hosting, redirects and forms",
    "html": "<p>A rebuild doesn&rsquo;t have to mean changing everything at once, and deliberately we didn&rsquo;t.</p><ul><li><strong>Hosting stayed put.</strong> The new site runs on the same SiteGround hosting the WordPress site did. Static files are undemanding, so there was no need to add a hosting migration to an already fiddly job.</li><li><strong>Every old URL still works.</strong> We mapped the old WordPress addresses to their new equivalents and wrote 301 redirects into the <code>.htaccess</code> file, so old links, bookmarks and Google results all land somewhere sensible. This is the single most important step in any rebuild &mdash; skip it and you throw away years of accumulated search history.</li><li><strong>The forms kept working.</strong> Our enquiry forms post to HubSpot, and they did before too. Enquiries flowed through the changeover without a gap.</li></ul><p>The lesson we&rsquo;d pass on: separate the decisions. Changing your website, your hosting and your forms on the same weekend is how things get lost.</p>"
   },
   {
    "eyebrow": "Under the bonnet",
    "h2": "How the site ships now: no CMS, no database, no admin login",
    "html": "<p>The new site is plain HTML, CSS and a little JavaScript, generated by a build script we wrote ourselves. There&rsquo;s no content management system, no database and no admin login page &mdash; which means there&rsquo;s nothing for the usual automated WordPress attacks to find.</p><p>Publishing works like this: we edit the source files, push the change to GitHub, and a GitHub Action automatically uploads the built site to our hosting over FTPS. From saving a change to it being live takes about a minute, and every version of the site is kept in history, so we can wind anything back.</p><p>In plain English: the site became a set of finished pages sitting on a server, rather than a program that assembles each page when somebody asks for it. Less machinery means less to slow down, less to update and less to break. The trade-off is real, though &mdash; there&rsquo;s no dashboard where a non-technical person can edit a page, which is exactly why this approach suits some businesses and not others.</p>"
   },
   {
    "eyebrow": "Results",
    "h2": "The numbers, honestly framed",
    "html": "<p>Here is the before-and-after we can actually stand behind. On our own Google PageSpeed and Lighthouse runs, the mobile performance score went from roughly <strong>65 on the old WordPress site to the high 80s</strong> on the new static site (June 2026). Two honest footnotes:</p><ul><li>These are <strong>our own measurements of our own site</strong>. Scores vary run to run &mdash; sometimes by several points &mdash; depending on network conditions and which page you test. Treat any site that quotes a single exact score with suspicion.</li><li>We are <strong>not</strong> claiming a traffic or revenue jump. The rebuild is recent, search results move for lots of reasons, and pretending we can isolate one cause would be exactly the kind of claim we set out to avoid.</li></ul><p>What the speed change does mean is straightforward: pages appear faster on real phones, which matters for the humans using them &mdash; and page experience is one of the things Google says it looks at, as we cover in <a href=\"/website-speed-local-seo/\">website speed and local SEO</a>.</p><p>You can get the same numbers for your own site in about a minute with our free <a href=\"/website-checker/\">website checker</a> &mdash; it runs the checks we ran, and it doesn&rsquo;t ask for your email address.</p><p>We have since done the same for clients and measured it properly. A Dorset builder&rsquo;s WordPress site and its replacement, both measured on the last day the old one existed &mdash; every figure is in <a href=\"/website-rebuild-seo-case-study/\">what a website rebuild actually changes</a>. And for Beckox Plastic Fabrications of Poole &mdash; named with their permission &mdash; we ran the same Lighthouse against the same live address before and after: <a href=\"/website-rebuild-case-study-beckox/\">37 to 88 on mobile</a>, with the main content arriving in 2.1 seconds instead of 43.7.</p>"
   },
   {
    "eyebrow": "Full disclosure",
    "h2": "What broke on the way, and what we&rsquo;d do differently",
    "html": "<p>Case studies that go perfectly are usually edited. Here&rsquo;s what actually went wrong on ours.</p><ul><li><strong>Our own animation was tanking our own score.</strong> A hero animation on the homepage briefly hid the largest visible element while it played &mdash; and Google&rsquo;s speed measurement clocks when that element appears. Our mobile score sat lower than it should have until we found it. Self-inflicted, and invisible unless you know where to look.</li><li><strong>The hosting firewall fought us.</strong> The first scripted request to our own API endpoints came back with a 403 error &mdash; the host&rsquo;s web application firewall assumed we were a bot. Fair enough, but it cost an afternoon.</li><li><strong>An embedded booking widget rendered blank.</strong> We&rsquo;d used the wrong embed address for a third-party widget and its security headers silently blocked it from loading in the page. The fix was one line; finding it wasn&rsquo;t.</li><li><strong>One hand-edited page kept getting forgotten.</strong> Our homepage sits outside the build script, so site-wide changes had to be applied to it by hand &mdash; and occasionally weren&rsquo;t. Document your exceptions.</li></ul><p>What we&rsquo;d do differently: build the redirect map <em>first</em>, not last; take before measurements on the same pages and device you&rsquo;ll test afterwards; and add no animation until the plain version measures well. If your current site is slow and you&rsquo;re weighing up tuning versus starting again, we&rsquo;ve written up that decision separately in <a href=\"/slow-wordpress-site-fix-or-rebuild/\">slow WordPress site: fix it or rebuild it?</a></p>"
   },
   {
    "eyebrow": "Money",
    "h2": "What it honestly costs to run now",
    "html": "<p>A myth worth puncturing: going static did not make our website free. We still pay for the same shared hosting plan we always did, plus the annual domain renewal &mdash; those costs didn&rsquo;t change at all.</p><p>What did change is everything around them. There are no plugin licences, no premium theme renewal, no page-builder subscription, and &mdash; the big one &mdash; no monthly maintenance time spent applying updates and checking nothing broke. For us the saving is mostly measured in hours rather than pounds, and in the background worry that&rsquo;s gone with the admin login.</p><p>The honest flip side: the cost moved from subscriptions to skill. Editing a static site means editing files, which we&rsquo;re happy doing and most business owners understandably aren&rsquo;t. If that&rsquo;s the bit that puts you off, that&rsquo;s a solvable problem rather than a dealbreaker &mdash; it&rsquo;s precisely the gap our <a href=\"/web-design-hosting/\">web design &amp; hosting</a> service exists to fill, and it&rsquo;s worth reading before you decide anything.</p>"
   },
   {
    "eyebrow": "What happened next",
    "h2": "What we built after &mdash; and doing it again for someone else",
    "html": "<p>Once the machinery existed, adding pages became cheap. Over the following weeks we built out nearly forty free browser tools &mdash; speed checkers, SSL and domain checkers, generators, a GPU benchmark &mdash; all on the same stack: no CMS, no plugins, no database. They&rsquo;re all in our <a href=\"/free-tools/\">free tools</a> hub, and every one of them is a page that simply couldn&rsquo;t have carried its own weight on the old plugin-laden site.</p><p>Then we did the whole process again, this time for a client: a long-established Dorset builder whose ageing site needed the same treatment. Same recipe &mdash; keep the domain, map every old URL to a 301 redirect, rebuild as fast static pages, keep what already worked. We&rsquo;re not naming them here without their say-so, which tells you something about how we treat the businesses we work with.</p><p>That&rsquo;s really the point of this page. The rebuild you&rsquo;ve just read about is the exact process we&rsquo;ve since productised for other businesses &mdash; the same redirect-first, measure-everything, break-nothing approach. If your site needs it, the service version lives at <a href=\"/website-rebuild/\">website rebuild</a>. And if you&rsquo;ve outgrown a website builder rather than WordPress, the same thinking applies &mdash; see <a href=\"/outgrown-wix-squarespace/\">outgrown Wix or Squarespace?</a></p>"
   }
  ],
  "faqs": [
   {
    "q": "Why did you move away from WordPress?",
    "a": "Three reasons: the constant update treadmill (core, theme and plugin updates every week), the security surface of an admin login plus dozens of plugins, and a mobile speed ceiling we couldn&rsquo;t tune our way past. WordPress wasn&rsquo;t broken &mdash; it just wasn&rsquo;t the right tool for us any more. For many businesses it still is."
   },
   {
    "q": "Did your Google rankings drop when you switched?",
    "a": "We kept every old URL alive with 301 redirects in .htaccess before the switch, and we didn&rsquo;t see a drop we could attribute to the migration. That said, we deliberately make no traffic claims &mdash; the rebuild is recent and search results move for many reasons. The redirect map is the part that protects you; skipping it is how rebuilds go wrong."
   },
   {
    "q": "What does &ldquo;static site&rdquo; actually mean?",
    "a": "The pages are finished HTML files sitting on the server, sent to visitors as-is. A WordPress site instead assembles each page on demand from a database using PHP and plugins. Static means less machinery between the visitor and the page &mdash; faster, and with far less to update or attack &mdash; but no edit-in-your-browser dashboard."
   },
   {
    "q": "How much faster did the site get?",
    "a": "On our own PageSpeed and Lighthouse runs, mobile performance went from roughly 65 to the high 80s (June 2026). Scores genuinely vary run to run, so we&rsquo;d rather say &ldquo;high 80s&rdquo; than quote a single exact number. You can test your own site free with our website checker at /website-checker/."
   },
   {
    "q": "Did you have to change hosting?",
    "a": "No. The static site runs on the same SiteGround hosting the WordPress site used. Static files are so undemanding that almost any existing hosting plan handles them easily, which meant one less thing to change &mdash; and one less thing to go wrong."
   },
   {
    "q": "How do you update a site with no CMS?",
    "a": "We edit the source files and push the change to GitHub; an automated action uploads the built site to the hosting within about a minute. Every change is kept in version history, so anything can be rolled back. It suits people comfortable with files &mdash; for clients who aren&rsquo;t, we handle the edits as part of looking after the site."
   },
   {
    "q": "Would my site get the same speed improvement?",
    "a": "We honestly can&rsquo;t promise that. Our numbers are measurements of our own site, and every site starts from a different place &mdash; some WordPress sites are already quick. The sensible first step is to measure yours: our free checker at /website-checker/ gives you the same scores we used, with no email required."
   },
   {
    "q": "Is a static site right for my business?",
    "a": "Sometimes, and sometimes not. If your site changes rarely and needs to be fast and low-maintenance, it&rsquo;s a strong fit. If non-technical staff update content daily, a CMS earns its keep. We&rsquo;ve written an even-handed comparison at /static-site-vs-wordpress-small-business/ &mdash; and we&rsquo;ll tell you honestly if your current site is fine as it is."
   },
   {
    "q": "What did the rebuild cost you to run afterwards?",
    "a": "The hosting and domain costs didn&rsquo;t change at all &mdash; going static did not make the site free. What disappeared were plugin licences, theme renewals and the monthly maintenance hours spent applying updates. For us the saving is mostly time and worry rather than a dramatic cash figure, and we&rsquo;d rather say that plainly than invent one."
   }
  ],
  "schemaKind": "service",
  "serviceName": "WordPress to Static Website Rebuild (Case Study)",
  "howToName": "How we moved our website from WordPress to a static site",
  "howToSteps": [
   {
    "name": "Map everything first",
    "text": "List every existing URL, form and third-party integration before touching anything, and build the 301 redirect map so no old link or Google result gets orphaned."
   },
   {
    "name": "Rebuild as static pages, keep what works",
    "text": "Recreate the pages as plain HTML and CSS via a build script, while keeping the existing hosting and working forms exactly as they are &mdash; change one thing at a time."
   },
   {
    "name": "Automate publishing",
    "text": "Wire a one-push deployment: a change pushed to the code repository triggers an automatic upload to the hosting, with full version history for rollbacks."
   },
   {
    "name": "Measure, fix, repeat",
    "text": "Run PageSpeed on the same pages before and after, on mobile, and fix what the numbers reveal &mdash; including self-inflicted problems like animations that hide the largest visible element."
   }
  ],
  "crossLinksHtml": "<h3>Related reading &amp; next steps</h3><ul><li><a href=\"/website-rebuild/\">Website rebuild service</a> &mdash; the productised version of the exact process on this page</li><li><a href=\"/web-design-hosting/\">Web design &amp; hosting</a> &mdash; if you want someone to look after the site rather than rebuild it</li><li><a href=\"/static-site-vs-wordpress-small-business/\">Static site vs WordPress for a small business</a> &mdash; the balanced comparison</li><li><a href=\"/slow-wordpress-site-fix-or-rebuild/\">Slow WordPress site: fix or rebuild?</a> &mdash; how to make that call</li><li><a href=\"/outgrown-wix-squarespace/\">Outgrown Wix or Squarespace?</a> &mdash; the same thinking for builder platforms</li><li><a href=\"/website-speed-local-seo/\">Website speed and local SEO</a> &mdash; why the numbers matter</li><li><a href=\"/website-checker/\">Free website checker</a> &mdash; measure your own site in about a minute</li><li><a href=\"/free-tools/\">All free tools</a> &mdash; the nearly forty tools we built on this stack</li></ul>",
  "crumbName": "How We Rebuilt Our Site",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "website-speed-local-seo",
  "title": "Does Website Speed Affect Local SEO? The Honest Answer | 365 Techies",
  "metaDesc": "Does website speed affect local search rankings? What Google actually says (relevance, distance, prominence), where speed really matters, and our own before-and-after numbers. Plain-English advice from a Dorset family firm.",
  "ogTitle": "Does website speed affect local search rankings? The honest answer, with receipts",
  "eyebrow": "Website Speed &amp; Local SEO",
  "h1": "Does website speed affect local search rankings? The honest answer",
  "lede": "Plenty of marketing blogs will tell you a slow website is &ldquo;tanking your local rankings&rdquo;. Google&rsquo;s own documentation says something more nuanced &mdash; and more useful. Here&rsquo;s what actually decides local rankings, where speed genuinely does matter, and the before-and-after numbers from fixing our own slow site.",
  "chips": [
   "What Google actually says, cited",
   "Our real before &amp; after",
   "Family-run since 1995"
  ],
  "ctaHead": "Not sure why your site feels slow &mdash; or whether it&rsquo;s worth fixing?",
  "ctaSub": "We&rsquo;ll look at your scores, tell you plainly which fixes are cheap and which aren&rsquo;t worth the money, and quote only if a bigger job genuinely makes sense. Family-run in Dorset since 1995, rated 4.9 on Google. Call 01202 775566 (Mon&ndash;Fri 9&ndash;5) or text 07520 615332.",
  "sections": [
   {
    "eyebrow": "What Google says",
    "h2": "The three things Google says decide local rankings &mdash; and speed isn&rsquo;t one of them",
    "html": "<p>When people ask whether speed affects &ldquo;local SEO&rdquo;, they usually mean the map results &mdash; the local pack that appears when someone nearby searches for a plumber, a caf&eacute; or a computer repair firm. Google publishes a help page explaining exactly how those results are ranked, and it lists three factors:</p><ul><li><strong>Relevance</strong> &mdash; how well your Business Profile matches what the person searched for.</li><li><strong>Distance</strong> &mdash; how far your business is from the searcher.</li><li><strong>Prominence</strong> &mdash; how well known your business is, including reviews and links to it from around the web.</li></ul><p>That&rsquo;s the whole list. Website speed does not appear anywhere on <a href=\"https://support.google.com/business/answer/7091\">Google&rsquo;s own local ranking page</a> &mdash; we checked it again before publishing this. So when an agency tells you a slow site is directly &ldquo;killing your map rankings&rdquo;, they&rsquo;re overclaiming. If your local visibility is poor, the first place to look is your Google Business Profile &mdash; its category, description, reviews and photos &mdash; not your page load time.</p><p>That&rsquo;s not the end of the story, though. Speed genuinely matters &mdash; just in different places than the sales pitches suggest.</p>"
   },
   {
    "eyebrow": "Where speed really counts",
    "h2": "So does speed matter? Yes &mdash; here&rsquo;s exactly where",
    "html": "<p>Three places, in honest order of impact for a local business:</p><ul><li><strong>Visitors who give up before the page appears.</strong> Most local searches happen on a phone, often on patchy mobile signal. If your homepage takes ages to paint, a slice of the people who tapped your link go back and tap the next business instead. No ranking factor involved &mdash; just lost customers. This is usually where a slow site does its real damage.</li><li><strong>Ordinary organic results.</strong> For the normal blue-link listings (as opposed to the map pack), Google Search Central&rsquo;s <a href=\"https://developers.google.com/search/docs/appearance/page-experience\">page experience documentation</a> confirms that &ldquo;Core Web Vitals are used by our ranking systems&rdquo; &mdash; while also cautioning that there is no single page-experience signal and that relevant content comes first. In plain English: speed is a genuine but modest organic factor, more of a tie-breaker than a trump card.</li><li><strong>What happens after they arrive.</strong> A fast site makes it easier to read your prices, find your number and get in touch. And happy visitors are the people who go on to leave the reviews and links that feed the <em>prominence</em> factor Google does list &mdash; an indirect effect, but a real one.</li></ul><p>So the accurate summary: speed won&rsquo;t rescue a neglected Business Profile, but a slow site quietly leaks customers at every other stage.</p>"
   },
   {
    "eyebrow": "Our own receipt",
    "h2": "What happened when we fixed our own slow site",
    "html": "<p>We&rsquo;re not guessing about any of this &mdash; we lived it. For years our own website ran on WordPress, and despite plenty of tinkering it was never quick on a phone. In June 2026 we replaced it with a hand-built static site: no page builder, no plugin stack, no database sitting between the visitor and the page.</p><p>By our own Lighthouse measurements, mobile performance went from roughly 65 to the high 80s. We&rsquo;ll say plainly what the tools&rsquo; small print says: these scores vary a little from run to run, and they&rsquo;re our measurements of our site &mdash; not a promise of what any other site would score. But the direction was unmistakable, and the site simply feels different on a phone now.</p><p>We wrote up the whole project &mdash; what we kept, what broke, and what we&rsquo;d do differently &mdash; in <a href=\"/how-we-rebuilt-our-website/\">how we rebuilt our own website</a>. If you&rsquo;re weighing up a similar move, that page is the evidence; this one is the why.</p>"
   },
   {
    "eyebrow": "Local reality",
    "h2": "What this means for a Bournemouth or Poole business",
    "html": "<p>Picture two everyday Dorset searches. Someone in Poole with a leaking tank searches &ldquo;emergency plumber near me&rdquo; from their kitchen, on a phone. Which plumbers appear in the map pack is decided by relevance, distance and prominence &mdash; the plumber with the well-kept Business Profile and forty good reviews wins the tap, fast website or not. But the moment the customer taps through to check prices and call, speed takes over: if the page hangs, they&rsquo;re back to the results and onto the next name before it loads.</p><p>Or a gift shop in Boscombe: it appears in the map results for its own name and category regardless, but for broader searches like &ldquo;unusual gifts Bournemouth&rdquo; it&rsquo;s competing in the ordinary organic listings &mdash; where Core Web Vitals genuinely are part of Google&rsquo;s ranking systems, alongside far weightier things like whether the page actually answers the search.</p><p>The honest ordering for a local business, then: <strong>first</strong> your Google Business Profile and reviews, <strong>second</strong> pages that genuinely say what you do and where, <strong>third</strong> speed &mdash; because it protects everything the first two earn. If you&rsquo;d like the full picture of where your site stands, our free <a href=\"/website-checker/\">website checker</a> looks at all of it in one pass.</p>"
   },
   {
    "eyebrow": "The thresholds",
    "h2": "How fast is fast enough? Google&rsquo;s published numbers",
    "html": "<p>You don&rsquo;t have to guess what counts as &ldquo;fast&rdquo; &mdash; Google publishes exact thresholds for its three Core Web Vitals on <a href=\"https://web.dev/articles/vitals\">web.dev</a>:</p><ul><li><strong>Largest Contentful Paint (LCP) &mdash; 2.5 seconds or less.</strong> How long until the main content of the page is visible. This is the one visitors feel most.</li><li><strong>Interaction to Next Paint (INP) &mdash; 200 milliseconds or less.</strong> How quickly the page responds when someone taps a button or menu.</li><li><strong>Cumulative Layout Shift (CLS) &mdash; 0.1 or less.</strong> How much the page jumps around while loading &mdash; the classic &ldquo;the button moved just as I tapped it&rdquo; problem.</li></ul><p>Google assesses these at the 75th percentile of real visits, measured separately for mobile and desktop &mdash; meaning roughly three-quarters of your actual visitors need to get the good experience, and your site&rsquo;s mobile numbers stand on their own. For a local business that&rsquo;s the detail that matters, because local searches overwhelmingly happen on phones.</p><p>You can check your own numbers in about a minute with our <a href=\"/website-checker/\">free website speed test</a> &mdash; no sign-up, no sales call afterwards.</p>"
   },
   {
    "eyebrow": "Fixing it",
    "h2": "What to do about a slow score &mdash; cheapest fixes first",
    "html": "<p>Most slow sites don&rsquo;t need a rebuild. Work down this list in order and stop when your scores come right:</p><ol><li><strong>Measure before you touch anything.</strong> Run the <a href=\"/website-checker/\">speed test</a> and note your mobile scores, so you can tell whether each change actually helped.</li><li><strong>Shrink your images.</strong> Enormous photos are the single most common culprit we see. Resizing and compressing them costs nothing and often transforms LCP on its own.</li><li><strong>Prune plugins and scripts.</strong> On WordPress sites especially, every plugin, tracking snippet and chat widget adds weight. Remove what you don&rsquo;t genuinely use.</li><li><strong>Sort your caching and hosting.</strong> Proper caching, and a hosting tier that isn&rsquo;t creaking, fix slow server response times that no front-end tweak can.</li><li><strong>Only then consider a rebuild.</strong> If you&rsquo;ve done all of the above and your site is still slow &mdash; or it breaks every time it&rsquo;s updated &mdash; the problem is structural. Our guide to <a href=\"/slow-wordpress-site-fix-or-rebuild/\">fixing versus rebuilding a slow WordPress site</a> walks through that decision honestly, including when staying put is the right call, and our <a href=\"/website-rebuild/\">website rebuild service</a> covers how we migrate a site without losing its rankings.</li></ol><p>Steps one to four are genuinely DIY-able, and we&rsquo;d rather you tried them first. Where we earn our keep is the judgement call at step five &mdash; and we&rsquo;re happy to give you a straight answer over the phone before anyone talks about money.</p>"
   }
  ],
  "faqs": [
   {
    "q": "Is website speed a Google local ranking factor?",
    "a": "Not for the map results. Google&rsquo;s own local ranking help page lists exactly three factors &mdash; relevance, distance and prominence &mdash; and speed isn&rsquo;t among them. Speed does play a modest role in the ordinary organic listings, where Google confirms Core Web Vitals are used by its ranking systems, and it strongly affects whether visitors stay once they tap through."
   },
   {
    "q": "Will making my website faster get me into the local three-pack?",
    "a": "Not directly, and anyone promising that is overclaiming. The local pack is driven by your Google Business Profile &mdash; relevance, distance and prominence. Improving speed helps the searches that land on your website, keeps mobile visitors from bouncing, and makes the good reviews that feed prominence more likely. Sort your Business Profile first, then your speed."
   },
   {
    "q": "How fast should my website load in the UK?",
    "a": "Google&rsquo;s published Core Web Vitals thresholds on web.dev are the benchmark: main content visible within 2.5 seconds (LCP), response to taps within 200 milliseconds (INP), and a layout-shift score of 0.1 or less (CLS), measured for real mobile visitors at the 75th percentile. If your site meets those on a phone, speed is not your problem."
   },
   {
    "q": "How do I check my website speed for free?",
    "a": "Run our free website speed test at /website-checker/ &mdash; it takes about a minute and there&rsquo;s no sign-up. Google&rsquo;s own PageSpeed Insights is the other tool worth using; it shows both lab scores and real-visitor Core Web Vitals data where available. Always look at the mobile numbers, not just desktop."
   },
   {
    "q": "What&rsquo;s a good PageSpeed or Lighthouse score for a small business site?",
    "a": "As a rule of thumb, 90-plus on mobile is strong and anything under about 50 is costing you visitors. But treat lab scores as a guide, not gospel &mdash; they vary a little between runs, and Google&rsquo;s ranking systems care about real-visitor Core Web Vitals rather than the headline number. Our own site went from roughly 65 to the high 80s on mobile when we rebuilt it in June 2026, by our own measurements."
   },
   {
    "q": "Is it true customers leave if a page takes more than three seconds?",
    "a": "That statistic gets quoted everywhere, usually without a source. It traces back to Google mobile research from 2017, but the original article is no longer live, so we won&rsquo;t present the exact figure as current fact. The direction is undoubtedly right &mdash; slow pages lose impatient mobile visitors &mdash; we just prefer numbers we can still point to."
   },
   {
    "q": "My WordPress site is slow even with caching &mdash; what now?",
    "a": "That usually points past the easy fixes to something structural: a heavy theme or page builder, plugin bloat, or hosting that can&rsquo;t keep up. Our guide to fixing versus rebuilding a slow WordPress site walks through the triage honestly, including the cases where staying on WordPress is genuinely the right answer."
   },
   {
    "q": "Do I need to rebuild my website to fix a slow speed score?",
    "a": "Usually not. Compressed images, fewer plugins, decent caching and a sensible hosting tier fix the majority of slow sites for very little money, and we&rsquo;d always suggest trying those first. A rebuild is the last resort, for sites where the slowness is baked into how they&rsquo;re built &mdash; and it&rsquo;s worth doing properly so you don&rsquo;t lose the rankings you already have."
   },
   {
    "q": "Does website speed matter more on mobile?",
    "a": "Yes, for two reasons. Most local searches happen on phones, often on slower connections, so mobile visitors feel every delay. And Google assesses Core Web Vitals separately for mobile and desktop, so a quick desktop site doesn&rsquo;t excuse a sluggish mobile one. When you test your site, the mobile score is the one to act on."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Website Speed &amp; Local SEO Advice",
  "howToName": "How to check whether website speed is costing you local customers",
  "howToSteps": [
   {
    "name": "Run a free speed test",
    "text": "Test your site with our free website speed test and note the mobile scores &mdash; local customers overwhelmingly search on phones, so the mobile numbers are the ones that matter."
   },
   {
    "name": "Compare against Google&rsquo;s thresholds",
    "text": "Check your results against Google&rsquo;s published Core Web Vitals: main content visible within 2.5 seconds, taps answered within 200 milliseconds, and minimal layout shift while the page loads."
   },
   {
    "name": "Apply the cheap fixes first",
    "text": "Compress oversized images, remove plugins and scripts you don&rsquo;t use, enable proper caching and make sure your hosting tier isn&rsquo;t the bottleneck. Re-test after each change to see what actually helped."
   },
   {
    "name": "Get an honest second opinion",
    "text": "If the score still won&rsquo;t budge, the problem is likely structural. Call 365 Techies on 01202 775566 for a plain-English review &mdash; we&rsquo;ll tell you whether it&rsquo;s worth fixing or rebuilding before anyone talks about money."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/website-checker/\">Free website speed test</a> &mdash; check your mobile scores in about a minute</li><li><a href=\"/website-checker/\">Free website checker</a> &mdash; the full health check, beyond just speed</li><li><a href=\"/slow-wordpress-site-fix-or-rebuild/\">Slow WordPress site: fix or rebuild?</a> &mdash; the honest decision guide</li><li><a href=\"/how-we-rebuilt-our-website/\">How we rebuilt our own website</a> &mdash; the full before-and-after story</li><li><a href=\"/website-rebuild/\">Website rebuild service</a> &mdash; migrating without losing your rankings</li><li><a href=\"/free-tools/\">All our free tools</a> &mdash; 39 free checkers and testers, no sign-up</li></ul>",
  "crumbName": "Speed &amp; Local SEO",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "website-maintenance-cost-uk",
  "title": "Website Maintenance Cost UK (2026) &mdash; What Should You Really Pay?",
  "metaDesc": "What should website maintenance actually cost in the UK? Verified 2026 market rates, what a legitimate plan includes, the red flags, and a five-minute self-audit &mdash; from a family-run Dorset IT firm.",
  "ogTitle": "Website Maintenance Cost UK: the honest 2026 breakdown",
  "eyebrow": "Honest Pricing Guide",
  "h1": "What should website maintenance actually cost in the UK &mdash; and what are you really getting?",
  "lede": "Almost every guide to UK website maintenance costs is written by a company selling maintenance plans. We sell one too, at " + _wp.P_MONTHLY + " a month, so hold us to the same figures: here are the verified 2026 market rates, what a legitimate plan must include, and a quick way to check whether your monthly fee still makes sense.",
  "chips": [
   "Verified 2026 UK market rates",
   "Our own price is on the page too",
   "Family-run since 1995"
  ],
  "ctaHead": "Not sure what your monthly fee is actually buying?",
  "ctaSub": "Send us what you pay and what you get. We will tell you plainly whether it looks fair, light or excessive, even if the answer is to stay where you are.",
  "sections": [
   {
    "eyebrow": "The Short Answer",
    "h2": "The short answer &mdash; and why the long answer matters",
    "html": "<p>Here is the honest 2026 picture for a typical UK small-business website. Published guides from UK maintenance providers put most small-business WordPress maintenance at roughly <strong>&pound;40&ndash;&pound;120 a month</strong> (Gilmour Web Design), monthly retainers from established specialists at <strong>&pound;75&ndash;&pound;200</strong>, and a sensible annual budget at <strong>&pound;1,000&ndash;&pound;2,500</strong> (ThriveWP). EJK Web Solutions breaks the market into budget national providers at &pound;20&ndash;&pound;40 a month, local specialists at &pound;80&ndash;&pound;200, and larger agencies at &pound;200&ndash;&pound;500 or more. We re-checked every one of those figures against the source guides in July 2026 before publishing this page. They are market context. Our own price is " + _wp.P_MONTHLY + " a month, and what it covers is further down this page.</p><p>Now the part those guides rarely dwell on: every one of them is written by a company that sells maintenance plans, and that includes us. It does not make the numbers wrong, but it does mean almost nobody ranking for this search has an incentive to tell you when a fee is too high &mdash; or when a site barely needs maintaining at all. So the sources are named, you can check them, and we will be blunt in both directions: some people are underpaying for something that is not really maintenance, and some are overpaying for a site that hardly needs any.</p>"
   },
   {
    "eyebrow": "What You Should Get",
    "h2": "What legitimate website maintenance actually includes",
    "html": "<p>Before you can judge a price, you need to know what the money is supposed to buy. A genuine maintenance service for a CMS site (WordPress, Joomla and similar) includes all of the following:</p><ul><li><strong>Core, plugin and theme updates &mdash; applied and checked.</strong> Not just auto-updates switched on and left alone. Updates occasionally break things; someone should be looking at the site afterwards.</li><li><strong>Backups with a tested restore.</strong> A backup nobody has ever restored is a hope, not a backup. Ask when yours was last test-restored &mdash; it is the single most revealing question you can put to a provider.</li><li><strong>Security and uptime monitoring.</strong> Someone should know the site is down or compromised before your customers tell you.</li><li><strong>SSL certificate and domain renewals watched.</strong> An expired certificate or lapsed domain takes a site offline just as thoroughly as a hack does.</li><li><strong>A record of what was done.</strong> Dates, updates applied, issues found. If nothing is ever itemised, you cannot know whether anything happened.</li></ul><p>Anything less than this is not maintenance &mdash; it is a standing order. Small content tweaks (changing opening hours, swapping a photo) are a common and reasonable extra, but they are a convenience on top, not a substitute for the list above.</p>"
   },
   {
    "eyebrow": "Market Rates",
    "h2": "What UK providers actually charge in 2026 &mdash; attributed and re-verified",
    "html": "<p>These are the published figures from named UK providers&rsquo; own pricing guides, re-checked at the time of writing (July 2026). None of them are 365 Techies prices: ours is " + _wp.P_MONTHLY + " a month.</p><div style=\"overflow-x:auto\"><table><thead><tr><th>Service level</th><th>Typical cost</th><th>Source</th></tr></thead><tbody><tr><td>Budget / national providers</td><td>&pound;20&ndash;&pound;40 per month</td><td>EJK Web Solutions</td></tr><tr><td>Typical small-business WordPress site</td><td>&pound;40&ndash;&pound;120+ per month</td><td>Gilmour Web Design</td></tr><tr><td>Specialist monthly retainers</td><td>&pound;75&ndash;&pound;200 per month</td><td>ThriveWP</td></tr><tr><td>Local specialist firms</td><td>&pound;80&ndash;&pound;200 per month</td><td>EJK Web Solutions</td></tr><tr><td>Larger agencies</td><td>&pound;200&ndash;&pound;500+ per month</td><td>EJK Web Solutions</td></tr><tr><td>Ad-hoc freelance work</td><td>&pound;40&ndash;&pound;120 per hour</td><td>ThriveWP</td></tr><tr><td>Sensible annual budget, small business</td><td>&pound;1,000&ndash;&pound;2,500 per year</td><td>ThriveWP</td></tr></tbody></table></div><p>Remember the fixed costs that exist whatever you pay for maintenance: ThriveWP&rsquo;s guide puts domain renewals at &pound;10&ndash;&pound;25 a year, shared hosting at &pound;5&ndash;&pound;15 a month and managed hosting at &pound;20&ndash;&pound;50 a month. If your single monthly fee quietly bundles hosting, domain and maintenance together, unpick it &mdash; that is often where confusion (and overcharging) hides.</p>"
   },
   {
    "eyebrow": "Red Flags",
    "h2": "When a maintenance fee deserves hard questions",
    "html": "<p>Price alone does not tell you whether you are getting value. These patterns do:</p><ul><li><strong>Rock-bottom plans that skip the essentials.</strong> Gilmour Web Design&rsquo;s own guide warns that cheaper plans often miss key protections like restore support, monitoring and proper testing. A &pound;25-a-month plan that is really just auto-updates left switched on is not a bargain &mdash; it is a tick-box.</li><li><strong>A retainer where nothing is ever itemised.</strong> If you have paid monthly for two years and never once seen a note of what was updated, checked or fixed, you are entitled to ask. A good provider will answer happily; evasion is your answer too.</li><li><strong>Maintenance fees on a simple static brochure site.</strong> A hand-built site with no CMS, no plugins and no database has very little to maintain. A full CMS-grade monthly fee on a site like that needs a very good explanation.</li><li><strong>Neglect dressed up as maintenance.</strong> The expensive scenario is paying monthly while the site quietly rots. EJK Web Solutions&rsquo; guide describes a neglected site running outdated PHP where the only sensible fix was a rebuild at around &pound;850 &mdash; for a simple site. Neglect always costs more later than maintenance costs now.</li><li><strong>Vague descriptions.</strong> As the Gilmour guide puts it, some companies charge &pound;50 a month, others &pound;150 or more, and the descriptions can feel vague or overly technical. Vague wording usually means a vague service.</li></ul><p>One honest note in the other direction: if your provider is doing the full list from the section above, documenting it, and charging within the market ranges &mdash; that is fair money for real work. Not every monthly fee is a rip-off, and good maintenance genuinely does prevent expensive emergencies.</p>"
   },
   {
    "eyebrow": "Self-Audit",
    "h2": "Am I paying too much? A five-minute self-audit",
    "html": "<p>Work through these before you challenge (or cancel) anything:</p><ul><li><strong>Write down exactly what you pay</strong> &mdash; and separate hosting, domain and maintenance if they are bundled.</li><li><strong>Ask for the last three months&rsquo; work log.</strong> What was updated, when, and what was checked afterwards?</li><li><strong>Ask when a backup restore was last tested.</strong> If the answer is a blank look, that tells you a lot.</li><li><strong>Run your site through our <a href=\"/website-checker/\">free website checker</a></strong> and the speed test in our <a href=\"/free-tools/\">free tools suite</a>. Out-of-date software, missing security headers and a slow mobile score are exactly what paid maintenance is supposed to prevent &mdash; five minutes with free tools shows you what state the site is actually in.</li><li><strong>Compare your fee to the attributed ranges above</strong>, for the level of service you can actually evidence &mdash; not the level described in the sales page.</li></ul><p>If the checks come back clean and the log is real, you are probably in decent hands. If you are paying &pound;100 a month and the checker finds a slow, outdated site nobody has touched since 2024, you have your answer &mdash; and if your provider has stopped replying altogether, our guide to <a href=\"/web-designer-disappeared/\">getting your website back when a web designer disappears</a> walks through the recovery steps.</p>"
   },
   {
    "eyebrow": "The Structural Point",
    "h2": "The cheapest maintenance is a site that needs less of it",
    "html": "<p>Here is the point almost no maintenance-plan seller will make: how much maintenance a site needs is a design decision. A WordPress site carries a CMS, a database, a theme and typically a dozen or more plugins &mdash; every one of them a moving part that needs patching, and every patch a small chance of something breaking. That is not a criticism of WordPress; it is simply the trade-off you accept for easy self-editing. But it means part of your monthly fee exists purely to service the platform&rsquo;s own overhead.</p><p>We know because we lived both sides of it. Our own site ran on WordPress for years. In June 2026 we replaced it with a hand-built static site: no CMS, no plugins, no database &mdash; and therefore almost nothing to patch. Mobile performance went from roughly 65 to the high 80s in Lighthouse, by our own measurements. We have since done the same for a client site, measured the day before switchover &mdash; page requests fell from 111 to 15 and time to first byte from 1,320ms to 97ms; the before-and-after is written up in <a href=\"/website-rebuild-seo-case-study/\">what a website rebuild actually changes</a>. The full warts-and-all write-up is in <a href=\"/how-we-rebuilt-our-website/\">how we rebuilt our own website</a>. Static is not right for everyone &mdash; if you edit content weekly or run a shop, a CMS still earns its keep &mdash; but if your site is a brochure you touch twice a year, you may be paying every month to maintain machinery you never use.</p><p>Two related situations worth naming: if part of your fee seems to go on keeping a slow site limping along, read <a href=\"/slow-wordpress-site-fix-or-rebuild/\">slow WordPress site: fix or rebuild</a> before renewing anything. And if you are weighing up a fresh start entirely, our <a href=\"/web-design-hosting/\">web design and hosting service</a> covers what a low-maintenance build looks like from day one.</p>"
   },
   {
    "eyebrow": "How We Work",
    "h2": "What 365 Techies charges, and what it covers",
    "html": '<p>We have one monthly price, <strong>' + _wp.P_MONTHLY + '</strong>, and it goes with every website we build. It covers fast hosting with the padlock (SSL) and a backup every day, up to an hour of changes, one improvement (a new page, a better page or a technical fix), a check on which searches you show up for on Google and Bing, and a report in plain English of what was done. It is 30-day rolling, and if we do not do the work you do not pay for that month. The full list is on our <a href="/web-care/">website prices page</a>.</p><p>We can do the same for a site we did not build, on the hosting you already have. The one thing we do not take on is WordPress core, plugin and security updates, because doing that properly means someone on call the day a flaw is published. If you are staying on WordPress, use a firm that specialises in it and hold them to the list above. If yours is a brochure site you rarely edit, <a href="/website-rebuild/">rebuilding it without WordPress</a> takes that job away altogether: ' + _wp.REVAMP_LINE + ' for up to 10 pages. And if your site barely needs looking after, we will say so.</p><p>What you get with us that a maintenance-only shop cannot offer: one family firm for the website, the hosting, the email, Microsoft 365 and the IT that sits behind it all &mdash; with your domain registered in <em>your</em> name, not ours. For businesses on our <a href="/business-it-support-plans/">business IT support plans</a>, every session ends with a written Service Report, so the &ldquo;what did we actually get this month?&rdquo; question this whole page is about simply never arises.</p><p>We are family-run since 1995, rated 4.9 on Google, and we work remotely first &mdash; with on-site visits (priced before we come) across Bournemouth, Poole and the rest of Dorset, and by-appointment meetings at Kinson Community Centre. No call centre, no ticket black hole: the phone is answered Mon&ndash;Fri 9&ndash;5 on <a href="tel:+441202775566">01202 775566</a>, or text us any time on <a href="sms:+447520615332">07520 615332</a>.</p>'
   }
  ],
  "faqs": [
   {
    "q": "How much does website maintenance cost in the UK in 2026?",
    "a": "Published guides from UK providers put typical small-business WordPress maintenance at around &pound;40&ndash;&pound;120 a month (Gilmour Web Design), specialist retainers at &pound;75&ndash;&pound;200 a month and a sensible annual budget at &pound;1,000&ndash;&pound;2,500 (ThriveWP), with larger agencies charging &pound;200&ndash;&pound;500+ a month (EJK Web Solutions). Those are attributed market figures. Our own price is " + _wp.P_MONTHLY + " a month including hosting, but not WordPress updates."
   },
   {
    "q": "What should be included in a website maintenance plan?",
    "a": "At minimum: core, plugin and theme updates that are applied and then checked; backups with a periodically tested restore; security and uptime monitoring; SSL certificate and domain renewals managed; and an itemised record of the work done. Anything less is not really maintenance."
   },
   {
    "q": "Is a &pound;20&ndash;&pound;40 per month maintenance plan any good?",
    "a": "Sometimes &mdash; but check what it actually covers. Budget national providers do operate in that range (per EJK Web Solutions), and Gilmour Web Design&rsquo;s guide warns that cheaper plans often miss key protections like restore support, monitoring and proper testing. If it is just auto-updates switched on, you are paying for a tick-box."
   },
   {
    "q": "Does a simple brochure website need monthly maintenance?",
    "a": "Far less than a CMS site does. A hand-built static site with no CMS, no plugins and no database has almost nothing to patch, so a full CMS-grade monthly fee on a simple brochure site deserves hard questions. It still needs its domain, SSL and hosting watched, and an occasional check &mdash; but that is a much smaller job."
   },
   {
    "q": "My provider charges monthly but never shows me what they do. Is that normal?",
    "a": "It is common, but it is not acceptable. Ask for the last three months&rsquo; work log and when a backup restore was last tested. A good provider answers happily; if you get evasion, run the free checks on our website checker and free tools pages and judge the results for yourself."
   },
   {
    "q": "What happens if I stop paying for maintenance?",
    "a": "On a CMS site, updates stop, security holes accumulate and backups quietly lapse &mdash; and neglect costs more later than maintenance costs now. EJK Web Solutions&rsquo; guide describes a neglected site on outdated PHP where the only sensible fix was a rebuild at around &pound;850, for a simple site. If you want to stop paying, first confirm you hold your own domain, hosting and CMS logins."
   },
   {
    "q": "Can I maintain a WordPress site myself?",
    "a": "Yes, if you are comfortable taking backups before updates, testing the site afterwards and keeping an eye on security &mdash; the tasks are not difficult, they are just relentless. Where DIY goes wrong is consistency: it gets skipped for six months and then an update breaks something with no recent backup. Be honest about whether you will actually keep it up."
   },
   {
    "q": "I pay for maintenance but my WordPress site is still slow. Why?",
    "a": "Maintenance keeps a site patched and backed up &mdash; it does not make a heavy site fast. Slowness usually comes from hosting, plugin bloat and unoptimised images, and sometimes the honest answer is a rebuild rather than more fees. Our guide on whether to fix or rebuild a slow WordPress site walks through that decision."
   },
   {
    "q": "My web designer has stopped responding and I still pay them monthly. What should I do?",
    "a": "First, document your attempts to reach them and gather your contracts, invoices and logins. Then check what you actually control &mdash; domain, hosting, CMS admin. Our step-by-step guide for when a web designer disappears covers the full UK recovery route, including domain transfers. Do not cancel payments until you know what the fee keeps alive, such as your hosting."
   },
   {
    "q": "Does 365 Techies sell website maintenance packages?",
    "a": "Yes, one: " + _wp.P_MONTHLY + " a month for hosting, daily backups, up to an hour of changes, one improvement, a check on your Google and Bing searches, and a report in plain English. It is 30-day rolling. It does not include WordPress core, plugin and security updates. If your site barely needs looking after, we will say so. Call 01202 775566, Mon&ndash;Fri 9&ndash;5."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Website Maintenance Advice &amp; Support",
  "howToName": "How to check whether your website maintenance fee is fair",
  "howToSteps": [
   {
    "name": "List what you pay and unbundle it",
    "text": "Write down your total monthly fee and separate hosting, domain renewal and maintenance if they are bundled into one payment. You cannot judge a maintenance fee until you know how much of it is actually maintenance."
   },
   {
    "name": "Ask for the work log and restore test",
    "text": "Ask your provider for the last three months&rsquo; itemised work log and the date a backup restore was last tested. A legitimate provider answers both easily; evasion on either is itself the answer."
   },
   {
    "name": "Run the free checks",
    "text": "Put your site through the free website checker and speed test at 365techies.co.uk. Outdated software, missing security basics and a poor mobile score are exactly what paid maintenance should be preventing."
   },
   {
    "name": "Compare against attributed market rates",
    "text": "Compare your fee with published 2026 UK ranges &mdash; roughly &pound;40&ndash;&pound;120 a month for a typical small-business WordPress site per Gilmour Web Design, &pound;75&ndash;&pound;200 for specialist retainers per ThriveWP &mdash; for the service level you can evidence, then ask for an itemised quote if the numbers do not add up."
   }
  ],
  "crossLinksHtml": "<p><strong>Related guides &amp; tools</strong></p><ul><li><a href=\"/website-checker/\">Free Website Checker</a> &mdash; see what state your site is actually in before you judge the fee</li><li><a href=\"/free-tools/\">Free online tools</a> &mdash; speed test, SSL check and more, no sign-up</li><li><a href=\"/slow-wordpress-site-fix-or-rebuild/\">Slow WordPress site: fix or rebuild?</a> &mdash; when maintenance money is keeping a slow thing slow</li><li><a href=\"/web-designer-disappeared/\">Web designer disappeared?</a> &mdash; the step-by-step UK recovery playbook</li><li><a href=\"/how-we-rebuilt-our-website/\">How we rebuilt our own website</a> &mdash; the low-maintenance build, with our own numbers</li><li><a href=\"/web-care/\">Our website prices</a> &mdash; what we charge, and what the monthly price covers</li><li><a href=\"/web-design-hosting/\">Web design &amp; hosting</a> &mdash; what a low-maintenance site looks like from day one</li></ul>",
  "crumbName": "Maintenance Costs UK",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 },
 {
  "slug": "websites-for-builders-tradesmen",
  "title": "Websites for Builders &amp; Trades in Bournemouth, Poole &amp; Dorset | 365 Techies",
  "metaDesc": "Honest, fast websites for builders and trades across Bournemouth, Poole and Dorset &mdash; from the family firm that recently rebuilt a Dorset heritage builder&rsquo;s site. Since 1995.",
  "ogTitle": "Websites for Builders and Trades in Dorset",
  "eyebrow": "Web design for trades",
  "h1": "Websites for Builders &amp; Trades in Bournemouth, Poole &amp; Dorset",
  "lede": "A builder&rsquo;s website has one job: make it dead easy for the right local person to ring you. We&rsquo;re a family firm, going since 1995, and we recently rebuilt the website of a long-established Dorset builder &mdash; so this page isn&rsquo;t theory. Here&rsquo;s what actually works, what you can check yourself in ten minutes, and an honest answer to whether you need a website at all.",
  "chips": [
   "Page-per-service builds",
   "Your job photos, not stock",
   "Family-run since 1995"
  ],
  "ctaHead": "Want a website that earns its keep?",
  "ctaSub": "Tell us your trade and the towns you cover. We&rsquo;ll give you a straight opinion &mdash; even if that opinion is &ldquo;your current site just needs three fixes&rdquo;.",
  "sections": [
   {
    "eyebrow": "Proof, not promises",
    "h2": "We recently rebuilt a Dorset heritage builder&rsquo;s website",
    "html": "<p>A long-established Dorset builder &mdash; decades of work behind them &mdash; came to us with a website that no longer did their reputation justice. We rebuilt it from the ground up: a full modern rebuild, mobile-first, led by their own photography rather than stock images, with the pages structured around what Google Search Console showed real people were actually typing in to find them. We measured that rebuild the day before the old WordPress site was switched off: server response fell from 1,320ms to 97ms, requests from 111 to 15, and the site grew from 20 pages to 79. The full before-and-after &mdash; including what we are not claiming yet &mdash; is in <a href=\"/website-rebuild-seo-case-study/\">what a website rebuild actually changes</a>.</p><p>That last part matters more than anything else on this page. Most trades websites are organised around what the firm calls its work. Customers don&rsquo;t search that way &mdash; they search for the problem they have, in the town they live in. Building the site around the real search data, not guesswork, is the difference between a brochure and a tool that wins work.</p><p>We do the same kind of rebuild for our own site, too &mdash; we replaced our old WordPress site with a hand-built static site in June 2026, and our mobile Lighthouse score went from roughly 65 to the high 80s in our own measurements. You can read exactly how (and steal the approach) in <a href=\"/how-we-rebuilt-our-website/\">how we rebuilt our own website</a>.</p>"
   },
   {
    "eyebrow": "The essentials",
    "h2": "What a builder&rsquo;s website actually needs",
    "html": "<p>Strip away the agency talk and a trades website needs five things done properly:</p><ul><li><strong>Tap-to-call everywhere.</strong> Most of your visitors are on a phone, often standing next to the problem. Your number should be one thumb-tap away on every single page &mdash; not buried on a contact page.</li><li><strong>A page per service.</strong> A page called &ldquo;roof leak repair&rdquo; will beat a page called &ldquo;general roofing&rdquo; for the person with water coming through the ceiling. One honest page for each thing you genuinely do, in plain words.</li><li><strong>Your own photos.</strong> Your van, your scaffolding, your finished jobs. Homeowners can smell stock photography a mile off, and it quietly tells them you have nothing of your own to show.</li><li><strong>Say where you work.</strong> Name your towns &mdash; Bournemouth, Christchurch, Poole, Wimborne, wherever you actually go. &ldquo;Dorset and surrounding areas&rdquo; helps nobody, including Google.</li><li><strong>Visible trust signals.</strong> Real reviews on the page, your trade-body memberships, how long you&rsquo;ve been going, insurance. People are about to let you into their home &mdash; make it easy to trust you.</li></ul><p>None of this is secret knowledge. It&rsquo;s just rarely all done well on the same site &mdash; which is exactly the gap a good rebuild closes.</p>"
   },
   {
    "eyebrow": "Ten-minute check",
    "h2": "Trade website not getting enquiries? Check these first",
    "html": "<p>Before you pay anyone a penny &mdash; including us &mdash; run this ten-minute check on your current site. You can do every step yourself:</p><ol><li><strong>Open your site on your phone, on mobile data</strong> (not your Wi-Fi). Count the seconds before you could actually read it. Then run it through our <a href=\"/website-checker/\">free website checker</a> for the numbers behind the feeling.</li><li><strong>Look for the padlock</strong> in the address bar. No padlock means browsers are warning your customers off before they&rsquo;ve read a word.</li><li><strong>The five-second test:</strong> does your homepage say what you do and where you do it, without scrolling? Show it to someone who doesn&rsquo;t know your business and ask them.</li><li><strong>Count your contact form fields.</strong> Every extra box loses people. Name, number, and a message box is plenty &mdash; and check the form actually sends. You&rsquo;d be amazed how many silently fail.</li><li><strong>Tap your own phone number.</strong> If it doesn&rsquo;t start a call, that&rsquo;s enquiries leaking away every week.</li></ol><p>If your site fails two or more of these, it&rsquo;s fixable &mdash; sometimes cheaply, sometimes with a proper <a href=\"/website-rebuild/\">rebuild</a>. If it passes all five and you&rsquo;re still not getting enquiries, the problem is more likely visibility than the site itself &mdash; our <a href=\"/free-tools/\">free tools</a> can help you dig into that, and we&rsquo;re happy to have a look with you.</p>"
   },
   {
    "eyebrow": "Rent or own",
    "h2": "Checkatrade vs your own website",
    "html": "<p>This one deserves a straight answer, because the directories are a real cost. Trade-comparison site trustedtradesman.co.uk puts Checkatrade membership at roughly &pound;60&ndash;&pound;120 a month and MyBuilder at &pound;5&ndash;&pound;30 per lead &mdash; their reported figures, not ours, and worth checking against the current rate cards before you sign anything. Over a few years that&rsquo;s serious money, and it buys you a listing where your reviews sit directly alongside your competitors&rsquo;, on a platform that encourages every customer to collect three quotes.</p><p>That&rsquo;s renting visibility. Your own website is owning it: every review, every photo, every page you add compounds into an asset that&rsquo;s yours, with nobody else&rsquo;s advert next to it.</p><p>But directories genuinely earn their keep in some situations. If you&rsquo;re newly qualified or new to the area with no reviews to your name, a directory is one of the fastest ways to build that first bank of feedback. Plenty of established trades sensibly run both &mdash; the point is to know which one is actually producing the work, and stop paying for the one that isn&rsquo;t.</p><p>And whatever you decide: claim your <strong>Google Business Profile</strong> first. It&rsquo;s free, it&rsquo;s often the first thing a local customer sees, and it works whether or not you have a website at all.</p>"
   },
   {
    "eyebrow": "Straight answer",
    "h2": "Do you even need a website?",
    "html": "<p>Honestly? Not always. If your diary is full for months from referrals and repeat customers, and you like it that way, you can skip the website and nothing bad will happen. We&rsquo;d rather tell you that than sell you something you don&rsquo;t need.</p><p>A website starts earning its keep when any of these are true:</p><ul><li>You&rsquo;re pushing into a <strong>new area</strong> where nobody knows your name yet.</li><li>You&rsquo;re <strong>growing the team</strong> and need a steadier flow of work than word-of-mouth provides.</li><li>You&rsquo;re after <strong>higher-value jobs</strong> &mdash; extensions, renovations, full refits &mdash; where homeowners research every firm carefully before they ring anyone. Even a warm referral will usually look you up first, and if they find nothing (or something ten years old), some of them quietly ring the next name instead.</li></ul><p>That&rsquo;s the honest shape of it. If you&rsquo;re in the first camp, bookmark this page for later. If you&rsquo;re in the second, read on.</p>"
   },
   {
    "eyebrow": "Why us",
    "h2": "One local family firm for the whole lot",
    "html": '<p>We&rsquo;ve been a family-run Dorset firm since 1995, with a 4.9 rating on Google. The difference with us is that the website isn&rsquo;t a separate world from the rest of your tech: we handle the <a href="/web-design-hosting/">design, hosting, domain and email</a> as one job, so there&rsquo;s one local number to ring &mdash; 01202 775566 &mdash; whether the site&rsquo;s down, your email&rsquo;s playing up, or the office laptop won&rsquo;t start.</p><p>We build the way we built the heritage builder&rsquo;s site and our own: fast, mobile-first, photo-led, structured around real searches, with your domain registered in <em>your</em> name so you&rsquo;re never held over a barrel by a supplier. We work remote-first, with on-site visits across Bournemouth, Poole and the rest of Dorset when the job calls for it, priced before we come.</p><p>The prices are fixed. A new trades website of up to 10 pages is <strong>' + _wp.P_NEW + '</strong>, and revamping an old one is <strong>' + _wp.REVAMP_LINE + '</strong>. Then it&rsquo;s ' + _wp.P_MONTHLY + ' a month for hosting, changes and Google work. If you want a page for every service in every town, that&rsquo;s a bigger job, and we price it in writing before you agree to anything. <a href="/web-care/">See what&rsquo;s included</a>.</p><p>And if you want the computers looked after too, our <a href="/business-it-support-plans/">business IT support plans</a> come with a written Service Report after every visit, so you can see exactly what was done &mdash; no jargon, no mystery invoices.</p>'
   }
  ],
  "faqs": [
   {
    "q": "How much does a trades website cost?",
    "a": "With us a new site of up to 10 pages is " + _wp.P_NEW + ", and revamping an old one is " + _wp.REVAMP_LINE + ". Then it&rsquo;s " + _wp.P_MONTHLY + " a month for hosting, changes and Google work. A bigger site we price in writing before you agree to anything. Ring 01202 775566 or text 07520 615332 and we&rsquo;ll talk it through."
   },
   {
    "q": "How long does it take to build?",
    "a": "It depends mostly on how quickly we can gather your photos, services and review quotes &mdash; the build itself is usually the quick part. Once we&rsquo;ve agreed the content, a typical trades site takes a few weeks, not months. We&rsquo;ll give you an honest timeline in the quote."
   },
   {
    "q": "I already have a website but it gets no enquiries. Rebuild or start again?",
    "a": "Run the ten-minute check on this page first &mdash; sometimes it&rsquo;s three cheap fixes, not a new site. If the foundations are genuinely tired (slow, not mobile-friendly, impossible to update), a rebuild usually costs less than years of patching. Our website rebuild page explains how we handle keeping your address and your Google standing intact."
   },
   {
    "q": "Do I have to write all the words myself?",
    "a": "No. We draft the pages from a conversation with you &mdash; you tell us about the work, we turn it into plain English, and you check the facts. You know your trade; we know what makes a page work. It usually costs you an hour of chat, not a weekend of writing."
   },
   {
    "q": "What about photos? Mine are just phone snaps.",
    "a": "Phone snaps of real jobs beat professional stock photos every time &mdash; homeowners want to see your actual work, your van, your team. We&rsquo;ll give you a simple list of shots to take on your next few jobs (before, during, after) and we&rsquo;ll handle making them look right on the site."
   },
   {
    "q": "Will I actually own my domain and website?",
    "a": "Yes. Your domain is registered in your name, not ours, and you get the access details. It&rsquo;s your business asset. We&rsquo;ve helped too many firms whose old designer vanished or withheld their site to ever do it any other way."
   },
   {
    "q": "Should I cancel Checkatrade once I have my own website?",
    "a": "Not automatically. If a directory is reliably paying for itself in jobs, keep it &mdash; the sensible move is to track where each enquiry actually comes from for a few months, then stop paying for whatever isn&rsquo;t working. A website and a directory aren&rsquo;t either/or; the website just makes sure you own something permanent."
   },
   {
    "q": "Do you handle the hosting and email as well?",
    "a": "Yes &mdash; design, hosting, your domain and your @yourbusiness email all under one roof, with one local number when anything needs sorting. See our web design &amp; hosting page for how that works."
   },
   {
    "q": "Which areas do you cover?",
    "a": 'We&rsquo;re based in the Bournemouth area and work with trades across Bournemouth, Christchurch, Poole, Wimborne and the wider Dorset area. Most website work happens remotely, and we visit on-site when it helps, priced before we come &mdash; Mon&ndash;Fri, 9&ndash;5.'
   },
   {
    "q": "Can you look after our office computers too?",
    "a": "Yes &mdash; that&rsquo;s actually where we started in 1995. Our business IT support plans cover the PCs, laptops, email and backups behind the scenes, and every visit ends with a written Service Report so you can see exactly what was done and why."
   }
  ],
  "schemaKind": "service",
  "serviceName": "Websites for Builders and Trades in Dorset",
  "howToName": "How to get a trades website that wins local work",
  "howToSteps": [
   {
    "name": "Run the free checks first",
    "text": "Put your current site (if you have one) through our free website checker and the ten-minute checklist on this page. Sometimes the answer is three small fixes, not a new website."
   },
   {
    "name": "Tell us your trade and your towns",
    "text": "Call 01202 775566 or text 07520 615332. We need to know what you do, which services earn you the most, and exactly which towns you cover &mdash; that conversation shapes the whole site."
   },
   {
    "name": "We build it around real searches",
    "text": "A page per service in plain English, tap-to-call on every page, your own job photos, your reviews, and your areas named &mdash; structured around what people actually type into Google, the same way we rebuilt a Dorset heritage builder&rsquo;s site."
   },
   {
    "name": "We keep it running &mdash; and it stays yours",
    "text": "Hosting, domain, email and updates handled by one family firm, with your domain registered in your name. One local number whenever anything needs sorting."
   }
  ],
  "crossLinksHtml": "<ul><li><a href=\"/how-we-rebuilt-our-website/\">How we rebuilt our own website</a> &mdash; the same approach, applied to ourselves, with the before-and-after numbers</li><li><a href=\"/website-rebuild/\">Website rebuilds</a> &mdash; for a trades site that&rsquo;s tired rather than missing</li><li><a href=\"/web-design-hosting/\">Web design &amp; hosting</a> &mdash; the full service this page feeds into</li><li><a href=\"/website-checker/\">Free website checker</a> &mdash; test your current site in under a minute</li><li><a href=\"/website-speed-local-seo/\">Website speed &amp; local SEO</a> &mdash; why a slow site loses local work</li><li><a href=\"/web-designer-disappeared/\">Web designer disappeared?</a> &mdash; if the person who built your site has vanished</li><li><a href=\"/website-held-hostage/\">Website held hostage?</a> &mdash; if a supplier won&rsquo;t hand over your domain or files</li></ul>",
  "crumbName": "Websites for Trades",
  "primaryCta": [
   "Get Honest Help",
   "/contact/"
  ],
  "secondaryCta": [
   "Call 01202 775566",
   "tel:+441202775566"
  ]
 }
]
