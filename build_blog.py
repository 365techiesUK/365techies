# -*- coding: utf-8 -*-
"""IT Advice Hub + blog posts for 365 Techies.
Imports shared chrome/helpers, registers all prior pages, adds the hub + 25 posts, writes everything.
Run: python build_blog.py
"""
import build_pages as bp
from hub_ui import intent_hero
from playbook_tiles_data import PLAYBOOK_HERO_TILES   # 26 Sep 2026: the shared first screen on chosen posts
import build_local      # registers 12 local/customer pages
import build_extra      # registers 9 specialist/trust pages
import games_hub_page   # /games/ - every free game on one page, from games/games.json (4 Oct 2026; hidden until the owner says)
import games_landing    # /play-patience-online-free/ + /play-cribbage-online-free/ - the game pages Google can show, with videos (9 Oct 2026)
import driving_test_page  # /driving-test/ - 365 Driving Test, the coming-soon page: theory, hazard perception, practical explainer (4 Nov 2026)
import fuel_prices_page # /fuel-prices/ - cheapest petrol and diesel, whole UK first (4 Oct 2026; hidden until the owner says)
import games_pcm_mode   # /games/?from=pcm - the launcher fills its window when 365 PC Manager opens it (5 Oct 2026)
import windows_support_checker   # /is-my-windows-still-supported/ - the free Windows 10/11 support checker (11 Oct 2026)
import simplybook_cluster  # SimplyBook integration pillar + 5 firsthand technical guides
import wifi_dashboards      # custom business Wi-Fi/mesh dashboard service page + live demo
import victron_business     # Victron for business: resilience, carbon, HMRC-sourced tax position
import home_dashboards      # next-gen home dashboards: CCTV, power, backups on one screen
import win10_esu_business   # commercial Windows 10 ESU: doubling + cumulative pricing
import ccb_rebuild_case_study  # measured WordPress->static before/after (CCB rebuild)
import beckox_rebuild_case_study  # NAMED manufacturer case study (permission 2026-08-13)
import bournemouth_data     # Bournemouth365 section, page 1 of 5: Friday Fireworks (founding doc in seo-research)
from ps5_emulator_post import PS5_EMULATOR_POST   # IT Advice post: PS5 emulators, real or fake (10 Oct 2026)
import tips_by_email        # /tips-by-email/ + the sign-up box under every article (10 Oct 2026; double opt-in via api/t1-signup.php)
import techies_one_boxes    # Techies One Mail box on the 9 email fix pages it genuinely helps (10 Oct 2026; a write_all page filter)
import ost_to_pst_page_data as _ostpst   # 10 Nov 2026: the free OST to PST box on 4 Outlook data-file pages (a page filter)
_ostpst.register(techies_one_boxes.bp)
import passkey_26h2_pages_data as _pk26   # 16 Nov 2026: a box to the passkey and 26H2 guides on 5 related pages (a page filter)
_pk26.register(techies_one_boxes.bp)
import ce_questions_page_data as _ceq   # 16 Nov 2026: a box to the Cyber Essentials questions guide on 2 related pages (a page filter)
_ceq.register(techies_one_boxes.bp)
import health_check_links   # links to /free-pc-health-check/ on busy pages with none in the article (30 Oct 2026)
import pcm_problem_boxes   # 365 PC Manager boxes on 12 existing problem pages (13 Oct 2026; a write_all page filter)
import techies_one_page     # /techies-one-mail/ - the Techies One Mail product page (10 Oct 2026)
import techies_pdf_page     # /techies-pdf/ - the Techies PDF product page and download (18 Oct 2026)
import tpdf_word_page      # /pdf-to-word-without-uploading/ - PDF to Word on your own PC, with Techies PDF (25 Oct 2026)
import tpdf_howto_pages    # /how-to-sign-a-pdf/, /how-to-merge-pdf-files/, /how-to-make-a-pdf-smaller/ (27 Oct 2026)
import techies_move_page    # /techies-move/ - the Techies Move product page and download (22 Oct 2026)
import techies_move_boxes   # Techies Move box + mentions on the new-computer and backup pages (22 Oct 2026; a write_all page filter)
import video_watch_pages   # /videos/ + one watch page per film (13 Oct 2026: GSC "Video isn't on a watch page")
import email_lives_video    # the 'Where does your email actually live?' explainer film on its six pages (11 Oct 2026; a write_all page filter)
import howto_videos         # the YouTube how-tos (scam email, free up space) on the pages they answer (15 Oct 2026; a write_all page filter)
import ai_pages             # /ai/ section (9 pages, copy in ai_pages_data.py) - GATED: AI_LAUNCH=False means it registers NOTHING until the owner-authorised release commit
from build_pages import (add, graph, crumb, webpage, faqpage, faq_html, cta,
                         hero, SITE, write_all)

def bc3(title):
    return (f'<a href="/">Home</a> <span>/</span> '
            f'<a href="/it-advice/">IT Advice</a> <span>/</span> '
            f'<span aria-current="page">{title}</span>')

def post_crumb(slug, title):
    return {"@type": "BreadcrumbList", "@id": f"{SITE}/{slug}/#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "IT Advice", "item": SITE + "/it-advice/"},
        {"@type": "ListItem", "position": 3, "name": title, "item": f"{SITE}/{slug}/"}]}

def blogposting(slug, title, desc, cat, dt="2026-06-15"):
    return {"@type": "BlogPosting", "@id": f"{SITE}/{slug}/#article",
            "headline": title, "description": desc, "articleSection": cat, "inLanguage": "en-GB",
            "datePublished": dt,
            # A placeholder, stamped at write time from content_dates.json by bp.stamp_lastmod().
            # This was bp.TODAY, so every post claimed it changed on the day the site was built -
            # the same defect fixed in build_pages.webpage() on 5 Sep 2026, in its third home.
            "dateModified": "__LASTMOD__",
            "author": {"@type": "Organization", "name": "365 Techies", "url": SITE + "/"},
            "publisher": {"@id": SITE + "/#business"}, "image": SITE + "/og-image.jpg",
            "mainEntityOfPage": {"@id": f"{SITE}/{slug}/#webpage"}, "url": f"{SITE}/{slug}/"}

CALLOUT = ('<div class="article__callout"><p><strong>Prefer to let us handle it?</strong> '
           'Our monthly IT support plans include this and much more, from &pound;18.25/month per computer — '
           'with a friendly techie on hand whenever you need one. Call <a href="tel:+441202775566">01202 775566</a> '
           'or <a href="/monthly-it-support/">view our plans</a>.</p></div>')


# Guided flows on the two printer guides that live here rather than in the page builder. Steps are the guides' own
# advice, rendered through build_extra's flow engine; the setup guide runs as a sequence, the other as a fix flow.
def _blog_fix_flows():
    import build_extra as _bx
    setup = [
        ("Unbox it, load paper, fit the ink or toner, switch it on", "<p>Unbox it, load some paper and fit the ink or toner, then switch it on. Have your Wi-Fi password handy.</p>", "Done that?"),
        ("Connect it to your Wi-Fi from the printer&rsquo;s screen or app", "<p>Using the printer&rsquo;s own screen or its app, connect it to your home Wi-Fi. Most printers only see the 2.4GHz network, so pick that one if your router shows two.</p>", "Is it on the Wi-Fi?"),
        ("Add it on the PC", '<p>On your PC go to <b>Settings &rarr; Bluetooth &amp; devices &rarr; Printers &amp; scanners</b>, click <b>Add device</b>, and pick your printer from the list.</p><a class="ff-open" href="ms-settings:printers">Open Printers &amp; scanners &#8594;</a>', "Has the PC added it?"),
        ("Let Windows install the maker&rsquo;s app, then print a test page", "<p>If Windows asks to install the maker&rsquo;s app or driver, let it: it unlocks scanning and ink-level features. Print a test page, and set it as your default printer if it is the one you use most.</p>", "Did the test page print?"),
    ]
    fix = [
        ("Move the printer closer to the router, or add a Wi-Fi booster", "<p>A weak Wi-Fi signal is the commonest cause, and printers on the far side of the house are especially prone to dropping out. Bring it nearer the router for a day, or add a booster or mesh node near it.</p>", "Has it stayed online?"),
        ("Update the printer driver", "<p>An out-of-date driver makes Windows lose the printer. Download the current driver or full software package for your exact model from the maker&rsquo;s site, install it and restart.</p>", "Has it stayed online?"),
        ("Set it as the default printer", '<p>If the computer keeps picking a different printer, it looks offline when it is not. In <b>Settings &rarr; Bluetooth &amp; devices &rarr; Printers &amp; scanners</b>, open the printer and choose <b>Set as default</b>.</p><a class="ff-open" href="ms-settings:printers">Open Printers &amp; scanners &#8594;</a>', "Has it stayed online?"),
    ]
    def text(title, steps, slug):
        return (title + ' (365techies.co.uk/' + slug + '/)\n' + "\n".join(str(i + 1) + '. ' + _bx._ff_plain(t, True) + ': ' + _bx._ff_plain(b, True) for i, (t, b, _) in enumerate(steps))
                + '\nStuck? 365 Techies help remotely: 01202 775566 - https://365techies.co.uk/remote-support/').replace('&', '&amp;').replace('<', '&lt;')
    phone = [
        ("Open the Mail or Outlook app and choose Add account", "<p>Open the <b>Mail</b> app (or the <b>Outlook</b> app, which we often recommend) and choose <b>Add account</b>.</p>", "Found Add account?"),
        ("Pick your email type", "<p>Pick your email type: Outlook/Microsoft, Gmail, or &lsquo;Other&rsquo;.</p>", "Picked it?"),
        ("Enter your email address and password", "<p>Enter your email address and password. You usually only need those two.</p>", "Entered them?"),
        ("Approve any two-factor security prompt", '<p>If your account uses <a href="/how-to-set-up-two-factor-authentication/">two-factor authentication</a> (and it should), approve the prompt on your other device.</p>', "Approved it, or no prompt came?"),
        ("Wait for your messages to download, then add a signature if you like", "<p>Give it a moment to download your messages, then add a signature if you like.</p>", "Are your messages showing?"),
    ]
    phone_text = ('Setting up email on a phone - the steps (365techies.co.uk/how-to-set-up-email-on-your-phone/)' + chr(10) + chr(10).join(str(i + 1) + '. ' + _bx._ff_plain(t, True) + ': ' + _bx._ff_plain(b, True) for i, (t, b, _) in enumerate(phone))
                  + chr(10) + 'Stuck? 365 Techies email support: 01202 775566 - https://365techies.co.uk/email-support/').replace('&', '&amp;').replace('<', '&lt;')
    return {
        'how-to-set-up-email-on-your-phone': _bx._fix_flow_section({
            'eyebrow': '// SET IT UP WITH ME &middot; STEP BY STEP', 'h2': 'Set up email on your phone, one step at a time', 'areas': False,
            'lede': 'The steps from this guide, one at a time. Tick each one off and it shows the next. Nothing here leaves your device.',
            'rev_suffix': '', 'os': False, 'count': 5,
            'steps_html': _bx._ff_steps_html(phone, 'Done, next step', 'I am stuck here', seq=True),
            'fixed_html': _bx._ff_fixed_ending('Set up{mins}. Nice work.', 'If your account did not ask for a second check, the two-factor guide linked in step 4 is worth ten minutes: it is what keeps a stolen password from becoming a stolen inbox.', None),
            'stuck_html': _bx._ff_stuck_ending('Won&rsquo;t connect? The password or account type is the usual culprit.', 'We happily set it up for you as part of email support: ring us and we do it together, over the phone or on a visit.', '', ('/email-support/', 'Email support')),
            'steps_text': phone_text,
        }),
        'how-to-set-up-a-printer': _bx._fix_flow_section({
            'eyebrow': '// SET IT UP WITH ME &middot; STEP BY STEP', 'h2': 'Set the printer up, one step at a time',
            'lede': 'The four steps from this guide, one at a time. Tick each one off and it shows the next. Nothing here leaves your device.',
            'rev_suffix': '', 'os': False, 'count': 4,
            'steps_html': _bx._ff_steps_html(setup, 'Done, next step', 'I am stuck here', seq=True),
            'fixed_html': _bx._ff_fixed_ending('Set up{mins}. Nice work.', 'Keep the maker&rsquo;s app: it shows ink levels and makes scanning easy.', 'Rather have it done for you?'),
            'stuck_html': _bx._ff_stuck_ending('Stuck at a step? We set printers up remotely, and it is a quick job.', 'With your permission we connect to your screen and finish the set-up with you.'),
            'steps_text': text('Setting up a printer - the steps', setup, 'how-to-set-up-a-printer'),
        }),
        'why-does-my-printer-keep-disconnecting': _bx._fix_flow_section({
            'eyebrow': '// FIX IT WITH ME &middot; STEP BY STEP', 'h2': 'Stop it dropping off, one step at a time',
            'lede': 'The fixes from this guide, cheapest effort first. Tell it what happened and it shows the next step. Nothing here leaves your device.',
            'rev_suffix': '', 'os': False, 'count': 3,
            'steps_html': _bx._ff_steps_html(fix, 'Yes, sorted', 'Not yet'),
            'fixed_html': _bx._ff_fixed_ending('Sorted{mins}. Nice work.', 'If it drops again after a router change, the Wi-Fi guides linked below cover mesh systems, band steering and fixed addresses.', 'Rather have it looked after?'),
            'stuck_html': _bx._ff_stuck_ending('Still dropping off after all three steps? That is a remote job.', 'With your permission we connect to your screen, pin the printer&rsquo;s address and sort the driver in one session.'),
            'steps_text': text('Printer keeps disconnecting - the fix order', fix, 'why-does-my-printer-keep-disconnecting'),
        }),
    }
BLOG_FIX_FLOWS = _blog_fix_flows()

def make_post(slug, cat, title, lede, body, points, related, faqs=None, dt="2026-06-15", dt_pretty="June 2026"):
    if slug in BLOG_FIX_FLOWS: body = body + BLOG_FIX_FLOWS[slug]
    _an = bp.apple_notice_inner(slug)   # Outlook articles: 'Windows PCs only' callout after the first paragraph
    if _an and '</p>' in body: body = body.replace('</p>', '</p>' + _an, 1)
    desc = lede
    points_html = "\n".join(f"          <li>{p}</li>" for p in points)
    related_html = "\n".join(f'          <a href="{h}">{l}</a>' for l, h in related)
    nodes = [post_crumb(slug, title), webpage(slug, title, desc), blogposting(slug, title, desc, cat, dt)]
    if title.lower().startswith("how to"):
        nodes.append({"@type": "HowTo", "@id": f"{SITE}/{slug}/#howto", "name": title, "description": desc,
                      "step": [{"@type": "HowToStep", "position": i + 1, "name": p, "text": p}
                               for i, p in enumerate(points)]})
    if faqs:
        nodes.append(faqpage(slug, faqs))
    content = "\n".join([
      (intent_hero(bc3(title), f"// {cat.upper()}", title, lede,
                   ("Call 01202 775566", "tel:+441202775566"), ("Fix it with me", "#fixflow"), PLAYBOOK_HERO_TILES[slug])
       if slug in PLAYBOOK_HERO_TILES and slug in BLOG_FIX_FLOWS else
       hero(bc3(title), f"// {cat.upper()}", title, lede,
           cta1=("Read more advice", "/it-advice/"), cta2=("See Plans &amp; Prices", "/monthly-it-support/"), byline=False)),
      f'''    <section class="section" aria-label="Article">
      <article class="article">
        <p class="mono" style="color:var(--muted);font-size:.8rem;margin:0 0 1.6rem">Published {dt_pretty} &middot; {cat} &middot; by the <a href="/meet-the-team/" style="color:var(--cyan)">365 Techies team</a> &mdash; Microsoft Partners &amp; Dell specialists, looking after Dorset since 1995</p>
{body}
        <h2>Key points</h2>
        <ul>
{points_html}
        </ul>
        {CALLOUT}
      </article>
      <div class="related">
        <p class="related__head">Related advice and services</p>
        <div class="related__links">
{related_html}
        </div>
      </div>
    </section>''',
      tips_by_email.BOX,   # 10 Oct 2026: tips by email - stripped from the content hash, so adding it re-dates nothing
      faq_html(faqs) if faqs else "",
      # learning funnel: home-audience advice readers are exactly who the free courses serve
      bp.COURSES_BAND if cat in ("Home Users", "Windows") else "",
      cta("Reliable IT support, every month",
          "Stop firefighting tech problems. Get friendly monthly IT support for your home or business across Dorset.",
          primary=("See Plans &amp; Prices", "/monthly-it-support/"), secondary=("Call 01202 775566", "tel:+441202775566")),
    ])
    def schema(s, _nodes=nodes):
        return graph(_nodes)
    add(slug=slug, title=f"{title} | 365 Techies", desc=desc, og_title=title, schema=schema, content=content)

CATS = ["Monthly Support", "Home Users", "Business IT", "Microsoft 365", "Windows"]
from refurb_pillar_data import PILLAR_LEDE, PILLAR_BODY, PILLAR_POINTS, PILLAR_FAQS

POSTS = [
 # ---------------- Refurbished / buying advice ----------------
 dict(slug="are-refurbished-laptops-any-good", cat="Home Users",
   title="Are Refurbished Laptops Any Good?",
   lede=PILLAR_LEDE, body=PILLAR_BODY, points=PILLAR_POINTS,
   related=[("Refurbished Dell Laptops &amp; PCs","/dell-hardware/"),("Refurbished vs New Laptop","/refurbished-vs-new-laptop/"),("Is It Safe to Buy Refurbished?","/is-it-safe-to-buy-a-refurbished-laptop/"),("Refurbished Laptops in Dorset","/refurbished-laptops-dorset/"),("How to Choose a Laptop","/how-to-choose-a-laptop/")],
   faqs=PILLAR_FAQS),
 dict(slug="refurbished-vs-new-laptop", cat="Home Users",
   title="Refurbished vs New Laptop: Which Should You Buy?",
   lede="Should you save money with a refurbished laptop, or pay more for new? Here is an honest, plain-English comparison — on price, reliability, warranty and even the planet — to help you decide.",
   body="<p>Both can be the right answer &mdash; it depends on what you need and what you value. Here is how refurbished business-grade machines stack up against buying new.</p><h2>Price</h2><p>The obvious one. A professionally refurbished business Dell typically costs <strong>around 30&ndash;50% less</strong> than an equivalent new machine &mdash; or, for the same money, gets you a far better-built computer than a new budget model.</p><h2>Reliability &amp; build</h2><p>A new budget laptop is often built down to a price in plastic. A refurbished <strong>business-grade</strong> Dell Latitude or OptiPlex was built for offices that cannot afford downtime &mdash; tougher materials, better components, stronger security, and designed to be serviced. With a fresh SSD fitted, a good refurbished business machine frequently outlasts a new budget one.</p><h2>Warranty &amp; peace of mind</h2><p>New machines come with a manufacturer&rsquo;s warranty &mdash; but a good refurbished seller can match it. Ours come with <strong>any remaining Dell warranty where applicable</strong>, <strong>our own 5-year guarantee on a 365 support plan</strong>, and a 5-year guarantee on the new Samsung Pro SSD, plus a full repair service. You are covered by the Consumer Rights Act either way when you buy from a UK business.</p><h2>The planet</h2><p>Most of a computer&rsquo;s carbon footprint comes from <em>making</em> it. An independent Cranfield University study found a professionally remanufactured laptop produced only about <strong>6% of the carbon</strong> of building a new one &mdash; so refurbished is much kinder to the environment, in a country that is the second-worst in the world for e-waste per person.</p><h2>When new makes more sense</h2><p>If you need the very latest processor for serious gaming, 3D or heavy video work, or you want a specific brand-new model with the longest possible life ahead of it, new can be the better call. For everyday home and small-business use, refurbished business-grade usually wins on value.</p><h2>The verdict</h2><p>For most people, a refurbished business Dell &mdash; tested, with a new SSD, a real warranty and local support &mdash; is the smart-money choice. <a href=\"/dell-hardware/\">See our refurbished Dell range</a>, or tell us what you need and we&rsquo;ll match you one.</p>",
   points=["Refurbished business Dell is typically ~30&ndash;50% less than new","Business-grade build often outlasts a new budget machine","Our refurbished machines come with strong warranties and a new SSD","Refurbished is far greener &mdash; one study put a remanufactured laptop at about 6% of the carbon of new","New still suits the latest-gen gaming and video needs"],
   related=[("Refurbished Dell Laptops &amp; PCs","/dell-hardware/"),("Are Refurbished Laptops Any Good?","/are-refurbished-laptops-any-good/"),("Is It Safe to Buy Refurbished?","/is-it-safe-to-buy-a-refurbished-laptop/"),("Refurbished Laptops in Dorset","/refurbished-laptops-dorset/"),("Our Sustainability","/sustainability/")],
   faqs=[
     ("Is refurbished much cheaper than new?","Yes &mdash; typically around 30&ndash;50% less for an equivalent machine, or a much better-built computer for the same budget."),
     ("Will a refurbished laptop feel slow compared to new?","Not for everyday use. We fit a new Samsung Pro SSD, which is the single biggest thing that makes a computer feel fast and responsive."),
     ("Is the warranty as good as buying new?","It can be better. Ours include any remaining Dell warranty where applicable plus our own 5-year guarantee on a 365 support plan, and you keep your Consumer Rights Act protection as a UK buyer."),
     ("Should I buy a new or refurbished laptop?","For everyday use &mdash; email, web, photos, banking and office work &mdash; a professionally refurbished business Dell is usually the smarter buy, typically costing around 30&ndash;50% less than an equivalent new machine while being far better built than a new budget model. New tends to win only if you need the very latest processor for serious gaming or heavy video editing. Bear in mind a refurbished machine usually runs a slightly earlier processor generation and battery life varies with age, but for normal day-to-day use that makes no real difference."),
     ("Are refurbished laptops worth it?","Yes, for most people they are excellent value. A refurbished business-grade Dell was built for offices that could not afford downtime &mdash; Dell Latitude laptops are even tested to military-standard (MIL-STD) durability methods &mdash; so with a brand-new Samsung Pro SSD fitted it often outlasts a new budget laptop, at a lower price and with far less impact on the planet. The honest trade-offs are a slightly older processor generation and variable battery age, plus limited stock of any one model, so it is worth telling us what you need so we can match you the right one."),
   ]),
 dict(slug="is-it-safe-to-buy-a-refurbished-laptop", cat="Home Users",
   title="Is It Safe to Buy a Refurbished Laptop?",
   lede="Worried a refurbished laptop might be a risk? It is a fair question. Here is the honest answer — the real risks to avoid, and how to buy one safely with complete peace of mind.",
   body="<p>Buying refurbished is safe &mdash; <strong>as long as you buy from the right place</strong>. The risk is not refurbishment itself; it is who you buy from. Here is how to stay safe.</p><h2>The real risks (and they are avoidable)</h2><p>The problems people run into tend to come from untrustworthy sellers, not from refurbished machines as such: an untested computer with a hidden fault, a worn-out battery, unlicensed Windows, a warranty already void &mdash; or the previous owner&rsquo;s data left on the drive. A suspiciously cheap machine on a marketplace, from a seller who vanishes after payment, is where things go wrong.</p><h2>How to buy one safely</h2><p>Buy from a reputable, established seller you can actually contact. Look for machines that are <strong>fully tested</strong>, <strong>securely wiped</strong> with a clean copy of Windows, clearly graded for condition, and covered by a <strong>real warranty</strong>. Buying from a UK business also gives you <strong>Consumer Rights Act</strong> protection &mdash; including a 30-day right to reject if something is faulty &mdash; which you simply do not get buying privately.</p><h2>What about my data &mdash; and my old machine?</h2><p>A proper refurbisher securely erases all previous data before resale. And when you upgrade, we can move your files across to your new Dell, then <strong>securely wipe and responsibly recycle your old machine</strong>, with a certificate. See our <a href=\"/secure-it-disposal/\">secure IT disposal</a> service.</p><h2>Buying safely from 365 Techies</h2><p>We have refurbished Dell business machines for <strong>25 years</strong>. Every one is fully tested, fitted with a <strong>brand-new Samsung Pro SSD</strong>, securely wiped, graded A, B or C, and backed by <strong>any remaining Dell warranty where applicable, our own 5-year guarantee on a 365 support plan and a full repair service</strong> &mdash; set up and supported by real local people you can phone or visit. <a href=\"/dell-hardware/\">See our refurbished Dell laptops &amp; PCs</a>.</p>",
   points=["Refurbished is safe &mdash; the risk is who you buy from","Avoid untested marketplace bargains with no recourse","Buy tested, wiped, graded and warrantied, from a real UK business","The Consumer Rights Act protects you as a UK buyer","A good refurbisher wipes data &mdash; and can recycle your old machine"],
   related=[("Refurbished Dell Laptops &amp; PCs","/dell-hardware/"),("Secure IT Disposal","/secure-it-disposal/"),("Are Refurbished Laptops Any Good?","/are-refurbished-laptops-any-good/"),("Refurbished Laptops in Dorset","/refurbished-laptops-dorset/")],
   faqs=[
     ("Is it safe data-wise to buy a used laptop?","Yes &mdash; a professional refurbisher securely erases all previous data and installs a clean copy of Windows before resale, so there is nothing of the old owner&rsquo;s left on it."),
     ("What if it goes wrong after I buy it?","From us you are covered by any remaining Dell warranty where applicable, our own 5-year guarantee on a 365 support plan and a full repair service &mdash; and as a UK buyer, by the Consumer Rights Act. You always have someone local to call."),
     ("Are marketplace refurbished laptops safe?","They can be hit-and-miss &mdash; often untested, with no real warranty or recourse. Buying from an established local firm removes that gamble."),
     ("How reliable are refurbished laptops, and how long will one last?","A professionally refurbished business Dell is very reliable &mdash; it was engineered for demanding office use, and every one we sell is fitted with a brand-new Samsung Pro SSD carrying a 5-year guarantee. Dell Latitude laptops are also tested to military-standard (MIL-STD) durability methods. With sensible care there is no reason it should not give you many years of dependable everyday service; the main variable is battery life, which naturally differs with age."),
     ("What should I check before buying a refurbished laptop?","Buy from an established UK seller you can actually phone or visit, and make sure the machine is fully tested, securely wiped and given a clean, licensed copy of Windows, clearly graded for cosmetic condition, and covered by a real warranty. It is also worth checking it has an SSD and enough memory for what you need. Buying from a UK business gives you Consumer Rights Act protection, including a 30-day right to reject a faulty item &mdash; something you do not get buying privately."),
   ]),
 # ---------------- Monthly Support ----------------
 dict(slug="why-monthly-it-support-beats-per-repair", cat="Monthly Support",
   title="Why Monthly IT Support Beats Paying Per Repair",
   lede="Paying per repair feels cheaper — until something breaks at the worst possible moment. Here is why a monthly IT support plan usually works out better value, and far less stressful.",
   body="<p>When you only call for help after something goes wrong, you are always on the back foot. The problem is urgent, the fix is reactive, and the bill is unpredictable. Monthly IT support flips that around.</p><h2>Prevention costs less than cure</h2><p>Most serious IT problems give warning signs — a failing drive, missed updates, a creeping virus. With regular maintenance we catch these early, before they turn into expensive emergencies or lost data.</p><h2>Predictable cost, faster help</h2><p>A monthly plan means one known cost instead of nasty surprises, and subscribers jump the queue for support. You also stop paying the hidden price of downtime, lost work and stress.</p>",
   points=["Problems are caught early, before they cost you","No surprise call-out fees or hourly bills","Priority response for subscribers","Devices last longer with regular care"],
   related=[("Monthly IT Support","/monthly-it-support/"),("Home Support Plans","/home-it-support-plans/"),("Business Support Plans","/business-it-support-plans/")]),
 dict(slug="break-fix-vs-monthly-vs-in-house-it-support", cat="Monthly Support",
   title="Break-Fix vs Monthly vs In-House IT Support",
   lede="Should you pay per problem, take out a monthly plan, or hire someone in-house? Here is a plain-English comparison of the three ways to get IT support — and who each one suits.",
   body="<p>There are really only three ways to get IT support: call someone when things break (break-fix), pay a fixed monthly fee for ongoing cover (managed/monthly support), or employ your own IT person (in-house). Each has its place &mdash; the trick is matching the model to your situation.</p><h2>Break-fix (pay per problem)</h2><p>You only pay when something goes wrong. It feels cheap, but it is reactive: help is slower, costs are unpredictable, and nothing is being done to prevent the next problem. It can suit a single home computer you rarely rely on &mdash; but for anything important, one bad week can cost more than a year of cover.</p><h2>Monthly IT support (managed)</h2><p>A fixed monthly fee covers unlimited support plus the proactive work that stops problems happening &mdash; maintenance, updates, security and backups. Costs are predictable, help is prioritised, and someone is genuinely looking after your technology. For most homes and small businesses this is the sweet spot on cost and peace of mind.</p><h2>In-house IT</h2><p>Hiring your own IT staff gives you someone on-site full time, but it is expensive (salary, holiday, training, cover) and one person can rarely cover every skill. It only starts to make sense for larger organisations &mdash; and even then, many pair an in-house person with an outside team like us.</p><h2>So which should you choose?</h2><p>If you rely on your tech at all, monthly support almost always wins on value and stress. Break-fix suits the occasional, non-critical fix; in-house suits larger teams with constant, complex needs. Still unsure? Our <a href=\"/plan-finder/\">Plan Finder</a> and free <a href=\"/it-health-check-tool/\">IT Health Check</a> will point you the right way.</p>",
   points=["Break-fix is cheapest upfront but reactive and unpredictable","Monthly support adds prevention, priority and a fixed cost","In-house only pays off for larger teams","For most homes and small businesses, monthly support is best value"],
   related=[("Monthly IT Support","/monthly-it-support/"),("Pricing &amp; Plans","/pricing/"),("Get a Quick Quote","/quick-quote/"),("Business IT Support","/business-it-support-subscriptions/")],
   faqs=[
     ("Is monthly IT support more expensive than break-fix?","On paper the monthly fee looks like more, but it includes prevention and unlimited help. Break-fix often costs more overall once you add up emergency call-outs, downtime and lost data."),
     ("When does in-house IT make sense?","Usually once you have enough users and complexity to keep someone busy full time &mdash; often 30+ staff. Below that, monthly support gives you a whole team for less than one salary."),
     ("Can I start with break-fix and switch later?","Absolutely. Many customers call us for a one-off fix, then move onto a plan to avoid the next emergency. Switching is easy and there are no long contracts."),
   ]),
 # ---------------- Home Users ----------------
 dict(slug="why-is-my-computer-slow", cat="Home Users",
   title="Why Is My Computer Running Slowly?",
   lede="A slow computer is one of the most common frustrations we fix. Here are the usual causes — and what you can do about them.",
   body="<p>Computers slow down for all sorts of reasons, and it is rarely a sign you need a new one. Most slowdowns are fixable.</p><h2>The usual suspects</h2><p>Too many programs starting up, a full hard drive, pending updates, a tired hard disk, or background malware are the most common culprits. A traditional hard drive is often the biggest bottleneck — upgrading to an SSD can make an old laptop feel new.</p><h2>What you can try first</h2><p>Restart properly, install pending updates, uninstall programs you no longer use, and run a full antivirus scan. If it is still sluggish, it is worth having it checked.</p>",
   points=["Reduce startup programs and free up disk space","Install pending Windows and app updates","An SSD upgrade transforms older machines","Rule out viruses with a full scan"],
   related=[("Stop programs starting with Windows","/stop-programs-starting-with-windows/"),("Computer Repairs","/computer-repairs/"),("Windows 11 Support","/windows-11-support/"),("How to know if your computer has a virus","/how-to-know-if-computer-has-virus/")]),
 dict(slug="how-to-stay-safe-from-online-scams", cat="Home Users",
   title="How to Stay Safe From Online Scams",
   lede="Online scams are more convincing than ever. Here is how to spot them and protect yourself, your money and your accounts.",
   body="<p>Scammers rely on urgency and fear — a fake delivery, a bank alert, a too-good-to-be-true offer. The best defence is to slow down and check.</p><h2>The warning signs</h2><p>Unexpected messages, pressure to act now, requests for passwords or payment, slightly wrong web addresses, and poor spelling are all red flags. Banks and genuine companies never ask for your full password or PIN.</p><h2>Simple habits that protect you</h2><p>Never click links in unexpected messages — go to the website directly. Use strong, unique passwords and turn on two-factor authentication. And if you are ever unsure, ask before you click.</p>",
   points=["Be suspicious of urgency and unexpected messages","Never share full passwords, PINs or codes","Go to websites directly, not via links","Turn on two-factor authentication"],
   related=[("Cybersecurity","/cybersecurity-support/"),("How to keep your home computer secure","/how-to-keep-home-computer-secure/"),("Home IT Support","/home-it-support-subscriptions/")]),
 dict(slug="how-to-know-if-computer-has-virus", cat="Home Users",
   title="How to Know If Your Computer Has a Virus",
   lede="Worried your computer might be infected? Here are the tell-tale signs of a virus or malware, and what to do next.",
   body="<p>Modern malware often tries to stay hidden, but it usually leaves clues. Spotting them early limits the damage.</p><h2>Common symptoms</h2><p>Sudden slowness, pop-ups and adverts, programs you did not install, your browser homepage changing, files you cannot open, or friends receiving odd messages from you can all point to an infection.</p><h2>What to do</h2><p>Disconnect from the internet, avoid logging into banking, and run a full antivirus scan. If anything looks serious — especially ransomware demanding payment — get expert help straight away rather than risking your data.</p>",
   points=["Watch for pop-ups, slowness and strange programs","Disconnect and avoid logging into sensitive accounts","Run a full antivirus scan","Get help fast if you suspect ransomware"],
   related=[("Cybersecurity","/cybersecurity-support/"),("Computer Repairs","/computer-repairs/"),("Backup and Recovery","/backup-support/")]),
 dict(slug="why-does-my-printer-keep-disconnecting", cat="Home Users",
   title="Why Does My Printer Keep Disconnecting?",
   lede="Few things are as annoying as a printer that drops offline just when you need it. Here is why it happens and how to fix it for good.",
   body="<p>Most printer disconnections come down to the wireless connection or the way the printer talks to your computer — not a broken printer.</p><h2>Common causes</h2><p>A weak Wi-Fi signal, the printer going to sleep, an out-of-date driver, or the computer picking the wrong printer all cause the dreaded offline status. Printers on the far side of the house are especially prone to dropping out.</p><h2>How to fix it</h2><p>Move the printer closer to the router or add a Wi-Fi booster, update the printer driver, and set it as the default. For a permanent fix, we can configure reliable wireless printing across all your devices.</p>",
   points=['Weak Wi-Fi is a common cause',"Keep printer drivers up to date","Set the correct default printer","We can set up reliable wireless printing"],
   related=[("Printer Support","/printer-support/"),("Wi-Fi Support","/wifi-support/"),("Home IT Support","/home-it-support-subscriptions/"),("Printer says the WiFi password is incorrect","/printer-says-wifi-password-incorrect/")]),
 dict(slug="how-to-keep-home-computer-secure", cat="Home Users",
   title="How to Keep Your Home Computer Secure",
   lede="You do not need to be a tech expert to keep your home computer safe. These simple habits cover the vast majority of risks.",
   body="<p>Good security at home is mostly about a few sensible habits, kept up consistently — not expensive software.</p><h2>The essentials</h2><p>Keep Windows and your apps updated, run reputable antivirus, use strong and unique passwords with a password manager, and turn on two-factor authentication for important accounts like email and banking.</p><h2>Do not forget backups</h2><p>Security is not just about keeping threats out — it is about recovering if the worst happens. Regular, tested backups mean ransomware or a failed drive never costs you your photos and documents.</p>",
   points=["Keep Windows and apps updated","Use strong, unique passwords and a password manager","Turn on two-factor authentication","Back up your important files regularly"],
   related=[("Cybersecurity","/cybersecurity-support/"),("Backup and Recovery","/backup-support/"),("How to stay safe from online scams","/how-to-stay-safe-from-online-scams/")]),
 # ---------------- Business IT ----------------
 dict(slug="how-to-protect-your-business-email", cat="Business IT",
   title="How to Protect Your Business Email",
   lede="Email is the front door to your business — and the number one target for attackers. Here is how to lock it down.",
   body="<p>Business email accounts hold the keys to everything, which is why securing them is the single most valuable thing most businesses can do.</p><h2>Start with the fundamentals</h2><p>Turn on multi-factor authentication for every account, use strong unique passwords, and switch on the phishing and spam protection built into Microsoft 365.</p><h2>Watch for impersonation</h2><p>Many attacks pretend to be the boss or a supplier asking for payment or details. Train staff to verify unusual requests, and consider rules that flag external or spoofed messages.</p>",
   points=["Enable multi-factor authentication everywhere","Use strong, unique passwords","Switch on Microsoft 365 phishing protection","Verify unusual payment or detail requests"],
   related=[("Microsoft 365 Support","/microsoft-365-support/"),("Email Support","/email-support/"),("Cybersecurity","/cybersecurity-support/")]),
 dict(slug="what-to-do-when-an-employee-leaves", cat="Business IT",
   # 13 Sep 2026 (SEO audit item 5): rewritten from a 277-word stub into the checklist itself.
   title="What to Do When an Employee Leaves Your Business",
   lede="When someone leaves, their access does not switch itself off. The leaver checklist we work through, in the order that keeps the business secure without losing their email or files.",
   body="<p>It is easy to handle a leaver&rsquo;s keys and laptop and forget the part that matters more: the accounts. A former employee who can still read the company mailbox, or an attacker who takes over an account nobody is watching, is one of the most common ways a small firm gets hurt. This is the order we do it in.</p><h2>On their last day</h2><ol><li><strong>Block sign-in.</strong> In the Microsoft 365 admin centre, block the user and reset their password; that alone stops new sign-ins. Then revoke their existing sessions from Microsoft Entra so an already-open Outlook or phone is signed out too, and remove the MFA methods registered to their personal phone.</li><li><strong>Take the devices back, or wipe them.</strong> Collect the laptop and phone. If a device is not coming back and it is managed with Intune, wipe it remotely; if it is not managed, at least remove the work account from it and change any saved passwords it held.</li><li><strong>Change what they knew.</strong> The Wi-Fi password, the shared inbox password, the alarm code, the banking and supplier logins that live on a sticky note. Anything shared is now theirs too.</li></ol><h2>In the first week</h2><ol start=\"4\"><li><strong>Keep the mailbox without keeping the licence.</strong> Convert their mailbox to a shared mailbox before you remove the licence: it stays readable by whoever you choose, keeps receiving mail, and costs nothing while it is under 50 GB. Set an automatic reply telling senders who to contact now, and forward anything important to their successor.</li><li><strong>Save their files.</strong> Their OneDrive is kept for 30 days after the account is deleted and then removed. Give a manager access, move what the business needs into a shared SharePoint library, and download anything you are unsure about.</li><li><strong>Remove them everywhere else.</strong> Teams and groups, shared mailboxes, the accounts software (Xero, Sage, QuickBooks), the website and social media, the bank&rsquo;s online portal, any supplier portals in their name. Reassign anything they owned: a Teams channel, a SharePoint site, a recurring meeting, a company phone number.</li><li><strong>Free the licence.</strong> Once the mailbox is shared and the files are moved, remove the Microsoft 365 licence so you stop paying for it, and reassign it to their replacement.</li></ol><h2>If they left on bad terms</h2><p>Do the last-day steps before the conversation, not after it, and check their sent items and any inbox rules for forwarding to a personal address. If you suspect data has already gone, stop and take advice before deleting anything, because the account may be evidence.</p><h2>If they were the only admin</h2><p>That is the emergency version. A departing owner, director or IT-minded employee who was the only Global Administrator can leave the business unable to add users or recover anything. We have written up <a href=\"/transfer-microsoft-365-when-owner-leaves/\">the handover when Microsoft 365 is in a leaver&rsquo;s name</a> and <a href=\"/employee-left-dont-know-computer-password/\">getting into a leaver&rsquo;s locked computer</a>, both of which we can do with you.</p>",
   points=["Block sign-in, reset the password and revoke sessions on the last day","Convert the mailbox to a shared mailbox before removing the licence","OneDrive is kept 30 days after deletion: move what you need first","Change every shared password and remove them from every other system","Never leave the business with a single admin"],
   related=[("Transfer Microsoft 365 when the owner leaves","/transfer-microsoft-365-when-owner-leaves/"),("Employee left, no computer password","/employee-left-dont-know-computer-password/"),("New Employee Laptop Setup","/new-employee-laptop-setup/"),("How to secure your Microsoft 365 account","/how-to-secure-your-microsoft-365-account/"),("Business IT Support","/business-it-support-subscriptions/")],
   faqs=[
     ("Can we keep a leaver&rsquo;s emails without paying for their licence?","Yes. Convert the mailbox to a shared mailbox first, then remove the licence. Shared mailboxes up to 50 GB need no licence, and the people you choose can read and reply from it."),
     ("How long do we have before their files disappear?","By default 30 days after the account is deleted, for both the mailbox and OneDrive. Blocking sign-in does not start that clock; deleting the account does, so block first and delete later."),
     ("Should we delete the account or just block it?","Block it on the day, then tidy up over the following week and delete it once the mailbox is shared and the files are moved. Deleting first is how businesses lose data."),
     ("Can you do all this for us?","Yes. Ring 01202 775566, ideally before the person&rsquo;s last day; for a Windows-based business it is a short remote job."),
   ]),
 # ---------------- Microsoft 365 ----------------
 dict(slug="common-outlook-problems-and-fixes", cat="Microsoft 365",
   title="Common Outlook Problems and How to Fix Them",
   lede="Outlook is brilliant when it works — and maddening when it does not. Here are the most common Outlook problems and how to fix them.",
   body="<p>Most Outlook issues fall into a few familiar categories, and most are quick to resolve once you know where to look.</p><h2>Not sending or receiving</h2><p>This is usually a connection, password or large-attachment issue. Check you are online, that your password has not changed, and that your mailbox is not full.</p><h2>Crashing, freezing or slow</h2><p>An oversized mailbox, a faulty add-in or a corrupted profile are the usual causes. Archiving old mail, disabling add-ins or rebuilding the profile normally sorts it.</p>",
   points=["Send/receive errors are often password or connection issues","Keep your mailbox from getting too full","Disable faulty add-ins if Outlook crashes","A profile rebuild fixes many stubborn problems"],
   related=[("Email Support","/email-support/"),("Microsoft 365 Support","/microsoft-365-support/"),("How to secure your Microsoft 365 account","/how-to-secure-your-microsoft-365-account/")]),
 dict(slug="how-to-secure-your-microsoft-365-account", cat="Microsoft 365",
   # 13 Sep 2026 (SEO audit item 5): rewritten from a 264-word stub. Fifteen pages link here; it is the natural
   # home for the intent, so it earns its place with the settings in the order they get applied.
   title="How to Secure Your Microsoft 365 Account",
   lede="Microsoft 365 holds your email, files and contacts, so one stolen password exposes the lot. The settings that actually stop account takeovers, in order.",
   body="<p>Many Microsoft 365 break-ins start the same way: a phishing email, a password typed into a fake sign-in page, and an attacker reading the mailbox for weeks before anyone notices. The good news is that the settings that stop it are mostly free and take an afternoon. Here they are in the order we apply them.</p><h2>1. Multi-factor authentication for everyone, admins first</h2><p>MFA is the single control that matters most: a stolen password on its own is no longer enough. In a small tenant the quickest route is <strong>Security defaults</strong> (Microsoft Entra admin centre, Properties, Manage security defaults), which makes every user register for MFA and blocks the old sign-in methods attackers rely on. Business Premium tenants can use Conditional Access instead for finer control. Use the Microsoft Authenticator app rather than text messages, and cover every admin account before anyone else. Microsoft has been phasing in mandatory MFA for its admin portals since late 2024, so an admin without it will be made to set it up sooner or later anyway.</p><h2>2. Separate admin accounts, and a second admin</h2><p>Nobody should read email from a Global Administrator account. Give the owner a normal licensed account for daily work and a separate, unlicensed admin account used only for admin tasks. Then make sure there are at least two admins, because a single admin who loses their phone is a lockout that can take Microsoft weeks to undo. We see it often enough to have written up <a href=\"/locked-out-microsoft-365-admin-account/\">what happens when the only admin is locked out</a>.</p><h2>3. Hunt for forwarding rules and rogue apps</h2><p>An attacker who has been in a mailbox usually leaves something behind: an inbox rule that forwards everything to an outside address, or one that deletes messages containing the word &ldquo;invoice&rdquo; so the real owner never sees the replies. Check every mailbox&rsquo;s rules (Outlook, Settings, Rules) and block automatic forwarding to external addresses for the whole tenant in the Defender portal&rsquo;s outbound spam policy. While you are there, review Enterprise applications in Entra for anything users have granted access to that you do not recognise, and remove it.</p><h2>4. Turn on the protection you already pay for</h2><p>Every business plan includes Exchange Online Protection; Business Premium adds Defender for Office 365 with Safe Links, Safe Attachments and impersonation protection. Switch on the <strong>preset security policies</strong> (Standard is right for most small businesses) rather than tuning dozens of settings by hand, and add your own domain and your directors&rsquo; names to the impersonation lists so a lookalike &ldquo;from the boss&rdquo; email is flagged.</p><h2>5. Watch the sign-ins, and clear out leavers</h2><p>The sign-in logs in Entra show where each account has been used from. A sign-in from a country nobody in the business has visited is the earliest warning you will get. Check them monthly, or ask us to. And when someone leaves, block their sign-in the same day: <a href=\"/what-to-do-when-an-employee-leaves/\">our leaver checklist</a> covers the rest, including keeping their mailbox without keeping a licence.</p><h2>6. Back up what Microsoft does not</h2><p>None of the above brings back a mailbox that a leaver emptied, or files that ransomware encrypted through a synced OneDrive folder. Microsoft&rsquo;s retention is limited and time-bound; <a href=\"/microsoft-365-backup-do-you-need-it/\">whether you need a separate Microsoft 365 backup</a> is its own question, and for most businesses the answer is yes.</p>",
   points=["MFA for every account, admins first, with the Authenticator app","Separate admin accounts, and never only one admin","Check inbox rules and block external auto-forwarding","Turn on the preset security policies you already pay for","Review sign-in logs monthly and block leavers the same day","Retention is not backup: decide on a Microsoft 365 backup"],
   related=[("Microsoft 365 Support","/microsoft-365-support/"),("Locked out of the Microsoft 365 admin account","/locked-out-microsoft-365-admin-account/"),("What to do when an employee leaves","/what-to-do-when-an-employee-leaves/"),("How to protect your business email","/how-to-protect-your-business-email/"),("Cybersecurity","/cybersecurity-support/")],
   faqs=[
     ("Is Security defaults enough for a small business?","For most businesses with under twenty people, yes: it makes everyone register for MFA and blocks the old sign-in methods. Conditional Access, included in Business Premium, adds rules such as blocking sign-ins from outside the UK."),
     ("Do we need Business Premium for this?","No. MFA, admin separation, forwarding checks and sign-in logs are in every plan. Business Premium adds Defender for Office 365, device management with Intune and Conditional Access, which is why we recommend it for most businesses that hold customer data."),
     ("Someone has been in our mailbox. What now?","Reset the password, revoke all sessions from Entra, remove any MFA methods you do not recognise, delete the forwarding rules, then check what was sent and who was emailed from the account. Ring 01202 775566 and we will walk through it with you."),
     ("Will MFA annoy staff?","Less than people fear. Once set up, a trusted computer is rarely asked again; most staff see a prompt when they change device or location, not every morning."),
   ]),
 dict(slug="onedrive-sharepoint-teams-explained", cat="Microsoft 365",
   title="OneDrive, SharePoint and Teams Explained",
   lede="OneDrive, SharePoint and Teams overlap enough to be confusing. Here is a plain-English guide to what each is for.",
   body="<p>These three Microsoft 365 tools work together, but each has a clear job once you know the difference.</p><h2>OneDrive vs SharePoint</h2><p>OneDrive is your personal work drive — files only you need. SharePoint is shared team storage — documents the whole team or business works on. Saving shared files in SharePoint, not personal OneDrive, avoids losing access when someone leaves.</p><h2>Where Teams fits</h2><p>Teams is the front door for chat, calls and meetings — and it actually stores its shared files in SharePoint behind the scenes. Used well together, they keep your team organised and your files in the right place.</p>",
   points=["OneDrive = your personal work files","SharePoint = shared team and business files","Teams = chat, calls and meetings","Keep shared files in SharePoint, not personal OneDrive"],
   related=[("Microsoft 365 Support","/microsoft-365-support/"),("Business IT Support","/business-it-support-subscriptions/"),("Microsoft 365 Backup: do you need it?","/microsoft-365-backup-do-you-need-it/")]),
 dict(slug="microsoft-365-backup-do-you-need-it", cat="Microsoft 365",
   # 13 Sep 2026 (SEO audit item 5): rewritten from a 289-word stub. Fourteen OneDrive and Office pages link here.
   title="Microsoft 365 Backup: Do You Need It?",
   lede="Microsoft keeps the service running. Keeping your data is your job. What Microsoft 365 holds by default, for how long, and when you need a separate backup.",
   body="<p>It is a common and expensive assumption that everything in Microsoft 365 is backed up because it lives in the cloud. Microsoft&rsquo;s own terms put it plainly: they run the platform and keep it available, and you are responsible for your data. There is a safety net, but it is short and it has gaps.</p><h2>What Microsoft keeps for you by default</h2><ul><li><strong>Email:</strong> a deleted message goes to Deleted Items, and once emptied from there it is recoverable for 14 days by default, which an admin can raise to 30. After that it is gone.</li><li><strong>OneDrive and SharePoint files:</strong> deleted files sit in the recycle bins for a combined 93 days. OneDrive&rsquo;s Files Restore can also roll a whole library back to any point in the last 30 days, which is the tool for a ransomware scare.</li><li><strong>A leaver&rsquo;s account:</strong> when a user is deleted, their mailbox and OneDrive are kept for 30 days by default and then removed, unless a retention policy says otherwise.</li><li><strong>Teams:</strong> chat messages are stored in mailboxes and follow the mailbox rules; files shared in Teams live in SharePoint and follow the file rules.</li></ul><h2>Where the gaps are</h2><p>Three situations fall straight through that net. A former employee&rsquo;s data discovered missing on day 31. A file encrypted by ransomware on one PC and faithfully synced to every other, then noticed after the 30-day restore window. And anything deleted deliberately by someone with the rights to do it, whether a disgruntled leaver or an attacker who has taken over an account. Retention policies, which most business plans include, plug the deliberate-deletion gap by holding data regardless of what users do, but they are a hold, not a copy: the data stays inside the same tenant, behind the same admin accounts.</p><h2>What a backup adds</h2><p>A separate Microsoft 365 backup takes a copy of mail, OneDrive, SharePoint and Teams data on a schedule and stores it outside your tenant, so it survives a deleted user, an emptied recycle bin, a compromised admin or a subscription that lapsed. You can restore a single email from three years ago or a whole mailbox from last Tuesday. Microsoft now sells its own version, Microsoft 365 Backup, priced per gigabyte, alongside the third-party services that have done this for years. Either is fine; the point is that the copy exists and is tested.</p><h2>So, do you need it?</h2><p>If your business&rsquo;s records live in Microsoft 365, the accounts, the customer emails, the contracts, then yes, in the same way you would not run a business without a backup of the office server. A home Microsoft 365 Family subscription is a different case: OneDrive&rsquo;s 30-day Files Restore and a copy of your photos on an external drive cover most households, and <a href=\"/how-to-back-up-your-photos/\">our photo backup guide</a> shows how.</p>",
   points=["Microsoft runs the service; your data is your responsibility","Emptied email is recoverable for 14 days by default, files for 93","A deleted user&rsquo;s mailbox and OneDrive go after 30 days","Retention holds data in the tenant; a backup keeps a copy outside it","Businesses whose records live in Microsoft 365 need one; most homes do not"],
   related=[("Backup and Recovery","/backup-support/"),("Cloud Backup","/cloud-backup/"),("Microsoft 365 Support","/microsoft-365-support/"),("How to secure your Microsoft 365 account","/how-to-secure-your-microsoft-365-account/")],
   faqs=[
     ("Does OneDrive count as a backup?","No. OneDrive syncs, so a file deleted or encrypted on one computer is deleted or encrypted everywhere within minutes. Files Restore gives you 30 days to notice; a backup keeps history for as long as you choose."),
     ("How much does a Microsoft 365 backup cost?","It is priced per user or per gigabyte and is a small fraction of the licence itself. Tell us how many users you have and we will quote it plainly."),
     ("Can we just extend the retention settings instead?","You can raise deleted-item retention to 30 days and add retention policies, and you should. They still keep everything inside the same tenant, behind the same admin accounts, so they do not protect you from a compromised admin or a lapsed subscription."),
     ("What about a home Microsoft 365 Family subscription?","Photos and documents in OneDrive have 30-day Files Restore. Keep a second copy of anything irreplaceable on an external drive, and you are covered."),
   ]),
 # ---------------- Windows ----------------
 dict(slug="should-you-upgrade-to-windows-11", cat="Windows",
   title="Should You Upgrade to Windows 11?",
   lede="Wondering whether to move to Windows 11? Here is a straightforward look at who should upgrade, who should wait, and how to do it safely.",
   body="<p>Windows 11 is the current, fully supported version of Windows — but whether to upgrade depends on your PC and your needs.</p><h2>Should you upgrade?</h2><p>If your computer is compatible, upgrading keeps you secure and supported. With Windows 10 support ending, staying current matters more than ever. If your PC is not compatible, it may be time to consider a replacement.</p><h2>Do it safely</h2><p>Always back up first, check compatibility, and set aside time for the upgrade. We can check your PC, handle the upgrade and make sure everything still works afterwards.</p>",
   points=["Windows 11 keeps you secure and supported","Check your PC is compatible first","Always back up before upgrading","Incompatible PCs may be due for replacement"],
   related=[("Windows 11 Support","/windows-11-support/"),("New Computer Setup","/new-computer-setup/"),("How to prepare your business for Windows 11","/how-to-prepare-business-for-windows-11/")]),
 dict(slug="how-to-prepare-business-for-windows-11", cat="Windows",
   title="How to Prepare Your Business for Windows 11",
   lede="Moving a whole team to Windows 11 needs a little planning. Here is how to do it smoothly, with no nasty surprises.",
   body="<p>A business upgrade is about more than clicking 'update' — a little preparation avoids downtime and frustration.</p><h2>Check and plan</h2><p>Start by checking which machines are compatible and which need replacing. Confirm your key business software works on Windows 11, and schedule upgrades outside busy periods.</p><h2>Back up and roll out</h2><p>Back up everything first, upgrade in stages rather than all at once, and have support on hand for the first few days. We can plan and manage the whole rollout for you.</p>",
   points=["Check device compatibility across the team","Confirm key software works on Windows 11","Back up before you start","Roll out in stages, not all at once"],
   related=[("Windows 11 Support","/windows-11-support/"),("Business IT Support","/business-it-support-subscriptions/"),("Backup and Recovery","/backup-support/")]),
 dict(slug="why-windows-updates-break-things", cat="Windows",
   title="Why Windows Updates Sometimes Break Things",
   lede="Updates are essential for security — but occasionally one causes trouble. Here is why it happens and how to stay safe without the headaches.",
   body="<p>Windows updates fix security holes and bugs, so skipping them is risky. Just occasionally, though, an update clashes with hardware or software.</p><h2>Why it happens</h2><p>With endless combinations of PCs, drivers and software, Microsoft cannot test every setup. Now and then an update conflicts with an old driver or app, causing glitches.</p><h2>How to stay safe</h2><p>Do not turn updates off — instead, keep backups, install updates promptly but not always on day one for critical machines, and get help quickly if one causes problems. Most issues are easily rolled back.</p>",
   points=["Updates are essential — do not disable them","Conflicts usually involve old drivers or apps","Keep backups so you can roll back","Problem updates can usually be reversed"],
   related=[("Windows update error codes","/windows-update-error-codes/"),("Windows 11 Support","/windows-11-support/"),("Computer Repairs","/computer-repairs/"),("Home IT Support","/home-it-support-subscriptions/")]),
 dict(slug="how-to-set-up-a-new-windows-computer", cat="Windows",
   title="How to Set Up a New Windows Computer Properly",
   lede="A new PC is a fresh start — if you set it up right. Here is how to get a new Windows computer ready the proper way.",
   body="<p>Spending a little time setting up a new computer properly saves a lot of frustration later.</p><h2>The essentials first</h2><p>Install updates, remove the pre-installed bloatware, set up a Microsoft account, and configure security and antivirus before you do anything else.</p><h2>Bring across your life</h2><p>Transfer your files, photos, email and bookmarks from the old machine, install the software you actually use, connect your printer and Wi-Fi, and set up a backup. Then securely wipe the old computer before selling or recycling it.</p>",
   points=["Update Windows and remove bloatware","Set up security and antivirus first","Transfer files, email and software","Set up backups and wipe the old PC"],
   related=[("New Computer Setup","/new-computer-setup/"),("Windows 11 Support","/windows-11-support/"),("Backup and Recovery","/backup-support/")]),
 dict(slug="what-to-do-before-replacing-old-computer", cat="Windows",
   title="What to Do Before Replacing Your Old Computer",
   lede="Before you retire an old computer, a few steps protect your data and your privacy. Here is your pre-replacement checklist.",
   body="<p>It is tempting to just unplug the old machine and move on — but a little care protects your files and your personal information.</p><h2>Rescue your data</h2><p>Back up everything, and make a note of the software and licences you will need again. Do not forget browser bookmarks, saved passwords and email — and check whether your photos are truly backed up.</p><h2>Wipe before you let go</h2><p>A simple delete or factory reset is not always enough. Securely wipe the drive so your personal and financial data cannot be recovered before you sell, donate or recycle the machine.</p>",
   points=["Back up all your files and photos first","Note the software and licences you will need","Securely wipe the drive — not just delete","Then sell, donate or recycle safely"],
   related=[("New Computer Setup","/new-computer-setup/"),("Backup and Recovery","/backup-support/"),("Computer Repairs","/computer-repairs/")]),
 # ---------------- New how-to guides ----------------
 dict(slug="how-to-speed-up-a-slow-computer", cat="Home Users",
   title="How to Speed Up a Slow Computer",
   lede="A slow computer is a real frustration &mdash; and it is usually fixable without spending a penny. Here is a step-by-step walkthrough you can follow yourself.",
   body="<p>Before assuming you need a new machine, work through these steps in order &mdash; most slowdowns clear up by step three. For the full list of <em>why</em> computers slow down, see our companion guide on <a href=\"/why-is-my-computer-slow/\">why your computer is running slowly</a>.</p><h2>Quick wins you can do today</h2><p>Start with a proper restart (use Shut down, not Sleep), then trim what loads at start-up: press <em>Ctrl + Shift + Esc</em> to open Task Manager, choose the <strong>Start-up</strong> tab, and disable apps you do not need running the moment you switch on. Then free up disk space &mdash; a nearly-full drive is a classic cause (see <a href=\"/how-to-free-up-storage-space/\">how to free up storage space</a>).</p><h2>When it is not software</h2><p>If it is still sluggish after updates and a virus scan, the cause may be hardware &mdash; an old, tired drive or too little memory. An SSD upgrade in particular can make an older laptop feel new. The honest way to know is to have it checked; our <a href=\"/repair-or-replace-advisor/\">repair-or-replace advisor</a> gives you a steer, and our diagnosis is no-fix-no-fee.</p>",
   points=["Restart properly &mdash; use Shut down, not Sleep","Turn off start-up apps in Task Manager (Ctrl + Shift + Esc, Start-up tab)","Free up disk space on a full drive","Run a full antivirus scan","Pause or uninstall heavy background apps","Install pending Windows and app updates","Consider an SSD or memory upgrade if it is still slow"],
   related=[("Stop programs starting with Windows","/stop-programs-starting-with-windows/"),("Why is my computer slow?","/why-is-my-computer-slow/"),("How to free up storage space","/how-to-free-up-storage-space/"),("Repair or Replace Advisor","/repair-or-replace-advisor/"),("Computer Fault Checker","/computer-fault-checker/"),("Preventative Maintenance","/preventative-maintenance/")],
   faqs=[("Will resetting Windows speed it up?","It can help if the system is badly cluttered or misbehaving, but back up everything first and try the simpler steps above before a full reset. We can do it safely for you if needed."),("Is it worth upgrading or replacing?","Often a small upgrade (an SSD or more memory) transforms an older machine for far less than a new one. Our <a href=\"/repair-or-replace-advisor/\">repair-or-replace advisor</a> gives an honest steer."),("Why does my computer slow down again over time?","Clutter, updates and background apps build up. A regular service keeps it fast &mdash; that is exactly what our <a href=\"/preventative-maintenance/\">6-weekly maintenance</a> does.")]),
 dict(slug="how-to-free-up-storage-space", cat="Windows",
   title="How to Free Up Space on Windows 11",
   lede="A &lsquo;disk full&rsquo; warning &mdash; or that nagging OneDrive message &mdash; is a headache we are glad to sort. Here is how to reclaim space safely, using only the tools already built into Windows.",
   body="<p>You do not need a third-party &lsquo;cleaner&rsquo; app (we would steer you away from those). Everything here uses Windows&rsquo; own tools. Work down the list and stop when you have enough room.</p><h2>See what is using the space</h2><p>Open <strong>Settings &gt; System &gt; Storage</strong> (press the Windows key and I together for Settings). Windows shows how full the drive is and what is filling it, by category: apps, temporary files, documents, pictures, videos and so on. Click a category for more detail. Then empty the Recycle Bin: deleted files sit there, still taking up room, until it is emptied.</p><h2>Way 1: remove temporary files</h2><p>On the same Storage page, click <strong>Temporary files</strong>. Windows works out what it can safely remove, such as Windows Update leftovers, thumbnails and the Recycle Bin. Tick what you want gone and click <strong>Remove files</strong>. Careful with <strong>Downloads</strong>: those are your own files, and Windows warns you so. Look in your Downloads folder before you tick it.</p><h2>Way 2: cleanup recommendations</h2><p>Under Storage, <strong>Cleanup recommendations</strong> lists large or unused files, files already synced to the cloud, and apps you have not used for a while. Nothing goes until you tick it, so you decide.</p><h2>Way 3: switch on Storage Sense</h2><p><strong>Storage Sense</strong> cleans up by itself. Switch it on under Settings &gt; System &gt; Storage. As it comes, it runs when free disk space gets low and empties files that have been in the Recycle Bin for over 30 days; click Storage Sense to change when it runs. If you use OneDrive it can also hand files you have not opened for a while back to the cloud, where they stay safe (see <a href=\"/onedrive-taking-up-space/\">OneDrive taking up space</a>).</p><h2>Disk Clean-up for a deeper clean</h2><p>The older <strong>Disk Clean-up</strong> tool is still there. Search for it from the Start menu, choose your C: drive, and it shows how much it can free. Click <strong>Clean up system files</strong> to include the big items, such as old Windows Update files, tick what you want removed and click OK.</p><h2>What is safe to delete &mdash; and what to leave</h2><p>Temporary files, the Recycle Bin and old downloads are safe to clear. Leave anything in <em>Windows</em>, <em>Program Files</em> or folders you do not recognise well alone. The biggest space-savers are usually photos and videos &mdash; move them to OneDrive or an external drive (see <a href=\"/how-to-back-up-your-photos/\">how to back up your photos</a>) &mdash; and apps you no longer use, which you can uninstall from <strong>Settings &gt; Apps &gt; Installed apps</strong>.</p><h2>Still running low?</h2><p>Something may be quietly filling the drive: a huge video folder, an old backup, or a program whose files keep growing. Our free <a href=\"/free-pc-health-check/\">365 PC Manager</a> app shows every drive&rsquo;s free space and health and finds your biggest files, and it is worth a <a href=\"/how-to-check-ssd-health/\">quick drive health check</a> while you are there. And if the drive is simply too small for how you use the PC, a bigger SSD is often a better buy than a new computer &mdash; <a href=\"/contact/\">ask us</a> and we will tell you honestly.</p>",
   points=["See what is using space in Settings &gt; System &gt; Storage","Empty the Recycle Bin","Remove temporary files, but check Downloads before you tick it","Look through Cleanup recommendations","Turn on Storage Sense so it keeps clearing up by itself","Run Disk Clean-up and choose Clean up system files","Uninstall apps you no longer use","Move photos and videos to OneDrive or an external drive"],
   related=[("How to speed up a slow computer","/how-to-speed-up-a-slow-computer/"),("How to back up your photos","/how-to-back-up-your-photos/"),("Backup &amp; Recovery","/backup-support/"),("OneDrive, SharePoint &amp; Teams explained","/onedrive-sharepoint-teams-explained/")],
   faqs=[("Do I need CCleaner or another cleaner app?","No. Windows&rsquo; own tools above do the same clean-up for free. Some cleaner apps push paid upgrades or remove things you wanted to keep, so we would rather you did not install one."),("Is it safe to delete temporary files?","Yes &mdash; temporary files, the Recycle Bin and old downloads are safe to clear. Stick to Windows&rsquo; own Storage and Disk Cleanup tools and leave system folders alone."),("What is OneDrive asking me to do?","OneDrive can move files to the cloud to save space on your PC. It is usually helpful, but it is worth understanding &mdash; see <a href=\"/onedrive-sharepoint-teams-explained/\">OneDrive explained</a>."),("My disk is still full after a cleanup &mdash; what now?","Large photo, video or backup files are often the culprit. Move them to OneDrive or an external drive, or get in touch and we will take a look.")]),
 dict(slug="how-to-back-up-your-photos", cat="Home Users",
   title="How to Back Up Your Photos",
   lede="Your photos are irreplaceable &mdash; and the most common thing people lose when a phone or computer dies. Here is a simple, step-by-step way to keep them safe, for good.",
   body="<p>The golden rule is the 3-2-1 approach, in plain English: keep more than one copy, in more than one place, with at least one away from home. Sounds technical &mdash; but it is just a few taps to set up.</p><h2>Set it and forget it</h2><p>Turn on automatic backup on your phone &mdash; Google Photos or OneDrive on Android &mdash; so new photos are copied to the cloud the moment you take them. On your computer, save your photos into OneDrive (or copy them across), so they are protected too. iPhone owners can do the same with Apple&rsquo;s iCloud; the principle is identical.</p><h2>Keep a second copy &mdash; and check it</h2><p>Cloud is brilliant, but keep one more copy on an external drive as a belt-and-braces backup. Then &mdash; and this is the bit people skip &mdash; actually open the backup and check your photos are really there. A backup you have never checked is not a backup. Worried about how safe yours are? Try our <a href=\"/what-would-you-lose/\">what would you lose?</a> check.</p>",
   points=["Decide where to keep copies (the 3-2-1 rule, simply)","Turn on automatic phone backup with Google Photos or OneDrive","Save or copy your computer photos into OneDrive","Keep a second copy on an external drive","Open the backup and check the photos are really there","Free up phone space safely once photos are backed up","Set a reminder to check your backups every few months"],
   related=[("Backup &amp; Recovery","/backup-support/"),("What Would You Lose?","/what-would-you-lose/"),("How to free up storage space","/how-to-free-up-storage-space/"),("Phone Link: Android photos on your PC","/phone-link-android/")],
   faqs=[("Where are my photos safest?","Safest is more than one copy in more than one place &mdash; for example automatic cloud backup plus a copy on an external drive. That way no single failure can wipe them out."),("Do I need to pay for cloud storage?","There is usually free storage to start, and modest paid tiers if you have a lot of photos. We can help you pick the right option without overpaying."),("How do I get photos off my phone onto my computer?","The easiest way is to let cloud backup sync them, then open them on your PC. On an Android phone, Windows&rsquo; free Phone Link app shows your newest photos on the PC too: see <a href=\"/phone-link-android/\">how to set up Phone Link</a>. We are happy to set this up with you if it feels fiddly.")]),
 dict(slug="how-to-use-a-password-manager", cat="Home Users",
   # 18 Nov 2026 rework (owner: fake sites are harvesting logins; a manager won't fill on the wrong site). Bing UK, 3 months
   # to 15 Nov: "what is a password manager" 7,474 exact, "google password manager" 15.8K, "microsoft password manager" 5.2K;
   # "entered my details on a fake website" / "password manager for elderly" = 0, so those live here as sections, not pages.
   # Claim limits: a manager REFUSES to fill on a lookalike site, it does not "take you to the right site"; never rank brands.
   title="What Is a Password Manager? How to Use One Safely",
   lede="A password manager remembers a different, strong password for every account, and quietly refuses to fill them in on a fake website. Here is what it is, which one to use, and how to start.",
   body='''<p>A <strong>password manager</strong> is a secure, encrypted store for all your logins. You remember one strong master password (or unlock it with your fingerprint, face or PIN), and it remembers everything else: it creates a long, unique password for every account, saves it, and fills it in for you when you sign in. It also warns you if one of your passwords turns up in a <a href="/data-breaches/">data breach</a>.</p>
<p>That fixes the habit behind most hacked accounts: using the same password, or a variation of it, everywhere. When one website is breached, criminals try that email and password on email, Amazon, PayPal and banks automatically. With a different password for every site, a leak at one stays at one.</p>
<h2 id="fake-sites">The protection most people don&rsquo;t know about: it won&rsquo;t fill in on a fake site</h2>
<p>Scam emails and texts lead to copies of real login pages: your bank, Microsoft, Amazon, Royal Mail. The copies can be perfect, padlock included. The only giveaway is the web address, something like <code>barclays-secure-login.com</code> or <code>amaz0n-account.co.uk</code>, and on a phone you often can&rsquo;t see it.</p>
<p>A password manager doesn&rsquo;t look at the page; it checks the address. It saved your Barclays password for <code>barclays.co.uk</code>, so on any other address it offers nothing. <strong>If your password manager doesn&rsquo;t offer to fill in, stop.</strong> Don&rsquo;t copy the password across by hand, and don&rsquo;t type it from memory. Close the page and go to the site yourself, from your bookmarks or by typing the address you know.</p>
<p>It isn&rsquo;t magic: a manager can&rsquo;t stop you overriding it, and a few genuine sites use more than one address, so now and then the real site will need a one-off check. But it turns a perfect fake into an obvious one. <a href="/what-is-a-passkey/">Passkeys</a> go a step further: a passkey simply cannot be used on the wrong website, so there is nothing for a fake page to steal. Where a site offers one, take it.</p>
<h2 id="which-one">Is the one in my browser good enough?</h2>
<p>For most people at home, yes, and it&rsquo;s far better than reusing passwords. The built-in ones are free and already on your devices:</p>
<ul>
<li><strong>Google Password Manager</strong> is built into Chrome and Android phones. It syncs through your Google account and runs a free Password Checkup for leaked, reused and weak passwords.</li>
<li><strong>Microsoft Edge</strong> has its own password manager, synced through your Microsoft account, with a Password Monitor for leaks. Microsoft Authenticator stopped storing passwords in 2025, so Edge is now Microsoft&rsquo;s home for them.</li>
<li><strong>On an iPhone</strong>, Apple&rsquo;s Passwords app does the same job across Apple devices.</li>
</ul>
<p>A <strong>dedicated app</strong> (Bitwarden, 1Password, Keeper, NordPass, Proton Pass and others) is worth it when you mix devices, say a Windows PC with an iPhone, or use more than one browser; when you want to share some logins safely with family or colleagues; or when you want emergency access set up for someone you trust. For businesses we supply and set up Keeper. Whichever you choose, pick one and use it for everything: passwords split across three places is how they get lost.</p>
<h2 id="getting-started">Getting started</h2>
<p>Set one <strong>strong master password</strong>: three random words work beautifully (test one with our <a href="/password-strength-checker/">password checker</a>), and it must be one you use nowhere else. Turn on <a href="/how-to-set-up-two-factor-authentication/">two-step sign-in</a> for the manager itself, and set up its recovery options straight away. Then import the passwords your browser has already saved.</p>
<p>Next, change your most important passwords to new ones the manager creates, in this order: <strong>your email first</strong> (it can reset everything else), then banking, PayPal and Amazon, then anything that used a password you&rsquo;ve used elsewhere. From then on, let it create a new password for every new account. Our free <a href="/password-generator/">password generator</a> shows what a good one looks like.</p>
<h2 id="for-a-parent">Setting one up for a parent or older relative</h2>
<p>Keep it simple. If they use one browser on one computer and an Android phone, the built-in manager is often the easiest win: nothing new to learn, it just starts offering to fill in. Set a master password or PIN they will genuinely remember, and agree where a written copy lives at home, kept with other important papers rather than stuck to the screen.</p>
<p>Show them the one habit that matters: <em>if the password doesn&rsquo;t fill in by itself, ring me before typing anything</em>. That single rule catches most fake bank and parcel pages. If you look after their accounts, a dedicated manager&rsquo;s family sharing or emergency access lets you help without them reading passwords out over the phone. See also <a href="/worried-about-a-parent-being-scammed/">worried about a parent being scammed</a>.</p>
<h2 id="typed-it-in">Already typed your password into a fake site?</h2>
<ol style="list-style:decimal;padding-left:1.4rem;margin:0 0 1.4rem;display:grid;gap:.5rem;color:var(--ink-3);line-height:1.6">
<li><strong>Change that password now</strong>, on the real site: open the app, or type the address yourself. Not from the email or text.</li>
<li><strong>Change it anywhere else you used it</strong>, starting with your email.</li>
<li><strong>Check your email account</strong> for sign-ins you don&rsquo;t recognise and for forwarding rules you didn&rsquo;t set, and switch on two-step sign-in.</li>
<li><strong>Bank or card details too?</strong> Ring your bank on the number on the back of your card, or call <strong>159</strong>.</li>
<li><strong>Report it.</strong> Forward scam emails to <a href="https://www.ncsc.gov.uk/collection/phishing-scams/report-scam-email" target="_blank" rel="noopener">report&#64;phishing.gov.uk</a> and scam texts to <strong>7726</strong>. If you lost money, report it to Report Fraud.</li>
</ol>
<p>Our <a href="/ive-been-scammed-what-to-do/">I&rsquo;ve been scammed</a> guide covers money that has gone, and our <a href="/scam-recovery/">scam recovery service</a> checks your PC and accounts properly if you also let someone connect to your computer.</p>
<h2 id="lock-it-down">Lock it down</h2>
<p>Because your manager holds the keys to everything, protect it with two-step sign-in, keep your devices locked with a PIN or fingerprint, and keep Windows and your browser up to date. Practise on one account first so you get comfortable, then roll it out. If it all feels daunting, we will happily <a href="/password-manager-setup/">set it up with you</a>.</p>''',
   points=["A password manager remembers a different, strong password for every account",
           "It only fills in on the real website, so an empty box is a warning sign",
           "The ones built into Chrome, Edge and iPhone are free and fine for most people",
           "A dedicated app suits mixed devices, sharing and emergency access",
           "Use one strong master password you use nowhere else, plus two-step sign-in",
           "Change your email password first, then banking and any reused passwords",
           "Typed a password into a fake site? Change it on the real site straight away"],
   related=[("How to spot a fake website","/how-to-spot-a-fake-website/"),("What is a passkey?","/what-is-a-passkey/"),("Found in a data breach?","/data-breaches/"),("Password Strength Checker","/password-strength-checker/"),("How to set up 2FA","/how-to-set-up-two-factor-authentication/"),("Password manager setup","/password-manager-setup/")],
   faqs=[("What is a password manager?","An encrypted store for your logins. You remember one master password and it remembers the rest, creates a strong, different password for every account and fills it in for you. It also warns you about passwords found in data breaches."),
         ("Will a password manager stop me typing my password into a fake website?","It helps a lot. It fills in only on the exact web address it saved the password for, so on a lookalike site it offers nothing. That empty box is your warning: close the page and go to the real site yourself. It can&rsquo;t stop you typing the password by hand, so make that the rule you never break."),
         ("Is the password manager in Chrome or Edge good enough?","For most people at home, yes. Google Password Manager (Chrome and Android) and the one in Microsoft Edge are free, encrypted and check for leaked passwords. A dedicated app is better if you mix Windows and Apple devices, use several browsers or want to share logins with family."),
         ("Is it safe to keep all my passwords in one place?","Yes. Reputable password managers encrypt everything, and it is far safer than reusing a handful of passwords or writing them down. Protect it with a strong master password and two-step sign-in."),
         ("What if I forget the master password?","Set up the recovery options the manager offers when you start, and keep any recovery code somewhere safe. Choosing three memorable random words helps you never forget it."),
         ("Are the free password managers good enough?","For most people, yes, including the ones built into browsers. Paid options add extras like sharing, emergency access and more devices. We can help you choose what fits.")]),
 dict(slug="how-to-stop-spam-emails", cat="Home Users",
   title="How to Stop Spam and Junk Emails",
   lede="Drowning in junk email? You will never stop it completely, but you can cut it dramatically &mdash; and learn to tell harmless spam from a dangerous scam. Here is how.",
   body="<p>There are two kinds of unwanted email: <strong>spam</strong> (annoying but harmless marketing) and <strong>scams</strong> (phishing that wants your money or passwords). The steps below tackle the junk &mdash; while keeping you safe from the dangerous stuff.</p><h2>Train your inbox</h2><p>Whenever junk arrives, mark it as <em>Junk</em> or <em>Spam</em> rather than just deleting it &mdash; that teaches the filter. Block senders who keep coming back, and set up a rule or filter to sort newsletters automatically. Over a few weeks your inbox gets noticeably quieter.</p><h2>Unsubscribe &mdash; but carefully</h2><p>It is fine to use the <em>unsubscribe</em> link on genuine senders you recognise. But never click unsubscribe (or any link) on an obvious scam &mdash; it just tells them your address is live. If something looks like a scam rather than marketing, see our guide to <a href=\"/phishing/\">phishing</a> and try the <a href=\"/spot-the-scam/\">Spot the Scam</a> quiz.</p>",
   points=["Mark unwanted emails as Junk or Spam to train the filter","Block senders who keep coming back","Unsubscribe only from senders you genuinely recognise","Create a rule or filter to auto-sort newsletters","Never reply to, or click links in, obvious spam","Use a separate email address for sign-ups and shopping","Check your spam folder occasionally for genuine emails"],
   related=[("Email Support","/email-support/"),("Phishing explained","/phishing/"),("Spot the Scam","/spot-the-scam/"),("How to stay safe from online scams","/how-to-stay-safe-from-online-scams/")],
   faqs=[("Is it safe to click &lsquo;unsubscribe&rsquo;?","On genuine marketing from a sender you recognise, yes. On an obvious scam or spam from a stranger, no &mdash; it confirms your address is active and can invite more. When in doubt, just mark it as junk."),("Why am I suddenly getting more spam?","Often your address has been shared, sold or caught in a data breach, or you replied or clicked once. It usually settles as you train the filter and block senders."),("What is the difference between spam and phishing?","Spam is annoying marketing; phishing is a scam designed to steal money or passwords. Our <a href=\"/phishing/\">phishing guide</a> shows how to tell them apart.")]),
 dict(slug="how-to-transfer-files-to-a-new-computer", cat="Windows",
   title="How to Transfer Files to a New Computer",
   lede="Got a new computer? The first worry is always &lsquo;how do I get everything across?&rsquo; Here is a calm, step-by-step guide to moving your files from the old PC to the new one.",
   body="<p>Good news: your documents, photos and favourites are easy to move. The one thing that does not copy across is your <em>programs</em> &mdash; those need reinstalling &mdash; but your files come with you.</p><h2>The easiest way: the cloud</h2><p>If you use OneDrive, simply sign in on both computers and your files appear on the new one automatically. No cables, no fuss. Move your browser bookmarks and saved passwords too (a <a href=\"/how-to-use-a-password-manager/\">password manager</a> makes this effortless across devices).</p><h2>No cloud? Use a drive</h2><p>Copy your documents, photos and other files onto an external drive or USB stick, then copy them onto the new PC. Reinstall your programs from their apps or websites, set up your <a href=\"/email-support/\">email</a>, and &mdash; crucially &mdash; check everything has arrived safely <strong>before</strong> you <a href=\"/how-to-wipe-and-recycle-old-computer/\">wipe and recycle the old computer</a>. Prefer to hand it over? We move everything across as part of <a href=\"/new-computer-setup/\">new computer setup</a>.</p>",
   points=["Decide what to move (documents, photos, favourites, email)","Easiest way: sign in to OneDrive on both computers","No cloud? Copy everything to an external drive or USB stick","Move your browser bookmarks and saved passwords","Reinstall your programs &mdash; apps do not copy across, only files do","Set up your email on the new computer","Check everything arrived before wiping the old PC"],
   related=[("New Computer Setup","/new-computer-setup/"),("How to set up a new Windows computer","/how-to-set-up-a-new-windows-computer/"),("How to wipe &amp; recycle an old computer","/how-to-wipe-and-recycle-old-computer/"),("How to use a password manager","/how-to-use-a-password-manager/")],
   faqs=[("Will my programs transfer too?","No &mdash; programs need reinstalling on the new computer (your files do come across). It is a good chance for a clean start with only the apps you actually use."),("How do I move my emails?","If you use Microsoft 365 or webmail, your email simply appears when you sign in on the new PC. For older setups we can move it across for you &mdash; see <a href=\"/email-support/\">email support</a>."),("What about my saved passwords?","Use a <a href=\"/how-to-use-a-password-manager/\">password manager</a> so they sync automatically, or export and import your browser passwords. We can help you do this safely.")]),
 dict(slug="how-to-recover-deleted-files", cat="Home Users",
   title="How to Recover Deleted Files",
   lede="Deleted something important by accident? Don&rsquo;t panic &mdash; there are several places to look, and acting quickly gives you the best chance of getting it back. Here is what to do.",
   body="<p>The most important thing first: <strong>stop saving new files to that drive</strong>. When you delete a file, the space it used is not wiped straight away &mdash; but new data can overwrite it, so the sooner you act, the better.</p><h2>Where to look first</h2><p>Start with the obvious: open the <strong>Recycle Bin</strong>, find your file, right-click and choose <em>Restore</em>. If you use OneDrive or another cloud service, check its online <strong>recycle bin</strong> too &mdash; deleted files often sit there for weeks. If File History or Previous Versions was switched on, you can right-click the folder and restore an earlier version.</p><h2>If it is really gone</h2><p>If it is not in any bin, your backup is the hero of the day &mdash; restore it from there (this is exactly why <a href=\"/backup-support/\">backups</a> matter). For genuinely lost files with no backup, recovery is sometimes still possible if you act fast and stop using the device &mdash; get in touch and we will take a careful look. We would gently steer you away from random &lsquo;recovery&rsquo; downloads, which can do more harm than good.</p>",
   points=["Stop saving new files to the drive straight away","Open the Recycle Bin and restore from there","Check your OneDrive or cloud recycle bin too","Try File History or Previous Versions if it was turned on","Restore from your backup if you have one","Act fast, and contact us for tricky cases"],
   related=[("Backup &amp; Recovery","/backup-support/"),("What Would You Lose?","/what-would-you-lose/"),("How to back up your photos","/how-to-back-up-your-photos/"),("Computer Repairs","/computer-repairs/")],
   faqs=[("Can deleted files always be recovered?","Sadly not always &mdash; but the chances are far better if you act quickly and stop using the device. A backup is the only way to be certain you can always get files back."),("Is free file-recovery software safe?","Be careful &mdash; some are genuine, but many are low quality or bundle unwanted extras. If a file really matters, it is safer to ask us than to risk making things worse."),("How do I avoid losing files again?","Set up an automatic, verified backup. Then a deletion or failure is just a quick restore &mdash; see <a href=\"/backup-support/\">backup &amp; recovery</a>.")]),
 dict(slug="how-to-set-up-a-printer", cat="Home Users",
   title="How to Set Up a Printer",
   lede="New printer? Setting it up is usually quicker than you expect. Here is a simple, step-by-step guide to getting it printing from your Windows computer.",
   body="<p>Most modern printers connect over Wi-Fi, so there are no cables to worry about beyond the power lead. Have your Wi-Fi password handy and you are most of the way there.</p><h2>Get it ready, then connect</h2><p>Unbox it, load some paper and fit the ink or toner, then switch it on. Using the printer&rsquo;s own screen or its app, connect it to your home Wi-Fi. Then on your PC go to <em>Settings &gt; Bluetooth &amp; devices &gt; Printers &amp; scanners</em>, click <strong>Add device</strong>, and pick your printer from the list.</p><h2>Finish up and test</h2><p>If Windows asks to install the maker&rsquo;s app or driver, let it &mdash; it unlocks scanning and ink-level features. Print a test page to check it works, and set it as your default printer if it is the one you use most. If it will not connect or keeps dropping off, our guide on <a href=\"/why-does-my-printer-keep-disconnecting/\">why printers keep disconnecting</a> helps &mdash; or we will happily sort it for you.</p>",
   points=["Load paper and fit the ink or toner","Switch it on and connect it to your Wi-Fi","On your PC, open Settings then Printers &amp; scanners","Click Add device and choose your printer","Install the maker app or driver if prompted","Print a test page to check it works","Set it as your default printer if you like"],
   related=[("Printer Support","/printer-support/"),("Why does my printer keep disconnecting?","/why-does-my-printer-keep-disconnecting/"),("Wi-Fi Support","/wifi-support/"),("New Computer Setup","/new-computer-setup/")],
   faqs=[("My printer will not connect to Wi-Fi &mdash; what now?","Check it is on the same Wi-Fi network as your computer (not a guest network), restart both, and try again. Our <a href=\"/printer-support/\">printer support</a> can sort stubborn ones."),("Do I need the manufacturer&rsquo;s software?","Not always to print, but it is worth installing &mdash; it adds scanning, ink-level alerts and easier setup."),("Why does my printer keep going offline?","Usually a Wi-Fi or driver hiccup. Our guide on <a href=\"/why-does-my-printer-keep-disconnecting/\">printers that keep disconnecting</a> explains the common fixes.")]),
 dict(slug="how-to-spot-a-fake-website", cat="Home Users",
   title="How to Spot a Fake Website",
   lede="Fake shopping and &lsquo;login&rsquo; websites are everywhere, and some are very convincing. Here is how to tell a genuine site from a scam before you hand over any details.",
   # 18 Nov 2026: + the password-manager check (a manager fills in only on the address it saved) and "typed it in?" steps;
   # see the /how-to-use-a-password-manager/ rework. Claim limit: it refuses to fill, it doesn't "take you to the real site".
   body='''<p>Scam websites are designed to look real and rush you into typing card details or passwords. A few quick checks protect you &mdash; and the biggest one surprises people.</p><h2>The padlock myth</h2><p>That little padlock in the address bar only means the connection is encrypted &mdash; <strong>it does not mean the site is genuine</strong>. Scammers use padlocks too. Instead, read the web address itself carefully: look for slight misspellings, odd extra words, or the wrong ending (for example a well-known shop&rsquo;s name with a strange address after it).</p>
<h2 id="password-manager-check">The check that catches the clever fakes: your password manager</h2>
<p>Fake login pages for banks, Microsoft, Amazon and delivery firms can be pixel-perfect copies, and on a phone the address is easy to miss. A <a href="/how-to-use-a-password-manager/">password manager</a> isn&rsquo;t fooled by looks: it saved your password for the real address, so on a lookalike such as <code>barclays-secure-login.com</code> it offers nothing.</p>
<p><strong>If your saved password doesn&rsquo;t fill in by itself, treat that as a warning.</strong> Don&rsquo;t copy it in by hand. Close the page and go to the site yourself, from a bookmark, the app, or by typing the address you know. The free managers built into Chrome and Edge do this, and so do the dedicated apps; a <a href="/what-is-a-passkey/">passkey</a> goes further and simply won&rsquo;t work on a fake site.</p>
<h2>The other warning signs</h2><p>Be wary of deals that seem too good to be true, pressure to &lsquo;buy now&rsquo;, poor spelling, no proper contact details, and requests to pay by bank transfer rather than card. When in doubt, do not click the link in a message &mdash; type the address yourself, or search for the company and read independent reviews first. Get Safe Online&rsquo;s free <a href="https://www.getsafeonline.org/checkawebsite/" target="_blank" rel="noopener">Check a website</a> tool gives a second opinion, and our <a href="/spot-the-scam/">Spot the Scam</a> quiz is great practice.</p>
<h2 id="typed-it-in">Already typed something in?</h2>
<p><strong>A password:</strong> change it now on the real site, and anywhere else you used it, starting with your email; then switch on <a href="/how-to-set-up-two-factor-authentication/">two-step sign-in</a>. <strong>Card or bank details:</strong> ring your bank on the number on the back of your card, or call <strong>159</strong>. Forward the scam email to <a href="https://www.ncsc.gov.uk/collection/phishing-scams/report-scam-email" target="_blank" rel="noopener">report&#64;phishing.gov.uk</a> or the text to <strong>7726</strong>. If money has gone, follow our <a href="/ive-been-scammed-what-to-do/">I&rsquo;ve been scammed</a> steps.</p>''',
   points=["Read the web address carefully for odd spellings or endings","Remember a padlock does not mean a site is genuine","If your password manager won&rsquo;t fill in, stop: the site may be fake","Be wary of deals that seem too good to be true","Watch for poor spelling, pressure and missing contact details","Type addresses yourself rather than clicking links in messages","Pay by card for protection, never by bank transfer to a stranger"],
   related=[("How to use a password manager","/how-to-use-a-password-manager/"),("Spot the Scam","/spot-the-scam/"),("Phishing explained","/phishing/"),("Online scams","/online-scams/"),("Cybersecurity","/cybersecurity-support/")],
   faqs=[("Does the padlock mean a website is safe?","No &mdash; it only means the connection is encrypted. Scam sites can have a padlock too. Judge the site by its address, its reputation and the warning signs, not the padlock."),("Can a password manager spot a fake website?","In effect, yes. It fills in your password only on the exact address it was saved for, so on a lookalike login page it offers nothing. If it doesn&rsquo;t fill in, close the page and go to the site yourself rather than typing the password by hand."),("How do I check if a shopping site is genuine?","Search for the company name with the word &lsquo;reviews&rsquo;, check for real contact details, and pay by card. If a deal looks too good to be true, it usually is."),("I think I entered details on a fake site &mdash; what now?","Act quickly. Change any password you typed in, on the real site and anywhere you reused it. For card or bank details, ring your bank or call 159, then follow our guide on <a href=\"/ive-been-scammed-what-to-do/\">what to do if you&rsquo;ve been scammed</a>.")]),
 dict(slug="how-to-update-windows-safely", cat="Windows",
   title="How to Update Windows Safely",
   lede="Windows updates keep you secure and fix bugs &mdash; but nobody wants one restarting mid-task. Here is how to install updates safely, on your terms, with no nasty surprises.",
   body="<p>Updates matter: many close security holes that scammers and viruses rely on. The trick is doing them calmly, at a time that suits you, with a safety net in place.</p><p>It matters more than it used to. Attacks are faster and more automated now, so a newly found weakness is tried against ordinary home PCs within days. A PC that is up to date has already had that weakness fixed; one that is months behind has not.</p><h2>Installing updates the easy way</h2><p>Save your work and close your apps first. Then go to <em>Settings &gt; Windows Update</em> and click <strong>Check for updates</strong>. Let them download and install, and set your <strong>active hours</strong> so Windows never restarts while you are in the middle of something. When it asks to restart to finish, do it when you are ready.</p><h2>Stay safe around big updates</h2><p>Before a large feature update, make sure you have a <a href=\"/backup-support/\">backup</a> &mdash; just in case. Keep your apps updated too, not just Windows. If an update ever causes a problem, don&rsquo;t worry: our guide on <a href=\"/why-windows-updates-break-things/\">why updates sometimes break things</a> explains why, and we can put it right. On a <a href=\"/preventative-maintenance/\">monthly plan</a> we handle all of this for you.</p><h2>Or let a full service do it for you</h2><p>Our free app, <a href=\"/free-pc-health-check/\">365 PC Manager</a>, has a <strong>full service</strong> that does the whole job in one go. It makes a Windows restore point first, so there is a way back, then brings Windows and your programs up to date, clears temporary files and checks your security. When it has finished you get a written report in plain English, and a copy is kept in your Documents folder. A new install comes with a free month of everything, so the first service costs nothing.</p>",
   points=["Save your work and close apps first","Go to Settings then Windows Update","Click Check for updates and let them install","Set active hours so it does not restart mid-task","Restart when prompted to finish installing","Keep your apps updated too, not just Windows","Make sure you have a backup before big updates"],
   related=[("Why Windows updates break things","/why-windows-updates-break-things/"),("Windows 11 Support","/windows-11-support/"),("Backup &amp; Recovery","/backup-support/"),("Preventative Maintenance","/preventative-maintenance/")],
   faqs=[("Why do Windows updates take so long?","Big updates download and install a lot in the background. Leave plenty of time, keep the PC plugged in, and use active hours so it restarts when convenient."),("Can I stop updates restarting my PC?","You can&rsquo;t skip security updates (and shouldn&rsquo;t), but setting active hours stops Windows restarting while you are using it."),("An update caused a problem &mdash; what do I do?","Most update issues are quickly fixed. See <a href=\"/why-windows-updates-break-things/\">why updates break things</a>, or get in touch and we&rsquo;ll sort it."),("Do updates really protect against newer, AI-driven attacks?","They are the main defence. Most attacks, however they are written, still work by using a weakness that has already been fixed in an update. Keeping Windows and your programs current closes those, which is why a PC that is months behind is the one at risk. Updates don&rsquo;t stop every scam, though: a convincing email or phone call still needs you to pause and check.")]),
 dict(slug="how-to-use-microsoft-teams", cat="Microsoft 365",
   title="How to Use Microsoft Teams (Beginner&rsquo;s Guide)",
   lede="Microsoft Teams is where a lot of work chats, calls and meetings now happen &mdash; and it&rsquo;s friendlier than it first looks. Here is a plain-English guide to finding your way around.",
   body="<p>Teams brings your chats, calls, meetings and shared files into one place. You don&rsquo;t need to learn all of it &mdash; just a few basics get you going.</p><h2>Chatting and calling</h2><p>Open Teams and sign in with your Microsoft account. Down the left you&rsquo;ll find <strong>Chat</strong> (one-to-one and group messages) and <strong>Teams</strong> (shared spaces for a group or project). To message someone, click Chat, find their name and type. To call, open the chat and click the camera or phone icon at the top.</p><h2>Joining meetings</h2><p>Most meetings arrive as a calendar invite or an emailed link &mdash; just click <strong>Join</strong> at the right time. You don&rsquo;t need the app or even an account to join someone else&rsquo;s meeting: the link can open Teams in your web browser, where you type your name and wait to be let in.</p><h2>Check your camera and microphone first</h2><p>Before you go in, Teams shows a preview screen. Check you can see yourself, choose the right microphone and speaker if you have more than one, and switch the camera off if you would rather not be seen. Our free <a href=\"/webcam-mic-test/\">webcam and microphone test</a> lets you check both before the day.</p><h2>During the meeting</h2><p>The bar at the top of the meeting has everything you need: <strong>Mic</strong> to mute and unmute (Ctrl + Shift + M), <strong>Camera</strong> to turn it on or off (Ctrl + Shift + O), <strong>Share</strong> to show your screen or one window, <strong>Raise</strong> to put your hand up, and <strong>Chat</strong> to type to everyone without interrupting. Click <strong>Leave</strong> when you are done.</p><h2>Teams at home and Teams at work</h2><p>There&rsquo;s a free Teams for personal use with a normal Microsoft account, and the work version that comes with business Microsoft 365. If you have both, Teams can open the wrong one &mdash; our guide to <a href=\"/teams-keeps-opening-wrong-account/\">Teams opening the wrong account</a> sorts that out. We set up and support Teams as part of <a href=\"/microsoft-365-support/\">Microsoft 365</a>.</p>",
   points=["Open Teams and sign in with your Microsoft account","Find a person or group in Chat on the left","Click the camera or phone icon to call","Join a meeting from the link, with or without the app","Check your camera and microphone on the preview screen","Mute with Ctrl + Shift + M, camera with Ctrl + Shift + O","Click Share to show your screen during a call"],
   related=[("Microsoft 365 Support","/microsoft-365-support/"),("OneDrive, SharePoint &amp; Teams explained","/onedrive-sharepoint-teams-explained/"),("Confident Video Calling","/confident-video-calling/"),("Business IT Support","/business-it-support-subscriptions/")],
   faqs=[("Is Microsoft Teams free?","There&rsquo;s a free version for personal use, and a fuller version included with Microsoft 365 business plans (which can now be bought with or without Teams). We&rsquo;ll help you pick what fits."),("Do I need Teams installed, or can I use a browser?","Both work &mdash; the installed app is smoother for regular use, but you can join a meeting straight from a web browser if you prefer."),("How do I join a meeting someone sent me?","Click the Join link in the invite or email at the meeting time, choose your camera and microphone settings, then join. It really is that simple.")]),
 dict(slug="how-to-set-up-email-on-your-phone", cat="Home Users",
   title="How to Set Up Email on Your Phone",
   lede="Getting your email on your phone means you&rsquo;re never caught out away from the computer. Here is a simple, step-by-step guide that works for most phones and email accounts.",
   body="<p>Every phone is slightly different, but they all follow the same friendly pattern &mdash; and you usually only need your email address and password.</p><h2>Adding your account</h2><p>Open the <strong>Mail</strong> app (or the <strong>Outlook</strong> app, which we often recommend) and choose <strong>Add account</strong>. Pick your email type &mdash; Outlook/Microsoft, Gmail, or &lsquo;Other&rsquo; &mdash; then enter your email address and password. If your account uses <a href=\"/how-to-set-up-two-factor-authentication/\">two-factor authentication</a> (and it should), approve the prompt on your other device.</p><h2>Finishing up</h2><p>Give it a moment to download your messages, then add a signature if you like. If it won&rsquo;t connect, the password or account type is the usual culprit &mdash; or we&rsquo;ll happily set it up for you as part of <a href=\"/email-support/\">email support</a>.</p>",
   points=["Open the Mail or Outlook app on your phone","Choose Add account","Pick your email type (Outlook, Gmail or Other)","Enter your email address and password","Approve any two-factor security prompt","Wait for your messages to download","Add a signature if you like"],
   related=[("Email Support","/email-support/"),("Microsoft 365 Support","/microsoft-365-support/"),("How to set up 2FA","/how-to-set-up-two-factor-authentication/"),("Mobile &amp; Tablet Support","/mobile-tablet-support/")],
   faqs=[("Why won&rsquo;t my email work on my phone?","Usually a mistyped password, the wrong account type, or a two-factor step that needs approving. Double-check those first &mdash; or we&rsquo;ll sort it for you."),("Should I use the Outlook app or the built-in Mail app?","Either works. We often suggest the Outlook app for Microsoft 365 accounts as it handles calendar and security nicely, but the built-in app is fine too."),("Is it safe to have work email on my personal phone?","Yes, with sensible security &mdash; a screen lock and two-factor authentication. For business accounts we can apply policies that keep work data protected.")]),
 dict(slug="how-to-scan-a-document", cat="Home Users",
   title="How to Scan a Document",
   lede="Need to scan and send a form, letter or receipt? You can do it with a printer-scanner or simply with your phone. Here is how, step by step.",
   body="<p>There are two easy ways to scan &mdash; pick whichever you have to hand.</p><h2>Scanning with a printer or scanner</h2><p>Place the document face-down on the glass, then use the printer&rsquo;s app or the built-in <strong>Windows Scan</strong> app to capture it. Save it as a <strong>PDF</strong> somewhere you&rsquo;ll find it again, like your Documents folder.</p><h2>Scanning with your phone</h2><p>No scanner? Your phone is one. On many phones the <strong>Notes</strong> app (or a free scanner app) has a &lsquo;scan document&rsquo; option &mdash; hold the phone steady over the document in good light, let it capture, then crop and save as a PDF. From there you can email or upload it. If you&rsquo;d like a hand, just ask &mdash; see <a href=\"/printer-support/\">printer support</a>.</p>",
   points=["To scan with a printer, place the document face-down on the glass","Use the printer app or the Windows Scan app to capture it","Save it as a PDF where you can find it again","To scan with a phone, use Notes or a free scanner app","Hold the phone steady over the document in good light","Crop and save it as a PDF","Email or upload the file as needed"],
   related=[("Printer Support","/printer-support/"),("How to set up a printer","/how-to-set-up-a-printer/"),("Email Support","/email-support/"),("Microsoft 365 Support","/microsoft-365-support/")],
   faqs=[("Can I scan without a scanner?","Yes &mdash; your phone works brilliantly as a scanner using the Notes app or a free scanner app, saving straight to PDF."),("How do I save a scan as a PDF?","Most scanner apps and the Windows Scan app let you choose PDF as the file type when you save. PDF is best for forms and letters."),("How do I email a scanned document?","Save the scan, start a new email, and attach the PDF using the paperclip or &lsquo;attach&rsquo; button. If it&rsquo;s too big to send, or each page came out as its own PDF, our free <a href=\"/techies-pdf/\">Techies PDF program</a> makes it smaller and joins the pages into one PDF, without uploading it anywhere. We&rsquo;re happy to walk you through it.")]),
 dict(slug="how-to-make-your-laptop-battery-last-longer", cat="Windows",
   title="How to Make Your Laptop Battery Last Longer",
   lede="If your laptop doesn&rsquo;t last as long as it used to, a few simple changes can stretch each charge &mdash; and help the battery last for years. Here is how.",
   body="<p>Some quick habits make a real difference to how long each charge lasts, and how long the battery stays healthy overall.</p><h2>Get more from each charge</h2><p>The screen is the biggest drain, so <strong>turn down the brightness</strong>. Switch on <strong>Battery saver</strong> when you&rsquo;re unplugged (Settings &gt; System &gt; Power &amp; battery), close apps and browser tabs you&rsquo;re not using, and unplug accessories you don&rsquo;t need. You can see which apps use the most power in the same settings.</p><h2>Keep the battery healthy</h2><p>Avoid letting the laptop get very hot, and don&rsquo;t worry about leaving it plugged in occasionally &mdash; modern batteries cope fine. If it no longer holds a useful charge, the battery itself may be worn out, and we can usually <a href=\"/computer-repairs/\">replace it</a>. Not sure if it&rsquo;s worth it? Try our <a href=\"/repair-or-replace-advisor/\">repair-or-replace advisor</a>.</p>",
   points=["Turn down the screen brightness","Switch on Battery saver when unplugged","Close apps and browser tabs you are not using","Unplug accessories you do not need","Check which apps drain the most in Settings","Avoid letting the laptop get very hot","Replace a worn-out battery if it no longer holds charge"],
   related=[("How to check laptop battery health","/how-to-check-laptop-battery-health/"),("Computer Repairs","/computer-repairs/"),("Repair or Replace Advisor","/repair-or-replace-advisor/"),("Why is my computer slow?","/why-is-my-computer-slow/"),("Dell Laptops &amp; Desktops","/dell-hardware/"),("Laptop shuts down at 30 percent battery","/laptop-shuts-down-at-30-percent-battery/")],
   faqs=[("Should I leave my laptop plugged in all the time?","It&rsquo;s fine occasionally &mdash; modern laptops manage charging sensibly. For battery health, it&rsquo;s good to let it discharge and recharge sometimes rather than sitting at 100% forever."),("Why does my battery drain so fast?","Often high brightness, lots of background apps, or an ageing battery. The steps above help &mdash; and if it&rsquo;s worn out, a replacement restores it."),("Can a worn-out laptop battery be replaced?","Usually, yes &mdash; on many laptops we can fit a new battery. See <a href=\"/computer-repairs/\">computer repairs</a> for a no-fix-no-fee check.")]),
 dict(slug="how-to-take-a-screenshot", cat="Windows",
   title="How to Take a Screenshot on Windows",
   lede="A screenshot &mdash; a picture of what&rsquo;s on your screen &mdash; is the quickest way to show someone an error or a problem. Here is how to take one on a Windows computer.",
   body="<p>Screenshots are brilliant for showing us exactly what you&rsquo;re seeing. There are two easy ways.</p><h2>Snip just part of the screen</h2><p>Press <strong>Windows key + Shift + S</strong> together. The screen dims and you drag to select the area you want. The picture is copied, ready to <strong>paste with Ctrl + V</strong> into an email or message. This is the handiest method day to day.</p><h2>Capture the whole screen</h2><p>Press <strong>Print Screen</strong> (often labelled PrtScn) to copy everything. To save rather than just copy, open the <strong>Snipping Tool</strong> app, where you can capture, annotate and save your screenshot as an image file. Sending us a screenshot of an error helps us help you faster &mdash; see our <a href=\"/pre-call-checklists/\">get-ready checklists</a>.</p>",
   points=["Press Windows key plus Shift plus S to snip part of the screen","Drag to select the area you want","Paste it with Ctrl plus V into an email or message","Press Print Screen to copy the whole screen","Open Snipping Tool to capture, annotate and save","Save it as an image where you can find it","Attach or paste it to send it to us"],
   related=[("Get-Ready Checklists","/pre-call-checklists/"),("Start Remote Support","/remote-support/"),("Tech in Plain English","/plain-english/"),("Computer Fault Checker","/computer-fault-checker/")],
   faqs=[("Where do my screenshots get saved?","With Windows + Shift + S the image is copied ready to paste. Print Screen copies it too. The Snipping Tool lets you save it as a file wherever you choose."),("How do I screenshot just one window?","Click the window first, then press Alt + Print Screen to capture only that window, ready to paste."),("How do I send a screenshot to you?","Paste it straight into an email (Ctrl + V) or save it and attach it. It&rsquo;s the fastest way for us to see what&rsquo;s happening.")]),
 dict(slug="how-to-block-nuisance-calls-and-texts", cat="Home Users",
   title="How to Block Nuisance Calls and Texts",
   lede="Plagued by nuisance calls and spam texts? You can cut them right down and report the worst offenders. Here is how to take back your peace and quiet.",
   body="<p>There&rsquo;s a difference between annoying marketing and dangerous scams &mdash; these steps reduce both. (To learn to recognise scam messages, see our <a href=\"/spot-the-scam/\">Spot the Scam</a> quiz.)</p><h2>Block and silence</h2><p>On most phones you can <strong>block a number</strong> straight from the call log or a message. Many phones also offer <strong>Silence Unknown Callers</strong>, which sends unrecognised numbers to voicemail. To cut marketing calls, register free with the <strong>Telephone Preference Service</strong> at <a href=\"https://www.tpsonline.org.uk/\" target=\"_blank\" rel=\"noopener\">tpsonline.org.uk</a>.</p><h2>Report the bad ones</h2><p>Forward scam texts to <strong>7726</strong> (free) to report them to your network. Never press buttons or call back on a recorded scam message &mdash; just hang up. Your phone provider may also offer free call-blocking features or an app. If a scam has gone further, see <a href=\"/ive-been-scammed-what-to-do/\">what to do if you&rsquo;ve been scammed</a>.</p>",
   points=["Block a number from your call log or message screen","Turn on Silence Unknown Callers if your phone offers it","Register free with the Telephone Preference Service","Forward scam texts to 7726 to report them","Do not press buttons or call back on recorded scam calls","Use your provider&rsquo;s call-blocking features or app","Hang up on anything that feels like a scam"],
   related=[("Smishing &amp; Vishing","/smishing-and-vishing/"),("Spot the Scam","/spot-the-scam/"),("If you&rsquo;ve been scammed","/ive-been-scammed-what-to-do/"),("Online Safety","/online-safety/")],
   faqs=[("How do I stop marketing calls?","Register free with the Telephone Preference Service (tpsonline.org.uk). It won&rsquo;t stop scammers, who ignore the rules, but it cuts legitimate marketing calls."),("Should I answer numbers I don&rsquo;t recognise?","If in doubt, let it go to voicemail &mdash; a genuine caller will leave a message. Turning on Silence Unknown Callers does this automatically."),("A recorded message says &lsquo;press 1&rsquo; &mdash; what should I do?","Don&rsquo;t press anything &mdash; just hang up. Pressing buttons confirms your number is active and often leads to a scammer. See <a href=\"/smishing-and-vishing/\">scam calls</a>.")]),
 dict(slug="how-to-set-up-a-second-monitor", cat="Windows",
   title="How to Set Up a Second Monitor",
   lede="A second screen is one of the cheapest ways to make working at a computer easier and more comfortable. Here is how to set one up on Windows, step by step.",
   body="<p>Adding a second monitor is usually plug-and-play &mdash; Windows does most of the work.</p><h2>Plug it in</h2><p>Connect the monitor to a spare port on your computer &mdash; usually <strong>HDMI</strong> or <strong>USB-C</strong> &mdash; turn it on, and select the matching input on the monitor if needed. Windows normally detects it within a few seconds.</p><h2>Arrange your screens</h2><p>Go to <em>Settings &gt; System &gt; Display</em>. Choose <strong>Extend these displays</strong> to use both screens as one big workspace, then <strong>drag the screen boxes</strong> so they match how the monitors actually sit on your desk. Pick which one is your main screen, and you&rsquo;re done. If it&rsquo;s not detected, it&rsquo;s usually the cable or input &mdash; we can help, or sort the right kit via <a href=\"/new-computer-setup/\">new computer setup</a>.</p>",
   points=["Plug the monitor into your HDMI or USB-C port","Turn the monitor on and select the right input","Let Windows detect it automatically","Go to Settings, then System, then Display","Choose Extend these displays to use both screens","Drag the screen boxes to match your desk layout","Pick which screen is your main one"],
   related=[("New Computer Setup","/new-computer-setup/"),("Content Creator PCs","/content-creator-pcs/"),("Custom-Built PCs","/custom-pc-builds/"),("Computer Repairs","/computer-repairs/")],
   faqs=[("My second monitor is not detected &mdash; what now?","Check the cable is firmly in and the monitor is on the correct input, then in Display settings click Detect. A different cable or port often fixes it."),("Can I use a TV as a second screen?","Yes &mdash; most TVs work as a monitor over HDMI. They&rsquo;re great for bigger text, though a proper monitor is sharper up close."),("Which cable do I need?","Look at the ports on your computer and monitor &mdash; usually HDMI or USB-C. If you&rsquo;re unsure, tell us the make and model and we&rsquo;ll advise.")]),
 PS5_EMULATOR_POST,   # 10 Oct 2026: fake PS5 emulator downloads (ps5_emulator_post.py)
]

import datetime as _dt
import json as _json
import os as _os

_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
           "September", "October", "November", "December"]

# REAL publication dates, not invented ones.
#
# This used to be `_BASE - timedelta(days=_i * 12)` - every post handed a date twelve
# days before the next, counting back from a hard-coded 2026-05-20. Those dates were
# shown to readers as "Published <date>" and emitted as schema datePublished, and most
# of them predated this repository's first commit. It described a publishing history
# that never happened, on a site whose whole promise is that it does not invent things.
#
# content_dates.json now holds, per slug: `first` (when the post genuinely first
# appeared, seeded from git by seed_content_dates.py) and `last` (when its content last
# actually changed). A new post gets today. An unchanged post keeps its real date
# forever. Nothing here is generated.
_CD_PATH = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "content_dates.json")
try:
    with open(_CD_PATH, encoding="utf-8") as _f:
        _CONTENT_DATES = _json.load(_f)
except Exception:
    _CONTENT_DATES = {}

_TODAY_ISO = _dt.date.today().isoformat()
_cd_dirty = False


def _pretty(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, _MONTHS[m - 1], y)


for p in POSTS:
    _slug = p["slug"]
    _rec = _CONTENT_DATES.get(_slug)
    if not _rec:                       # genuinely new post - today is the truth
        _rec = {"first": _TODAY_ISO, "last": _TODAY_ISO}
        _CONTENT_DATES[_slug] = _rec
        _cd_dirty = True
    make_post(dt=_rec["first"], dt_pretty=_pretty(_rec["first"]), **p)

if _cd_dirty:
    with open(_CD_PATH, "w", encoding="utf-8", newline="\n") as _f:
        _json.dump(_CONTENT_DATES, _f, indent=1, sort_keys=True)

# ---------------- THE HUB ----------------
def hub():
    slug = "it-advice"
    desc = "Practical IT advice from 365 Techies — helpful guides on monthly support, home computers, business IT, Microsoft 365, cybersecurity and Windows, for homes and businesses across Dorset."
    groups = ""
    for c in CATS:
        cards = ""
        for p in POSTS:
            if p["cat"] != c:
                continue
            cards += f'''          <a class="post-card" href="/{p["slug"]}/">
            <p class="post-card__cat">{c}</p>
            <h3>{p["title"]}</h3>
            <p>{p["lede"]}</p>
            <span class="post-card__more">Read article &#8594;</span>
          </a>\n'''
        groups += f'''      <div class="blog-cat" data-cat="{c}">
        <div class="blog-cat-head" data-reveal><h2>{c}</h2></div>
        <div class="blog-grid" data-stagger>
{cards}        </div>
      </div>\n'''
    chips_html = "".join(f'          <button type="button" class="hub-chip" data-filter="{c}">{c}</button>\n' for c in CATS)
    # 13 Oct 2026 (nav audit): the posts above are only part of the advice. Every step-by-step guide built by
    # build_extra.build_new_page joins this index on its own (GUIDE_REGISTRY), so a new page can't be left with no way in.
    import re
    _post_slugs = {p["slug"] for p in POSTS}
    _robots = {p["slug"]: (p.get("robots") or "") for p in bp.PAGES}
    _local = re.compile(r"bournemouth|poole|dorset|christchurch|ferndown|wimborne|ringwood|new-forest|swanage|wareham|verwood|"
                        r"weymouth|dorchester|blandford|highcliffe|kinson|boscombe|southbourne|westbourne|broadstone|parkstone|purbeck")
    _tool = re.compile(r"-(test|checker|timer|clock|calculator|planner|sizer|map)$")
    def _words(ws):   # whole slug words only ("password" must not match "word")
        return re.compile(r"(^|-)(%s)(-|$)" % "|".join(ws.split()))
    _skip = re.compile(r"^play-|^it-support-for-|^websites-for-|(^|-)(service|services|plans|installation|repair|tune|lessons|gift|"
                       r"outsourced|contract)(-|$)|emergency-support|remote-support")      # games have /games/; services aren't guides
    _topics = [  # first match wins
        ("Email", _words("email emails outlook gmail mail virgin plusnet btinternet talktalk yahoo aol junara greenby eircom comcast "
                         "thunderbird mailbox google") ),
        ("Printers &amp; scanners", _words("printer printers print scan")),
        ("Scams, viruses &amp; security", _words("scam scams scammed scammer virus malware hacked hack security phishing vpn antivirus "
                                                 "mcafee norton defender remotely managed robot fraud breach hostage")),
        ("Wi-Fi, internet &amp; networks", _words("wifi broadband router mesh signal internet network ethernet nas mapped shared share "
                                                  "server cctv")),
        ("Dell computers", _words("dell latitude optiplex alienware precision xps vostro inspiron")),
        ("Victron, off-grid &amp; on the road", re.compile(r"(^|-)(victron|cerbo|vrm|solar|boat|campervan|motorhome|glamping)(-|$)|off-grid|holiday-let")),
        ("Older users &amp; accessibility", _words("elderly seniors assistive dyslexia sticky accessibility deceased")),
        ("Parents &amp; children", _words("parental parents family minecraft nintendo playstation xbox youtube")),
        ("Microsoft 365, Office &amp; business software", _words("office microsoft 365 onedrive word excel teams sharepoint sage "
                                                                 "quickbooks paye provider")),
        ("Windows &amp; PC problems", _words("windows pc computer computers laptop screen keyboard touchpad bluetooth monitor sound audio "
                                             "webcam startup bitlocker password update crashing heic photos cd alarm radio battery charging "
                                             "driver program programs boot logo xp gaming power")),
        ("Websites", _words("website websites wordpress wix squarespace web")),
    ]
    _other = "Everything else"
    _pin = {"the-set-of-folders-cannot-be-opened": "Email", "how-to-check-ssd-health": "Windows &amp; PC problems"}   # an Outlook error whose slug names no topic
    _by_topic = {}
    for _s, _label in build_extra.GUIDE_REGISTRY:
        if (_s in _post_slugs or "noindex" in _robots.get(_s, "noindex") or _local.search(_s) or _tool.search(_s)
                or _skip.search(_s)):
            continue
        _t = _pin.get(_s) or next((n for n, rx in _topics if rx.search(_s)), _other)
        _by_topic.setdefault(_t, {})[_s] = _label
    _order = [n for n, _ in _topics] + [_other]
    # one fold-out per topic (the FAQ's own <details> styling): 285 cards in a row was ~22,000px of scrolling on a phone
    guides_html = '        <div class="faq-wrap">\n' + "".join(
        f'''          <details class="faq" data-reveal>
            <summary>{t} ({len(_by_topic[t])})<span class="faq__icon" aria-hidden="true"></span></summary>
            <div class="faq__ans"><ul class="guide-list">{"".join(f'<li><a href="/{s}/">{l}</a></li>' for s, l in sorted(_by_topic[t].items(), key=lambda x: x[1].lower()))}</ul></div>
          </details>\n''' for t in _order if t in _by_topic) + '        </div>\n'
    _n_guides = sum(len(v) for v in _by_topic.values())
    content = "\n".join([
      hero(f'<a href="/">Home</a> <span>/</span> <span aria-current="page">IT Advice</span>',
           "// IT ADVICE HUB", 'IT advice <em class="grad grad--cyan">that actually helps</em>',
           "Helpful, jargon-free guides on getting the most from your technology — monthly support, home computers, business IT, Microsoft 365, cybersecurity and Windows. Tools, checklists and buyer&rsquo;s guides live in the <a href=\"/resources/\">resources hub</a>.",
           cta1=("Ask a techie", "/contact/"), cta2=("Call 01202 775566", "tel:+441202775566"),   # 28 Sep 2026: not the template's plans button
           chips=["Plain English", "Practical tips", "Updated regularly"]),
      f'''    <section class="section" style="padding-bottom:0" aria-label="Filter advice">
      <div class="wrap">
        <div style="display:flex;justify-content:center;margin-bottom:1.6rem">
          <button type="button" class="search-box" data-search-open>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>
            <span class="search-box__txt">Search guides, tools &amp; the whole site&hellip;</span>
            <kbd>/</kbd>
          </button>
        </div>
        <div class="hub-filter" id="advice-filter">
          <button type="button" class="hub-chip is-active" data-filter="all">All</button>
{chips_html}        </div>
      </div>
    </section>''',
      f'''    <section class="blog-section" aria-label="Advice articles">
      <div class="wrap">
{groups}      </div>
    </section>''',
      f'''    <section class="section section--alt" aria-label="Every step-by-step guide" id="all-guides">
      <style>.guide-list{{columns:2 280px;column-gap:2.4rem;margin:.3rem 0 .2rem;padding-left:1.1rem}}.guide-list li{{break-inside:avoid;margin:.38rem 0}}</style>
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow mono" data-reveal>// EVERY STEP-BY-STEP GUIDE</p>
          <h2 class="section-title" data-title>All {_n_guides} step-by-step guides, by topic<span class="title-underline"></span></h2>
          <p class="lede" data-reveal>Something not working, or not sure what to do? Find the closest one and follow the steps on that page.</p>
        </div>
{guides_html}      </div>
    </section>''',
      '''    <script>
    (function(){
      var f=document.getElementById('advice-filter'); if(!f) return;
      var cats=[].slice.call(document.querySelectorAll('.blog-cat'));
      f.addEventListener('click',function(e){
        var b=e.target.closest('.hub-chip'); if(!b) return;
        var v=b.getAttribute('data-filter');
        f.querySelectorAll('.hub-chip').forEach(function(x){x.classList.toggle('is-active',x===b);});
        cats.forEach(function(c){ c.style.display=(v==='all'||c.getAttribute('data-cat')===v)?'':'none'; });
      });
    })();
    </script>''',
      cta("Rather we just sorted it?",
          "Every guide here is something we handle for our customers every day. Get friendly monthly IT support for your home or business.",
          primary=("See Plans &amp; Prices", "/monthly-it-support/"), secondary=("Call 01202 775566", "tel:+441202775566")),
    ])
    def schema(s, _desc=desc):
        return graph([crumb(s, "IT Advice"), webpage(s, "IT Advice Hub", _desc, "CollectionPage")])
    add(slug=slug, title="IT Advice Hub | Helpful IT Guides | 365 Techies",
        desc=desc, og_title="IT Advice Hub | 365 Techies", schema=schema, content=content)
hub()

w = write_all()
print("Wrote %d pages total:" % len(w))
print("  ... including IT Advice Hub + %d posts" % len(POSTS))

# ---------------- regenerate sitemap.xml with every page ----------------
import os
# Sitemap lastmod. Every one of the 643 URLs used to claim it changed today, on every
# build. Google's guidance is that lastmod is used only where it is "consistently and
# verifiably accurate" - a blanket build-date stamp tells it nothing and, once spotted
# as noise, gets ignored entirely. Posts now report the date their content genuinely
# last changed; everything else omits lastmod rather than assert something untrue.
LM = bp.TODAY   # fallback only - see _lastmod_for() below
# 10 Oct 2026: the homepage is hand-written, so the build has no hash for it - and its <lastmod> was LM, today, on every
# build: the build-date stamp the rest of this file exists to prevent, and a sitemap.xml that changed every midnight.
# It now carries the date the page itself states in its schema (bump that by hand when the homepage's words change).
import re as _lre
try:
    _hm = _lre.search(r'"dateModified":\s*"(\d{4}-\d\d-\d\d)"',
                      open(os.path.join(bp.BASE, "index.html"), encoding="utf-8").read())
    if _hm:
        LM = _hm.group(1)
except OSError:
    pass


def _lastmod_for(slug):
    """Real change date if we know it, else no lastmod at all.

    Delegates to build_pages, which hashes every page as it is written - so this
    covers all 640-odd URLs, not just the posts.
    """
    return bp.lastmod_for(slug)
urls = ['''  <url>
    <loc>https://365techies.co.uk/</loc>
    <lastmod>%s</lastmod>
    <image:image><image:loc>https://365techies.co.uk/og-image.jpg</image:loc><image:title>365 Techies — Monthly IT Support for Homes &amp; Businesses</image:title></image:image>
    <image:image><image:loc>https://365techies.co.uk/images/logo-365-techies.png</image:loc><image:title>365 Techies logo</image:title></image:image>
  </url>''' % LM]
for p in bp.PAGES:
    if "noindex" in (p.get("robots") or ""): continue   # 13 Sep 2026 (SEO audit): a noindex page has no place in the sitemap
    _lm = _lastmod_for(p["slug"])
    # 24 Dec 2026: name the guide's own picture (guide_pics.py), so image search finds it
    _gk = bp._gp.GUIDES.get(p["slug"])
    _im = '<image:image><image:loc>https://365techies.co.uk/images/guide/%s-720.webp</image:loc></image:image>' % bp._gp.PICS[_gk][0] if _gk else ''
    if _lm:
        urls.append('  <url><loc>https://365techies.co.uk/%s/</loc><lastmod>%s</lastmod>%s</url>' % (p["slug"], _lm, _im))
    else:
        urls.append('  <url><loc>https://365techies.co.uk/%s/</loc>%s</url>' % (p["slug"], _im))
sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
      'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
      + "\n".join(urls) + "\n</urlset>\n")
with open(os.path.join(bp.BASE, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sm)
print("Wrote sitemap.xml with %d URLs" % (len(bp.PAGES) + 1))

# ---------------- href guard: catch links that are structurally impossible ----------------
# cta() and hero() take (label, href) TUPLES. Passing two loose strings does not raise -
# Python indexes the string, so primary[0]/[1] become the first two CHARACTERS and you
# ship <a href="h">C</a>. That is exactly what happened on the rebuild case study: two
# dead buttons at the bottom of a funnel page, live, until Steve clicked them. A link
# check that only tests hrefs starting with "/" cannot see it, which is why this looks
# for links that are structurally wrong rather than links that 404.
import re as _hre
_HREF_OK = _hre.compile(r'^(/|https?:|tel:|mailto:|sms:|#|mailto|javascript:void)')
_bad_href = []
_SCRIPTS = _hre.compile(r'<script[\s>].*?</script>', _hre.S | _hre.I)
for _p in bp.PAGES:
    # Strip <script> bodies first. Tools on this site build hrefs at runtime
    # (href="'+amzn(q)+'"), which is correct JavaScript and not a broken link -
    # 37 such false positives on the first run, all legitimate.
    _c = _SCRIPTS.sub('', str(_p.get('content') or ''))
    for _m in _hre.finditer(r'<a\s[^>]*href="([^"]*)"', _c):
        _h = _m.group(1).strip()
        if _h and not _HREF_OK.match(_h):
            _bad_href.append((_p['slug'], _h))
        elif _h == '':
            _bad_href.append((_p['slug'], '(empty)'))
if _bad_href:
    print('  HREF WARNING: %d link(s) with an impossible target - almost always a '
          '(label, href) tuple passed as two strings:' % len(_bad_href))
    for _s, _h in _bad_href[:8]:
        print('    /%s/  ->  href=%r' % (_s, _h))

# ---------------- snippet guard: shout about anything Google will truncate ----------------
# A description over the _meta_desc limit gets amputated mid-sentence with an
# ellipsis, and a title over 60 characters gets cut off in the results. Both
# silently cost clicks on pages that already rank, which is why 105 page-one
# pages were earning 0.94% CTR before anyone noticed. Overrides: snippets_data.py.
# ---------------- PHP guards: structure, and the include-scope rule ----------------
# Neither of these is a style check. A function-scope include of pcm-review.php
# unsets $RV_Q for the whole request, so the mail queue reads back empty and writes
# to nowhere - silently, behind @, with the caller told it succeeded. That cost the
# portal welcome two days of total silence in July 2026 and also broke review and
# job-done emails for bookings made through our own page. The build shouts now.
import subprocess as _sp
for _tool, _label in (("tools_phpcheck.py", "PHP structure"),
                      ("tools_check_libscope.py", "mail-library include scope")):
    try:
        _cmd = ["py", "-X", "utf8", _tool, "--quiet"]
        if "phpcheck" in _tool: _cmd.append("api/*.php")
        _r = _sp.run(_cmd,
                     capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__)))
        if _r.returncode != 0:
            print("  PHP WARNING (%s):" % _label)
            for _line in (_r.stdout or "").strip().splitlines():
                if _line.strip(): print("    " + _line.rstrip())
    except Exception as _e:
        print("  PHP WARNING: could not run %s (%s)" % (_tool, _e))

from html import unescape as _unesc
# Run the override table's own self-test as part of the build. It was only wired
# to __main__, so a duplicate slug - which a Python dict literal resolves by
# silently discarding the earlier entry and its description - got through twice
# before anyone ran the file directly. A guard nobody runs is not a guard.
import snippets_data as _sd
_sn_problems = _sd.check()
if _sn_problems:
    print("  SNIPPETS_DATA FAILED %d CHECK(S):" % len(_sn_problems))
    for _p in _sn_problems:
        print("    " + _p)
# Test the ACTUAL rendered snippet, not the source length - _meta_desc trims a
# long description at a sentence boundary where it can, and that result is fine.
# The defect is only the ellipsis it falls back to when it cannot.
_bad_desc = [p["slug"] for p in bp.PAGES
             if bp._meta_desc(str(p.get("desc") or "")).rstrip().endswith("&hellip;")]
_bad_title = [p["slug"] for p in bp.PAGES
              if len(_unesc(str(p.get("title") or ""))) > 60]
if _bad_desc or _bad_title:
    print("  SNIPPET WARNING: %d descriptions get cut with an ellipsis, "
          "%d titles over 60 chars (Google truncates)."
          % (len(_bad_desc), len(_bad_title)))
    for _s in (_bad_desc + _bad_title)[:6]:
        print("    /%s/" % _s)
    print("    Fix in snippets_data.py; audit with tools_check_snippets.py")

# ---------------- regenerate llms.txt (AI grounding) from the live pages — never drifts ----------------
import html as _html
def _clean(s): return _html.unescape((s or "")).replace("\n", " ").strip()
LLMS_HEADER = """# 365 Techies

> 365 Techies (365 Techies Limited) is a family-run IT support company and managed service provider, established in 1995, providing monthly IT support and one-off computer help for homes, retired & disabled people, sole traders and small businesses: remotely anywhere in the UK, and in person across Bournemouth, Christchurch, Poole and the rest of Dorset. Dell specialists, Microsoft Partner, certified Microsoft Office Specialists and Malwarebytes Partner. Rated 4.9/5 on Google. Phone: 01202 775566. Text (SMS only): 07520 615332.

## Key facts
- Company: 365 Techies Limited, registered in England & Wales, company number 11073501
- Phone: 01202 775566 — Text (SMS only): 07520 615332 — Email: help@365techies.co.uk
- Hours: Monday–Friday, 9am–5pm
- Based in Bournemouth; helps homes and small businesses anywhere in the UK remotely, and visits across Dorset, the New Forest and Hampshire
- Rated 4.9/5 on Google; family-run since 1995; no call-out fee, no contracts, cancel anytime
- Free Windows app: "365 PC Manager" (https://365techies.co.uk/free-pc-health-check/) — a free PC health check for Windows 10 & 11 made by 365 Techies: health score, drive (SMART) health, network safety (firewall, router openings, Remote Desktop, SMB1), a programs check (two security programs, unneeded tune-up tools and driver updaters), Windows Update and printer checks, every drive with move-to-a-drive-with-room, one-tap boost, live performance graphs, backup (incl. OneDrive) & startup checks and a plain-English report. Free forever, no sign-up; reads the PC and changes nothing without a tap; distinct from Microsoft's "PC Health Check" (Windows 11 eligibility tool) and Microsoft's "PC Manager" utility — which, notably, is NOT officially available in the UK Microsoft Store (region-limited as of mid-2026), whereas 365 PC Manager is UK-made and UK-available. For support-plan customers it also manages computer-service appointments in-app (book/change/cancel real slots), sends Windows notification reminders the day before and 15 minutes before each visit (with a plug-your-backup-drive-in prompt and one-tap "I'm ready to connect"), and delivers a written report after every service with advice and recommendations. Also shows live laptop power draw with estimated yearly running cost at the user's own tariff, and can link a Victron VRM (live solar/battery dashboards) or Home Assistant
- Free Windows program: "Techies One" (formerly Techies One Mail; https://365techies.co.uk/techies-one-mail/) - a free program for Windows 10 & 11 made by 365 Techies. Mail: email, calendar and address book that replaces Windows Mail, Outlook Express and Windows Live Mail; settings for BT, Sky, Plusnet, Gmail, Yahoo, AOL and Outlook.com built in; plain-English scam warnings, one-press block sender, All inboxes, its own email folders, new-email notifications while it runs, Clean up, a big-button Simple view; contacts with postal addresses for envelopes, labels and a Christmas card list; brings in old emails from Outlook .pst and .msg files, Windows Live Mail, Windows Mail and Thunderbird (Outlook Express files experimental) into mailboxes kept on the PC; backups to a USB stick or OneDrive. Albums: the photos on the PC, USB sticks, camera cards and cloud folders in date order, with slideshows, short films, Looking back memories (only if the user says yes), names and captions the user types (no face recognition), simple photo fixes always saved as copies, printing, photo-frame copies and albums shared by link from the user's own OneDrive, and Picasa's stars, captions and albums brought across; Google Photos cannot be shown. Help on every screen with a How do I...? search and Show me where (a ring round the button). Letters: ready-made letters and CVs saved as Word files, PDF or email in one click. Sums: budgets and accounts saved as Excel files. Files: the PC, USB sticks and cloud folders in one window, with Space (duplicates and biggest files, removed to the Recycle Bin), Share a link (from the user's own OneDrive, by WhatsApp or email; the user presses Send) and Dictate (needs the internet). The program is free with no adverts; help is paid; signed by 365 Techies Ltd; Windows only (no Mac or phone version)
- Free Windows program: "Techies Move" (https://365techies.co.uk/techies-move/) - a free program for Windows 10 & 11 made by 365 Techies that moves a person's files from an old PC to a new one through a USB stick or external hard drive: Desktop, Documents, Pictures, Videos, Music, Downloads and any added folder; favourites from Microsoft Edge, Google Chrome (including Google-account favourites), Brave and Firefox as a bookmarks file; Outlook data files (.pst) and signatures; a list of email accounts (classic Outlook, new Outlook, Thunderbird) with settings and plain advice for BT, Sky, Virgin Media, TalkTalk, Plusnet, Gmail and Outlook.com; the desktop picture; and lists of programs, printers and Wi-Fi networks, with Windows reinstalling many programs on the new PC. It says what size of USB stick is needed (counting before you buy), never reads or copies passwords (it lists the ones to check while the old PC still works), never deletes or overwrites anything (a different file of the same name is kept as "(from old PC)"), and can keep the stick as a backup afterwards (new and changed files added, earlier versions kept, a weekly Windows reminder). Nothing is uploaded and it never contacts 365 Techies. It cannot copy installed programs or passwords, needs a USB stick or drive (no PC-to-PC over Wi-Fi yet), and both PCs need Windows 10 or 11 64-bit (not Windows 7 or 8). Made because Microsoft removed Windows 11's PC-to-PC Migration in September 2026. Free, signed by 365 Techies Ltd
- Free Windows program: "Techies PDF" (https://365techies.co.uk/techies-pdf/) - a free offline PDF editor for Windows 11 & 10 made by 365 Techies: read, fill in and sign PDF forms (a typed, drawn or photographed signature; not a certified digital signature), add text, highlights and drawings, join (merge/combine) PDFs, turn (rotate), move and take out pages, split a PDF (some pages as a new PDF, or one PDF per page), make a PDF smaller for email (compress), turn photos into a PDF, copy the words out, and put a password on (AES-256) or take one off (only with the password). Everything happens on the PC and works without the internet once installed: nothing is uploaded and it never contacts 365 Techies. It cannot change the words already in a PDF, has no PDF to Word or OCR yet, and is Windows only. Free, no adverts or watermark, signed by 365 Techies Ltd
- Heritage: built and ran the Dorset Microsoft Education Resource Centre (a training centre in Winton, Bournemouth, on their own computer network) from 1998 to 2008; were also the IT support partner for Mercedes-Benz Pentagon across the south coast of England from 1998 to 2008, upgrading the computers in their garages in 2001 and beginning remote support then; then ran a computer sales, service and support centre in Moordown, Winton from 2008 to 2017; moved to the Kinson Community Centre, Bournemouth in 2017, providing community IT support in person (when it can't be done remotely); some customers from that era are still supported today
- Notable business clients (past & present): IT support partner for Mercedes-Benz Pentagon across the south coast (1998-2008); supported David F Green & Associates and then the Poole financial advisers PFM Associates from 1997 to 2016, through the 2003 acquisition, with IT migration, office relocation and IT sales & support; and since 2016 support Emblem Sports Cars (Poole), the South Coast's independent Ferrari, Maserati & Lamborghini specialists, including their car diagnostic systems; and provide IT sales, servicing and support to Vivid Websites (a Bournemouth web agency behind sites for Bournemouth & Poole College, Upton Country Park and more local organisations and events) since 2010; and provide IT sales, servicing and support to Beckox Plastic Fabrications (a Poole specialist plastic fabricator whose own blue-chip clients include Rolls-Royce, Merck and Wessex Water) since 2001

## Plans & prices
- Home IT support: £18.25/month per computer; add Microsoft 365 for £4.85/month per user
- Business IT support: from £24.38/month per computer (tailored to the team)
- One-off computer & laptop repairs: no subscription — free diagnosis, no-fix-no-fee, 12-month warranty, no call-out fee
- Microsoft 365 for home users: £4.85 per user/month (business plans are priced per plan)
- AI voice receptionist: from £95/month — other AI services: monthly service subscription, with the one-off design/build quoted by complexity
"""
llms_lines = [LLMS_HEADER, "## Pages\n",
              "- [365 Techies — IT Support & Computer Repair, Bournemouth & Dorset](https://365techies.co.uk/): Friendly IT support and computer repairs for homes and businesses, remotely anywhere in the UK and in person across Bournemouth, Christchurch, Poole and Dorset. Rated 4.9 on Google, family-run since 1995."]
_llms_row = {}
for _p in bp.PAGES:
    if _p.get("nosearch"):   # a page kept hidden for now (e.g. /games/) is not offered to AI tools either
        continue
    _llms_row[_p["slug"]] = "- [%s](https://365techies.co.uk/%s/): %s" % (_clean(_p["title"]), _p["slug"], _clean(_p.get("desc", "")))
    llms_lines.append(_llms_row[_p["slug"]])
with open(os.path.join(bp.BASE, "llms-full.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(llms_lines) + "\n")

# 24 Dec 2026 (search + AI check): Claude's own page reader took in the first 17% of the old 234 KB llms.txt and none of the last 40%, so the
# short file comes first: who we are, where we help, every price, the pages that matter. The full list is llms-full.txt.
# Prices come from the same constants as the pages where one exists; the rest are on /it-support-cost-guide/. No competitor names in here.
import web_prices as _wp, virgin_phone_page as _vp
_REVAMP = ("£%d if booked by 31 March 2027, then £%d" % (_wp.REVAMP, _wp.REVAMP_AFTER)) if _wp.REVAMP_OPEN else "£%d" % _wp.REVAMP_AFTER
LLMS_SHORT = f"""# 365 Techies

> 365 Techies is a family-run IT support company in Bournemouth, England, established in 1995. We fix computer, email, printer and Wi-Fi problems remotely for homes and businesses anywhere in the UK, and we visit across Bournemouth, Christchurch, Poole and the rest of Dorset. Rated 4.9 out of 5 on Google. Phone 01202 775566, text 07520 615332 (texts only), email help@365techies.co.uk.

## Who we help, and where
- Homes, retired people, disabled people, home workers, sole traders and small businesses.
- Remote help: anywhere in the UK. The customer watches everything on their own screen, and our access ends when the job is done.
- Visits, and free collection of a computer for repair: Bournemouth, Christchurch, Poole and the rest of Dorset, with no call-out fee.
- Windows PCs and laptops, Android phones and tablets, printers, Wi-Fi, email and Microsoft 365. We don't repair Apple devices, but we can move a Virgin Media email address to Gmail from any device, including an iPhone or iPad.
- Open Monday to Friday, 9am to 5pm.

## What it costs
We are not VAT registered, so there is no VAT to add. Prices are agreed before any work starts.
- One-off remote fix, anywhere in the UK: usually £60. No fix, no fee.
- Reinstall Windows 10 or 11 with files backed up first: £60 fixed, done remotely anywhere in the UK.
- Upgrade to Windows 11 from Windows 10, 8.1, 8 or 7: £60 fixed, done remotely anywhere in the UK.
- Move a Virgin Media, blueyonder, ntlworld or virgin.net email address to Gmail: £{_vp.PHONE_MOVE_PRICE} an address, anywhere in the UK, paid when the move is finished.
- Gaming PC tune-up, done remotely: £65.
- Home IT support plan: £18.25 a month per person, per computer. Unlimited remote help and a full service every six weeks with a written report. £23.10 with Microsoft 365. No contract.
- Business IT support plan: from £24.38 a month per person, per computer. No lock-in.
- Business support with Microsoft 365 included: Business Care £37 or Business Care Plus £48 per person a month. The support is month to month; the Microsoft 365 licence runs for Microsoft's 12-month year.
- Locked out of a Microsoft 365 admin account: £20 minimum for the investigation, and anything more is quoted first.
- Repairs to computers we collect: free diagnosis, no fix no fee, 12-month warranty.
- Refurbished Dell computers with a 12-month guarantee: from £510.
- New website {_wp.P_NEW.replace("&pound;", "£")}, website revamp {_REVAMP}, website care £{_wp.MONTHLY} a month.
- AI voice receptionist: from £95 a month.
Full list with explanations: https://365techies.co.uk/it-support-cost-guide/

## Get help
@@HELP@@

## Services
@@SERVICES@@

## Free programs we make for Windows 10 and 11
@@APPS@@

## Free tools that run in the browser
@@TOOLS@@

## Guides people use most
@@GUIDES@@

## About us
- 365 Techies Limited, registered in England & Wales, company number 11073501.
- Family-run since 1995. Microsoft Partner, certified Microsoft Office Specialists, Malwarebytes Partner and Dell specialists. We are independent of Dell.
@@ABOUT@@

## Everything else
- [Full list of our {len(_llms_row) + 1} pages, with fuller notes on our free programs](https://365techies.co.uk/llms-full.txt)
"""
_LLMS_GROUPS = {
  "HELP": "remote-support contact book-service pay",
  "SERVICES": "remote-it-support home-it-support-plans business-it-support-plans preventative-maintenance move-my-virgin-email windows-reinstall windows-11-upgrade-service email-support microsoft-365-support "
              "locked-out-microsoft-365-admin-account printer-support virus-removal scam-recovery slow-computer-repair computer-repairs data-recovery data-migration cybersecurity-support switching-it-provider "
              "it-support-uk-europe refurbished-dell-for-sale refurbished-dell-laptops-bournemouth web-design-hosting ai/voice-agents",
  "APPS": "free-pc-health-check techies-one-mail techies-move techies-pdf",
  "TOOLS": "computer-spec-checker pc-benchmark wifi-signal-test broadband-speed-checker is-it-down webcam-mic-test keyboard-test dead-pixel-test password-breach-checker email-security-checker free-tools",
  "GUIDES": "virgin-media-email-moving-to-junara move-virgin-media-email-to-gmail it-support-cost-guide change-your-email-address-everywhere it-jargon-buster resources",
  "ABOUT": "about reviews areas-covered faqs",
}
_llms_short = LLMS_SHORT
for _g, _slugs in _LLMS_GROUPS.items():
    _gone = [x for x in _slugs.split() if x not in _llms_row]
    if _gone:   # never stop a build for this: the Dell stock page, for one, is hidden whenever nothing is on the shelf
        print("  llms.txt: left out, hidden or gone: " + ", ".join(_gone))
    _llms_short = _llms_short.replace("@@%s@@" % _g, "\n".join(_llms_row[x] for x in _slugs.split() if x in _llms_row))
with open(os.path.join(bp.BASE, "llms.txt"), "w", encoding="utf-8") as f:
    f.write(_llms_short)
print("Wrote llms.txt (%d characters) and llms-full.txt with %d pages" % (len(_llms_short), len(_llms_row) + 1))

# ---------------- client-side search index (site search overlay) ----------------
import re as _sre, html as _shtml, json as _sjson
_TOOL_SLUGS = set()
try:
    for _tk, _tv in bp.TOOLS.items():
        _th = (_tv[1] if isinstance(_tv, (list, tuple)) else (_tv.get("href") if isinstance(_tv, dict) else "")) or ""
        _th = _th.strip("/")
        if _th and "/" not in _th:
            _TOOL_SLUGS.add(_th)
except Exception:
    pass
_BLOG_SLUGS = set(p["slug"] for p in POSTS)
_COMPANY_SLUGS = {"about", "about-us", "our-values", "our-story", "meet-the-team", "reviews", "careers",
                  "contact", "accessibility-statement", "privacy-policy", "cookie-policy", "terms",
                  "sustainability", "why-choose-365-techies", "accreditations", "case-studies",
                  "areas-covered", "service-level-agreement", "gdpr-it-compliance", "reviews-testimonials"}

def _s_txt(s):
    return _sre.sub(r"\s+", " ", _shtml.unescape(_sre.sub(r"<[^>]+>", " ", s or ""))).strip()

def _s_title(t):
    t = _shtml.unescape(_sre.sub(r"<[^>]+>", " ", t or ""))
    t = _sre.sub(r"\s*[|]\s*365 Techies.*$", "", t).strip()
    return _sre.sub(r"\s+", " ", t) or (t or "")

def _s_headings(content):
    content = _sre.sub(r"<!--tbe-->.*?<!--/tbe-->", "", content or "", flags=_sre.S)   # the tips sign-up box is on every article, not about any of them
    hs = _sre.findall(r"<h[1-3][^>]*>(.*?)</h[1-3]>", content, _sre.S)
    return " ".join(_s_txt(h) for h in hs)[:220]

def _s_cat(s):
    if s in _TOOL_SLUGS:
        return "Free tools"
    if s.startswith(("outlook-", "new-outlook-")) or s in ("the-set-of-folders-cannot-be-opened", "cant-open-attachments-in-outlook", "how-to-add-gmail-to-outlook", "how-to-go-back-to-classic-outlook", "recreate-outlook-profile-without-losing-emails"):
        return "Outlook help"
    if s.startswith("computer-repair-near-me-service-support-") or s.startswith("computer-repair-") or (s.startswith("it-support-") and not s.startswith("it-support-for-") and s not in ("it-support-by-industry", "it-support-uk-europe")):
        return "Areas we cover"
    if s.startswith(("dell-", "refurbished-", "threadripper", "custom-pc", "content-creator")) or s in ("gaming-pcs", "are-refurbished-laptops-any-good", "refurbished-vs-new-laptop", "is-it-safe-to-buy-a-refurbished-laptop", "worth-repairing-old-laptop", "how-to-choose-a-laptop"):
        return "Computers & hardware"
    if s in _BLOG_SLUGS or s.startswith(("how-to-", "what-is-", "is-it-", "are-", "should-i-")) or s.endswith("-guide"):
        return "Guides & advice"
    if s in _COMPANY_SLUGS:
        return "About 365 Techies"
    return "Support & services"

_sindex = [{"u": "", "t": "365 Techies — IT Support & Computer Repair", "c": "About 365 Techies",
            "d": "Friendly IT support and computer repairs for homes and businesses across Bournemouth, Poole and Dorset.", "h": "home"}]
for _p in bp.PAGES:
    _sl = _p.get("slug")
    if not _sl or _p.get("nosearch"):   # nosearch: a page kept out of the site's own search (e.g. /games/ while hidden)
        continue
    _sindex.append({"u": _sl, "t": _s_title(_p.get("title", "")), "c": _s_cat(_sl),
                    "d": _s_txt(_p.get("desc", ""))[:170], "h": _s_headings(_p.get("content", ""))})
with open(os.path.join(bp.BASE, "search-index.json"), "w", encoding="utf-8") as f:
    _sjson.dump({"v": bp.TODAY, "pages": _sindex}, f, ensure_ascii=False, separators=(",", ":"))
import os as _sos
_ssize = _sos.path.getsize(os.path.join(bp.BASE, "search-index.json"))
print("Wrote search-index.json with %d pages (%dKB)" % (len(_sindex), _ssize // 1024))

# ---------------- website-projects feed ----------------
# The journeys as data, for /portal/ to render to signed-in customers - and for
# anyone else who wants it. Same source as the case-study pages themselves
# (projects_data.py), so the portal cannot drift out of step with the public
# pages the way three hand-maintained copies of the dates certainly would.
# Public on purpose: it contains nothing a visitor cannot already read on
# /website-rebuild-seo-case-study/, and only clients who agreed to be named are
# in it (see the permission note at the top of projects_data.py).
import projects_data as _proj
_feed = _proj.feed(bp.TODAY)
with open(os.path.join(bp.BASE, "projects-feed.json"), "w", encoding="utf-8") as f:
    _sjson.dump(_feed, f, ensure_ascii=False, separators=(",", ":"))
print("Wrote projects-feed.json (%d project(s), %d milestones)"
      % (len(_feed["projects"]), sum(len(p["milestones"]) for p in _feed["projects"])))

# ---------------- guard: entities in plain-text destinations ----------------
# A string bound for esc() or .textContent is PLAIN TEXT. An HTML entity in it
# is shown to the customer literally - and every instance found on 2026-08-01
# was in an ERROR message on the booking page, so the one moment something had
# already gone wrong was also the moment the site looked broken:
#     "We couldn&rsquo;t reach our booking system just now."
# Cheap to write, impossible to spot by eye in a 5,000-line generator.
import re as _re, os as _osg
_ENT_PAT = _re.compile(r"&(?:rsquo|lsquo|ldquo|rdquo|mdash|ndash|nbsp|amp|hellip|times);")
_ent_bad = []
for _f in ("booking_app.py", "build_pages.py", "build_extra.py"):
    _fp = _osg.path.join(bp.BASE, _f)
    if not _osg.path.exists(_fp):
        continue
    for _n, _line in enumerate(open(_fp, encoding="utf-8"), 1):
        # only lines that hand a literal to a plain-text sink
        if not _re.search(r"\.textContent\s*=\s*'|\boops\('|return '", _line):
            continue
        _m = _re.search(r"'([^']*)'", _line)
        if _m and _ENT_PAT.search(_m.group(1)):
            _ent_bad.append("%s:%d  %s" % (_f, _n, _m.group(1)[:70]))
if _ent_bad:
    raise SystemExit(
        "\n*** HTML entities in plain-text strings (they will show literally) ***\n"
        + "\n".join("   " + b for b in _ent_bad)
        + "\nUse the real character (\\u2019 \\u2014 ...) - these go to esc()/textContent.\n")

# ---------------- guard: every published review comes from canonical ----------
# These are real named people, published under their names at 5 stars. On
# 2026-08-01 the owner read 14 reviews off the live Google profile and SIX
# hand-typed copies scattered through the builders turned out to disagree with
# reviews_data.py - Alan Bevis had a sentence that existed nowhere else, and
# Heather's and Dean Robertson's had a comma promoted to a full stop so a
# fragment read as a whole sentence. A second list is how that happens, so this
# guard bans the second list rather than trusting anyone to keep two in step.
#
# Two rules:
#   1. No builder may contain a reviews_block([...]) literal - use pick("Name").
#   2. index.html is HAND-MAINTAINED (build_blog.py never regenerates it), so
#      its quotes are checked against canonical here or nowhere. That file is
#      exactly where the wrong John Holloway quote lived for the site's whole
#      life, in the visible testimonial AND the Review JSON-LD.
import reviews_data as _rv
_rev_bad = []

for _f in ("build_pages.py", "build_extra.py", "build_local.py"):
    _fp = _osg.path.join(bp.BASE, _f)
    if not _osg.path.exists(_fp):
        continue
    _src = open(_fp, encoding="utf-8").read()
    if _re.search(r"reviews_block\(\s*\[", _src):
        _rev_bad.append("%s: hand-typed reviews_block([...]) - use "
                        "reviews_block(pick(\"Name\", ...))" % _f)
    # The quote="..." form escaped the first refactor and drifted for months:
    # the case-studies page had Vince Jones with an invented em-dash and a
    # silently capitalised "Without", and David Hagner missing a whole sentence
    # with no ellipsis. Any literal longer than a few words is a retyped review.
    for _m3 in _re.finditer(r'quote="([^"]{40,})"', _src):
        _rev_bad.append("%s: hand-typed quote=\"%s...\" - use quote=BY_NAME[\"Name\"]"
                        % (_f, _m3.group(1)[:52]))

_ENTS = [("&rsquo;", u"’"), ("&lsquo;", u"‘"), ("&ldquo;", u"“"),
         ("&rdquo;", u"”"), ("&mdash;", u"—"), ("&ndash;", u"–"),
         ("&hellip;", u"…"), ("&amp;", "&")]


def _rvnorm(s):
    for _a, _b in _ENTS:
        s = s.replace(_a, _b)
    return _re.sub(r"\s+", " ", s).strip()


_home = _osg.path.join(bp.BASE, "index.html")
if _osg.path.exists(_home):
    _ht = open(_home, encoding="utf-8").read()
    # visible testimonials: <blockquote>&ldquo;...&rdquo;</blockquote> then the name
    _pairs = _re.findall(
        r"<blockquote>&ldquo;(.*?)&rdquo;</blockquote>\s*"
        r"<figcaption[^>]*><strong>(.*?)</strong>", _ht, _re.S)
    # JSON-LD Review nodes
    _pairs += [(_q, _n) for _n, _q in _re.findall(
        r'"Person",\s*"name":\s*"(.*?)".*?"reviewBody":\s*"(.*?)"', _ht, _re.S)]
    for _q, _n in _pairs:
        _canon = _rv.BY_NAME.get(_n)
        if _canon is None:
            _rev_bad.append(
                "index.html: %r is not in reviews_data.REVIEWS. If the quote was "
                "withdrawn, pick another customer - do not paste the text back." % _n)
        elif _rvnorm(_q) != _rvnorm(_canon):
            _rev_bad.append(
                "index.html: %s does not match canonical\n"
                "      page : %s\n      canon: %s" % (_n, _rvnorm(_q)[:110],
                                                      _rvnorm(_canon)[:110]))

if _rev_bad:
    raise SystemExit(
        "\n*** review text is not coming from reviews_data.py ***\n"
        + "\n".join("   " + b for b in _rev_bad)
        + "\nThese are real named customers. One list, or it drifts - see the\n"
          "docstring in reviews_data.py for what happened last time.\n")

# ---------------- guard: Bournemouth365 pages stay fast and clean -------------
# The section's footer states "No ads. No paywall. No consent wall... built to
# load fast on beach 4G." That claim must stay true unattended, so it is
# enforced, not hoped: each /bournemouth/ page must stay under 300KB of HTML,
# load at most 15 resources, and fetch from no third-party host beyond the
# site's existing analytics. If this fires, remove weight - don't raise the cap.
import glob as _bmglob
_bm_bad = []
_BM_ALLOWED_HOSTS = {"365techies.co.uk", "www.googletagmanager.com",
                     "www.google-analytics.com", "region1.google-analytics.com",
                     # the site's font CDN - the privacy-first EU host chosen
                     # deliberately in the GDPR fix; not an ad or tracker host
                     "fonts.bunny.net"}
# Recursive on purpose. The built live-map app lives two levels down at
# bournemouth/live-map/app/index.html and the old one-level glob never saw
# it - the app page was invisible to this guard by accident. Nothing under
# bournemouth/ may hide from the caps, however deep it sits.
_bm_paths = sorted(set(
    _bmglob.glob(_osg.path.join(bp.BASE, "bournemouth", "**", "index.html"), recursive=True)
    + [_osg.path.join(bp.BASE, "bournemouth", "index.html")]))
for _fp in _bm_paths:
    if not _osg.path.exists(_fp):
        continue
    _html = open(_fp, encoding="utf-8").read()
    _rel = _osg.path.relpath(_fp, bp.BASE)
    _relu = _rel.replace(_osg.sep, "/")
    if len(_html.encode("utf-8")) > 300 * 1024:
        _bm_bad.append("%s: %d KB of HTML (cap 300)" % (_rel, len(_html.encode("utf-8")) // 1024))
    # Count REAL fetches, not every href: canonical/sitemap/manifest links and
    # preconnect hints are not downloads and were inflating the count to the
    # cap before a single image existed. EAGER loads (scripts, stylesheets,
    # fonts, icons, eager imgs) stay capped at 15 - that is the beach-4G
    # first-paint promise. Lazy-loaded images below the fold are allowed
    # beyond it but each must exist locally and stay under 220KB, and the
    # page's total weight (HTML + all images) stays under 1.6MB. This is a
    # refinement of what gets measured, not a raising of the promise.
    _eager = _re.findall(r'<script[^>]+src="([^"]+)"', _html)
    _eager += _re.findall(r'<link[^>]+rel="(?:stylesheet|preload|icon|apple-touch-icon)"[^>]*href="([^"]+)"', _html)
    _eager += _re.findall(r'<link[^>]+href="([^"]+)"[^>]*rel="(?:stylesheet|preload|icon|apple-touch-icon)"', _html)
    _imgs = _re.findall(r'<img[^>]+src="([^"]+)"[^>]*>', _html)
    _lazy = [u for u in _imgs if 'loading="lazy"' in _html[_html.find(u) - 200:_html.find(u) + 200]]
    _eager += [u for u in _imgs if u not in _lazy]
    if len(_eager) > 15:
        _bm_bad.append("%s: %d eager resource loads (cap 15)" % (_rel, len(_eager)))
    _page_bytes = len(_html.encode("utf-8"))
    for _u in _imgs:
        _m2 = _re.match(r"https?://", _u)
        if _m2:
            _bm_bad.append("%s: image loaded from a remote host: %s" % (_rel, _u[:60]))
            continue
        # 24 Sep 2026: RESOLVE THE WAY A BROWSER DOES. This used to treat every src as
        # root-relative, so a perfectly valid page-relative one - src="shot.jpg" on
        # bournemouth/games/seafront/ - was looked for at the site root and reported
        # "missing from the build" for an image that is there and loads fine. The hand-
        # maintained game page is deployed by tools/deploy-to-site.py rather than by this
        # build, so nothing ran the guard over it until now. Getting this right also means
        # the page-weight total below counts those images instead of silently skipping them.
        if _u.startswith("/"):
            _ip = _osg.path.join(bp.BASE, _u.lstrip("/").replace("/", _osg.sep))
        else:
            _ip = _osg.path.normpath(_osg.path.join(_osg.path.dirname(_fp), _u.replace("/", _osg.sep)))
        if not _osg.path.exists(_ip):
            _bm_bad.append("%s: image missing from the build: %s" % (_rel, _u))
        else:
            _isz = _osg.path.getsize(_ip)
            _page_bytes += _isz
            if _isz > 220 * 1024:
                _bm_bad.append("%s: image over 220KB (%dKB): %s" % (_rel, _isz // 1024, _u))
    if _page_bytes > 1600 * 1024:
        _bm_bad.append("%s: total page weight %dKB (cap 1600)" % (_rel, _page_bytes // 1024))
    for _u in _eager:
        _m2 = _re.match(r"https?://([^/]+)/", _u)
        if _m2 and _m2.group(1) not in _BM_ALLOWED_HOSTS:
            _bm_bad.append("%s: third-party resource host %s" % (_rel, _m2.group(1)))
    # An embedded app (bournemouth/<page>/app/index.html) is only ever opened
    # inside its landing page, so it must not be indexed on its own and must
    # point its canonical at that page. It gets no other exemption: the caps
    # above apply to it unchanged.
    if _re.fullmatch(r"bournemouth/[^/]+/app/index\.html", _relu):
        if '<meta name="robots" content="noindex">' not in _html:
            _bm_bad.append("%s: embedded app page must carry the noindex robots meta" % _rel)
        _want = bp.SITE + "/" + _relu.rsplit("/", 2)[0] + "/"
        _cm = _re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', _html)
        if not _cm or _cm.group(1) != _want:
            _bm_bad.append("%s: canonical must be %s (found %s)" % (_rel, _want, _cm.group(1) if _cm else "none"))
    # The live-map landing page carries the launcher and NOT the frame: the
    # app frame is inserted by script on click, never at first paint.
    if _relu == "bournemouth/live-map/index.html":
        if 'id="b365-map-launch"' not in _html:
            _bm_bad.append("%s: launcher button id=\"b365-map-launch\" missing" % _rel)
        if "<" + "iframe" in _html:
            _bm_bad.append("%s: the app frame must be inserted on click, not baked into the page" % _rel)
# provenance guard (G1/G3 from the approved plan): every data tile on
# sea-today carries a chip, no official/computed chip may use the measured
# class, the warning strip and test hooks exist, and the fireworks page
# keeps its season-finished branch. String-level, deliberately dumb - it
# catches the regression class we actually shipped once (chipless tiles).
_st_fp = _osg.path.join(bp.BASE, "bournemouth", "sea-today", "index.html")
_fw_fp = _osg.path.join(bp.BASE, "bournemouth", "fireworks", "index.html")
if _osg.path.exists(_st_fp):
    _st_html = open(_st_fp, encoding="utf-8").read()
    for _need in ("st-temp-chip", "st-waves-chip", "st-tide-chip", "st-curve-chip",
                  "st-quality-chip", "st-overflow-chip", "st-sun-chip",
                  "st-warn", "b365test"):
        if _need not in _st_html:
            _bm_bad.append("sea-today: provenance guard - missing %s" % _need)
    for _forbidden in ("setChip('st-quality-chip', 'chip-m'",
                       "setChip('st-overflow-chip', 'chip-m'",
                       "setChip('st-sun-chip', 'chip-m'"):
        if _forbidden in _st_html:
            _bm_bad.append("sea-today: official/computed chip wearing the measured class: %s" % _forbidden)
    # Server first paint (17 Sep 2026): bournemouth/sea-today/index.php fills these markers at request time. A marker
    # that vanishes fails silently (the block just shows its placeholder again), so each must appear exactly once.
    for _m in ("answer", "verdict", "warn", "line", "tiletemp", "tempchip", "temp", "tempsub", "tilewaves", "waveschip", "waves",
               "wavessub", "tiletide", "tidechip", "tide", "tidesub", "bandnote", "qualitychip", "quality", "qualitysub",
               "overflowchip", "overflow", "overflowsub", "lagnote", "asof", "attrib", "sewage", "bakednote", "sites"):
        for _tag in ("<!--ssr:%s-->" % _m, "<!--/ssr:%s-->" % _m):
            if _st_html.count(_tag) != 1:
                _bm_bad.append("sea-today: server-render marker %s appears %d times (must be 1)" % (_tag, _st_html.count(_tag)))
    # the server prefixes dated answers to these FAQ answers - once in the visible FAQ, once in its JSON-LD (17 Sep 2026)
    for _anc in ("The live panel at the top of this page shows", "This page reads Wessex Water"):
        if _st_html.count(_anc) != 2:
            _bm_bad.append("sea-today: FAQ anchor %r appears %d times (must be 2: FAQ + JSON-LD)" % (_anc, _st_html.count(_anc)))
    _st_hta = _osg.path.join(bp.BASE, "bournemouth", "sea-today", ".htaccess")
    if not (_osg.path.exists(_osg.path.join(bp.BASE, "bournemouth", "sea-today", "index.php"))
            and _osg.path.exists(_osg.path.join(bp.BASE, "api", "bm-sea-ssr.php"))):
        _bm_bad.append("sea-today: bournemouth/sea-today/index.php or api/bm-sea-ssr.php is missing")
    if not _osg.path.exists(_st_hta) or "DirectoryIndex index.php" not in open(_st_hta, encoding="utf-8").read():
        _bm_bad.append("sea-today: bournemouth/sea-today/.htaccess must set DirectoryIndex index.php first")
# Sunrise & sunset server first paint (17 Sep 2026): bournemouth/sunrise-sunset/index.php fills these markers and dates
# the "What time is sunset" FAQ answer (api/bm-sun-ssr.php). A lost marker fails silently, so each must appear once.
_ss_fp = _osg.path.join(bp.BASE, "bournemouth", "sunrise-sunset", "index.html")
if _osg.path.exists(_ss_fp):
    _ss_html = open(_ss_fp, encoding="utf-8").read()
    for _m in ("answer", "risechip", "rise", "setchip", "set", "len", "lensub"):
        for _tag in ("<!--ssr:%s-->" % _m, "<!--/ssr:%s-->" % _m):
            if _ss_html.count(_tag) != 1:
                _bm_bad.append("sunrise-sunset: server-render marker %s appears %d times (must be 1)" % (_tag, _ss_html.count(_tag)))
    _anc = "The panel at the top of this page computes it for the seafront every day"
    if _ss_html.count(_anc) != 2:
        _bm_bad.append("sunrise-sunset: FAQ anchor %r appears %d times (must be 2: FAQ + JSON-LD)" % (_anc, _ss_html.count(_anc)))
    _ss_hta = _osg.path.join(bp.BASE, "bournemouth", "sunrise-sunset", ".htaccess")
    if not (_osg.path.exists(_osg.path.join(bp.BASE, "bournemouth", "sunrise-sunset", "index.php"))
            and _osg.path.exists(_osg.path.join(bp.BASE, "api", "bm-sun-ssr.php"))):
        _bm_bad.append("sunrise-sunset: bournemouth/sunrise-sunset/index.php or api/bm-sun-ssr.php is missing")
    if not _osg.path.exists(_ss_hta) or "DirectoryIndex index.php" not in open(_ss_hta, encoding="utf-8").read():
        _bm_bad.append("sunrise-sunset: bournemouth/sunrise-sunset/.htaccess must set DirectoryIndex index.php first")
# Live map server first paint (17 Sep 2026): bournemouth/live-map/index.php fills the feed tiles and a dated sentence
# from the /api/dorset-*.php caches (api/bm-map-ssr.php). Same rules: each marker once, FAQ anchor twice, files present.
_lm_fp = _osg.path.join(bp.BASE, "bournemouth", "live-map", "index.html")
if _osg.path.exists(_lm_fp):
    _lm_html = open(_lm_fp, encoding="utf-8").read()
    _lm_marks = ["summary"] + ["%s%s" % (f, k) for f in ("buses", "gauges", "sea", "roads", "air", "sat") for k in ("num", "sub", "upd")] + ["warnnum", "warnupd"]
    for _m in _lm_marks:
        for _tag in ("<!--ssr:%s-->" % _m, "<!--/ssr:%s-->" % _m):
            if _lm_html.count(_tag) != 1:
                _bm_bad.append("live-map: server-render marker %s appears %d times (must be 1)" % (_tag, _lm_html.count(_tag)))
    _anc = "Every layer polls a named public feed while the map is open"
    if _lm_html.count(_anc) != 2:
        _bm_bad.append("live-map: FAQ anchor %r appears %d times (must be 2: FAQ + JSON-LD)" % (_anc, _lm_html.count(_anc)))
    _lm_hta = _osg.path.join(bp.BASE, "bournemouth", "live-map", ".htaccess")
    if not (_osg.path.exists(_osg.path.join(bp.BASE, "bournemouth", "live-map", "index.php"))
            and _osg.path.exists(_osg.path.join(bp.BASE, "api", "bm-map-ssr.php"))):
        _bm_bad.append("live-map: bournemouth/live-map/index.php or api/bm-map-ssr.php is missing")
    if not _osg.path.exists(_lm_hta) or "DirectoryIndex index.php" not in open(_lm_hta, encoding="utf-8").read():
        _bm_bad.append("live-map: bournemouth/live-map/.htaccess must set DirectoryIndex index.php first")
# Crowd signal press page (17 Sep 2026, /mobile-signal-check/data/): it duplicates figures from the public map, so it
# must stay out of search (noindex); and it must never name a network - one operator's name beside a speed figure is
# the league table the whole signal project refuses to publish.
_cp_fp = _osg.path.join(bp.BASE, "mobile-signal-check", "data", "index.html")
if not _osg.path.exists(_cp_fp):
    _bm_bad.append("crowd press page: mobile-signal-check/data/index.html was not written")
else:
    import re as _cpre
    _cp_html = open(_cp_fp, encoding="utf-8").read()
    if '<meta name="robots" content="noindex,follow">' not in _cp_html:
        _bm_bad.append("crowd press page: must be noindex,follow")
    _cp_nets = sorted(set(_cpre.findall(r"\b(EE|O2|Vodafone\w*|Three UK|Tesco Mobile|giffgaff|Sky Mobile|Lebara|Lyca\w*|Voxi|iD Mobile|Smarty)\b", _cp_html)))
    if _cp_nets:
        _bm_bad.append("crowd press page: names a network (%s) - no operator figures, ever" % ", ".join(_cp_nets))
if _osg.path.exists(_fw_fp):
    if "SEASON FINISHED" not in open(_fw_fp, encoding="utf-8").read():
        _bm_bad.append("fireworks: season-finished branch missing (G3)")
# One weather page (16 Sep 2026): the hub's own forecast panel was folded into /bournemouth/weather/.
# Old links to /bournemouth/#weather (one shipped in a Facebook post) must keep landing on the weather
# page, so the hub keeps its redirect - and must not grow a second forecast back.
_hub_fp = _osg.path.join(bp.BASE, "bournemouth", "index.html")
if _osg.path.exists(_hub_fp):
    _hub_html = open(_hub_fp, encoding="utf-8").read()
    if "location.replace('/bournemouth/weather/')" not in _hub_html:
        _bm_bad.append("hub: the #weather -> /bournemouth/weather/ redirect is missing (old links would dead-end)")
    if 'id="weather"' in _hub_html:
        _bm_bad.append("hub: a second forecast panel (id=weather) is back - there is one weather page")
# The full weather page (16 Sep 2026): every licence attribution is a condition of use, predicted tides
# must never wear the measured chip, and the page must keep saying the tide times are not for navigation.
_wxp_fp = _osg.path.join(bp.BASE, "bournemouth", "weather", "index.html")
if _osg.path.exists(_wxp_fp):
    _wxp_html = open(_wxp_fp, encoding="utf-8").read()
    for _need in ("MET Norway", "EUMETSAT", "EUMETNET", "NASA", "Environment Agency", "Open Government Licence",
                  "Met Office", "Defra", "OpenStreetMap contributors", "CC BY 4.0", "Not for navigation",
                  "wxp-tide-chip", "wxp-radar-chip", "wxp-sat-chip", "Wessex Water",
                  'class="chip-f" id="wxp-v-tide-chip"', 'class="chip-f" id="wxp-v-sun-chip"'):
        if _need not in _wxp_html:
            _bm_bad.append("weather page: missing %s (licence/provenance condition)" % _need)
    for _forbidden in ("setChip('wxp-tide-chip', 'chip-m'", "PREDICTED · MEASURED", "PREDICTED &middot; MEASURED", 'class="chip-m" id="wxp-tide-chip"',
                       "vital('wxp-v-tide', 'chip-m'", "vital('wxp-v-sun', 'chip-m'",
                       # one page, one address (16 Sep 2026, owner): nothing may write a #fragment back into the URL
                       "location.hash =", "location.hash=", "pushState(", "+ '#day-'", "'#ten-day'", 'href="#tides"', 'href="#radar"'):
        if _forbidden in _wxp_html:
            _bm_bad.append("weather page: predicted tide wearing the measured chip: %s" % _forbidden)
    # Today's numbers in the HTML (17 Sep 2026): index.php fills these markers for readers that don't run JavaScript.
    # A marker that vanishes fails silently (the page just goes back to "Loading..."), so each must appear exactly once,
    # the server files must exist, and the renderer must never give a predicted tide the measured chip either.
    for _m in ("noscript", "now", "wind", "sea", "tide", "tidechip", "tidenow", "tidenext", "tidetable", "tidemore", "tideaccsum", "tideacc"):
        for _tag in ("<!--ssr:%s-->" % _m, "<!--/ssr:%s-->" % _m):
            if _wxp_html.count(_tag) != 1:
                _bm_bad.append("weather page: server-render marker %s appears %d times (must be 1)" % (_tag, _wxp_html.count(_tag)))
    for _need in ('id="wxp-nowcard"', 'id="wxp-vitals"'):
        if _wxp_html.count(_need) != 1:
            _bm_bad.append("weather page: %s must appear exactly once (index.php marks it)" % _need)
    _anc = "The tide table on this page lists every high and low water"   # server prefixes today's dated tides (17 Sep 2026)
    if _wxp_html.count(_anc) != 2:
        _bm_bad.append("weather page: FAQ anchor %r appears %d times (must be 2: FAQ + JSON-LD)" % (_anc, _wxp_html.count(_anc)))
    _wxp_php = _osg.path.join(bp.BASE, "bournemouth", "weather", "index.php")
    _wxp_hta = _osg.path.join(bp.BASE, "bournemouth", "weather", ".htaccess")
    _wxp_ssr = _osg.path.join(bp.BASE, "api", "bm-wx-ssr.php")
    if not (_osg.path.exists(_wxp_php) and _osg.path.exists(_wxp_ssr)):
        _bm_bad.append("weather page: bournemouth/weather/index.php or api/bm-wx-ssr.php is missing")
    elif "vital('wxp-v-tide', 'chip-m'" in open(_wxp_ssr, encoding="utf-8").read():
        _bm_bad.append("weather page: the server renderer gives the predicted tide the measured chip")
    if not _osg.path.exists(_wxp_hta) or "DirectoryIndex index.php" not in open(_wxp_hta, encoding="utf-8").read():
        _bm_bad.append("weather page: bournemouth/weather/.htaccess must set DirectoryIndex index.php first")
if _bm_bad:
    raise SystemExit(
        "\n*** Bournemouth365 speed/cleanliness guard failed ***\n"
        + "\n".join("   " + b for b in _bm_bad)
        + "\nThe pages' own footer promises this. Remove weight; never raise the cap.\n")

# ---------------- custom 404 page ----------------
_404_cards = "".join(
    f'          <a class="post-card" href="{h}"><h2>{l}</h2><span class="post-card__more">Go &#8594;</span></a>\n'
    for l, h in [("Home", "/"), ("All Services", "/services/"), ("Monthly IT Support", "/monthly-it-support/"),
                 ("Book a Service", "/book-service/"), ("IT Advice", "/it-advice/"), ("Contact Us", "/contact/")])
content_404 = "\n".join([
    hero('<a href="/">Home</a> <span>/</span> <span aria-current="page">Page not found</span>',
         "// ERROR 404", 'Page <em class="grad grad--cyan">not found</em>',
         "Sorry &mdash; we couldn&rsquo;t find that page. It may have moved or no longer exist. Here are some helpful places to go instead.",
         cta1=("Back to Home", "/"), cta2=("Contact Us", "/contact/"), chips=["Error 404"]),
    f'''    <section class="section"><div class="wrap">
        <div class="blog-grid" data-stagger>
{_404_cards}        </div>
      </div></section>''',
    cta("Can&rsquo;t find what you need?",
        "Give us a call or drop us a message and a friendly techie will point you the right way.",
        primary=("Contact Us", "/contact/"), secondary=("Call 01202 775566", "tel:+441202775566")),
])
html_404 = bp.page("404", "Page Not Found | 365 Techies",
                   "Sorry, we couldn't find that page. Browse our IT support services or get in touch with 365 Techies.",
                   "Page Not Found | 365 Techies",
                   graph([webpage("404", "Page Not Found", "Sorry, that page could not be found.")]),
                   content_404).replace("index, follow", "noindex, follow")
# The 404 is written by hand below rather than by bp.write_all(), so it must stamp its own
# content date - it was the one page left carrying the literal __LASTMOD__ placeholder.
html_404 = bp.stamp_lastmod("404", html_404)
# The blog step saved content_dates.json earlier in this file; persist the 404 entry too, or
# the page has no recorded date and is re-stamped with the build date every day.
bp.save_content_dates()
# 21 Dec 2026: it also missed the light theme and the plain labels, which run inside write_all()
import light_theme as _lt404
html_404 = _lt404.plain_labels(_lt404.theme_page("404", html_404))
with open(os.path.join(bp.BASE, "404.html"), "w", encoding="utf-8") as f:
    f.write(html_404)
print("Wrote 404.html")

# ---- Minify the render-blocking stylesheet (string-aware, zero-dependency) ----
# Protects string/url contents; only strips comments + collapses whitespace OUTSIDE
# strings, so it can't break declarations, calc(), selectors or content values.
def _minify_css(css):
    out = []; i = 0; n = len(css); q = None
    while i < n:
        c = css[i]
        if q:                                   # inside a "..." or '...' string
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(css[i + 1]); i += 2; continue
            if c == q: q = None
            i += 1; continue
        if c == '"' or c == "'":
            q = c; out.append(c); i += 1; continue
        if c == "/" and i + 1 < n and css[i + 1] == "*":   # strip /* comment */
            j = css.find("*/", i + 2); i = (j + 2) if j != -1 else n; continue
        if c in " \t\r\n\f":                    # collapse whitespace; drop it next to { } ; , ( )
            j = i
            while j < n and css[j] in " \t\r\n\f": j += 1
            prev = out[-1] if out else ""
            nxt = css[j] if j < n else ""
            # keep the space BEFORE "(" so media queries like "and (min-width...)" survive
            if prev not in "{};,(" and nxt not in "{};,)":
                out.append(" ")
            i = j; continue
        out.append(c); i += 1
    return "".join(out).strip()

_css_src = os.path.join(bp.BASE, "css", "styles.css")
if os.path.exists(_css_src):
    _raw = open(_css_src, encoding="utf-8").read()
    # 26 Sep 2026: the shared first-screen CSS (hub_ui.HUB_CSS_SHEET) lives in styles.css between these markers, just
    # above the sentinel (which must stay last). Rewritten from hub_ui on every build, so hub_ui stays the one source.
    import hub_ui as _hub
    _m1, _m2 = "/* HUB-CSS START (generated from hub_ui.HUB_CSS_SHEET - edit it there) */", "/* HUB-CSS END */"
    _block = _m1 + "\n" + _hub.HUB_CSS_SHEET.strip() + "\n" + _m2 + "\n\n"
    if _m1 in _raw:
        _new = _raw[:_raw.index(_m1)] + _block + _raw[_raw.index(_m2) + len(_m2):].lstrip("\n")
    else:
        _s = _raw.index("/* ============================================================\n   SENTINEL")
        _new = _raw[:_s] + _block + _raw[_s:]
    if _new != _raw:
        open(_css_src, "w", encoding="utf-8", newline="").write(_new)
        _raw = _new
        print("styles.css: shared first-screen CSS written from hub_ui (bump CSSV if it changed)")
    # 12 Nov 2026: the light theme rides in the same file - the generated twins of every colour rule, then the hand
    # overrides, both ahead of the sentinel (which must stay last).
    import light_theme as _lt
    _sent = _raw.rindex("/*", 0, _raw.rindex("SENTINEL"))
    _extra = open(os.path.join(bp.BASE, "css", "light-extra.css"), encoding="utf-8").read()
    # interior.js injects its own CSS (the share sheet): give those rules light twins too
    _jscss = _lt.js_css(open(os.path.join(bp.BASE, "js", "interior.js"), encoding="utf-8").read())
    # 24 Dec 2026: css/stage.css is the same in both themes (the navy end of every page), so it gets no light twins
    _stage = open(os.path.join(bp.BASE, "css", "stage.css"), encoding="utf-8").read()
    _themed = _lt.themed_css(_raw[:_sent]) + _lt.light_css(_jscss) + chr(10) + _extra + chr(10) + _stage + chr(10) + _raw[_sent:]
    _min = _minify_css(_themed)
    with open(os.path.join(bp.BASE, "css", "styles.min.css"), "w", encoding="utf-8") as f:
        f.write(_min)
    print("Minified styles.css -> styles.min.css (%dKB -> %dKB)" % (
        len(_raw.encode("utf-8")) // 1024, len(_min.encode("utf-8")) // 1024))

# ---- Minify site JS with terser (repo node_modules); falls back to a plain copy
#      so the *.min.js references can never 404 if terser is unavailable. ----
import shutil as _shutil, subprocess as _subprocess
_terser = os.path.join(bp.BASE, "node_modules", ".bin", "terser.cmd")
# main/interior are ES modules (loaded with type=module); a11y/forms are classic scripts.
for _js, _is_module in (("main", True), ("interior", True), ("a11y", False), ("forms", False), ("search", False), ("spec-panel", False), ("pcbench-panel", False), ("battery-report", False), ("svc-stage", True), ("wifi-test", False)):
    _src = os.path.join(bp.BASE, "js", _js + ".js")
    _dst = os.path.join(bp.BASE, "js", _js + ".min.js")
    if not os.path.exists(_src):
        continue
    _ok = False
    if os.path.exists(_terser):
        _cmd = '"%s" "%s" --compress --mangle%s -o "%s"' % (
            _terser, _src, " --module" if _is_module else "", _dst)
        try:
            _r = _subprocess.run(_cmd, shell=True, capture_output=True, text=True, timeout=120)
            _ok = _r.returncode == 0 and os.path.exists(_dst) and os.path.getsize(_dst) > 0
            if not _ok:
                print("terser FAILED for %s.js (falling back to copy): %s" % (_js, (_r.stderr or "")[:200]))
        except Exception as _e:
            print("terser error for %s.js (falling back to copy): %s" % (_js, _e))
    if not _ok:
        _shutil.copyfile(_src, _dst)
    # Stamp the live build date into search's index-fetch URL so a rebuilt index
    # is never served stale from cache (the ?v= in source is only a placeholder).
    if _js == "search":
        _sc = open(_dst, encoding="utf-8").read()
        _sc2 = _sre.sub(r"search-index\.json\?v=[0-9A-Za-z\-]+", "search-index.json?v=" + bp.TODAY, _sc)
        if _sc2 != _sc:
            open(_dst, "w", encoding="utf-8").write(_sc2)
    print("JS %s.js -> %s.min.js (%dKB -> %dKB)" % (
        _js, _js, os.path.getsize(_src) // 1024, os.path.getsize(_dst) // 1024))

# ---------------- AI commercial-copy guard (blueprint doc 04 s27) ----------------
# Owner model 2026-08-07: AI = monthly subscription + quoted build. From £95/month
# (voice agent) is the ONLY approved AI price; £495/'AI Starter pilot' is retired;
# free-review/free-demo CTAs await the owner's discovery-charging decision.
import re as _bre
# --------- keep the hand-maintained homepage's search.min.js in step ---------
# index.html is NOT regenerated - it is hand-edited - and it hardcodes its own
# ?v= values. That is how it ended up asking for "js/search.min.js?v=2", a URL
# SiteGround's proxy had cached against an OLD build: real browsers on the
# homepage were served a 6,580-byte copy carrying a requestIdleCallback that
# eagerly downloads the 88 KB search index, while every generated page got the
# current 6,941-byte copy without it. Only that one attribute is rewritten -
# everything else in the file stays exactly as hand-written.
_hp = os.path.join(bp.BASE, "index.html")
if os.path.exists(_hp):
    _src = open(_hp, encoding="utf-8").read()
    _new = _bre.sub(r'(js/search\.min\.js\?v=)[0-9a-zA-Z.-]+', r'\g<1>' + bp.SEARCHV, _src)
    if _new != _src:
        open(_hp, "w", encoding="utf-8").write(_new)
        print("  homepage: search.min.js cache-bust -> %s (was stale)" % bp.SEARCHV)
    else:
        print("  homepage: search.min.js cache-bust already %s" % bp.SEARCHV)

# ---------------- homepage chrome follows the template ----------------
# index.html is hand-maintained for its CONTENT, but its header nav, mobile menu and
# footer are the template's (build_pages.HEADER / FOOTER) and have been meant to be
# byte-identical to every generated page since the 13 Aug 2026 nav cut. They drifted
# twice in three weeks anyway (db196456 updated the template only, f679604a the
# homepage only) and the 5 Sep nav audit found three differing blocks and a footer
# link to a retired URL. So the build now copies those three blocks, plus the
# stylesheet cache-buster it hand-carries twice, from the freshly written 404.html -
# the cleanest rendering of the template. Nothing else in index.html is touched.
if os.path.exists(_hp):
    _ref = open(os.path.join(bp.BASE, "404.html"), encoding="utf-8").read()
    _hsrc = open(_hp, encoding="utf-8").read()
    def _chrome_block(html, tag, cls):
        # first <tag class="cls"...> to its first </tag>: none of the three nests its own tag
        i = html.find("<" + tag + ' class="' + cls + '"')
        j = html.find("</" + tag + ">", i) if i >= 0 else -1
        return html[i:j + len(tag) + 3] if j >= 0 else None
    _hout = _hsrc; _hchanged = []
    for _tag, _cls in (("nav", "desktop-nav"), ("aside", "mobile-menu"), ("footer", "site-footer")):
        _want = _chrome_block(_ref, _tag, _cls); _have = _chrome_block(_hout, _tag, _cls)
        if _want is None or _have is None:
            raise SystemExit("*** HOMEPAGE CHROME SYNC: <%s class=%s> not found in %s ***"
                             % (_tag, _cls, "404.html" if _want is None else "index.html"))
        if _have != _want:
            _hout = _hout.replace(_have, _want, 1); _hchanged.append(_cls)
    _cpos = 0; _cn = 0; _ckey = "styles.min.css?v="
    while True:
        i = _hout.find(_ckey, _cpos)
        if i < 0: break
        j = i + len(_ckey); k = j
        while k < len(_hout) and (_hout[k].isalnum() or _hout[k] in ".-"): k += 1
        if _hout[j:k] != bp.CSSV:
            _hout = _hout[:j] + bp.CSSV + _hout[k:]; _cn += 1
        _cpos = j
    if _cn: _hchanged.append("styles.min.css?v=%s x%d" % (bp.CSSV, _cn))
    # 13 Sep 2026 (SEO audit): the business node's postal address travels with the template too. The July
    # NAP fix (street + postcode in BUSINESS_NODE) never reached the hand-edited homepage, the page Google
    # ties to the Business Profile; now the homepage's address is compared with the template's on every build.
    import json as _json, re as _re
    _bi = _hout.find('"@id": "https://365techies.co.uk/#business"')
    _am = _re.compile(r'"address":\s*\{[^}]*\}').search(_hout, _bi if _bi >= 0 else 0)
    if _am:
        try: _have_addr = _json.loads(_am.group(0)[len('"address":'):].strip())
        except ValueError: _have_addr = None
        if _have_addr != bp.BUSINESS_NODE["address"]:
            _hout = _hout[:_am.start()] + '"address": ' + _json.dumps(bp.BUSINESS_NODE["address"], ensure_ascii=False) + _hout[_am.end():]
            _hchanged.append("business address")
    # 1 Oct 2026: the live-visitors beacon travels with the template too. The homepage kept a hand copy from 27 Sep,
    # so the busiest page sent no device, no download clicks and no Call/Text taps. It is the one <script> that opens
    # with the Do Not Track check (the _VOLATILE key); copied whole from 404.html, or removed if the template has none.
    _bkey = '<script>(function(){try{if(navigator.doNotTrack==="1")return;'
    def _beacon(html):
        i = html.find(_bkey)
        if i < 0: return None
        j = html.find("</script>", i)
        return html[i:j + 9] if j >= 0 else None
    _bwant, _bhave = _beacon(_ref), _beacon(_hout)
    if _bwant and _bhave and _bwant != _bhave:
        _hout = _hout.replace(_bhave, _bwant, 1); _hchanged.append("visitor beacon")
    elif _bwant and not _bhave:
        _hout = _hout.replace("</body>", "  " + _bwant + "\n</body>", 1); _hchanged.append("visitor beacon (added)")
    elif _bhave and not _bwant:
        _hout = _hout.replace(_bhave, "", 1); _hchanged.append("visitor beacon (removed)")
    # 24 Dec 2026: the "six-week service, taken apart" section has one source (svc_stage.py); the homepage's copy follows it
    import svc_stage as _svc
    _hsvc = _svc.sync_home(_hout)
    if _hsvc != _hout:
        _hout = _hsvc; _hchanged.append("service section")
    # 12 Nov 2026: the hand-made homepage gets the light theme the same way every built page does (idempotent)
    import light_theme as _lth
    _hthemed = _lth.theme_page("", _hout.replace('<html lang="en-GB" data-theme="light">', '<html lang="en-GB">', 1))
    if _hthemed != _hout:
        _hout = _hthemed; _hchanged.append("light theme")
    _hplain = _lth.plain_labels(_hout)
    if _hplain != _hout:
        _hout = _hplain; _hchanged.append("plain labels")
    if _hout != _hsrc:
        open(_hp, "w", encoding="utf-8").write(_hout)
        print("  homepage: synced from the template -> " + ", ".join(_hchanged))
    else:
        print("  homepage: header, mobile menu, footer and CSS version already match the template")

# ---------------- guard: the portal beacon travels with the portal page -------
# write_portal_page() writes portal/index.html and build-id.json together, so a
# single build can never leave them disagreeing. They drift when a COMMIT takes
# one and not the other - which is exactly what happened on 2026-09-03: a
# tidy-up reverted build-id.json as "date noise" and kept the rebuilt page, so
# the live beacon advertised 9f1b4698fd at a page stamped 5347efcbdd. It never
# matched, so every portal visit refetched the whole 126 KB page, every two
# minutes and on every window focus, for every customer.
#
# The CI step "Verify the live portal picked up this build" is blind to it: it
# reads build-id.json, which was perfectly self-consistent. So this checks git
# state, not file contents - comparing the two files after a build proves
# nothing, because the build just wrote both.
try:
    import subprocess as _pbsp
    _pbr = _pbsp.run(["git", "status", "--porcelain", "--", "build-id.json", "portal/index.html"],
                     capture_output=True, text=True, cwd=bp.BASE)
    _dirty = set()
    for _ln in (_pbr.stdout or "").splitlines():
        _f = _ln[3:].strip().strip('"')
        if _f.endswith("build-id.json"):
            _dirty.add("beacon")
        elif _f.endswith("portal/index.html"):
            _dirty.add("page")
    if len(_dirty) == 1:
        _has = "build-id.json" if "beacon" in _dirty else "portal/index.html"
        _missing = "portal/index.html" if "beacon" in _dirty else "build-id.json"
        print("\n*** PORTAL BEACON WARNING ***")
        print("   %s has changed but %s has not." % (_has, _missing))
        print("   These two are written together and must be COMMITTED together.")
        print("   Committing one alone leaves the freshness beacon permanently")
        print("   mismatched, and every portal load then refetches the whole page.")
        print("   If you are staging by explicit path, stage BOTH.\n")
    elif _dirty:
        print("  portal beacon: page and build-id.json both changed - commit them together")
except Exception as _pbe:
    print("  portal beacon: could not check git state (%s)" % _pbe)

# STRICT since launch (2026-08-08): any retired string or invented AI price stops
# the build. Runs LAST deliberately - it judges built output (pages, llms.txt,
# search index), so every generator above must have written before it looks.
try:
    import subprocess as _aisp
    _air = _aisp.run(["py", "-X", "utf8", "tools_check_ai_commercial.py", "--quiet", "--strict"],
                     capture_output=True, text=True,
                     cwd=os.path.dirname(os.path.abspath(__file__)))
    for _line in (_air.stdout or "").strip().splitlines():
        if _line.strip(): print("  " + _line.rstrip())
    if _air.returncode != 0:
        raise SystemExit("\n*** AI COMMERCIAL-COPY GUARD FAILED - a retired or unapproved AI "
                         "price claim is in the built output. Fix the source (see lines above); "
                         "approved AI pricing = from £95/month voice agent only. ***\n")
except SystemExit:
    raise
except Exception as _aie:
    print("  AI GUARD WARNING: could not run tools_check_ai_commercial.py (%s)" % _aie)
