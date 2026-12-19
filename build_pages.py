# -*- coding: utf-8 -*-
"""365 Techies multi-page generator.
Holds the shared header/footer/head once; each PAGE supplies unique content + SEO + schema.
Run: python build_pages.py  (writes <slug>/index.html for every page)
"""
import os, re, json, datetime
from reviews_data import pick
from office_cluster import _office_cluster_section
from tool_seo_data import TOOL_TITLES, TOOL_SEO
from snippets_data import SNIPPETS
from dashboard_promo import plan_band as _dash_band
from hub_ui import DELL_HUB_CSS, _dh_ico, _dell_hub_quotes, intent_hero, intent_tiles, proof_strip, quotes_block   # intent-first layout pieces (26 Sep 2026)
TODAY = datetime.date.today().isoformat()

# Cache-bust for search.min.js, derived from the CONTENT of js/search.js.
# It was "?v={TODAY}", which re-busted all 698 pages every midnight for a file
# that changes a few times a year - and, worse, the hand-maintained homepage
# hardcoded "?v=2", a URL SiteGround's proxy had cached against an OLD build.
# Real browsers on the homepage were served a 6,580-byte copy with a
# requestIdleCallback that eagerly downloads the 88 KB search index, while every
# generated page got the current 6,941-byte copy without it. A content hash
# changes exactly when the file does, and never otherwise.
# 10 Oct 2026: hashed with line endings folded to LF. core.autocrlf checks the file out CRLF in a fresh worktree and
# LF wherever a tool last wrote it, so the raw bytes gave every checkout its own ?v - a clean build in a new
# worktree rewrote the ?v on all ~740 pages (and the pcbench.min.js ?v on three) with nothing changed.
try:
    import hashlib as _shl
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "js", "search.js"), "rb") as _sf:
        SEARCHV = _shl.sha1(_sf.read().replace(b"\r\n", b"\n")).hexdigest()[:8]
except Exception:
    SEARCHV = TODAY

# 14 Sep 2026 (performance audit item 3): the spec checker and benchmark scripts left the HTML (22 + 29 KB inline,
# parser-blocking on every visit) for deferred, cached files. Same content-hash cache-bust as search.js.
def _jsv(name):
    try:
        import hashlib as _h
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "js", name), "rb") as _f:
            return _h.sha1(_f.read().replace(b"\r\n", b"\n")).hexdigest()[:8]
    except Exception:
        return TODAY
SPECV = _jsv("spec-checker.js")
BENCHV = _jsv("pcbench.js")
# Per-page attributes on <main>: data-cv marks the scene-heavy pages that get content-visibility on phones
# (the static home page carries it by hand). Volatile in the content hash, see _VOLATILE.
MAIN_ATTRS = {"dell-hardware": " data-cv"}
DOCK_HTML = """  <nav class="mobile-cta-bar" aria-label="Quick contact">
    <a href="tel:+441202775566"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.4 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>Call</a>
    <a href="/book-service/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3v3M17 3v3M4 8h16M5 6h14a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1z"/></svg>Book</a>
    <a href="sms:+447520615332"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.5 8.5 0 0 1-12.5 7.5L3 21l2-5.5A8.5 8.5 0 1 1 21 11.5z"/></svg>Text</a>
  </nav>
"""
# 6 Oct 2026 (owner): the free tools people come to USE carry no Call / Book / Text bar along the bottom of a phone -
# "they're trying to play the game, not give us a call ... it's just going to kill it". The page gets body.no-dock
# (styles.css drops the bar's bottom padding and lowers the Text size button); the footer still has the number.
NO_DOCK = {"fuel-prices", "bournemouth/fuel-prices", "mobile-signal-check", "games"}
# ...and where the page shows no phone number of its own (the footer's is folded away on a phone), one quiet line at
# the end of the page - not fixed, so it never covers the tool (owner: "a reference for IT support ... with our
# telephone number"). The UK fuel page and Mobile signal check end with their own "call 01202 775566" band and the Games
# list shows the number twice, so only the Bournemouth fuel page needs it.
HELP_LINE = {"bournemouth/fuel-prices"}
HELP_LINE_HTML = '    <p class="tool-help">Computer, phone or Wi-Fi trouble? 365 Techies can help: call <a href="tel:+441202775566">01202 775566</a>.</p>\n'
# Per-page CSS placed at the end of <head> (after the site stylesheet, so equal-specificity rules win, and parsed before
# anything paints). Set by a page module, e.g. the Bournemouth weather page's phone app view.
HEAD_EXTRA = {}
# Per-page home-screen identity: a page that should install as its own app (its own name, icon and scope) sets these.
# Default = the site manifest and the 365 Techies touch icon. write_portal_page() swaps the manifest by string - keep
# the default href identical to what it searches for.
MANIFEST_FOR = {}
TOUCH_ICON_FOR = {}

# ---------------------------------------------------------------------------
# HONEST LASTMOD
#
# Every URL in the sitemap used to claim it changed on the day of the build. That is
# not a freshness signal, it is noise - and Google's documented position is that it
# uses lastmod only where it is "consistently and verifiably accurate", so a blanket
# stamp gets discounted and takes the real signal down with it.
#
# We now hash each page as it is written, with the genuinely volatile parts stripped
# out (the visible "checked on" stamp, schema dateModified, asset cache-busters). If
# the hash moved, that page really did change today. If it did not, the page keeps
# the date it last actually changed. content_dates.json is committed, so the history
# survives CI builds and clean checkouts.
# ---------------------------------------------------------------------------
import hashlib as _hashlib
import json as _cdjson
import re as _cdre

_CD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content_dates.json")
try:
    with open(_CD_FILE, encoding="utf-8") as _cdf:
        CONTENT_DATES = _cdjson.load(_cdf)
except Exception:
    CONTENT_DATES = {}
_CD_DIRTY = [False]

# Strip what legitimately changes on every build, so a rebuild with no edits is a no-op.
_VOLATILE = [
    (_cdre.compile(r'"dateModified":\s*"[^"]*"'), '"dateModified":"X"'),
    # 27 Sep 2026: the live-visitors beacon (VIS_BEACON) is plumbing, not content - switching it on
    # must not re-date ~630 pages. Same reasoning as the analytics ID below.
    (_cdre.compile(r'\s*<script>\(function\(\)\{try\{if\(navigator\.doNotTrack==="1"\)return;.*?</script>', _cdre.S), ''),
    # The analytics measurement ID is plumbing, not content. Swapping it (5 Sep 2026, when the
    # site turned out to be feeding a property nobody could open) must not tell Google that
    # ~700 pages changed today.
    (_cdre.compile(r'G-[A-Z0-9]{8,12}'), 'G-X'),
    # A menu item added to the shared header (5 Sep 2026: the live map under Free Tools)
    # is navigation, not content. Without this line every page on the site would carry
    # today's date for it, which is the same false signal as the analytics swap above.
    (_cdre.compile(r'\s*<a href="/bournemouth/live-map/">Bournemouth Live Map</a>'), ''),
    (_cdre.compile(r'\s*<a href="/bournemouth/live-map/app/">Bournemouth in 3D</a>'), ''),
    # 17 Sep 2026: the same menu item now points at the landing page (#map opens the map there) - still chrome.
    (_cdre.compile(r'\s*<a href="/bournemouth/live-map/#map">Bournemouth in 3D</a>'), ''),
    # 2026-09-07: the scam help went into the chrome (strip item + Help menu). Chrome, not content.
    (_cdre.compile(r'\s*<a href="/ive-been-scammed-what-to-do/">I&rsquo;ve Been Scammed &mdash; What To Do</a>'), ''),
    (_cdre.compile(r'<a class="tk-alert"[^>]*>.*?</a>&ensp;<em class="tk-sep">//</em>&ensp;'), ''),
    # The dangling "By sector" separator removed from the Services menu (5 Sep 2026 nav audit)
    # is navigation too. A REMOVAL cannot be made invisible by a rule alone - the stored hashes
    # were taken with the label present - so the hashes were re-based once from the built pages
    # with this rule in place; from then on old and new builds hash alike.
    (_cdre.compile(r'\s*<span class="dropdown__label dropdown__label--sep">By sector</span>'), ''),
    # Cache-busters are numeric (?v=22) AND date-style (?v=2026-07-30 on search.js).
    # \d+ only ate the "2026", leaving "?v=X-07-30" to change every single day - which
    # made all 649 pages claim they changed on every build and quietly destroyed the
    # whole point of hashing them. Match the entire version token.
    # 13 Sep 2026 (funnel audit item 5): the mobile dock's third button changed from Chat (a HubSpot
    # widget that only exists after cookie consent) to Text. Chrome, not content: neither the old nor
    # the new link counts, and the stored hashes were re-based once with this rule in place.
    (_cdre.compile(r'\s*<a href="(?:#|sms:\+447520615332)"(?: data-open-chat)?><svg viewBox="0 0 24 24"[^>]*><path d="M21 11\.5a8\.5[^"]*"/></svg>(?:Chat|Text)</a>'), ''),
    # 13 Sep 2026 (nav audit item 4): the footer is navigation, not content. The whole block is stripped so
    # a footer edit never re-dates 718 pages; the stored hashes were re-based once with this rule in place.
    (_cdre.compile(r'<footer class="site-footer">.*?</footer>', _cdre.S), ''),
    # 2 Oct 2026 (nav tidy): the header menu and the phone menu are navigation too - stripped whole, like the footer,
    # so reorganising them never re-dates 712 pages. Re-based once with REBASE_HASHES=1 before the menus changed.
    (_cdre.compile(r'<nav class="desktop-nav".*?</nav>', _cdre.S), ''),
    (_cdre.compile(r'<aside class="mobile-menu".*?</aside>', _cdre.S), ''),
    (_cdre.compile(r'\s*<p class="page-hero__byline[^>]*>.*?</p>', _cdre.S), ''),   # the byline (and its indentation): constant text + a stamped date
    (_cdre.compile(r'\s*<div class="cookie-banner"[^>]*>.*?</div>\s*</div>', _cdre.S), ''),   # the cookie banner is chrome: its wording changed on 13 Sep 2026 and re-dated 703 pages before this rule
    # 14 Sep 2026 (performance audit item 1): the content-visibility hook on <main> is plumbing, not content.
    (_cdre.compile(r' data-cv\b'), ''),
    # 14 Sep 2026: the fix flow's own "Last reviewed <date>" line is a second copy of the page date. It was not
    # volatile, so a page whose stored date differed from the build date re-hashed differently on every build and
    # re-dated itself (135 pages looped the day after the flows shipped). Stamped text, not content.
    (_cdre.compile(r'<span class="ff-rev mono">Last reviewed [^<]*</span>'), '<span class="ff-rev mono">Last reviewed X</span>'),
    # 10 Oct 2026: the fix flow's own stylesheet (FIX_FLOW_STYLE, inline on ~139 pages) is presentation, not advice -
    # underlining its links must not re-date every flow page (owner's call). Re-based once with REBASE_HASHES=1.
    (_cdre.compile(r'<style>\s*#fixflow \.ff\{.*?</style>', _cdre.S), '<style>FIXFLOW</style>'),
    # 8 Oct 2026: the 365 PC Manager promo band's laptop picture (on ~110 service and town pages) is a site-wide promo,
    # not page content - swapping it for a new app version must not re-date them. Re-based once with REBASE_HASHES=1.
    (_cdre.compile(r'<img src="/images/pcm-(?:laptop|window)-[\w-]+\.webp" alt="365 PC Manager(?: on a laptop)?:[^"]*"[^>]*>'), '<img PCMBAND>'),
    # 1 Nov 2026: the keep band's app card picture (6 pages) is the same site-wide promo as the band above. Stripped so a
    # new app version's picture never re-dates them; those 6 rows were re-based by hand with this rule in place.
    (_cdre.compile(r'<a class="kb-shot" href="/free-pc-health-check/"[^>]*><img src="/images/pcm-(?:laptop|window)-[\w-]+\.webp"[^>]*>'), '<a class="kb-shot"><img PCMKB>'),
    (_cdre.compile(r'(<a class="kb-shot" href="/free-pc-health-check/"[^>]*>)<img [^>]*>'), r'\1<img PCMBAND>'),
    # 10 Oct 2026: an <!--ssr:x-->...<!--/ssr:x--> region holds a live reading - PHP rewrites it on every request, and
    # sea-today bakes the feed into it at build time with its own "as read at" stamp. Live data, not page copy: it
    # re-dated sea-today on every build, so sessions restored the page and content_dates.json drifted from it.
    (_cdre.compile(r'<!--ssr:([\w-]+)-->.*?<!--/ssr:\1-->', _cdre.S), r'<!--ssr:\1--><!--/ssr:\1-->'),
    # 10 Oct 2026: the tips-by-email sign-up box under every advice article (tips_by_email.BOX) is a site-wide sign-up,
    # not the article's content - adding it, or rewording it, must not re-date ~95 articles. An ADDITION, so no re-base.
    (_cdre.compile(r'\s*<!--tbe-->.*?<!--/tbe-->', _cdre.S), ''),
    # 10 Oct 2026: the Techies One Mail box on the email fix pages (techies_one_boxes.py) links the newest installer and
    # names its version and size. A new release is not new advice: it must not re-date those pages. (The box ITSELF is
    # content - adding it re-dates them once, honestly.)
    (_cdre.compile(r'TechiesOneMail-Setup-[\d.]+\.exe'), 'TechiesOneMail-Setup-X.exe'),
    # 11 Oct 2026 (365 PC Manager 36.1): every "Download 365 PC Manager" button links the newest installer by name
    # (365-pc-manager-setup-v37.exe). A new app release is not new advice: the ~40 pages with the button must not re-date
    # for it (the 36.1 swap re-dated 20 before this rule). Re-based once with REBASE_HASHES=1 on the release build.
    (_cdre.compile(r'365-pc-manager-setup-v\d+\.exe'), '365-pc-manager-setup-vX.exe'),
    (_cdre.compile(r'<span class="t1v">[^<]*</span>'), '<span class="t1v"></span>'),
    (_cdre.compile(r'\?v=[\w.\-]+'), '?v=X'),
    (_cdre.compile(r'checked on \d{1,2} \w+ \d{4}', _cdre.I), 'checked on X'),
    (_cdre.compile(r'Dates checked: \d{1,2} \w+ \d{4}', _cdre.I), 'Dates checked: X'),
    (_cdre.compile(r'Checked: \d{1,2} \w+ \d{4}', _cdre.I), 'Checked: X'),
    (_cdre.compile(r'portal build [^<]*'), 'portal build X'),
]


def content_hash(html):
    for rx, rep in _VOLATILE:
        html = rx.sub(rep, html)
    return _hashlib.sha1(html.encode("utf-8")).hexdigest()[:16]


def note_content(slug, html):
    """Record whether this page's content genuinely changed today.

    THE RULE: you can only claim a page changed today if you knew what it looked like
    yesterday. First sight records a baseline hash and asserts NOTHING about when the
    page last changed - so `last` stays absent and the sitemap omits lastmod for it,
    which is the honest answer to "when did this change?" when we do not know.
    """
    h = content_hash(html)
    rec = CONTENT_DATES.get(slug)
    if rec is None:                                   # never seen - baseline only
        CONTENT_DATES[slug] = {"first": TODAY, "h": h}
        _CD_DIRTY[0] = True
    elif "h" not in rec:                              # git-seeded post - adopt baseline,
        rec["h"] = h                                  # keep the real date from git
        _CD_DIRTY[0] = True
    elif rec["h"] != h and os.environ.get("REBASE_HASHES") == "1":
        # one-off re-base after a new _VOLATILE rule (2 Oct 2026): adopt the new hash, keep the real date.
        # Run it ONLY on a build whose content did not change, or a genuine change goes unrecorded.
        rec["h"] = h
        _CD_DIRTY[0] = True
    elif rec["h"] != h:                               # genuine, observed change
        rec["last"] = TODAY
        rec["h"] = h
        _CD_DIRTY[0] = True


def save_content_dates():
    if not _CD_DIRTY[0]:
        return
    with open(_CD_FILE, "w", encoding="utf-8", newline="\n") as f:
        _cdjson.dump(CONTENT_DATES, f, indent=1, sort_keys=True)
    _CD_DIRTY[0] = False


def lastmod_for(slug):
    """The date this page's content really last changed, or None - never a guess."""
    r = CONTENT_DATES.get(slug)
    return r.get("last") if r else None  # build date — used for dateModified / sitemap lastmod (freshness)
# Per-town UNIQUE researched local content (keyed by town name) — injected into repair/town
# pages so each is genuinely distinct (kills doorway/duplicate-content risk). Built by the
# town-local-content workflow into local_content.json.
try:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "local_content.json"), encoding="utf-8") as _lcf:
        LOCAL_CONTENT = json.load(_lcf)
except Exception:
    LOCAL_CONTENT = {}

BASE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://365techies.co.uk"
CSSV = "124"   # bumped 2026-11-13: labels in the body font (--font-mono is the label face, --font-code for real code) + SOS white on red in light. Earlier: v123 2026-11-12: light theme by default, dark by choice (light_theme.py + css/light-extra.css). Earlier: v122 2026-10-12: backdrop blur OFF on every screen (it was phones only) - the owner's video of the header and hero card flickering in Chrome on a customer's Dell 9020 (69 blurred elements on one page, two of them fixed). Earlier: v121 2026-10-10: links inside IT Advice posts styled like prose links (.article p a - they were the same colour as the text, no underline). Earlier: v120 2026-10-06: phones with big text (Chrome turns the text size into page zoom: 180-330 px wide) - the menu button stays on screen, slimmer header/Call bar, cookie note stacks, headings wrap. Earlier: v119 2026-10-03: links inside FAQ answers styled like prose links (they were invisible). Earlier: v118 2026-10-02 (2nd): the accessibility button moves into the strip left of the open phone menu, off its arrows. Earlier: v117 2026-10-02: the menus reorganised (nav check) - Services, Free Tools and Get Help open as three-column panels (.dropdown--mega). Earlier: v116 2026-09-26: the shared first-screen CSS moved into styles.css (was inlined in 520 pages) + compact phone tiles (site audit items 2 + 4). Earlier: v115 2026-09-25: phone footer folds into accordions + badge grid (it was 8,316 px at 390 wide). Earlier: v114 2026-09-14 (2nd): accessibility audit (tooltip box, breadcrumb contrast, focus ring, reveal on focus, clip). Earlier: v113 2026-09-14: performance audit (scenes paused off screen, content-visibility on phones, self-hosted body fonts, compositor glows). Earlier: v112 2026-09-13 (9th): inline form messages + jargon-term hint (UX audit item 6). Earlier: v111 2026-09-13 (8th): the phone cookie banner as one strip (UX audit item 4). Earlier: v110 2026-09-13 (7th): 12px floor for readable phone text (UX audit item 3). Earlier: v109 2026-09-13 (6th): tap-target padding on breadcrumb/towns/byline links (UX audit item 2); also retires v108, whose URL was requested before the file landed. Earlier: v108 2026-09-13 (5th): phone heroes under one screen (UX audit item 1). Earlier: v107 2026-09-13 (4th): the hero byline (.page-hero__byline). Earlier: v106 2026-09-13 (3rd): metric-matched local fallback fonts (size-adjust/ascent/descent overrides) so the web-font swap moves nothing; the lab home CLS of 0.169 was entirely the swap (SEO audit item 6). Earlier: v105 2026-09-13 (2nd): the phone cookie banner pins under the header, not over the hero Call button. Earlier: v104 2026-09-13: the Text size pill is an icon at bottom-right on phones (nav audit: it covered the hero Call button). Earlier: v103 2026-09-07: scam alert in the strip + homepage band, strip re-timed to 85s. Earlier: v102 2026-09-05 (3rd): mobile-menu contact links lifted to a 44px tap target. Earlier the same day: v101 = the >=1960 header expand moved to 2040 so "Contact" is never clipped. Earlier the same day: v100 = the A+ text steps hand the nav to the hamburger instead of clipping it (nav audit). Earlier: v99 2026-09-02: hero console card no longer tilted. Earlier: v98   # bumped 2026-09-02 again: v97 was poisoned in the SiteGround proxy by a pre-completion page load (old CSS cached under the new URL for browsers; curl variants showed MISS). NEVER load a page carrying a new ?v= until the deploy run is completed+success. v97 = 2026-09-02 (live-map launcher + overlay).   # bumped 2026-09-02 (Bournemouth365 live-map launcher + overlay). Earlier: v96 2026-08-27 (skip-link could not be outgrown by the a11y ladder). Earlier: v95 2026-08-19 (proof bar replaces the duplicate reviews teaser). Earlier: v94 2026-08-17 (status strip rebuild). Earlier the same day: v88 was poisoned in the SiteGround proxy by a pre-deploy probe (see deploy-hash-sync-blindspot); NEVER request a new ?v= URL before the deploy that ships it is confirmed complete
HERITAGE_DIMS = {'heritage-01.jpg': (1400, 787), 'heritage-02.jpg': (787, 1400), 'heritage-03.jpg': (1400, 787), 'heritage-04.jpg': (1400, 787), 'heritage-05.jpg': (787, 1400), 'heritage-07.jpg': (1400, 787), 'heritage-kinson.jpg': (1200, 710), 'heritage-moordown.jpg': (1400, 788), 'heritage-stock.jpg': (1400, 788), 'heritage-storefront.jpg': (1024, 683)}
try:
    from hero_scenes import SCENES as HERO_SCENES
except Exception:
    HERO_SCENES = {}
HUBSPOT_ID = "148562638"
# Public URL of the deployed 365 AI OS. When set, the /365-ai-os/ page shows a
# prominent "Launch the live demo" button. Leave empty ("") to hide it.
AI_OS_URL = ""
# Live-visitors beacon (Cloudflare Worker collector, see visitors-live-worker.js).
# Empty = no beacon is emitted anywhere. Set to the deployed Worker URL (no
# trailing slash) and rebuild; the staff portal's "Live on the sites" card reads
# the same Worker via api/visitors.php + the server-only api/visitors-key.php.
VISITORS_WORKER = "https://visitors-live.steve-2d4.workers.dev"   # live visitors ON 27 Sep 2026 (owner); KV free tier: see visitors-live-worker.js
# Public URL of the deployed broadband-coverage proxy (the AI OS server's
# /api/broadband endpoint). When set, the broadband checker shows live Ofcom
# coverage for the entered postcode. Leave empty ("") for signposting only.
BROADBAND_API = ""
# WhatsApp click-to-chat. Set WHATSAPP_NUMBER to international digits ONLY
# (no +, spaces or 0, e.g. "447520615332") once the shared WhatsApp Business
# number is live and verified; leave "" to hide every WhatsApp link site-wide
# (so no dead link is ever published). NOTE: also hand-edit index.html (static
# homepage) to add WhatsApp when you flip this on — see homepage-is-static.
WHATSAPP_NUMBER = ""
WHATSAPP_LINK = ("https://wa.me/" + WHATSAPP_NUMBER) if WHATSAPP_NUMBER else ""
# Ready-made footer/menu snippets — render to "" when no number is set.
WA_FOOTER = (f'<br /><a href="{WHATSAPP_LINK}" target="_blank" rel="noopener">WhatsApp us</a>') if WHATSAPP_NUMBER else ""
WA_MENU = (f'<br /><a href="{WHATSAPP_LINK}" target="_blank" rel="noopener">WhatsApp us</a>') if WHATSAPP_NUMBER else ""
WA_CONTACT_ROW = (f'<li><span class="k">WhatsApp</span><span class="v"><a href="{WHATSAPP_LINK}" target="_blank" rel="noopener">Chat on WhatsApp &#8594;</a></span></li>') if WHATSAPP_NUMBER else ""
# The 365 Get Help browser add-on ("Ring me back" from any web page; Chrome Web Store item
# iojhdcdcblphmeebjkobnigbdkioloej, submitted 2 Oct 2026). EMPTY until Google approves it: before that the store page
# says the item isn't available, so no link is published. Once approved, set it to
# "https://chromewebstore.google.com/detail/iojhdcdcblphmeebjkobnigbdkioloej" and rebuild - the contact page's
# "Or reach us directly" list and the scam pop-up guide (build_extra.build_new_page) then show it.
GET_HELP_ADDON_URL = "https://chromewebstore.google.com/detail/iojhdcdcblphmeebjkobnigbdkioloej"
GH_CWAY = (f'\n          <a class="cway" href="{GET_HELP_ADDON_URL}" target="_blank" rel="noopener"><span class="cway__i" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H8l-4 4V5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2z"/><path d="M10 8.5a2 2 0 1 1 2.7 1.9c-.5.2-.7.6-.7 1.1v.5M12 14h.01"/></svg></span><span class="cway__t"><b>Add our Get Help button</b><span>Ask us to ring back from any web page &middot; Chrome &amp; Edge</span></span></a>') if GET_HELP_ADDON_URL else ""
GH_BAND = (f'''    <section class="section" aria-label="The 365 Get Help button">
      <div class="wrap" style="max-width:860px;margin:0 auto">
        <div style="padding:1.2rem 1.3rem;border-radius:14px;border:1px solid rgba(125,170,220,.25);background:rgba(255,255,255,.03)">
          <h2 style="margin:0 0 .5rem;font-size:1.25rem">Next time, ask us from your browser</h2>
          <p style="margin:0 0 .7rem">Add our free <b>365 Get Help</b> button to Chrome or Microsoft Edge. If a scary warning appears, click it, pick what&rsquo;s wrong and type your number, and we&rsquo;ll ring you back. It also tells you what to do until we do.</p>
          <p style="margin:0 0 .6rem"><a class="button primary" href="{GET_HELP_ADDON_URL}" target="_blank" rel="noopener">Add to Chrome &#8599;</a></p>
          <p style="margin:0;color:var(--muted);font-size:.9rem">Made by us. It sends nothing until you press &ldquo;Ring me back&rdquo;, and it can&rsquo;t read what&rsquo;s on your web pages.</p>
        </div>
      </div>
    </section>''') if GET_HELP_ADDON_URL else ""
WA_CWAY = (f'\n          <a class="cway" href="{WHATSAPP_LINK}" target="_blank" rel="noopener"><span class="cway__i" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.4A8 8 0 1 1 21 12z"/></svg></span><span class="cway__t"><b>WhatsApp</b><span>Chat with us on WhatsApp</span></span></a>') if WHATSAPP_NUMBER else ""

# GoCardless Direct Debit subscription links (paste the hosted payment-link URL
# from your GoCardless dashboard for each plan; empty = route to /contact/).
GOCARDLESS = {
    # Reusable GoCardless Billing Request Template links (dashboard "Copy link"). Each is FIXED per 1 computer.
    "home-support":     "https://pay.gocardless.com/BRT01KY2ECK0E1JSJ9DX0FPG923HW",   # Home Support - 1 PC - GBP 18.25/mo
    "home-support-365": "https://pay.gocardless.com/BRT01KY2E5JE1V186N6Z0FJMVBEJY",   # Home + Microsoft 365 (1 PC) - GBP 23.10/mo
    "business-starter": "",                                                            # owner to add a Business template link
}
def subscribe_href(key):
    return GOCARDLESS.get(key) or "/contact/"

# --- Official GoCardless brand assets (GoCardless merchant brand toolkit) ---
# Show the logo UNMODIFIED, correct variant per background: greystone (mono light) or
# dawn (brand yellow) on our dark panels; darkmatter for light backgrounds. Clear space
# comes from the wrapper padding. Renders nothing if the asset is missing (same image
# guard used elsewhere); gc_badge falls back to a text chip so a layout never breaks.
GC_BRAND_VARIANT = "dawn"        # on-dark logo style: "greystone" (subtle) | "dawn" (yellow)
# variant -> (filename, intrinsic width, intrinsic height) so the width attribute is exact per asset
_GC_LOGO = {"greystone": ("gocardless-greystone.png", 639, 96),
            "dawn":       ("gocardless-dawn.png", 642, 96),
            "darkmatter": ("gocardless-darkmatter.png", 642, 96)}

def gc_logo(variant=None, h=22, block=True):
    fn, iw, ih = _GC_LOGO.get(variant or GC_BRAND_VARIANT, _GC_LOGO["greystone"])
    if not os.path.exists("images/" + fn):
        return ""
    w = round(h * iw / ih)
    disp = "block" if block else "inline-block"
    return (f'<img src="/images/{fn}" alt="GoCardless" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" '
            f'style="height:{h}px;width:auto;display:{disp};vertical-align:middle" />')

def gc_badge(variant=None, label="Payments powered by", h=22):
    img = gc_logo(variant, h=h)
    if not img:
        return '<span class="partner-badge">Direct Debit by GoCardless</span>'
    lab = (f'<span style="font-size:.75rem;letter-spacing:.1em;text-transform:uppercase;'
           f'color:var(--muted);white-space:nowrap">{label}</span>') if label else ''
    # flex-wrap lets the label drop above the mark on very narrow phones; padding/gap
    # give the wordmark its clear space (exclusion zone) on all sides.
    return (f'<span class="gc-badge" style="display:inline-flex;align-items:center;flex-wrap:wrap;'
            f'justify-content:center;gap:.9rem;padding:.7rem 1.1rem;'
            f'border:1px solid rgba(125,170,220,.22);border-radius:999px;'
            f'background:rgba(125,170,220,.06)">{lab}{img}</span>')

GC_NOTE = '''    <section class="section section--alt" aria-label="Direct Debit payments">
      <div class="wrap wrap--narrow" style="text-align:center">
        <p class="eyebrow eyebrow--center mono" data-reveal>// SIMPLE MONTHLY PAYMENTS</p>
        <h2 class="section-title section-title--center" data-title>Pay monthly by Direct Debit<span class="title-underline title-underline--center"></span></h2>
        <p class="lede lede--center" data-reveal>Pay monthly by secure Direct Debit, powered by GoCardless. Tell us your setup and we&rsquo;ll send your secure sign-up link the same working day — no card to re-enter each month, no contract, change or cancel anytime.</p>
        <div style="display:flex;justify-content:center;margin-top:1.6rem" data-reveal>''' + gc_badge() + '''</div>
        <div class="partner-badges" style="justify-content:center;margin-top:1rem" data-reveal>
          <span class="partner-badge partner-badge--green"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>FCA-regulated payments</span>
          <span class="partner-badge partner-badge--green"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>Cancel anytime</span>
        </div>
      </div>
    </section>'''
HUBSPOT_REGION = "eu1"

IMPORTMAP = '{ "imports": { "three": "/js/vendor/three-0.165.0-three.module.js?v=1" } }'

# ---- shared icons ----
IC = {
 "home": '<path d="M3 9.5 12 3l9 6.5V20a1 1 0 0 1-1 1h-5v-6H10v6H4a1 1 0 0 1-1-1z"/>',
 "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 21v-1a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v1"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M22 21v-1a5 5 0 0 0-3-4.6"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "cloud": '<path d="M7 18a4 4 0 0 1 .6-7.96A5.5 5.5 0 0 1 18.4 11 3.5 3.5 0 0 1 18 18z"/>',
 "wrench": '<path d="M15 6a4 4 0 0 0 5 5l-9 9-3-3 9-9a4 4 0 0 0-2-2z"/>',
 "lock": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 7 10 6 10-6"/>',
 "wifi": '<path d="M5 12.5a11 11 0 0 1 14 0M2 9a16 16 0 0 1 20 0M8 16a6 6 0 0 1 8 0"/><circle cx="12" cy="19.5" r="1"/>',
 "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
 "pin": '<path d="M12 22s7-6 7-12a7 7 0 0 0-14 0c0 6 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "windows": '<path d="M3 5.5 11 4v7H3zM13 3.7 21 2.5V11h-8zM3 13h8v7l-8-1.5zM13 13h8v8.5L13 20z"/>',
 "battery": '<rect x="2" y="7" width="17" height="10" rx="2"/><path d="M22 10v4M6 10v4M10 10v4"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/>',
 "leaf": '<path d="M4 20c0-9 7-16 16-16 0 9-7 16-16 16z"/><path d="M4 20C9 15 13 11 18 9"/>',
 "van": '<path d="M2 8h12l4 4h4v4h-2M2 8v8h2m4 0h6"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 6 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-6-3.8-9s1.3-6.5 3.8-9z"/>',
 "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/>',
 "bug": '<rect x="8" y="6" width="8" height="12" rx="4"/><path d="M12 6V3M5 9l3 1M5 15l3-1M19 9l-3 1M19 15l-3-1M5 5l2 2M19 5l-2 2"/>',
 "robot": '<rect x="4" y="8" width="16" height="11" rx="2"/><circle cx="9" cy="13" r="1.2"/><circle cx="15" cy="13" r="1.2"/><path d="M12 4v4M8 19v2M16 19v2M2 12v3M22 12v3"/>',
 "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 2v2M15 2v2M9 20v2M15 20v2M2 9h2M2 15h2M20 9h2M20 15h2"/>',
 "flow": '<circle cx="6" cy="6" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="12" cy="18" r="2"/><path d="M6 8v1a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V8M12 13v3"/>',
 "spark": '<path d="M12 2l1.8 5.2L19 9l-5.2 1.8L12 16l-1.8-5.2L5 9l5.2-1.8z"/><path d="M19 15l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>',
 "gift": '<rect x="3" y="9" width="18" height="12" rx="1"/><path d="M3 13h18M12 9v12"/><path d="M8.5 9a2.5 2.5 0 1 1 3.5-2.3C12 8 10 9 8.5 9zM15.5 9a2.5 2.5 0 1 0-3.5-2.3C12 8 14 9 15.5 9z"/>',
 "heart": '<path d="M12 21s-7-4.5-9.5-9A5 5 0 0 1 12 6a5 5 0 0 1 9.5 3c0 4.5-9.5 12-9.5 12z"/>',
 "handshake": '<path d="M8 13l2 2 3-3 3 3 2-2M2 12l4-4 4 2 4-2 4 4M6 8V6h4M18 8V6h-4"/>',
 "bell": '<path d="M6 9a6 6 0 0 1 12 0c0 5 2 6 2 6H4s2-1 2-6z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
}
def ico(name, cls="tile__ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[name]}</svg>'

# ---- the site menus (2 Oct 2026 nav check) ----
# Owner: "I can't find any of the Virgin Media pages ... the nav needs to be a little bit more organised ... a bit more
# straight to the point so we can find the stuff. I can't find any of the pages that we've done." So:
#  - ONE list feeds both the desktop menu and the phone menu (they were two hand-kept copies of ~130 links);
#  - every page is named for what it IS: the spec checker was "PC Hardware Checker", the Wi-Fi room survey "365 WiFi
#    Optimizer", the campervan 4G/5G map "Bournemouth Signal Map" (beside the real mobile signal check), and
#    "Bournemouth in 3D" was the live map again under a second name;
#  - a page appears once per menu (the PC Manager app was in three of them);
#  - the Virgin Media / Plusnet email pages and the fix-it hubs (printer, Outlook, OneDrive, Windows 11, all guides)
#    are in the menu at all - none of them were;
#  - Services, Free Tools and Get Help open as one wide panel in three columns (.dropdown--mega) instead of a 620px
#    list that scrolled inside itself and hid its own bottom half.
# A menu is (label, href, panel). panel None = a plain link. Otherwise {"cols": [[group, ...], ...]} with an optional
# "all": (text, href) link across the top; one column = an ordinary dropdown, three = the wide panel.
# A group is (heading or None, [(text, href), ...]). Text is HTML (entities, not raw ampersands).
NAV_MENUS = [
    ("Dell", "/dell-it-support-dorset/", None),
    ("For Home", "/home-it-support-subscriptions/", {"cols": [[(None, [
        ("Home IT Support", "/home-it-support-subscriptions/"),
        ("Home Support Plans", "/home-it-support-plans/"),
        ("Free PC Health Check &mdash; 365 PC Manager", "/free-pc-health-check/"),   # 30 Oct 2026 (owner): was "365 PC Manager &mdash; free app"
        ("Techies One Mail &mdash; free email app", "/techies-one-mail/"),   # 10 Oct 2026
        ("Techies PDF &mdash; free PDF app", "/techies-pdf/"),   # 18 Oct 2026
        ("Techies Move &mdash; free PC move app", "/techies-move/"),   # 22 Oct 2026
        ("Help for Seniors", "/computer-help-for-seniors/"),
        ("Families", "/family-it-support/"),
        ("Home Workers", "/it-support-for-home-workers/"),
        ("Retired Users", "/it-support-for-retired-users/"),
        ("Disabled People", "/it-support-for-disabled-people/"),
        ("Free Courses", "/free-courses/"),
        ("Free Games &mdash; no adverts", "/games/"),
        ("Parents&rsquo; Online Safety Guide", "/parents-guide-online-safety/"),
    ])]]}),
    ("For Business", "/business-it-support-subscriptions/", {"cols": [[(None, [
        ("Business IT Support", "/business-it-support-subscriptions/"),
        ("Business Support Plans", "/business-it-support-plans/"),
        ("Small Businesses", "/small-business-it-support/"),
        ("Sole Traders", "/it-support-for-sole-traders/"),
        ("Schools &amp; Education", "/it-support-for-education/"),
        ("IT Support by Industry", "/it-support-by-industry/"),
        ("Cyber Essentials", "/cyber-essentials/"),   # 16 Nov 2026 (owner: "is it in the nav?")
        ("Cyber Essentials Questions", "/cyber-essentials-questions/"),
        ("Business WiFi", "/business-wifi-installation/"),
        ("Broadband Emergency Plan", "/business-continuity-internet/"),
        ("Business Continuity Plan", "/disaster-recovery/"),   # 18 Nov 2026: free template
        ("Switching to Us", "/switching-it-provider/"),
    ])]]}),
    ("Services", "/services/", {"all": ("All Services", "/services/"), "cols": [
        [("Everyday support", [
            ("Remote IT Support", "/remote-it-support/"),
            ("Computer Repairs", "/computer-repairs/"),
            ("Preventative Maintenance", "/preventative-maintenance/"),
            ("Cybersecurity", "/cybersecurity-support/"),
            ("Backup Support", "/backup-support/"),
            ("Printer Support", "/printer-support/"),
            ("Windows 11 Upgrade", "/windows-11-upgrade-service/"),
            ("Windows Reinstall", "/windows-reinstall/"),
        ])],
        [("Email &amp; Microsoft 365", [
            ("Email Support", "/email-support/"),
            ("Microsoft 365", "/microsoft-365-support/"),
            ("Virgin Media Email Move", "/move-virgin-media-email-to-gmail/"),
            ("Email Migration", "/email-migration/"),
        ]), ("Computers", [
            ("Dell Laptops &amp; Desktops", "/dell-hardware/"),
            ("Custom-Built PCs", "/custom-pc-builds/"),
        ])],
        [("Wi-Fi &amp; internet", [
            ("Wi-Fi Support", "/wifi-support/"),
            ("Starlink Internet", "/starlink-internet/"),
            ("365 Emergency Internet", "/emergency-internet/"),
        ]), ("Web, AI &amp; off-grid", [
            ("AI &amp; Automation", "/ai/"),
            ("Website Design &amp; Hosting", "/web-design-hosting/"),
            ("365 Web Care", "/web-care/"),
            ("Off-Grid &amp; Victron Energy", "/off-grid-victron-energy/"),
            ("Custom VRM Dashboards", "/custom-vrm-dashboards/"),
        ])],
    ]}),
    ("Free Tools", "/free-tools/", {"all": ("All Free Tools", "/free-tools/"), "cols": [
        [("Games", [
            ("Free Games &mdash; no adverts", "/games/"),   # 4 Oct 2026, owner: "put the games page in the nav"
        ]), ("Check your computer", [
            ("PC Spec Checker", "/computer-spec-checker/"),
            ("PC Speed Test", "/pc-benchmark/"),
            ("Laptop Battery Health Check", "/how-to-check-laptop-battery-health/"),   # 19 Oct 2026 (app first, then the report checker)
            ("Free PC Health Check &mdash; 365 PC Manager", "/free-pc-health-check/"),   # 30 Oct 2026 (owner): was "365 PC Manager &mdash; free app"
            ("PC Build Budget Planner", "/custom-pc-builder/"),
        ]), ("Local &amp; specialist", [
            ("Bournemouth Live Map", "/bournemouth/live-map/"),
            ("Victron Cable &amp; Fuse Sizer", "/victron-system-builder/"),
        ])],
        [("Internet &amp; signal", [
            ("Broadband Speed Test", "/broadband-speed-checker/"),
            ("Wi-Fi Signal Test", "/wifi-signal-test/"),
            ("Wi-Fi QR Code Maker", "/wifi-qr-code-generator/"),
            ("Check Your Mobile Signal", "/mobile-signal-check/"),
            ("Campervan 4G/5G Map", "/van-signal-map/"),
            ("Is It Down? Live Status", "/is-it-down/"),
            ("Website Speed Checker", "/website-checker/"),
        ]), ("Documents", [
            ("Techies PDF &mdash; free PDF app", "/techies-pdf/"),   # 18 Oct 2026
        ]), ("New computer", [
            ("Techies Move &mdash; free PC move app", "/techies-move/"),   # 22 Oct 2026
        ])],
        [("Stay safe online", [
            ("Email Security Checker", "/email-security-checker/"),
            ("Password Breach Checker", "/password-breach-checker/"),
            ("Link Safety Checker", "/link-safety-checker/"),
            ("Spot the Scam Quiz", "/spot-the-scam/"),
            ("Free Online Safety Course", "/online-safety-course/"),
        ]), ("Email", [
            ("Techies One Mail &mdash; free email app", "/techies-one-mail/"),   # 10 Oct 2026
            ("Free Virgin Email Mover", "/virgin-email-mover/"),
        ]), ("On the road", [
            ("UK Fuel Prices", "/fuel-prices/"),   # 4 Oct 2026, owner: "go public"
        ])],
    ]}),
    ("Get Help", "/book-service/", {"all": ("Contact Us", "/contact/"), "cols": [
        [("Help right now", [
            ("I&rsquo;ve Been Scammed &mdash; What To Do", "/ive-been-scammed-what-to-do/"),
            ("Start Remote Support", "/remote-support/"),
            ("Emergency IT Help", "/emergency-it-help/"),
            ("Scam Pop-up Help", "/scam-pop-up-help-poole/"),
        ]), ("Book &amp; pay", [
            ("Book a Service", "/book-service/"),
            ("Book a Collection", "/book-a-collection/"),
            ("Quick Quote", "/quick-quote/"),
            ("Pay Us", "/pay/"),
        ])],
        [("Email changes", [
            ("Virgin Media Email Changes", "/virgin-media-email-moving-to-junara/"),
            ("Junara Email Login", "/junara-email-login/"),   # 19 Dec 2026: the biggest Junara search we had no page for
            ("Move Virgin Email to Gmail", "/move-virgin-media-email-to-gmail/"),
            ("We Move Your Virgin Email &mdash; any device", "/move-my-virgin-email/"),   # 6 Dec 2026: Google had never found the page (3 links in)
            ("Free Virgin Email Mover", "/virgin-email-mover/"),
            ("Plusnet Email Closing", "/move-plusnet-email-to-gmail/"),
        ]), ("Plans", [
            ("Monthly IT Support", "/monthly-it-support/"),
            ("Plan Finder", "/plan-finder/"),
        ]), ("Stay safe &amp; be ready", [   # 18 Nov 2026 (owner: "really easy to get to and navigate")
            ("Be Ready: 3-Day Digital Checklist", "/be-ready-digital-checklist/"),
            ("Cyber Attacks in the UK", "/cyber-threats/"),
            ("Found in a Data Breach?", "/data-breaches/"),
            ("I Think I&rsquo;ve Been Hacked", "/i-think-ive-been-hacked/"),
        ])],
        [("Fix it yourself", [
            ("Printer Problems", "/printer-support/"),
            ("Outlook Problems", "/outlook-problems/"),
            ("OneDrive Problems", "/onedrive-problems/"),
            ("Windows 11 Help", "/windows-11-support/"),
            ("Windows 11 26H2 Update", "/windows-11-26h2-update/"),   # 16 Nov 2026 (owner: "in our nav")
            ("What Is a Passkey?", "/what-is-a-passkey/"),
            ("Slow Wi-Fi?", "/wifi-troubleshooting/"),
            ("Broadband Down?", "/broadband-down/"),
            ("All Guides &amp; Advice &#8594;", "/it-advice/"),
        ])],
    ]}),
    ("Pricing", "/pricing/", None),
    ("About", "/about/", {"mobile": "About &amp; Trust", "cols": [[
        ("Who we are", [
            ("About 365 Techies", "/about/"),
            ("Meet the Team", "/meet-the-team/"),
            ("Why Choose Us", "/why-choose-365-techies/"),
        ]), ("Proof", [
            ("Reviews", "/reviews/"),
            ("Case Studies", "/case-studies/"),
            ("Our Guarantees", "/our-guarantees/"),
            ("Accreditations", "/accreditations/"),
        ]), ("Where we work", [
            ("Areas Covered", "/areas-covered/"),
        ]),
    ]]}),
    ("Contact", "/contact/", None),
]
_NAV_CARET = '<svg class="caret" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'


def _nav_groups(groups, pad, first_sep=True):
    out = []
    for i, (head, links) in enumerate(groups):
        if head:
            sep = " dropdown__label--sep" if (i or first_sep) else ""
            out.append(f'{pad}<span class="dropdown__label{sep}">{head}</span>')
        out += [f'{pad}<a href="{href}">{text}</a>' for text, href in links]
    return out


def nav_desktop_html():
    """The header menu bar, from NAV_MENUS."""
    out = ['      <nav class="desktop-nav" aria-label="Primary">']
    for label, href, panel in NAV_MENUS:
        if not panel:
            out.append(f'        <a href="{href}">{label}</a>')
            continue
        mega = len(panel["cols"]) > 1
        out.append(f'        <div class="nav-item has-dropdown{" nav-item--mega" if mega else ""}">')
        out.append(f'          <a href="{href}" aria-haspopup="true">{label}')
        out.append(f'            {_NAV_CARET}')
        out.append('          </a>')
        out.append(f'          <div class="dropdown{" dropdown--mega" if mega else ""}">')
        if "all" in panel:
            t, h = panel["all"]
            out.append(f'            <a class="dropdown__all" href="{h}">{t} &#8594;</a>')
        if mega:
            for col in panel["cols"]:
                out.append('            <div class="dropdown__col">')
                out += _nav_groups(col, "              ", first_sep=False)
                out.append('            </div>')
        else:
            out += _nav_groups(panel["cols"][0], "            ")
        out.append('          </div>')
        out.append('        </div>')
    out.append('      </nav>')
    return "\n".join(out)


def nav_mobile_groups():
    """The phone menu's fold-out groups, from the same NAV_MENUS (plain links sit above them, by hand)."""
    out = []
    for label, href, panel in NAV_MENUS:
        if not panel:
            continue
        out.append('      <details class="m-group">')
        out.append(f'        <summary>{panel.get("mobile", label)}</summary>')
        out.append('        <div class="m-group__links">')
        if "all" in panel:
            t, h = panel["all"]
            out.append(f'          <a href="{h}">{t} &#8594;</a>')
        for col in panel["cols"]:
            out += _nav_groups(col, "          ")
        out.append('        </div>')
        out.append('      </details>')
    return "\n".join(out)


# ---- shared chrome ----
HEADER = '''  <header class="site-header">
    <div class="status-ticker">
      <div class="status-ticker__track" aria-hidden="true">
        <span><b class="tk-live" data-tk-live hidden><i class="tk-dot" aria-hidden="true"></i>LIVE&ensp;<span data-tk-live-text></span>&ensp;<em class="tk-sep">//</em>&ensp;</b><a class="tk-alert" href="/ive-been-scammed-what-to-do/" tabindex="-1"><i class="tk-dot tk-dot--red" aria-hidden="true"></i>BEEN SCAMMED? WHAT TO DO NOW &rarr;</a>&ensp;<em class="tk-sep">//</em>&ensp;<a href="tel:+441202775566" tabindex="-1">CALL 01202 775566</a>&ensp;<em class="tk-sep">//</em>&ensp;MON&ndash;FRI 9&ndash;5 &middot; SAME-DAY, USUALLY MINUTES REMOTELY&ensp;<em class="tk-sep">//</em>&ensp;<a href="/pricing/" tabindex="-1">IT SUPPORT PLANS FROM &pound;18.25/MO</a>&ensp;<em class="tk-sep">//</em>&ensp;FAMILY BUSINESS SINCE 1995 &middot; VERIFIED MICROSOFT PARTNER &middot; BOURNEMOUTH &middot; POOLE &middot; DORSET&ensp;<em class="tk-sep">//</em>&ensp;<a href="/is-it-down/" tabindex="-1">IS IT DOWN, OR JUST YOU? CHECK LIVE</a>&ensp;<em class="tk-sep">//</em>&ensp;<a href="/sos/" tabindex="-1">SOS REMOTE SUPPORT &mdash; WE&rsquo;LL DO IT TOGETHER</a>&ensp;<em class="tk-sep">//</em>&ensp;<a href="/mobile-signal-check/" tabindex="-1"><b class="tk-new">NEW</b>&thinsp;BOURNEMOUTH MOBILE SIGNAL MAP</a>&ensp;<em class="tk-sep">//</em>&ensp;</span>
        <span><b class="tk-live" data-tk-live hidden><i class="tk-dot" aria-hidden="true"></i>LIVE&ensp;<span data-tk-live-text></span>&ensp;<em class="tk-sep">//</em>&ensp;</b><a class="tk-alert" href="/ive-been-scammed-what-to-do/" tabindex="-1"><i class="tk-dot tk-dot--red" aria-hidden="true"></i>BEEN SCAMMED? WHAT TO DO NOW &rarr;</a>&ensp;<em class="tk-sep">//</em>&ensp;<a href="tel:+441202775566" tabindex="-1">CALL 01202 775566</a>&ensp;<em class="tk-sep">//</em>&ensp;MON&ndash;FRI 9&ndash;5 &middot; SAME-DAY, USUALLY MINUTES REMOTELY&ensp;<em class="tk-sep">//</em>&ensp;<a href="/pricing/" tabindex="-1">IT SUPPORT PLANS FROM &pound;18.25/MO</a>&ensp;<em class="tk-sep">//</em>&ensp;FAMILY BUSINESS SINCE 1995 &middot; VERIFIED MICROSOFT PARTNER &middot; BOURNEMOUTH &middot; POOLE &middot; DORSET&ensp;<em class="tk-sep">//</em>&ensp;<a href="/is-it-down/" tabindex="-1">IS IT DOWN, OR JUST YOU? CHECK LIVE</a>&ensp;<em class="tk-sep">//</em>&ensp;<a href="/sos/" tabindex="-1">SOS REMOTE SUPPORT &mdash; WE&rsquo;LL DO IT TOGETHER</a>&ensp;<em class="tk-sep">//</em>&ensp;<a href="/mobile-signal-check/" tabindex="-1"><b class="tk-new">NEW</b>&thinsp;BOURNEMOUTH MOBILE SIGNAL MAP</a>&ensp;<em class="tk-sep">//</em>&ensp;</span>
      </div>
      <button type="button" class="tk-pause" data-tk-pause aria-label="Pause the scrolling strip" aria-pressed="false" title="Pause / play"><svg viewBox="0 0 12 12" width="10" height="10" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="0.6"/><rect x="7" y="1.5" width="3" height="9" rx="0.6"/></svg></button>
    </div>
    <div class="header-bar">
      <a class="logo" href="/" aria-label="365techies — home">
        <svg class="logo__mark" viewBox="0 0 32 32" aria-hidden="true">
          <circle cx="16" cy="16" r="13.4" fill="none" stroke="#8fb3d9" stroke-width="2" stroke-linecap="round" stroke-dasharray="63 22" transform="rotate(-55 16 16)"/>
          <circle cx="16" cy="16" r="9.4" fill="none" stroke="#1d97e3" stroke-width="2" stroke-linecap="round" stroke-dasharray="46 14" transform="rotate(115 16 16)"/>
          <path d="M12.4 18.4l3.6-5.8 3.4 5.1z" fill="none" stroke="#8fb3d9" stroke-width="1.2"/>
          <circle cx="12.4" cy="18.4" r="1.6" fill="#00ce1b"/>
          <circle cx="16" cy="12.6" r="1.6" fill="#1d97e3"/>
          <circle cx="19.4" cy="17.7" r="1.6" fill="#1d97e3"/>
        </svg>
        <span class="logo__text"><em>365</em>techies</span>
      </a>
''' + nav_desktop_html() + '''
      <div class="header-actions">
        <button type="button" class="nav-search" data-search-open aria-label="Search this website" aria-keyshortcuts="/ Control+K">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>
          <span class="nav-search__label">Search</span>
          <span class="nav-search__k" aria-hidden="true"><kbd>/</kbd></span>
        </button>
        <a href="tel:+441202775566" class="nav-phone" aria-label="Call 365 Techies on 01202 775566">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.4 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg><span class="nav-phone__num">01202 775566</span>
        </a>
        <a href="/portal/" class="nav-signin" aria-label="Sign in to your 365 customer portal">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg><span class="nav-signin__t">Sign in</span>
        </a>
        <a href="/book-service/" class="nav-book" aria-label="Book a computer service">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3v3M17 3v3M4 8h16M5 6h14a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1z"/></svg>Book
        </a>
        <a href="/sos/" class="nav-sos" target="_blank" rel="noopener" aria-label="SOS emergency remote support — download Splashtop SOS">
          <span class="sos-dot" aria-hidden="true"></span>SOS<span class="nav-sos__long">&nbsp;REMOTE SUPPORT</span>
        </a>
        <button class="mobile-menu-button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>
  <script>
  /* Header sign-in state. Telling a signed-in customer to "Sign in" reads as broken -
     and telling a first-time visitor only "Sign in" reads as members-only, hiding the
     free membership from the people we most want to join. So: signed OUT invites
     joining (in the drawer, where there is room); signed IN says where the button
     actually goes. Inline and tiny so it settles before anyone reads the header.
     Session shapes match the portal: customer = localStorage p365 with a wtoken;
     staff/view-as = sessionStorage p365s. Never render the person's name here - on a
     shared computer that would announce who last used it. */
  (function () {
    var cust = false, staff = false;
    try {
      var a = JSON.parse(localStorage.getItem('p365') || '{}') || {};
      var b = JSON.parse(sessionStorage.getItem('p365s') || '{}') || {};
      staff = !!(a.staff || a.stoken || b.staff || b.stoken);
      cust = !staff && !!a.wtoken;
    } catch (e) { return; }
    if (!cust && !staff) return;
    var label = staff ? 'Staff area' : 'Your portal';
    var aria = staff ? 'Open the 365 staff area' : 'Go to your 365 portal';
    var t = document.querySelector('.nav-signin .nav-signin__t');
    if (t) t.textContent = label;
    var a2 = document.querySelector('.nav-signin');
    if (a2) a2.setAttribute('aria-label', aria);
    var m = document.querySelector('.mobile-menu .m-signin');
    if (m) m.textContent = label;
  })();
  </script>

  <div class="menu-backdrop" aria-hidden="true"></div>
  <aside class="mobile-menu" id="mobile-menu" aria-hidden="true">
    <p class="mobile-menu__label mono">// NAVIGATION</p>
    <nav class="mobile-menu__nav" aria-label="Mobile">
      <a href="/">Home</a>
      <a href="/dell-it-support-dorset/">Dell</a>
      <a href="/pricing/">Pricing</a>
      <a href="/contact/">Contact</a>
      <a href="/portal/" class="m-signin">Sign in or join free</a>
''' + nav_mobile_groups() + '''
      <details class="m-group">
        <summary>Resources &amp; Info</summary>
        <div class="m-group__links">
          <a href="/resources/">Resources &amp; Guides</a>
          <a href="/it-advice/">IT Advice</a>
          <a href="/it-support-cost-guide/">IT Cost Guide</a>
          <a href="/it-jargon-buster/">IT Jargon Buster</a>
          <a href="/cybersecurity-checklist/">Cybersecurity Checklist</a>
          <a href="/be-ready-digital-checklist/">Be Ready: 3-Day Digital Checklist</a>
          <a href="/cyber-threats/">Cyber Attacks in the UK</a>
          <a href="/faqs/">FAQs</a>
          <a href="/system-status/">System Status</a>
          <a href="/privacy-policy/">Privacy Policy</a>
          <a href="/cookie-policy/">Cookie Policy</a>
          <a href="/terms/">Terms of Service</a>
          <a href="/accessibility-statement/">Accessibility</a>
        </div>
      </details>
    </nav>
    <div class="mobile-menu__plans">
      <a class="button sos" href="/sos/" target="_blank" rel="noopener"><span class="sos-dot" aria-hidden="true"></span>SOS Remote Support</a>
      <a class="button primary" href="/book-service/">Book a Service</a>
      <a class="button secondary" href="/home-it-support-plans/">Home Plans</a>
      <a class="button secondary" href="/business-it-support-plans/">Business Plans</a>
    </div>
    <p class="mobile-menu__foot mono"><a href="mailto:help@365techies.co.uk">help@365techies.co.uk</a><br /><a href="tel:+441202775566">01202 775566</a><br /><a href="sms:+447520615332">Text only: 07520 615332</a>''' + WA_MENU + '''</p>
  </aside>
'''

# Text-only SMS number (TextMagic) — customers can text but not call this line. See memory text-number.md.
TEXT_DISPLAY = "07520 615332"
TEXT_SMS = "sms:+447520615332"

# Malwarebytes affiliate (Partnerize). camref = campaign ref. Links MUST be rel="sponsored"
# (Google requirement) and accompanied by an affiliate disclosure (UK ASA). Banners are
# lazy-loaded and responsive so they don't slow pages or overflow on mobile.
MB_CAMREF = "1110lwBPw"
def mb_affiliate(creative_id, w, h, alt="Malwarebytes Premium &mdash; trusted protection"):
    return (f'<a class="affiliate-banner" href="https://prf.hn/click/camref:{MB_CAMREF}/creativeref:{creative_id}" '
            f'target="_blank" rel="sponsored noopener"><img src="https://creative.prf.hn/source/camref:{MB_CAMREF}/creativeref:{creative_id}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}" /></a>')
def mb_from_us_block(lead):
    # 3 Oct 2026 (owner): Malwarebytes is sold through us now, not the affiliate link - homes from our Malwarebytes
    # reseller account, businesses as ThreatDown through Pax8. The product name rides to the contact form's message.
    return (f'    <div class="affiliate-cta" data-reveal><p class="affiliate-lead">{lead}</p>'
            f'<a class="button primary" href="/contact/?topic=software-we-supply&amp;product=Malwarebytes">Ask us about Malwarebytes</a></div>')
def affiliate_block(creative_id, w, h, lead=""):
    lead_html = f'<p class="affiliate-lead">{lead}</p>' if lead else ""
    return (f'    <div class="affiliate-cta" data-reveal>{lead_html}{mb_affiliate(creative_id, w, h)}'
            f'<p class="affiliate-note mono">Affiliate link &mdash; we may earn a small commission if you buy through it, at no extra cost to you.</p></div>')

FOOTER = '''  <footer class="site-footer">
    <div class="footer-areas">
      <details class="footer-fold" open>
      <summary class="footer-areas__head mono">// AREAS WE COVER &mdash; DORSET, NEW FOREST &amp; HAMPSHIRE</summary>
      <nav class="footer-areas__links" aria-label="Areas we cover">
        <a href="/it-support-dorset/">IT support near you &mdash; all Dorset</a>
        <a href="/it-support-bournemouth/">Bournemouth</a>
        <a href="/it-support-christchurch/">Christchurch</a>
        <a href="/it-support-poole/">Poole</a>
        <a href="/it-support-ferndown/">Ferndown</a>
        <a href="/it-support-wimborne/">Wimborne</a>
        <a href="/it-support-broadstone/">Broadstone</a>
        <a href="/it-support-verwood/">Verwood</a>
        <a href="/it-support-ringwood/">Ringwood</a>
        <a href="/it-support-wareham/">Wareham</a>
        <a href="/it-support-swanage/">Swanage</a>
        <a href="/it-support-weymouth/">Weymouth</a>
        <a href="/it-support-dorchester/">Dorchester</a>
        <a href="/it-support-blandford-forum/">Blandford Forum</a>
        <a href="/it-support-shaftesbury/">Shaftesbury</a>
        <a href="/it-support-gillingham/">Gillingham</a>
        <a href="/it-support-sherborne/">Sherborne</a>
        <a href="/it-support-new-forest/">New Forest</a>
        <a href="/it-support-lymington/">Lymington</a>
        <a href="/it-support-new-milton/">New Milton</a>
        <a href="/it-support-brockenhurst/">Brockenhurst</a>
        <a href="/it-support-southampton/">Southampton</a>
        <a class="footer-areas__all" href="/areas-covered/">View all areas &#8594;</a>
      </nav>
      </details>
    </div>
    <div class="site-footer__grid">
      <div class="site-footer__brand">
        <a class="logo" href="/">
          <svg class="logo__mark" viewBox="0 0 32 32" aria-hidden="true">
            <circle cx="16" cy="16" r="13.4" fill="none" stroke="#8fb3d9" stroke-width="2" stroke-linecap="round" stroke-dasharray="63 22" transform="rotate(-55 16 16)"/>
            <circle cx="16" cy="16" r="9.4" fill="none" stroke="#1d97e3" stroke-width="2" stroke-linecap="round" stroke-dasharray="46 14" transform="rotate(115 16 16)"/>
            <path d="M12.4 18.4l3.6-5.8 3.4 5.1z" fill="none" stroke="#8fb3d9" stroke-width="1.2"/>
            <circle cx="12.4" cy="18.4" r="1.6" fill="#00ce1b"/>
            <circle cx="16" cy="12.6" r="1.6" fill="#1d97e3"/>
            <circle cx="19.4" cy="17.7" r="1.6" fill="#1d97e3"/>
          </svg>
          <span class="logo__text"><em>365</em>techies</span>
        </a>
        <p>The IT support experts. A family-run business established in 1995 — Dell hardware specialists, Microsoft partners and certified Microsoft Office Specialists, providing monthly IT support for homes and businesses across Bournemouth, Poole and Dorset.</p>
        <div class="partner-badges" role="group" aria-label="Accreditations">
          <span class="partner-badge"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="8" r="5"/><path d="M8.5 12.5 7 21l5-2.5L17 21l-1.5-8.5"/></svg>Family Business &middot; Est. 1995</span>
          <span class="partner-badge"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 18h18M9 22h6"/></svg>Dell Specialist</span>
          <span class="partner-badge partner-badge--green"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M8 13l2 2 3-3 3 3 2-2M2 12l4-4 4 2 4-2 4 4M6 8V6h4M18 8V6h-4"/></svg>Microsoft Partner &middot; ID 5190646</span>
          <span class="partner-badge partner-badge--green"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="13" rx="2"/><path d="M7 7h10M7 10.5h6"/><circle cx="17" cy="16" r="3"/><path d="M15.5 18.6 15 22l2-1.2 2 1.2-.5-3.4"/></svg>Microsoft Office Specialist</span>
          <span class="partner-badge partner-badge--green"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>Malwarebytes Partner</span>
          <span class="partner-badge partner-badge--green"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 2l1.8 5.2L19 9l-5.2 1.8L12 16l-1.8-5.2L5 9l5.2-1.8z"/></svg>Scan Partner</span>
          <a class="partner-badge partner-badge--gold" href="https://www.google.com/maps?cid=5924622613303465737" target="_blank" rel="noopener" title="See our 4.9-star reviews on Google"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.9 6.3 6.9.6-5.2 4.5 1.6 6.7L12 17l-6.2 3.6 1.6-6.7L2.2 8.9l6.9-.6z"/></svg>4.9 on Google</a>
          <a class="partner-badge partner-badge--green" href="/sustainability/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 20c0-9 7-16 16-16 0 9-7 16-16 16z"/><path d="M4 20C9 15 13 11 18 9"/></svg>Sustainable Dorset Member</a>
          <a class="partner-badge partner-badge--green" href="/help-in-dorset/" title="Patient computer &amp; tech help for older people — listed on Dorset's community help directory"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 21C8 17 3 13.5 3 8.8 3 6 5.2 4 7.8 4c1.7 0 3.2.9 4.2 2.4C13 4.9 14.5 4 16.2 4 18.8 4 21 6 21 8.8c0 4.7-5 8.2-9 12.2z"/></svg>Listed on #HelpAndKindness</a>
        </div>
      </div>
      <nav aria-label="Support links">
        <details class="footer-fold" open>
        <summary class="site-footer__head mono">SUPPORT</summary>
        <div class="footer-fold__body">
        <a href="/join/">Join the 365 Club &mdash; Free</a>
        <a href="/book-service/">Book a Service</a>
        <a href="/book-a-collection/">Book a Collection</a>
        <a href="/pay/">Pay Us</a>
        <a href="/remote-support/">Start Remote Support</a>
        <a href="/emergency-it-help/">Emergency IT Help</a>
        <a href="/ive-been-scammed-what-to-do/">I&rsquo;ve Been Scammed</a>
        <a href="/i-think-ive-been-hacked/">If You&rsquo;ve Been Hacked</a>
        <a href="/be-ready-digital-checklist/">Be Ready: 3-Day Checklist</a>
        <a href="/scam-pop-up-help-poole/">Scam Pop-up Help (Poole)</a>
        <a href="/virus-removal-christchurch/">Virus Removal (Christchurch)</a>
        <a href="/outlook-problems/">Outlook Problems &amp; Fixes</a>
        <a href="/virgin-media-email-moving-to-junara/">Virgin Media Email Changes</a>
        <a href="/support-portal/">Support Portal</a>
        <a href="/splashtop-business-guide/">Remote Access Guide</a>
        <a href="/dell-latitude-3520-guide/">Dell Laptop Guide</a>
            <a href="/dell-latitude-5000-guide/">Latitude 5000 Guide</a>
            <a href="/dell-latitude-7000-guide/">Latitude 7000 Guide</a>
        <a href="/dell-optiplex-guide/">Dell Desktop Guide</a>
        <a href="/heatwave-tech-guide/">Heatwave Tech Guide</a>
            <a href="/why-computer-prices-have-gone-up/">Why Prices Went Up</a>
        <a href="/monthly-it-support/">Monthly IT Support</a>
        <a href="/home-it-support-subscriptions/">Home IT Support</a>
        <a href="/business-it-support-subscriptions/">Business IT Support</a>
        <a href="/computer-repairs/">Computer Repairs</a>
        <a href="/switching-it-provider/">Switching to Us</a>
        <a href="/pricing/">Pricing</a>
        <a href="/quick-quote/">Quick Quote</a>
        <a href="/free-it-health-check/">Free IT Health Check</a>
        </div>
        </details>
      </nav>
      <nav aria-label="Free tools links">
        <details class="footer-fold" open>
        <summary class="site-footer__head mono">FREE TOOLS</summary>
        <div class="footer-fold__body">
        <a href="/free-courses/">Free Courses</a>
        <a href="/free-tools/">All Free Tools &#8594;</a>
        <a href="/free-pc-health-check/">Free PC Health Check &mdash; 365 PC Manager</a>
        <a href="/techies-one-mail/">Techies One Mail &mdash; free email app</a>
        <a href="/techies-pdf/">Techies PDF &mdash; free PDF app</a>
        <a href="/techies-move/">Techies Move &mdash; free PC move app</a>
        <a href="/games/">Free Games &mdash; no adverts</a>
        <a href="/online-safety-course/">Free Online Safety Course</a>
        <a href="/broadband-speed-checker/">Broadband Speed Test</a>
        <a href="/wifi-signal-test/">Wi-Fi Signal Test</a>
        <a href="/van-signal-map/">Campervan 4G/5G Map</a>
        <a href="/mobile-signal-check/">Check Your Mobile Signal</a>
        <a href="/bournemouth/live-map/">Bournemouth Live Map</a>
        <a href="/fuel-prices/">UK Fuel Prices</a>
        <a href="/pc-benchmark/">PC Speed Test</a>
        <a href="/website-checker/">Website Speed Checker</a>
        <a href="/email-security-checker/">Email Security Checker</a>
        <a href="/password-breach-checker/">Password Breach Checker</a>
        <a href="/link-safety-checker/">Link Safety Checker</a>
        <a href="/password-generator/">Password Generator</a>
        <a href="/wifi-qr-code-generator/">Wi-Fi QR Code Maker</a>
        <a href="/custom-pc-builder/">PC Build Budget Planner</a>
        <a href="/victron-system-builder/">Victron Cable &amp; Fuse Sizer</a>
        <a href="/solar-battery-calculator/">Battery &amp; Solar Calculator</a>
        <a href="/cost-calculator/">Cost Calculator</a>
        <a href="/plan-finder/">Plan Finder</a>
        <a href="/spot-the-scam/">Spot the Scam Quiz</a>
        <a href="/is-it-down/">Is It Down? Live Status</a>
        <a href="/computer-spec-checker/">PC Spec Checker</a>
        </div>
        </details>
      </nav>
      <nav aria-label="Services links">
        <details class="footer-fold" open>
        <summary class="site-footer__head mono">SERVICES</summary>
        <div class="footer-fold__body">
        <a href="/services/">All Services</a>
        <a href="/it-support-by-industry/">IT Support by Industry</a>
        <p class="site-footer__subhead mono">Support &amp; security</p>
        <a href="/preventative-maintenance/">Preventative Maintenance</a>
        <a href="/remote-it-support/">Remote IT Support</a>
        <a href="/microsoft-365-support/">Microsoft 365</a>
        <a href="/cybersecurity-support/">Cybersecurity</a>
        <a href="/malwarebytes-premium/">Malwarebytes Premium &amp; VPN</a>
        <a href="/disaster-recovery/">Disaster Recovery</a>
        <a href="/gdpr-it-compliance/">GDPR &amp; IT Compliance</a>
        <a href="/windows-11-support/">Windows 11</a>
        <a href="/windows-10-end-of-life/">Windows 10 End of Life</a>
        <a href="/email-support/">Email Support</a>
        <a href="/wifi-support/">Wi-Fi Support</a>
        <a href="/printer-support/">Printer Support</a>
        <a href="/backup-support/">Backup Support</a>
        <p class="site-footer__subhead mono">Hardware &amp; setup</p>
        <a href="/new-computer-setup/">New Computer Setup</a>
        <a href="/new-laptop-set-up-bournemouth/">New Laptop Set Up for You</a>
        <a href="/transfer-photos-to-a-new-computer-bournemouth/">Transfer Files to a New PC</a>
        <a href="/dell-it-support-dorset/">Dell IT Support &amp; Repair</a>
        <a href="/dell-hardware/">Dell Laptops &amp; Desktops</a>
            <a href="/refurbished-dell-latitude-3000/">Latitude 3000 Series</a>
            <a href="/refurbished-dell-latitude-5000/">Latitude 5000 Series</a>
            <a href="/refurbished-dell-latitude-7000/">Latitude 7000 Series</a>
            <a href="/refurbished-dell-optiplex-3000/">OptiPlex 3000 Tier</a>
            <a href="/refurbished-dell-optiplex-5000/">OptiPlex 5000 Tier</a>
            <a href="/refurbished-dell-optiplex-7000/">OptiPlex 7000 Tier</a>
        <a href="/dell-laptop-repair-bournemouth/">Dell Laptop Repair</a>
        <a href="/dell-support-bournemouth/">Dell Support Bournemouth</a>
        <a href="/dell-support-poole/">Dell Support Poole</a>
        <a href="/refurbished-dell-laptops-bournemouth/">Refurbished Dell Laptops</a>
        <a href="/second-hand-office-computers-poole/">Refurbished Office Computers</a>
        <a href="/custom-pc-builds/">Custom-Built PCs</a>
        <a href="/threadripper-workstations/">Threadripper Workstations</a>
        <a href="/gaming-pcs/">Gaming PCs</a>
        <a href="/content-creator-pcs/">Content Creator PCs</a>
        <a href="/home-cinema-entertainment/">Home Cinema &amp; AV</a>
        <p class="site-footer__subhead mono">Connectivity &amp; energy</p>
        <a href="/off-grid-victron-energy/">Off-Grid &amp; Victron Energy</a>
        <a href="/custom-vrm-dashboards/">Custom VRM Dashboards</a>
        <a href="/simplybook-integration/">Custom Booking Systems</a>
        <a href="/lithium-battery-installs-dorset/">Leisure &amp; Marine Batteries</a>
        <a href="/rural-and-farm-wifi-dorset/">Rural &amp; Farm Wi-Fi</a>
        <a href="/broadband-to-a-boat-mooring/">Broadband to a Boat Mooring</a>
        <a href="/wifi-for-a-shepherds-hut/">Wi-Fi for a Shepherd&rsquo;s Hut</a>
        <a href="/starlink-internet/">Starlink Internet</a>
        <p class="site-footer__subhead mono">Web, AI &amp; robotics</p>
        <a href="/ai/">AI &amp; Automation</a>
        <a href="/web-design-hosting/">Website Design &amp; Hosting</a>
        <a href="/ai/agents/">AI Agents</a>
        <a href="/365-ai-os/">365 AI OS</a>
        <a href="/ai/voice-agents/">AI Voice Agents</a>
        <a href="/unitree-robots/">Unitree Robots</a>
        <p class="site-footer__subhead mono">IT support by industry</p>
        <a href="/it-support-for-hotels-holiday-lets/">Hotels &amp; Holiday Lets</a>
        <a href="/it-support-for-vets/">Veterinary Practices</a>
        <a href="/it-support-for-salons-beauty/">Salons &amp; Beauty</a>
        <a href="/it-support-for-financial-advisers/">Financial Advisers</a>
        <a href="/it-support-for-recruitment-agencies/">Recruitment Agencies</a>
        <a href="/it-support-for-garages-automotive/">Garages &amp; Automotive</a>
        <a href="/it-support-for-gyms-fitness/">Gyms &amp; Fitness</a>
        <a href="/it-support-for-ecommerce/">E-commerce &amp; Online Retail</a>
        <a href="/it-support-for-property-management/">Property Management</a>
        <a href="/it-support-for-manufacturing/">Manufacturing &amp; Engineering</a>
        <a href="/it-support-for-nurseries-dorset/">Nurseries &amp; Childcare</a>
        <a href="/it-support-for-churches-faith/">Churches &amp; Faith Groups</a>
        </div>
        </details>
      </nav>
      <nav aria-label="Who we help links">
        <details class="footer-fold" open>
        <summary class="site-footer__head mono">WHO WE HELP</summary>
        <div class="footer-fold__body">
        <a href="/family-it-support/">Families</a>
        <a href="/it-support-for-retired-users/">Retired Users</a>
        <a href="/it-support-for-disabled-people/">Disabled People</a>
        <a href="/computer-help-for-seniors/">Help for Seniors</a>
        <a href="/it-support-for-home-workers/">Home Workers</a>
        <a href="/it-support-for-digital-nomads/">Digital Nomads</a>
        <a href="/it-support-for-sole-traders/">Sole Traders</a>
        <a href="/small-business-it-support/">Small Businesses</a>
        </div>
        </details>
      </nav>
      <nav aria-label="Company links">
        <details class="footer-fold" open>
        <summary class="site-footer__head mono">COMPANY</summary>
        <div class="footer-fold__body">
        <a href="/about/">About</a>
        <a href="/meet-the-team/">Meet the Team</a>
        <a href="/why-choose-365-techies/">Why Choose Us</a>
        <a href="/our-guarantees/">Our Guarantees</a>
        <a href="/our-values/">Our Values &amp; Promises</a>
        <a href="/how-we-price/">How We Price</a>
        <a href="/case-studies/">Case Studies</a>
        <a href="/reviews/">Reviews</a>
        <a href="/refer-a-friend/">Refer a Friend</a>
        <a href="/resources/">Resources &amp; Guides</a>
        <a href="/it-advice/">IT Advice</a>
        <a href="/bournemouth/">Bournemouth365</a>
        <a href="/faqs/">FAQs</a>
        <a href="/contact/">Contact</a>
        <a href="/portal/">Customer portal</a>
        <a href="tel:+441202775566">01202 775566</a>
        <a href="sms:+447520615332">Text only: 07520 615332</a>
        <a href="mailto:help@365techies.co.uk">help@365techies.co.uk</a>
        </div>
        </details>
      </nav>
    </div>
    <nav class="site-footer__legal-links mono" aria-label="Legal and policies">
      <a href="/privacy-policy/">Privacy Policy</a>
      <a href="/cookie-policy/">Cookie Policy</a>
      <a href="/terms/">Terms of Service</a>
      <a href="/service-level-agreement/">SLA</a>
      <a href="/accessibility-statement/">Accessibility</a>
      <a href="/accreditations/">Accreditations</a>
      <a href="/system-status/">System Status</a>
    </nav>
    <p class="site-footer__legal mono">&copy; 2026 365 TECHIES LIMITED &middot; REGISTERED IN ENGLAND &amp; WALES 11073501 &middot; ALL SYSTEMS OPERATIONAL <span class="pulse-dot pulse-dot--green"></span></p>
    <script>
    /* Below 768px the areas list and the five link columns fold into accordions. They ship open, so with
       no script (and to crawlers) every link is in plain view; this closes them on phones only. From 768px
       up they stay open and each summary is inert: out of the tab order, a click on it does nothing, and
       CSS draws it as the plain column heading it replaced, so the desktop footer is unchanged. */
    (function () {
      var f = document.currentScript.parentNode, m = matchMedia("(max-width: 767px)"),
          d = f.querySelectorAll("details.footer-fold");
      function fold() {
        for (var i = 0; i < d.length; i++) {
          d[i].open = !m.matches;
          if (m.matches) d[i].firstElementChild.removeAttribute("tabindex");
          else d[i].firstElementChild.setAttribute("tabindex", "-1");
        }
      }
      fold();
      if (m.addEventListener) m.addEventListener("change", fold); else if (m.addListener) m.addListener(fold);
      f.addEventListener("click", function (e) {
        if (!m.matches && e.target.closest && e.target.closest(".footer-fold > summary")) e.preventDefault();
      });
    })();
    </script>
  </footer>
'''

def _meta_desc(d, limit=158):
    """Trim the meta description to ~limit chars at a word boundary for clean SERP snippets;
    og:/twitter: descriptions keep the full text. Avoids cutting mid-word or mid-entity.
    Length is measured on the RENDERED text (entities like &rsquo;/&mdash;/&pound; count as
    one char) so entity-heavy descriptions that actually fit aren't trimmed mid-CTA."""
    from html import unescape as _unescape
    d = " ".join(d.split())
    if len(_unescape(d)) <= limit:
        return d
    # Prefer a SENTENCE boundary over a word boundary. GSC on 28 Jul 2026 showed 429 of 627
    # pages ending mid-thought with an ellipsis ("...rated 4.9 on Google&hellip;"), which reads
    # in the SERP as though the page itself is broken. Cutting at the last full stop inside the
    # limit leaves a complete sentence and needs no ellipsis at all.
    #
    # The 65% floor stops a short opening question or an abbreviation ("Broken or slow computer?"
    # at char 24, or a stray "Ltd.") from throwing away most of the description. Below that we
    # fall back to the original word-boundary cut.
    sent = max(d.rfind(". ", 0, limit + 1), d.rfind("? ", 0, limit + 1), d.rfind("! ", 0, limit + 1))
    if sent >= int(limit * 0.65):
        return d[:sent + 1]
    cut = d[:limit]
    if " " in cut:
        cut = cut[:cut.rfind(" ")]
    # Drop ONLY a trailing partial HTML entity (e.g. a '&amp' cut mid-entity),
    # not a literal ampersand like 'IT & security' — entities have no spaces and end in ';'.
    amp = cut.rfind("&")
    if amp != -1:
        tail = cut[amp:]
        if ";" not in tail and " " not in tail and len(tail) <= 8:
            cut = cut[:amp]
    # A COMPLETE entity at the end: the rstrip below would eat its ';' ("&mdash&hellip;" on the courses band,
    # 26 Sep 2026). Drop a trailing dash/separator entity; keep any other one intact.
    ent = re.search(r"\s*&[#a-zA-Z0-9]+;$", cut)
    if ent:
        if ent.group(0).strip() in ("&mdash;", "&ndash;", "&middot;", "&amp;", "&bull;"):
            cut = cut[:ent.start()]
        else:
            return cut + "&hellip;"
    return cut.rstrip(" ,.;:&-—") + "&hellip;"

# Cookieless one-ping-per-pageview beacon. text/plain keeps the request
# "simple" (no CORS preflight); the Worker parses the body as JSON regardless.
# Respects Do Not Track. Emitted only when VISITORS_WORKER is configured.
VIS_BEACON = "" if not VISITORS_WORKER else (
    '  <script>(function(){try{if(navigator.doNotTrack==="1")return;'
    'if(/bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternalhit/i.test(navigator.userAgent))return;'
    # staff are not visitors: a trusted staff device, or a live staff / view-as session, sends no ping
    'try{if(localStorage.getItem("p365staffdev")||/"staff":true|"back":/.test((localStorage.getItem("p365")||"")+(sessionStorage.getItem("p365s")||"")))return;}catch(e){}'
    # 29 Sep 2026: what they are on, coarsely - touch points, screen width (the Worker keeps a band only), dark mode,
    # language, the mobile flag, and on Windows the version Chrome/Edge give through client hints (pv: 13+ = Windows 11;
    # the User-Agent has said "Windows NT 10.0" for every Windows since 2021). The hint is asynchronous, so the ping
    # waits for it up to 400 ms and then goes without it; it goes exactly once either way.
    'var u=navigator.userAgentData,b={site:"t365",path:location.pathname,'
    # where they came from: the referrer's host only (never its path or search words); em = one of our email links
    'ref:(function(){try{return new URL(document.referrer).hostname}catch(e){return""}})(),'
    'em:/utm_medium=e-?mail|utm_source=(e-?mail|newsletter|hubspot)/i.test(location.search)?1:0,'
    't:navigator.maxTouchPoints||0,sw:(screen&&screen.width)||0,dk:(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)?1:0,'
    'lg:String(navigator.language||"").slice(0,12)},sent=false;if(u&&typeof u.mobile==="boolean")b.mb=u.mobile?1:0;'
    'var go=function(){if(sent)return;sent=true;try{fetch("' + VISITORS_WORKER + '/ping",{method:"POST",headers:{"Content-Type":"text/plain;charset=UTF-8"},body:JSON.stringify(b),keepalive:true}).catch(function(){});}catch(e){}};'
    'if(u&&u.getHighEntropyValues&&/Windows/.test(navigator.userAgent)){u.getHighEntropyValues(["platformVersion"]).then(function(h){b.pv=String((h&&h.platformVersion)||"").slice(0,12);go();},go);setTimeout(go,400);}else go();'
    # 1 Oct 2026: a click on a 365 PC Manager download (the installer .exe, any page) is one more ping, to the page
    # "/~dl/pcm/", so the live view and its statistics count download clicks by country and device like any page.
    # Later the same day, the other things a visitor can DO: a tap on a Call link (tel:) is /~call/<page>, on a Text
    # link (sms:) /~text/<page>, and an enquiry form that went through (js/forms.js fires tt:lead) /~lead/<page>.
    # The tally counts them once per visitor per day like pages; the portal shows them as Actions.
    'var tap=function(k){try{var d=JSON.parse(JSON.stringify(b));d.path=k;d.ref=location.hostname;d.em=0;'
    'fetch("' + VISITORS_WORKER + '/ping",{method:"POST",headers:{"Content-Type":"text/plain;charset=UTF-8"},body:JSON.stringify(d),keepalive:true}).catch(function(){});}catch(e){}};'
    'document.addEventListener("click",function(ev){try{var a=ev.target&&ev.target.closest&&ev.target.closest("a[href]");if(!a)return;'
    # 11 Oct 2026: with the page it was clicked on (/~dl/pcm/computer-spec-checker/), so the installs cards can say which
    # pages send downloads (vis_dl_tally); a bare /~dl/pcm/ = the home page
    # 14 Oct 2026: a download tap that something cancelled (js/interior.js, off Windows: the "Send it to your computer"
    # panel opens instead) is not a download - only real downloads count, so the installs cards compare like with like
    'var h=a.getAttribute("href")||"";if(ev.defaultPrevented&&/\\.exe([?#]|$)/i.test(h))return;'
    'if(/365-pc-manager-setup[^\\/?#]*\\.exe([?#]|$)/i.test(h))tap("/~dl/pcm"+location.pathname);'
    # 10 Oct 2026: a Techies One Mail download (the box on the email fix pages) is /~dl/t1/, shown on its installs card
    'else if(/TechiesOneMail-Setup[^\\/?#]*\\.exe([?#]|$)/i.test(h))tap("/~dl/t1"+location.pathname);'
    # 18 Oct 2026: a Techies PDF download is /~dl/tpdf/
    'else if(/TechiesPDF-Setup[^\\/?#]*\\.exe([?#]|$)/i.test(h))tap("/~dl/tpdf"+location.pathname);'
    # 22 Oct 2026: a Techies Move download is /~dl/tmove/
    'else if(/TechiesMove-Setup[^\\/?#]*\\.exe([?#]|$)/i.test(h))tap("/~dl/tmove"+location.pathname);'
    'else if(/^tel:/i.test(h))tap("/~call"+location.pathname);else if(/^sms:/i.test(h))tap("/~text"+location.pathname);}catch(e){}},true);'
    'document.addEventListener("tt:lead",function(){tap("/~lead"+location.pathname);});'
    # 14 Oct 2026: that panel's Send / Email / Copy (js/interior.js fires tt:send) is /~send/<app><page>
    'document.addEventListener("tt:send",function(e){var p=e&&e.detail&&e.detail.app;if(p==="pcm"||p==="t1"||p==="tpdf"||p==="tmove")tap("/~send/"+p+location.pathname);});'
    # 22 Oct 2026: "Share this page" (js/interior.js fires tt:share) is /~share/<how><page>
    'document.addEventListener("tt:share",function(e){var w=e&&e.detail&&e.detail.how;if(/^(native|whatsapp|email|facebook|copy)$/.test(w||""))tap("/~share/"+w+location.pathname);});'
    '}catch(e){}})();</script>\n')


def page(slug, title, desc, og_title, schema_json, content, og_image=None, robots=None):
    # the shared first-screen CSS moved into styles.css (26 Sep 2026): drop the empty inline tags its old call sites leave
    content = re.sub(r"[ \t]*<style>\s*</style>\n?", "", content)
    canon = f"{SITE}/{slug}/"
    robots_content = robots or "index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"
    # Article counts too, not just BlogPosting. The case study declares Article (there
    # is no CaseStudy type in schema.org), and og:type=website on a dated, authored
    # piece is simply wrong when it is shared.
    og_type = "article" if ('"BlogPosting"' in schema_json or '"Article"' in schema_json) else "website"
    # Per-page social share card; falls back to the site-wide default.
    og_img = og_image or f"{SITE}/og-image.jpg"
    if og_img.startswith("/"):
        og_img = SITE + og_img   # absolute, or Facebook's crawler ignores it (17 Sep 2026)
    # Escape raw double quotes so descriptions that OPEN with a quoted phrase
    # (e.g. '"Cannot start Microsoft Outlook..."') can't terminate the content=""
    # attribute early — that was silently emptying the meta description.
    desc = desc.replace('"', "&quot;")
    title = title.replace('"', "&quot;")
    og_title = og_title.replace('"', "&quot;")
    meta_desc = _meta_desc(desc)
    main_attrs = MAIN_ATTRS.get(slug, "")
    dock_html = "" if slug in NO_DOCK else DOCK_HTML
    help_line = HELP_LINE_HTML if slug in HELP_LINE else ""
    body_attrs = ' class="no-dock"' if slug in NO_DOCK else ""
    head_extra = HEAD_EXTRA.get(slug, "")
    manifest_href = MANIFEST_FOR.get(slug, "/site.webmanifest?v=2")
    # an installable (app) manifest reaches every browser but Samsung Internet, whose own app packages trip Google Play
    # Protect's "built for an older version of Android" block (6 Oct 2026): the plain site manifest, swapped in a line
    manifest_tag = '<link rel="manifest" href="/site.webmanifest?v=2" />' + ('' if manifest_href == "/site.webmanifest?v=2" else
        '<script>if(!/SamsungBrowser/i.test(navigator.userAgent))document.querySelector(\'link[rel="manifest"]\').href="' + manifest_href + '";</script>')
    touch_icon = TOUCH_ICON_FOR.get(slug, "/apple-touch-icon.png")
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <!-- Google tag (gtag.js) - Consent Mode v2: denied by default, granted on cookie-accept.
       The library itself loads lazily (first interaction, or idle ~4s) so its ~90KB never
       competes with LCP; calls below queue into dataLayer and replay when it arrives. -->
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('consent', 'default', {{ ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied', wait_for_update: 500 }});
    try {{ if (localStorage.getItem('tt_consent') === 'accepted') gtag('consent', 'update', {{ ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'granted' }}); }} catch (e) {{}}
    gtag('js', new Date());
    gtag('config', 'G-EBLTJ9WJXZ');
    // phone_click: a tap on any tel: link. Twelve phone leads a window were invisible to
    // every source; this counts the ones that start from the site. It queues into
    // dataLayer like every other call here - same consent gate, no extra Google contact.
    document.addEventListener('click', function (e) {{
      var a = e.target && e.target.closest && e.target.closest('a[href^="tel:"]');
      if (!a) return;
      gtag('event', 'phone_click', {{ phone_number: (a.getAttribute('href') || '').replace('tel:', ''), link_text: (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40) }});
    }}, true);
    (function () {{
      function loadGtagLib() {{
        if (window.__gtagLibLoaded) return; window.__gtagLibLoaded = true;
        var g = document.createElement('script'); g.async = true;
        g.src = 'https://www.googletagmanager.com/gtag/js?id=G-EBLTJ9WJXZ';
        document.head.appendChild(g);
      }}
      // Load on the first sign of a real person: mousemove/wheel cover desktop
      // readers who never click, touch/scroll cover mobile. Lab runs (Lighthouse,
      // PSI) never interact, so gtag stays out of TBT/TTI entirely. The 30s
      // fallback outlives any lab trace window (a 9s timer landed INSIDE PSI's
      // observation window and dragged TTI out — TBT 2.5s. Never shorten it).
      ['pointerdown', 'keydown', 'touchstart', 'scroll', 'mousemove', 'wheel'].forEach(function (evt) {{
        window.addEventListener(evt, loadGtagLib, {{ once: true, passive: true }});
      }});
      window.addEventListener('load', function () {{ setTimeout(loadGtagLib, 30000); }});
    }})();
  </script>
  <title>{title}</title>
  <meta name="description" content="{meta_desc}" />
  <link rel="canonical" href="{canon}" />
  <meta name="robots" content="{robots_content}" />
  <meta name="author" content="365 Techies Limited" />
  <meta name="geo.region" content="GB-BCP" />
  <meta name="geo.placename" content="Bournemouth, Dorset" />
  <meta name="geo.position" content="50.7192;-1.8808" />
  <meta name="ICBM" content="50.7192, -1.8808" />
  <meta name="theme-color" content="#070d22" />
  <meta name="color-scheme" content="dark" />
  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="365 Techies" />
  <meta property="og:locale" content="en_GB" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:title" content="{og_title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{og_img}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{og_title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{og_img}" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="{touch_icon}" />
  <!-- ?v= bumps past SiteGround's proxy cache. Learned the hard way 2026-08-01:
       the un-versioned URL was serving a month-old copy (proxy HIT, Last-Modified
       28 June) because no Cache-Control applied to it. The .htaccess rule now makes
       these revalidate, but a URL already stuck in the cache stays stuck until its
       TTL - a new URL is the only immediate escape. BUMP THIS when the manifest changes. -->
  {manifest_tag}
  <link rel="sitemap" type="application/xml" href="/sitemap.xml" />
  <link rel="preload" href="/fonts/clash-display-600.woff2" as="font" type="font/woff2" crossorigin fetchpriority="high" />
  <link rel="preload" href="/fonts/archivo-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="/css/styles.min.css?v={CSSV}" />
  <style>/* Emergency styles. Applied ONLY when the stylesheet above did not arrive,
    or arrived truncated - see the SENTINEL rule at the foot of styles.css. Keeps a
    failed page readable instead of raw giant-serif HTML. */
  html.css-sos{{background:#070d22;color:#eaf4ff;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}}
  html.css-sos body{{max-width:44rem;margin:0 auto;padding:1rem 1.1rem 3rem}}
  html.css-sos a{{color:#6cc4f5}}
  html.css-sos svg,html.css-sos img{{max-width:100%;max-height:64px;height:auto}}
  html.css-sos .status-ticker,html.css-sos canvas{{display:none!important}}
  html.css-sos h1{{font-size:1.55rem;line-height:1.25}}
  html.css-sos h2{{font-size:1.2rem}}
  html.css-sos nav a,html.css-sos .button{{display:inline-block;padding:.4rem .55rem}}
  </style>
  <script>
  /* Stylesheet insurance (2026-08-11, owner reported customers seeing raw HTML).
     A render-blocking <link> means a SLOW stylesheet only delays paint - it cannot
     produce an unstyled page. Unstyled means the response was UNUSABLE: 404/403, a
     bot-wall HTML body served for a .css request, a dropped connection, or a copy
     truncated by a deploy overwriting the file mid-flight (FTPS writes in place).
     And because .htaccess serves css/js as immutable for a year, one bad copy then
     STICKS on that machine until the version string changes - which is how a single
     bad second turned into customers repeatedly seeing an unstyled site.
     Scripts wait for pending stylesheets, so by the time this runs the sheet has
     applied or failed. Missing sentinel => make the page readable at once, then
     re-request the stylesheet with a cache-busting parameter, which bypasses the
     poisoned cache entry and usually repairs the page before anyone notices.
     Bounded to 2 attempts per tab. Never reloads the page. */
  (function () {{
    try {{
      var R = document.documentElement;
      if ((getComputedStyle(R).getPropertyValue('--css-ok') || '').trim() === '1') return;
      R.className += ' css-sos';
      var n = 0;
      try {{ n = parseInt(sessionStorage.getItem('tt_css_sos') || '0', 10) || 0; }} catch (e) {{}}
      if (n >= 2) return;
      try {{ sessionStorage.setItem('tt_css_sos', String(n + 1)); }} catch (e) {{}}
      var l = document.createElement('link');
      l.rel = 'stylesheet';
      l.href = '/css/styles.min.css?v={CSSV}&sos=' + Date.now();
      l.onload = function () {{
        if ((getComputedStyle(R).getPropertyValue('--css-ok') || '').trim() === '1') {{
          R.className = R.className.replace(/\\s*css-sos/, '');
        }}
      }};
      document.head.appendChild(l);
    }} catch (e) {{}}
  }})();
  </script>
  <script type="application/ld+json">
{schema_json}
  </script>
  <script>
    /* Motion gate: GSAP + ScrollTrigger are DESKTOP-ONLY. Phones, tablets and
       reduced-motion users skip the ~90KB download and all the ScrollTrigger
       layout work (the main mobile TBT cost) — reveals just render visible.
       main.js boots the animations on the motion-ready event. */
    (function () {{
      var wantMotion = window.innerWidth >= 920
        && window.matchMedia('(hover: hover)').matches
        && !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (!wantMotion) {{ document.documentElement.classList.add('no-motion'); return; }}
      function inject(src, onload) {{
        var s = document.createElement('script');
        s.src = src; s.async = true; s.onload = onload;
        document.head.appendChild(s);
      }}
      inject('/js/vendor/gsap-3.12.5-gsap.min.js?v=1', function () {{
        inject('/js/vendor/gsap-3.12.5-ScrollTrigger.min.js?v=1', function () {{
          window.dispatchEvent(new Event('motion-ready'));
        }});
      }});
    }})();
  </script>{head_extra}
</head>
<body id="top"{body_attrs}>
  <a class="skip-link" href="#main">Skip to content</a>
  <div class="cookie-banner" id="cookie-banner" role="dialog" aria-label="Cookie consent" aria-live="polite" hidden>
    <p>Cookies run our live chat and site stats. <a href="/cookie-policy/">Cookie policy</a>.</p>
    <div class="cookie-banner__actions">
      <button type="button" class="button secondary" data-cookie="decline">Decline</button>
      <button type="button" class="button primary" data-cookie="accept">Accept</button>
    </div>
  </div>
  <div class="grid-overlay" aria-hidden="true"></div>
  <div class="grain" aria-hidden="true"></div>
{HEADER}
  <main id="main"{main_attrs}>
{content}
{help_line}  </main>
{FOOTER}
{dock_html}  <div class="a11y" id="a11y">
    <button type="button" class="a11y__toggle" id="a11y-toggle" aria-expanded="false" aria-controls="a11y-panel" aria-label="Text size and accessibility options" title="Text size and accessibility options">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="3.6" r="1.6"/><path d="M3.5 8h17M12 8v6m0 0-3.2 6.4M12 14l3.2 6.4"/></svg><span class="a11y__togglelabel">Text size</span>
    </button>
    <div class="a11y__panel" id="a11y-panel" role="region" aria-label="Accessibility options" hidden>
      <p class="a11y__title mono">Accessibility</p>
      <div class="a11y__rowsize"><span>Text size</span><span class="a11y__btns"><button type="button" data-a11y="text-down" aria-label="Decrease text size">A&minus;</button><button type="button" data-a11y="text-up" aria-label="Increase text size">A+</button></span></div>
      <button type="button" class="a11y__opt" data-a11y="contrast" aria-pressed="false">High contrast</button>
      <button type="button" class="a11y__opt" data-a11y="readable" aria-pressed="false">Readable font</button>
      <button type="button" class="a11y__opt" data-a11y="reduce" aria-pressed="false">Reduce motion</button>
      <button type="button" class="a11y__opt" data-a11y="read" aria-pressed="false">Read this page aloud</button>
      <button type="button" class="a11y__reset" data-a11y="reset">Reset</button>
    </div>
  </div>
  <script type="module" src="/js/interior.min.js?v=28"></script>
  <script src="/js/a11y.min.js?v=14" defer></script>
  <script src="/js/forms.min.js?v=13" defer></script>
  <script src="/js/search.min.js?v={SEARCHV}" defer></script>
  <!-- Consent-gated chat / analytics (HubSpot loads only after consent) -->
  <script>
  (function () {{
    var KEY = "tt_consent";
    function loadConsented() {{
      if (!document.getElementById("hs-script-loader")) {{
        var s = document.createElement("script");
        s.id = "hs-script-loader"; s.async = true; s.defer = true;
        s.src = "//js-{HUBSPOT_REGION}.hs-scripts.com/{HUBSPOT_ID}.js";
        document.body.appendChild(s);
      }}
      if (window.ANALYTICS_SRC && !window.__analyticsLoaded) {{
        window.__analyticsLoaded = true;
        var a = document.createElement("script"); a.async = true; a.src = window.ANALYTICS_SRC;
        document.head.appendChild(a);
      }}
    }}
    var c = null;
    try {{ c = localStorage.getItem(KEY); }} catch (e) {{}}
    if (c === "accepted") {{ loadConsented(); }}
    else if (c !== "declined") {{ var b = document.getElementById("cookie-banner"); if (b) b.hidden = false; }}
    document.addEventListener("click", function (e) {{
      var t = e.target.closest("[data-cookie]"); if (!t) return;
      var v = t.getAttribute("data-cookie") === "accept" ? "accepted" : "declined";
      try {{ localStorage.setItem(KEY, v); }} catch (e) {{}}
      var b = document.getElementById("cookie-banner"); if (b) b.hidden = true;
      if (v === "accepted") {{ if (window.gtag) gtag('consent', 'update', {{ ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'granted' }}); loadConsented(); }}
    }});
  }})();
  </script>
{VIS_BEACON}</body>
</html>
'''

# ---- schema helpers ----
BUSINESS_NODE = {
    "@type": ["LocalBusiness", "ProfessionalService"], "@id": SITE + "/#business",
    "name": "365 Techies", "legalName": "365 Techies Limited", "url": SITE + "/",
    "telephone": "+441202775566", "email": "help@365techies.co.uk", "foundingDate": "1995",
    "image": SITE + "/og-image.jpg", "logo": SITE + "/logo.jpg", "priceRange": "££",
    # Every name real people and real backlinks actually use. "365techies" as one
    # word is not cosmetic: the 3-month GSC export shows "365 techies" (spaced)
    # at position 1 but "365techies" at position 29 on 96 impressions - people
    # searching for this business BY NAME and landing on page three. The site
    # only ever wrote the spaced form in prose, so nothing told Google they are
    # the same entity. "365 Computers" is the genuine former trading name (see
    # /about/, "back when we traded as 365 Computers") and is what Glassdoor,
    # Tracxn and a pile of directory listings still call the business.
    "alternateName": ["365 Techies Ltd", "365techies", "365 Computers", "365 Computers Limited"],
    "slogan": "The IT support experts",
    "description": "Family-run, leading Managed Service Provider (MSP) established in 1995 — Dell hardware specialists, Microsoft partners and certified Microsoft Office Specialists. Fully managed monthly IT support, cybersecurity, backups and cloud, plus one-off computer repairs and refurbished Dell hardware, for homes and small businesses across Bournemouth, Poole and Dorset.",
    "currenciesAccepted": "GBP",
    "paymentAccepted": "Direct Debit (GoCardless), Bank Transfer, Credit Card, Debit Card",
    "identifier": {"@type": "PropertyValue", "name": "Company registration number", "value": "11073501"},
    "memberOf": {"@type": "Organization", "name": "Sustainable Dorset", "url": "https://www.sustainabledorset.org/"},
    "knowsAbout": ["IT support", "Computer repair", "Laptop repair", "Microsoft 365", "Cybersecurity", "Data backup", "Network security", "Wi-Fi", "Remote support", "Dell hardware", "Dell Latitude laptops", "Dell OptiPlex desktops", "Refurbished computers", "Malwarebytes Premium", "VPN", "Online safety", "Accessible IT support", "IT support for retired people", "IT support for disabled people", "Website design", "Web hosting", "Business email", "Managed service provider", "Managed IT services", "MSP", "New Forest IT support"],
    "address": {"@type": "PostalAddress", "streetAddress": "Kinson Community Centre, Millhams Road, Kinson",
                "addressLocality": "Bournemouth", "addressRegion": "Dorset", "postalCode": "BH10 7LH", "addressCountry": "GB"},
    "geo": {"@type": "GeoCoordinates", "latitude": 50.7192, "longitude": -1.8808},
    "areaServed": [{"@type": "AdministrativeArea", "name": "Dorset"},
                   {"@type": "AdministrativeArea", "name": "Bournemouth, Christchurch and Poole"},
                   {"@type": "AdministrativeArea", "name": "New Forest"}],
    "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "17:00"},
    # No sitewide aggregateRating: star ratings live only where real Review nodes back them
    # (the /reviews/ page and the homepage), per Google's review-snippet guidelines — a self-serving
    # sitewide rating with no per-page reviews is structured-data spam.
    # Verified Google Business Profile (Place ID ChIJlTb8YRuic0gRCRczduB8OFI / CID 5924622613303465737)
    # links the site's business entity to the official Google listing for local-SEO entity confirmation.
    "hasMap": "https://www.google.com/maps/place/?q=place_id:ChIJlTb8YRuic0gRCRczduB8OFI",
    # No Facebook entry (24 Sep 2026): the old page address died when the page was renamed, and the
    # big page is becoming the owner's creative brand, not this IT business. Add the IT company's own
    # page here, and on the homepage (rel=me + sameAs), when it exists.
    "sameAs": ["https://www.google.com/maps/place/?q=place_id:ChIJlTb8YRuic0gRCRczduB8OFI",
               "https://find-and-update.company-information.service.gov.uk/company/11073501",
               # Help & Kindness (Dorset community help directory) listing - live 2026-07-27,
               # confirmed by their CEO; two dofollow links back. Real third-party profile.
               "https://www.helpandkindness.co.uk/service/7188/patient-computer-%26-tech-help-for-older-people-in-dorset"],
}
WEBSITE_NODE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
                "name": "365 Techies", "alternateName": ["365techies", "365 Techies Ltd"],
                "inLanguage": "en-GB", "publisher": {"@id": SITE + "/#business"}}

def graph(nodes):
    ids = {n["@id"] for n in nodes if isinstance(n, dict) and n.get("@id")}
    head = [x for x in (WEBSITE_NODE, BUSINESS_NODE) if x["@id"] not in ids]
    return json.dumps({"@context": "https://schema.org", "@graph": head + list(nodes)}, indent=2, ensure_ascii=False)

def crumb(slug, name):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    items.append({"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{slug}/"})
    return {"@type": "BreadcrumbList", "@id": f"{SITE}/{slug}/#breadcrumb", "itemListElement": items}

def crumb_sub(slug, parent_name, parent_slug, name):
    """3-level breadcrumb schema: Home > parent > this page (builds a silo)."""
    items = [
      {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
      {"@type": "ListItem", "position": 2, "name": parent_name, "item": f"{SITE}/{parent_slug}/"},
      {"@type": "ListItem", "position": 3, "name": name, "item": f"{SITE}/{slug}/"},
    ]
    return {"@type": "BreadcrumbList", "@id": f"{SITE}/{slug}/#breadcrumb", "itemListElement": items}

def webpage(slug, title, desc, wtype="WebPage", about=None, image=None):
    # about/image (17 Sep 2026, Bournemouth365 SEO audit): every page used to say it was ABOUT the IT business and
    # that its main image was the company's "Monthly IT Support" card - true for the service pages, false for a
    # sea-temperature or beach-parking page. Those pages now pass the place they describe and their own photo.
    if image and image.startswith("/"):
        image = SITE + image
    return {"@type": wtype, "@id": f"{SITE}/{slug}/#webpage", "url": f"{SITE}/{slug}/",
            "name": title, "description": desc, "inLanguage": "en-GB",
            "isPartOf": {"@id": SITE + "/#website"}, "about": about or {"@id": SITE + "/#business"},
            "breadcrumb": {"@id": f"{SITE}/{slug}/#breadcrumb"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": image or SITE + "/og-image.jpg"},
            # A PLACEHOLDER, substituted at write time by write_all() from content_dates.json.
            # This used to be TODAY, so every page claimed it changed on whatever day the site
            # was last built - lastmod_for() existed to stop that and was never called. The
            # hash normaliser strips any dateModified value, this token included.
            "dateModified": "__LASTMOD__"}

# ⚠️ PRICES IN SCHEMA MUST MATCH THE PAGE BODY, AND ONLY THESE PAGES CARRY ONE.
# Every figure below is the price the page itself prints (checked 2026-09-05 against the
# built HTML) - the same real prices as pricing-truth: home 18.25 / 23.10 per computer per
# month, business from 24.38, Microsoft 365 4.85 per user per month (home only - no Offer since 3 Oct 2026), remote fixes usually 60 (owner, 12 Nov 2026).
# An Offer in the schema is how AI answers and rich results read a price; without it the
# plan pages had Service + FAQ nodes and no machine-readable price at all. If a page's
# price changes, change it HERE THE SAME DAY or the schema lies. No web-care entry on
# purpose: those monthly prices were still owed by the owner when this was written.
def _offer(price, unit, url):
    return {"@type": "Offer", "price": price, "priceCurrency": "GBP",
            "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "GBP", "unitText": unit},
            "availability": "https://schema.org/InStock", "url": url,
            "seller": {"@type": "Organization", "name": "365 Techies"}}
def _from(low, unit, url, high=None):
    a = {"@type": "AggregateOffer", "lowPrice": low, "priceCurrency": "GBP",
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": low, "priceCurrency": "GBP", "unitText": unit},
         "availability": "https://schema.org/InStock", "url": url,
         "seller": {"@type": "Organization", "name": "365 Techies"}}
    if high: a["highPrice"] = high
    return a
SERVICE_OFFERS = {
    "home-it-support-plans":            lambda u: _from("18.25", "per person per computer per month", u, high="23.10"),
    "home-it-support-subscriptions":    lambda u: _offer("18.25", "per person per computer per month", u),
    "business-it-support-plans":        lambda u: _from("24.38", "per person per computer per month", u),
    "business-it-support-subscriptions": lambda u: _from("24.38", "per person per computer per month", u),
    "monthly-it-support":               lambda u: _from("18.25", "per person per computer per month", u),
    "small-business-it-support":        lambda u: _from("24.38", "per person per computer per month", u),
    "remote-it-support":                lambda u: _offer("60", "per remote fix", u),
    "windows-reinstall":                lambda u: _offer("60", "per computer", u),   # owner, 19 Dec 2026: fixed, remote, UK-wide, however long it takes
    "windows-11-upgrade-service":       lambda u: _offer("60", "per computer", u),
    # "microsoft-365-support": no Offer - 4.85 is home Microsoft 365 only and that page serves businesses too; business plans are priced per plan (owner, 3 Oct 2026)
}
# Fixed-price jobs done remotely for anyone in the UK (owner, 19 Dec 2026): their Service node says so,
# instead of the "Dorset, UK" default, so search and AI answers don't read them as local-only.
UK_REMOTE_SLUGS = {"windows-reinstall", "windows-11-upgrade-service"}
def service(slug, name, desc, stype=None, area=None):
    if area is None and slug in UK_REMOTE_SLUGS:
        area = {"@type": "Country", "name": "United Kingdom"}
    n = {"@type": "Service", "@id": f"{SITE}/{slug}/#service", "name": name, "description": desc,
         "serviceType": stype or name,
         "areaServed": area or {"@type": "AdministrativeArea", "name": "Dorset, UK"},
         "provider": {"@id": SITE + "/#business"}, "url": f"{SITE}/{slug}/"}
    if slug in SERVICE_OFFERS:
        n["offers"] = SERVICE_OFFERS[slug](f"{SITE}/{slug}/")
    return n

# Remote-by-design services (Victron dashboards, GPS trackers) genuinely serve worldwide.
WORLDWIDE_AREA = [{"@type": "Country", "name": "United Kingdom"}, {"@type": "Place", "name": "Europe"}, {"@type": "Place", "name": "Worldwide"}]

# ---- "Fix this now" SOS band - the help-ASAP funnel unit for problem-intent pages.
# Placed right after a problem page's first section: the visitor has just confirmed
# we understand their problem, and this is the moment they want it GONE. SOS only
# works when the computer still runs - never place on dead-hardware pages.
# ---- "Windows PCs only" notice for the Outlook pages (owner, 12 Sep 2026). Two truths, kept apart on purpose:
# Apple forbids third-party remote CONTROL of an iPad or iPhone (a real Apple restriction, see the device matrix
# in memory), while a Mac is simply outside our remote-support cover. Never claim Apple blocks Mac support.
# Owner, 29 Sep 2026: no exceptions for Apple devices, not even account-side jobs ("whatever job we do, we'll have
# to remote connect at some point and we can't with Mac"), so the boxes no longer offer any.
_APPLE_HELP_OUTLOOK = '<a href="https://support.microsoft.com/en-gb/outlook" rel="noopener" target="_blank">Microsoft&rsquo;s own Outlook help</a>'
_APPLE_HELP_MAIL = '<a href="https://support.apple.com/mail" rel="noopener" target="_blank">Apple&rsquo;s own Mail help</a>'
_APPLE_HELP_ONEDRIVE = '<a href="https://support.microsoft.com/en-gb/onedrive" rel="noopener" target="_blank">Microsoft&rsquo;s own OneDrive help</a>'
_APPLE_NOTICE_PC = ('<div class="callout callout--info" id="apple-note" style="padding:1.05rem 1.3rem">'
    '<p class="eyebrow mono" style="margin:0 0 .35rem">// WINDOWS PCS ONLY</p>'
    '<p style="margin:0;font-size:.98rem"><strong>We do not support {what} on Apple Macs, iPads or iPhones.</strong> Apple does not allow our remote-support tool to take control of an iPad or iPhone (an Apple restriction), and our remote support covers Windows PCs only. On an Apple device, {help} is the place to start. '
    '</p></div>')
_APPLE_NOTICE_PHONE = ('<div class="callout callout--info" id="apple-note" style="padding:1.05rem 1.3rem">'
    '<p class="eyebrow mono" style="margin:0 0 .35rem">// ANDROID AND WINDOWS, NOT APPLE</p>'
    '<p style="margin:0;font-size:.98rem"><strong>We do not support {what} on iPhones or iPads.</strong> Apple does not allow our remote-support tool to take control of them (an Apple restriction), so we cannot fix it for you from here. On an iPhone or iPad, {help} is the place to start. '
    '</p></div>')
# email pages that are not device support: courses, tools, the scam funnel, a SimplyBook how-to, the migration service
# and two admin/legal explainers. Owner asked for "the email pages" on 12 Sep 2026; these were left out and reported.
_APPLE_NOTICE_SKIP = {'email-basics-course', 'email-security-checker', 'email-signature-generator',
                      'youve-been-hacked-email-bitcoin-scam', 'business-email-compromise', 'simplybook-custom-email-notifications',
                      'business-email-when-closing-your-company', 'take-over-email-domain-after-buying-business'}   # email-migration added 12 Sep (owner)

_VIRGIN_ANY_DEVICE = {'move-virgin-media-email-to-gmail', 'virgin-media-email-moving-to-junara'}   # the Virgin move pages

def apple_notice_inner(slug):
    """The bare callout (for a blog article body), or None when the page is not an Outlook/email support page."""
    if slug in _APPLE_NOTICE_SKIP or not ('outlook' in slug or 'email' in slug or 'onedrive' in slug): return None
    # product word + help link per family; 'outlook' wins on a mixed slug (e.g. sage-50-wont-email-invoices-outlook)
    if 'outlook' in slug: what, help_ = 'Outlook', _APPLE_HELP_OUTLOOK
    elif 'onedrive' in slug: what, help_ = 'OneDrive', _APPLE_HELP_ONEDRIVE   # added 12 Sep 2026 (owner)
    else: what, help_ = 'email', _APPLE_HELP_MAIL
    tpl = _APPLE_NOTICE_PHONE if ('android' in slug or 'phone' in slug) else _APPLE_NOTICE_PC
    out = tpl.replace('{what}', what).replace('{help}', help_)
    if slug in _VIRGIN_ANY_DEVICE:   # 31 Oct 2026 (owner): a Virgin email MOVE works from any device - nothing is done on it
        out = out.replace(' is the place to start. </p>', ' is the place to start. <strong>Moving your Virgin email is different:</strong> '
                          'we can do that whatever device you have. <a href="/move-my-virgin-email/">How it works</a>.</p>')
    return out

def apple_notice_for(slug):
    """The callout as a page section, or None."""
    inner = apple_notice_inner(slug)
    if not inner: return None
    return ('    <section class="section" aria-label="Windows PCs only" style="padding-top:0">' + chr(10) +
            '      <div class="wrap" style="max-width:860px;margin:0 auto">' + inner + '</div>' + chr(10) + '    </section>')

SOS_BAND = '''    <section class="section" aria-label="Fix this now with remote support">
      <div class="wrap" style="max-width:860px;margin:0 auto">
        <div class="callout callout--good callout--center" data-reveal>
          <p class="eyebrow eyebrow--center mono" style="margin-bottom:0.5rem">// NEED THIS FIXED RIGHT NOW?</p>
          <p class="callout__lede">Skip the DIY &mdash; <strong>call 01202 775566</strong> and we can be looking at your screen within minutes. You watch everything we do, and most problems on this page are fixed in one short remote session. (Mon&ndash;Fri, 9am&ndash;5pm.)</p>
          <p class="callout__row">
            <a class="button primary" href="/sos/">Start SOS Remote Support</a>
            <a class="button secondary" href="tel:+441202775566">Call 01202 775566</a>
          </p>
        </div>
      </div>
    </section>'''

# ---- Free-courses promo band (learning funnel) ------------------------------
# Appended at the END of gentle/guide pages (never stacked with SOS_BAND: SOS =
# urgent problem, courses = calm learning; a page gets one or the other). The
# inline script swaps the copy for "continue where you left off" when the
# visitor has saved course progress - progress lives only in their browser.
try:
    from courses_data import COURSES as _CRS
except Exception:
    _CRS = []
_CRS_COUNT = len(_CRS) + 1  # + the online-safety flagship (not in courses_data)
_CRS_MAP = [{"k": "osc_progress_v1", "u": "/online-safety-course/", "t": "Staying Safe Online", "n": 6}] + [
    {"k": "crs_" + _c["slug"].replace("-", "_") + "_v1", "u": "/" + _c["slug"] + "/",
     "t": _c["courseTitle"], "n": len(_c["modules"])} for _c in _CRS]
import json as _cjson
_CRS_JSON = _cjson.dumps(_CRS_MAP).replace("</", "<\\/")
_CRS_RESUME_JS = ('(function(){try{var M=' + _CRS_JSON + ';var go=null,fin=null;'
    'for(var i=0;i<M.length;i++){var s=null;try{s=JSON.parse(localStorage.getItem(M[i].k)||"null")}catch(e){}'
    'if(!s)continue;if(s.m>0&&s.m<M[i].n&&!go){go=M[i];go.next=s.m+1}else if(s.m>=M[i].n&&!fin){fin=M[i]}}'
    'var tx=document.getElementById("crs-band-txt"),bt=document.getElementById("crs-band-go");if(!tx||!bt)return;'
    'if(go){tx.innerHTML="<strong>Welcome back!</strong> You&rsquo;re part-way through <strong>"+go.t+"</strong> &mdash; lesson "+go.next+" of "+go.n+" is ready when you are.";'
    'bt.href=go.u;bt.textContent="Continue where I left off \\u2192";}'
    'else if(fin){tx.innerHTML="<strong>Welcome back!</strong> You finished <strong>"+fin.t+"</strong> \\ud83c\\udf89 &mdash; ready to pick your next free course?";'
    'bt.textContent="Pick my next course \\u2192";}}catch(e){}})();')
COURSES_BAND = '''    <section class="section" aria-label="Free courses for beginners">
      <div class="wrap" style="max-width:860px;margin:0 auto">
        <div class="callout callout--info callout--center" data-reveal>
          <p class="eyebrow eyebrow--center mono" style="margin-bottom:0.5rem">// FREE &middot; LEARN SOMETHING NEW</p>
          <p id="crs-band-txt" class="callout__lede"><strong>''' + str(_CRS_COUNT) + ''' free, friendly online courses</strong> for beginners and older learners &mdash; computer basics, email, WhatsApp, staying safe online and more. Short plain-English lessons, a printable certificate at the end, and never a sign-up form.</p>
          <p class="callout__row">
            <a class="button primary" id="crs-band-go" href="/free-courses/">Browse the Free Courses</a>
            <a class="button secondary" href="/contact/?topic=computer-lessons">Ask About In-Person Lessons</a>
          </p>
        </div>
      </div>
      <script>''' + _CRS_RESUME_JS + '''</script>
    </section>'''

def faqpage(slug, faqs):
    return {"@type": "FAQPage", "@id": f"{SITE}/{slug}/#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

# ---- content helpers ----
def faq_html(faqs):
    items = "\n".join(
        f'''        <details class="faq" data-reveal>
          <summary>{q}<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__ans"><p>{a}</p></div>
        </details>''' for q, a in faqs)
    return f'''    <section class="faq-section section--alt" id="faq" aria-label="Frequently asked questions">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>// GOOD QUESTIONS</p>
        <h2 class="section-title section-title--center" data-title>Frequently asked<span class="title-underline title-underline--center"></span></h2>
        <div class="faq-wrap">
{items}
        </div>
      </div>
    </section>'''

MAPS_REVIEWS_URL = "https://www.google.com/maps/place/?q=place_id:ChIJlTb8YRuic0gRCRczduB8OFI"

def next_strip():
    """'What happens next' micro-strip under a primary CTA — every claim owner-verified
    (same-day response + no call-out fee are confirmed competitive-benchmark wins)."""
    return '<p class="next-strip mono" data-reveal>NO OBLIGATION &middot; A REAL PERSON REPLIES SAME WORKING DAY &middot; NO CALL-OUT FEE</p>'

def trust_bar():
    """Hero trust bar for money pages: the real 4.9 Google rating (linked to the
    verified GBP listing), heritage and the no-call-out-fee promise.
    NO review COUNT anywhere - counts drift weekly now the review ask is live
    (the homepage said 49 and 51 at once on 2026-07-31); the linked profile is
    the single source of truth."""
    return (f'\n        <p class="hero-trustbar" data-reveal>'
            f'<a href="{MAPS_REVIEWS_URL}" target="_blank" rel="noopener">'
            f'<span class="hero-trustbar__stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> '
            f'<strong>4.9</strong> on Google reviews</a>'
            f'<span>Family-run since 1995</span>'
            f'<span>No call-out fee</span></p>')

def _call_first(a, b):
    """Funnel audit, 13 Sep 2026: 123 pages opened with the contact form first and the phone second, and the phone side
    is the majority channel (12 of 19 contacts in Aug; every text and reserve lead in Sep arrived outside the form).
    Wherever a page offers BOTH the form and the phone, the phone goes first and the form stays second. Pages whose
    second button is a plan, a booking, the stock or an in-page jump keep their own order: those lead somewhere on purpose."""
    if a and b and str(a[1]).startswith("/contact/") and str(b[1]).startswith("tel:"):
        return b, a
    return a, b


def cta(title, text, primary=("See Plans &amp; Prices", "/monthly-it-support/"), secondary=("Call 01202 775566", "tel:+441202775566"), whats_next=False):
    primary, secondary = _call_first(primary, secondary)
    strip = ("\n        " + next_strip()) if whats_next else ""
    return f'''    <section class="cta-band" aria-label="Get started">
      <div class="cta-band__inner">
        <h2 data-title>{title}<span class="title-underline title-underline--center"></span></h2>
        <p class="lede lede--center" data-reveal>{text}</p>
        <div class="hero-buttons hero-buttons--center" data-reveal>
          <a href="{primary[1]}" class="button primary button--lg">{primary[0]}</a>
          <a href="{secondary[1]}" class="button secondary button--lg">{secondary[0]}</a>
        </div>{strip}
        <p class="cta__contact mono" data-reveal>01202 775566 &middot; help@365techies.co.uk &middot; MON&ndash;FRI 9AM&ndash;5PM</p>
      </div>
    </section>'''

def hero_trust(lede):
    """Append a '4.9 on Google' trust hook to a hero subtext unless one is already present.
    Used by landing-page heroes (service/town/customer pages) — NOT info/legal/tool pages."""
    return lede if "4.9" in lede else lede.rstrip() + " Rated 4.9 on Google."

def hero(crumbs_html, eyebrow, h1_html, lede, cta1=("See Plans &amp; Prices", "/monthly-it-support/"),
         cta2=("Get Support Today", "/contact/"), chips=None, scene=None, trustbar=False, byline=True):
    cta1, cta2 = _call_first(cta1, cta2)
    if trustbar:
        # the trust bar replaces both the dot-chips AND the lede's templated rating sentence
        lede = lede.replace(" Rated 4.9 on Google.", "")
        chips = None
    chips_html = trust_bar() if trustbar else ""
    if chips:
        lis = "".join(f"<li>&#9679; {c}</li>" for c in chips)
        chips_html = f'\n        <ul class="page-hero__chips mono">{lis}</ul>'
    scene_html = ""
    if scene:
        scene_html = f'\n        <div class="course-scene course-scene--band course-scene--hero" aria-hidden="true">{scene}</div>'
    # 13 Sep 2026 (content audit item 4): who wrote it and when it last changed, on every page. The date token is
    # stamped after hashing (like the fix flows' 'Last reviewed'), and the whole line is volatile to the content
    # hash, so adding it re-dated nothing and a page's date still moves only when its words do.
    byline_html = '\n        <p class="page-hero__byline mono"><span class="page-hero__byline-by">By the </span><a href="/meet-the-team/">365 Techies team</a> &middot; Reviewed __LASTMOD_HUMAN__</p>' if byline else ""
    return f'''    <section class="page-hero" aria-label="Introduction">
      <div class="page-hero__inner">
        <nav class="breadcrumb" aria-label="Breadcrumb">{crumbs_html}</nav>
        <p class="eyebrow mono">{eyebrow}</p>
        <h1>{h1_html}</h1>
        <p class="lede">{lede}</p>
        <div class="page-hero__cta">
          <a href="{cta1[1]}" class="button primary button--lg">{cta1[0]}</a>
          <a href="{cta2[1]}" class="button secondary button--lg">{cta2[0]}</a>
        </div>{chips_html}{byline_html}{scene_html}
      </div>
    </section>'''

def bc(name):
    return f'<a href="/">Home</a> <span>/</span> <span aria-current="page">{name}</span>'

# 27 Sep 2026: TASK pages (book, contact, prices, plans, pay) open with this compact heading and put the task itself
# straight under it. The intent-first hero kept each page's own sections underneath, which on a task page pushed the
# task further down (plans 6,919 px down on a phone). Same breadcrumb, H1 and byline as hero(); no buttons, no tiles.
def task_head(crumbs_html, h1_html, lede, trust=None):
    trust = trust or ['<a href="/reviews/">&#9733; Rated 4.9 on Google</a>', "Family-run since 1995", "Cancel anytime"]
    tr = "".join(f"<span>{x}</span>" for x in trust)
    return f"""    <section class="taskhead" aria-label="Introduction">
      <div class="wrap"><div class="taskhead__in">
        <nav class="breadcrumb" aria-label="Breadcrumb">{crumbs_html}</nav>
        <h1 class="taskhead__h">{h1_html}</h1>
        <p class="taskhead__lede">{lede}</p>
        <p class="taskhead__trust mono">{tr}</p>
        <p class="page-hero__byline mono"><span class="page-hero__byline-by">By the </span><a href="/meet-the-team/">365 Techies team</a> &middot; Reviewed __LASTMOD_HUMAN__</p>
      </div></div>
      <style>
        .taskhead{{padding:calc(var(--header-h) + var(--ticker-h) + 1.5rem) var(--pad-x) 0}}
        .taskhead__in{{max-width:1180px;margin:0 auto}}
        .taskhead .breadcrumb{{margin:0 0 .9rem}}
        .taskhead__h{{font-family:var(--font-display);font-weight:600;font-size:clamp(2rem,4.4vw,3rem);line-height:1.06;margin:0 0 .6rem}}
        .taskhead__lede{{color:var(--muted);font-size:1.06rem;line-height:1.55;margin:0 0 .75rem;max-width:48rem}}
        .taskhead__lede a{{color:var(--cyan-soft)}}
        .taskhead__trust{{display:flex;flex-wrap:wrap;gap:.35rem 1.2rem;margin:0;font-size:.8rem;letter-spacing:.03em;color:#9fb5d3}}
        .taskhead__trust a{{color:#9fb5d3;text-decoration:none}}
        .taskhead .page-hero__byline{{margin-top:.55rem}}
        .taskhead + .section{{padding-top:2rem}}
        .taskmore{{text-align:center;margin:0 auto;padding:0 var(--pad-x) 2.6rem;color:var(--muted);font-size:.95rem;line-height:1.7;max-width:62rem}}
        .taskmore a{{color:var(--cyan-soft)}}
      </style>
    </section>"""

def bc_sub(parent_name, parent_href, name):
    return f'<a href="/">Home</a> <span>/</span> <a href="{parent_href}">{parent_name}</a> <span>/</span> <span aria-current="page">{name}</span>'

def tiles(items):
    cells = "\n".join(
        f'''        <div class="tile">{ico(i)}<h3>{t}</h3><p>{d}</p></div>''' for i, t, d in items)
    return cells

def grid_cards(items):
    return "\n".join(f"        <li><h3>{t}</h3><p>{d}</p></li>" for t, d in items)

def checklist(items):
    return "\n".join(f"          <li>{i}</li>" for i in items)

def steps(items):
    out = []
    for n, item in enumerate(items, 1):
        t, d = item[0], item[1]
        scene = item[2] if len(item) > 2 else None
        scene_html = f'<div class="course-scene" aria-hidden="true">{scene}</div>\n          ' if scene else ''
        out.append(f'''        <li data-reveal>
          {scene_html}<p class="how__num mono">{n:02d}</p>
          <h3>{t}</h3>
          <p>{d}</p>
        </li>''')
    return "\n".join(out)

def reviews_block(revs):
    figs = "\n".join(f'''        <figure class="review" data-reveal>
          <p class="review__stars mono" role="img" aria-label="Rated 5 out of 5">&#9733;&#9733;&#9733;&#9733;&#9733;</p>
          <blockquote>&ldquo;{q}&rdquo;</blockquote>
          <figcaption data-initial="{who.strip()[0]}"><strong>{who}</strong><span class="mono">GOOGLE REVIEW</span></figcaption>
        </figure>''' for q, who in revs)
    return f'''    <section class="reviews" aria-label="Customer reviews">
      <p class="eyebrow eyebrow--center mono" data-reveal>// GOOGLE REVIEWS</p>
      <h2 class="section-title section-title--center" data-title>Rated 4.9 on Google<span class="title-underline title-underline--center"></span></h2>
      <p class="reviews__badge mono" data-reveal><span aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>&ensp;RATED 4.9 ON GOOGLE</p>
      <div class="reviews__grid">
{figs}
      </div>
      <div class="reviews__links" data-reveal>
        <a class="text-link" href="https://www.google.com/maps?cid=5924622613303465737" target="_blank" rel="noopener">Read all reviews on Google <span aria-hidden="true">&#8594;</span></a>
        <a class="text-link" href="https://search.google.com/local/writereview?placeid=ChIJlTb8YRuic0gRCRczduB8OFI" target="_blank" rel="noopener">Leave us a review <span aria-hidden="true">&#8594;</span></a>
      </div>
    </section>'''

# ---- Animated "live view" network map (signature motif, reusable on any page) ----
_NETMAP_N = 0
_NM_ICONS = {
 "monitor": '<rect x="-11" y="-8" width="22" height="14" rx="1.5"/><path d="M-4 10 H4 M0 6 V10"/>',
 "laptop": '<rect x="-10" y="-7" width="20" height="12" rx="1.5"/><path d="M-13 8 H13"/>',
 "phone": '<rect x="-6" y="-10" width="12" height="20" rx="2.5"/><path d="M-2 7 H2"/>',
 "printer": '<rect x="-9" y="-2" width="18" height="9" rx="1.5"/><path d="M-5 -2 V-8 H5 V-2"/><path d="M-5 7 H5 V11 H-5 Z"/>',
 "tablet": '<rect x="-8" y="-10" width="16" height="20" rx="2"/><path d="M-2 7 H2"/>',
 "server": '<rect x="-10" y="-9" width="20" height="8" rx="1.5"/><rect x="-10" y="1" width="20" height="8" rx="1.5"/><circle cx="-5" cy="-5" r="1" fill="#86b6e8" stroke="none"/><circle cx="-5" cy="5" r="1" fill="#86b6e8" stroke="none"/>',
 "pc": '<rect x="-6" y="-10" width="12" height="20" rx="1.5"/><circle cx="0" cy="-6" r="1.2" fill="#86b6e8" stroke="none"/><path d="M-3 5 H3"/>',
}
_NM_VARIANTS = {"home": ["monitor","laptop","phone","printer","tablet"],
                "business": ["server","pc","monitor","laptop","printer"]}
_NM_POS = [(200,52),(86,120),(314,120),(124,230),(276,230)]
_NM_LINKS = ('<path class="nm-link" d="M200 148 L200 60"/><path class="nm-link" d="M200 148 L86 120"/>'
             '<path class="nm-link" d="M200 148 L314 120"/><path class="nm-link" d="M200 148 L124 230"/>'
             '<path class="nm-link" d="M200 148 L276 230"/>')

def net_map(variant="home", label="LIVE VIEW &mdash; NETWORK"):
    """Self-contained framed animated network map (unique gradient ids so several can share a page)."""
    global _NETMAP_N
    _NETMAP_N += 1
    lg, hg = f"nmLink{_NETMAP_N}", f"nmHub{_NETMAP_N}"
    devs = _NM_VARIANTS.get(variant, _NM_VARIANTS["home"])
    delays = ["0s", ".5s", "1s", "1.5s", "2s"]
    nodes = "".join(
        f'<g class="nm-node" style="--d:{d}" transform="translate({x},{y})">'
        f'<circle r="19" fill="#0b1d3a" stroke="rgba(125,170,220,.35)" stroke-width="1.2"/>{_NM_ICONS[dev]}'
        f'<circle class="nm-dot" cx="13" cy="-13" r="3" fill="#00ce1b" stroke="none"/></g>'
        for (x, y), dev, d in zip(_NM_POS, devs, delays))
    return f'''        <div class="scene-frame" data-reveal>
          <svg class="net-map" viewBox="0 0 400 310" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false">
            <defs>
              <linearGradient id="{lg}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d97e3"/><stop offset="1" stop-color="#00ce1b"/></linearGradient>
              <radialGradient id="{hg}" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#123a66"/><stop offset="1" stop-color="#0a1f3d"/></radialGradient>
            </defs>
            <g fill="none" stroke="url(#{lg})" stroke-width="1.6" stroke-linecap="round">{_NM_LINKS}</g>
            <circle class="nm-scan" cx="200" cy="148" r="22"/><circle class="nm-scan nm-scan--b" cx="200" cy="148" r="22"/>
            <g fill="none" stroke="#86b6e8" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{nodes}</g>
            <g class="nm-hub" transform="translate(200,148)"><circle r="28" fill="url(#{hg})" stroke="#1d97e3" stroke-width="1.5"/><path d="M0 -14 L12 -9 V1 C12 9 6 13 0 16 C-6 13 -12 9 -12 1 V-9 Z" fill="rgba(0,206,27,.16)" stroke="#00ce1b" stroke-width="1.6"/><path d="M-5 0 L-1.5 4 L5.5 -4.5" fill="none" stroke="#00ce1b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>
          </svg>
          <span class="scene-frame__corner tl"></span><span class="scene-frame__corner tr"></span>
          <span class="scene-frame__corner bl"></span><span class="scene-frame__corner br"></span>
          <p class="scene-frame__label mono"><span class="rec-dot"></span> {label}</p>
        </div>'''

def net_map_section(eyebrow, heading, blurb_html, variant="home", label="LIVE VIEW &mdash; NETWORK", alt=False):
    """A split-2 band: text on the left, the animated network map on the right. Non-numbered eyebrow."""
    cls = "section section--alt" if alt else "section"
    return f'''    <section class="{cls}" aria-label="{heading}">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">{eyebrow}</p>
          <h2 class="section-title" data-title>{heading}<span class="title-underline"></span></h2>
{blurb_html}
        </div>
{net_map(variant, label)}
      </div>
    </section>'''

# ---- Heritage gallery (real certification plaques; self-activates when /images/ files exist) ----
HERITAGE_IMAGES = [
 ("heritage-05.jpg", "The door of our Microsoft Education Resource Centre in Winton, Bournemouth", "Our MERC door &middot; Winton"),
 ("heritage-07.jpg", "Inside our Microsoft training centre &mdash; rows of computers and the wall of certifications", "Inside the training centre"),
 ("heritage-02.jpg", "Microsoft Office User Specialist Training &amp; Certification plaque &mdash; MEC Centre, 2002 to 2003", "MEC Centre &middot; 2002&ndash;03"),
 ("heritage-03.jpg", "IC3 Internet and Computing Core Certification Authorised Testing Centre plaque, 2003", "IC&sup3; Testing Centre &middot; 2003"),
 ("heritage-01.jpg", "Microsoft Office Specialist Authorised Testing Centre plaque, 2004", "Office Specialist Centre &middot; 2004"),
 ("heritage-04.jpg", "Certiport Approved Testing Centre plaque, 2006", "Certiport Centre &middot; 2006"),
 ("heritage-storefront.jpg", "The shopfront of our computer sales and service centre in Moordown, Winton &mdash; Dell laptops and computers for home and business", "Our shopfront &middot; Moordown"),
 ("heritage-moordown.jpg", "Inside our computer sales and service centre in Moordown, Winton &mdash; the wall of Dell laptops and the bench of PCs", "Inside the shop &middot; Moordown"),
 ("heritage-stock.jpg", "Refurbished Dell laptops and PCs lined up, set up and tested in our Moordown centre", "Set up &amp; tested &middot; Moordown"),
 ("heritage-kinson.jpg", "The Kinson Community Centre in Bournemouth, our base since 2017, where we provide community IT support and group training classes", "Kinson Community Centre &middot; 2017&ndash;today"),
]
def heritage_gallery():
    """Returns the heritage plaque gallery only for images that actually exist in /images/ — so the
    build never emits broken <img>s. Drop the files in (see images/README-heritage.txt) and rebuild."""
    items = [x for x in HERITAGE_IMAGES if os.path.exists("images/" + x[0])]
    if not items:
        return ""
    figs = "\n".join(
        f'''          <figure class="heritage-card" data-reveal>
            <img src="/images/{f}" alt="{alt}" width="{HERITAGE_DIMS.get(f,(1400,787))[0]}" height="{HERITAGE_DIMS.get(f,(1400,787))[1]}" loading="lazy" decoding="async" />
            <figcaption class="mono">{cap}</figcaption>
          </figure>''' for (f, alt, cap) in items)
    return f'''    <section class="section section--alt" aria-label="Our heritage">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// OUR HERITAGE</p>
          <h2 class="section-title section-title--center" data-title>Our Dorset computing heritage<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>From the Dorset Microsoft Education Resource Centre (1998&ndash;2008) to our Moordown computer shop (2008&ndash;2017) and our base at the Kinson Community Centre (2017&ndash;today), we&rsquo;ve been a familiar local face in computing for decades. These are the real plaques &mdash; and the places. These days our office even moves: the 365 Crafter, an off-grid campervan on 5G with satellite backup, is <a href="/working-from-a-campervan/">where we work most days</a>.</p>
        </div>
        <div class="heritage-grid" data-stagger>
{figs}
        </div>
      </div>
    </section>'''

# ---- Service-promise touches (the human extras, reused across pages) ----
# Keep wording consistent here so the reassurance never drifts or over-claims.
PROMISE_CALL = ("We call before we connect",
  "Before any remote session or full computer service, we phone you first to check you&rsquo;re ready &mdash; we never connect out of the blue.")
PROMISE_ETA = ("We call when we&rsquo;re on our way",
  "For home and business visits we phone ahead to say we&rsquo;re on our way and give you an estimated arrival time &mdash; so you know exactly when to expect us.")
PROMISE_SMS = ("Backup reminders by text",
  "We set your backup to run daily, weekly or monthly, whichever suits you. If you&rsquo;d like, we&rsquo;ll text you a reminder to plug your backup drive in, timed to when it runs.")
PROMISE_PEOPLE = ("The same friendly faces",
  "Because we&rsquo;re a family team, you deal with people who get to know you. We remember how you like your computer set up, especially as we service it every six weeks.")

def promise_strip(items=None, alt=False, title="Looked after at every step"):
    its = items if items is not None else [PROMISE_CALL, PROMISE_ETA, PROMISE_SMS, PROMISE_PEOPLE]
    cls = "section section--alt" if alt else "section"
    return f'''    <section class="{cls}" aria-label="How we look after you">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// HOW WE LOOK AFTER YOU</p>
          <h2 class="section-title section-title--center" data-title>{title}<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="security-grid" data-stagger>
{grid_cards(its)}
        </ul>
      </div>
    </section>'''

def uk_remote_band(alt=False):
    """Slim, reusable trust band: local in Dorset, remote across the whole UK."""
    cls = "section section--alt" if alt else "section"
    return f'''    <section class="{cls}" aria-label="UK-wide remote support">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// WHEREVER YOU ARE IN THE UK</p>
          <h2 class="section-title section-title--center" data-title>Local in Dorset, remote across the whole UK<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Many problems can be fixed securely online, so wherever you are in the UK you get the same friendly, expert help. For hands-on work we visit across Bournemouth, Poole and Dorset. <a href="/remote-it-support/">See how remote support works &#8594;</a></p>
        </div>
      </div>
    </section>'''

# Shared free website-checker tool (embedded on /website-checker/ and /web-design-hosting/)
WCHECK_TOOL = r'''    <section class="section" aria-label="Free website checker" id="wctool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE INSTANT CHECK</p>
          <h2 class="section-title section-title--center" data-title>Check any website in seconds<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Enter a web address and we&rsquo;ll run a full health check &mdash; speed, SEO, accessibility, security and mobile-friendliness &mdash; powered by Google&rsquo;s own Lighthouse engine. Every check also shows how the site compares to <strong>our own website, measured live with the same tool</strong> &mdash; we lead by example, not by claims.</p>
        </div>
        <div id="wcheck" data-reveal>
          <form class="wc-form" id="wc-form" novalidate>
            <input type="url" id="wc-url" inputmode="url" autocomplete="url" spellcheck="false" placeholder="yourwebsite.co.uk" aria-label="Website address to check" required>
            <div class="wc-strat" role="tablist" aria-label="Device to test">
              <button type="button" data-strat="mobile" class="is-active" role="tab">Mobile</button>
              <button type="button" data-strat="desktop" role="tab">Desktop</button>
            </div>
            <button type="submit" class="button primary wc-go">Check website</button>
          </form>
          <p class="wc-hint">Free, no sign-up &mdash; check any public website, yours or a competitor&rsquo;s.</p>
          <div class="wc-loading" id="wc-loading" hidden>
            <div class="wc-spinner" aria-hidden="true"></div>
            <p id="wc-loadmsg">Fetching the page&hellip;</p>
            <p class="wc-note">A full check takes around 15&ndash;30 seconds.</p>
          </div>
          <div class="wc-error" id="wc-error" hidden></div>
          <div class="wc-results" id="wc-results" hidden>
            <p class="wc-tested">Results for <a id="wc-tested-url" href="#" target="_blank" rel="noopener nofollow" hidden></a> <span id="wc-tested-strat" class="wc-badge"></span></p>
            <div class="wc-gauges" id="wc-gauges"></div>
            <div class="wc-actions" id="wc-actions">
              <button type="button" class="button wc-ghost" id="wc-copy">Copy my report</button>
              <button type="button" class="button wc-ghost" id="wc-share" data-ttshare data-share-title="Website check result" data-share-text="Website check result:">Share my result</button>
              <!-- Only ever revealed for a signed-in CUSTOMER (see wcSaveInit).
                   Anonymous visitors and staff/view-as sessions never see it. -->
              <button type="button" class="button wc-ghost" id="wc-save" hidden>Save to my portal</button>
            </div>
            <p class="wc-savemsg" id="wc-savemsg" hidden></p>
            <div id="wc-compare"></div>
            <div id="wc-cwv"></div>
            <div id="wc-checks"></div>
            <div id="wc-issues"></div>
            <div class="wc-fix">
              <h3>Want these issues fixed?</h3>
              <p id="wc-fix-msg"></p>
              <div class="wc-fix-cta">
                <a class="button primary" href="/contact/?topic=website-rebuild">Get my free fix-it plan &#8594;</a>
                <a class="button wc-ghost" href="/web-design-hosting/">Our web design &amp; hosting</a>
              </div>
            </div>
          </div>
        </div>
        <p class="wc-powered">Powered by Google Lighthouse / PageSpeed Insights. Results are a point-in-time snapshot and can vary between runs.</p>
      </div>
      <style>
      #wcheck{max-width:920px;margin:0 auto}
      #wcheck .wc-form{display:flex;gap:.6rem;flex-wrap:wrap;align-items:stretch}
      #wcheck #wc-url{flex:1 1 240px;min-width:0;padding:.95rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #wcheck #wc-url:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #wcheck .wc-strat{display:flex;gap:.25rem;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:.25rem}
      #wcheck .wc-strat button{font:inherit;font-size:.85rem;font-weight:600;padding:.55rem .9rem;border-radius:9px;border:0;background:transparent;color:inherit;cursor:pointer;transition:.15s}
      #wcheck .wc-strat button.is-active{background:var(--cyan,#37c2c2);color:#04161a}
      #wcheck .wc-go{white-space:nowrap}
      #wcheck .wc-hint{font-size:.78rem;color:var(--muted,#9aa6c2);margin:.6rem 0 0}
      #wcheck .wc-loading{text-align:center;padding:2.5rem 1rem}
      #wcheck .wc-spinner{width:46px;height:46px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:wc-spin 1s linear infinite}
      @keyframes wc-spin{to{transform:rotate(360deg)}}
      #wcheck .wc-loading p{margin:.2rem 0}
      #wcheck .wc-loading .wc-note{font-size:.78rem;color:var(--muted,#9aa6c2)}
      #wcheck .wc-error{margin-top:1.3rem;padding:1rem 1.2rem;border-radius:12px;border:1px solid rgba(231,76,60,.45);background:rgba(231,76,60,.1);font-size:.92rem;line-height:1.55}
      #wcheck .wc-error a{color:var(--cyan,#37c2c2)}
      #wcheck .wc-results{margin-top:1.8rem}
      #wcheck .wc-tested{font-size:.9rem;color:var(--muted,#9aa6c2);text-align:center;margin:0 0 1.4rem;word-break:break-all}
      #wcheck .wc-tested a{color:var(--cyan,#37c2c2)}
      #wcheck .wc-badge{display:inline-block;margin-left:.4rem;font-size:.72rem;padding:.12rem .55rem;border:1px solid rgba(255,255,255,.18);border-radius:999px;white-space:nowrap}
      #wcheck .wc-gauges{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
      #wcheck .wc-gauge{text-align:center}
      #wcheck .wc-g-ring{position:relative;width:118px;max-width:100%;margin:0 auto;aspect-ratio:1}
      #wcheck .wc-g-ring svg{width:100%;display:block;transform:rotate(-90deg)}
      #wcheck .wc-g-track{fill:none;stroke:rgba(255,255,255,.1);stroke-width:9}
      #wcheck .wc-g-val{fill:none;stroke-width:9;stroke-linecap:round;transition:stroke-dashoffset 1.1s cubic-bezier(.3,.8,.3,1)}
      #wcheck .wc-g-num{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:1.6rem;font-weight:800;font-variant-numeric:tabular-nums}
      #wcheck .wc-g-lab{margin:.5rem 0 0;font-size:.82rem;color:var(--muted,#9aa6c2)}
      #wcheck .wc-sub{font-size:.95rem;font-weight:700;margin:2rem 0 .9rem;text-align:center}
      #wcheck .wc-cwv-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:.7rem}
      #wcheck .wc-metric{padding:.9rem 1rem;border-radius:12px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.03);text-align:center;border-left-width:4px}
      #wcheck .wc-metric-v{margin:0;font-size:1.35rem;font-weight:800;font-variant-numeric:tabular-nums}
      #wcheck .wc-metric-l{margin:.25rem 0 0;font-size:.74rem;color:var(--muted,#9aa6c2);line-height:1.35}
      #wcheck .wc-chk-grid{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center}
      #wcheck .wc-chk{font-size:.82rem;padding:.4rem .75rem;border-radius:999px;border:1px solid rgba(255,255,255,.14)}
      #wcheck .wc-chk.is-ok{color:#7ee2a8;border-color:rgba(46,204,113,.4);background:rgba(46,204,113,.08)}
      #wcheck .wc-chk.is-bad{color:#f5a39b;border-color:rgba(231,76,60,.4);background:rgba(231,76,60,.08)}
      #wcheck .wc-issue-list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.6rem}
      #wcheck .wc-issue-list li{padding:.8rem 1rem;border-radius:10px;background:rgba(255,255,255,.03);border-left:4px solid var(--muted,#9aa6c2)}
      #wcheck .wc-issue-list li b{display:block;font-size:.92rem;margin-bottom:.15rem}
      #wcheck .wc-issue-list li span{font-size:.82rem;color:var(--muted,#9aa6c2);line-height:1.5}
      #wcheck .wc-good .wc-g-val,#wcheck .wc-good.wc-metric{stroke:#2ecc71;border-left-color:#2ecc71}
      #wcheck .wc-good .wc-g-num{color:#2ecc71}
      #wcheck .wc-avg .wc-g-val,#wcheck .wc-avg.wc-metric{stroke:#f1c40f;border-left-color:#f1c40f}
      #wcheck .wc-avg .wc-g-num{color:#f1c40f}
      #wcheck .wc-poor .wc-g-val,#wcheck .wc-poor.wc-metric{stroke:#e74c3c;border-left-color:#e74c3c}
      #wcheck .wc-poor .wc-g-num{color:#e74c3c}
      #wcheck li.wc-poor{border-left-color:#e74c3c}
      #wcheck li.wc-avg{border-left-color:#f1c40f}
      #wcheck .wc-fix{margin-top:2.2rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #wcheck .wc-fix h3{margin:0 0 .5rem;font-size:1.25rem}
      #wcheck .wc-fix p{margin:0 auto 1.1rem;max-width:46ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #wcheck .wc-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #wcheck .wc-actions{display:flex;gap:.6rem;flex-wrap:wrap;justify-content:center;margin:1.2rem 0 .4rem}
      #wcheck .wc-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      /* MANDATORY, not tidiness: .button sets display:inline-flex in the author
         origin, which BEATS the user-agent [hidden]{display:none} rule - so the
         hidden attribute on #wc-save is a no-op without this, and every
         anonymous visitor is shown a Save button that cannot work. Same trap
         and same fix as #spc .spc-actions[hidden] in build_extra.py. */
      #wcheck #wc-save[hidden]{display:none}
      #wcheck .wc-savemsg{text-align:center;font-size:.84rem;line-height:1.55;margin:.2rem auto .6rem;max-width:52ch;color:var(--green,#00ce1b)}
      #wcheck .wc-savemsg.is-bad{color:#f0b34e}
      #wcheck .wc-powered{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.4rem 0 0;opacity:.8}
      @media(max-width:560px){#wcheck .wc-gauges{grid-template-columns:repeat(2,1fr)}#wcheck .wc-go{flex:1 1 100%}}
      #wcheck .wc-cmp{margin-top:1.6rem;padding:1.2rem 1.3rem;border:1px solid rgba(255,255,255,.12);border-radius:14px;background:rgba(255,255,255,.03)}
      #wcheck .wc-cmp h3{margin:0 0 .35rem;font-size:1.05rem}
      #wcheck .wc-cmp-sub{font-size:.8rem;color:var(--muted,#9aa6c2);margin:0 0 1rem}
      #wcheck .wc-cmp-row{display:grid;grid-template-columns:130px 1fr;gap:.35rem .8rem;align-items:center;margin-bottom:.75rem}
      #wcheck .wc-cmp-lab{font-size:.8rem;font-weight:600}
      #wcheck .wc-cmp-bars{display:flex;flex-direction:column;gap:.3rem}
      #wcheck .wc-cmp-bar{display:flex;align-items:center;gap:.5rem;font-size:.72rem}
      #wcheck .wc-cmp-bar .wc-cmp-who{flex:0 0 84px;color:var(--muted,#9aa6c2)}
      #wcheck .wc-cmp-bar .wc-cmp-track{flex:1;height:9px;border-radius:999px;background:rgba(255,255,255,.07);overflow:hidden}
      #wcheck .wc-cmp-bar .wc-cmp-fill{height:100%;border-radius:999px;width:0;transition:width .9s ease}
      #wcheck .wc-cmp-bar.wc-good .wc-cmp-fill{background:#39d353}
      #wcheck .wc-cmp-bar.wc-avg .wc-cmp-fill{background:var(--warn)}
      #wcheck .wc-cmp-bar.wc-poor .wc-cmp-fill{background:#e06a4a}
      #wcheck .wc-cmp-bar .wc-cmp-num{flex:0 0 28px;text-align:right;font-weight:700}
      #wcheck .wc-cmp-note{font-size:.74rem;color:var(--muted,#9aa6c2);margin:.9rem 0 0}
      #wcheck .wc-cmp-loading{font-size:.8rem;color:var(--muted,#9aa6c2);margin-top:1.2rem;text-align:center}
      @media(max-width:560px){#wcheck .wc-cmp-row{grid-template-columns:1fr}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('wcheck'); if(!root) return;
        var PSI_ENDPOINT=""; /* optional: your Cloudflare Worker proxy URL (recommended - keeps the API key private). If set, used instead of calling Google directly. */
        var PSI_KEY="AIzaSyAI4l9ezEtaKw--iiUtI4t24HKibpm1YLg";      /* PageSpeed Insights API key, referrer-locked to 365techies.co.uk in Google Cloud (safe to be public). Used when PSI_ENDPOINT is empty. */
        var strat='mobile';
        var form=root.querySelector('#wc-form'), urlInput=root.querySelector('#wc-url');
        var elLoad=root.querySelector('#wc-loading'), elMsg=root.querySelector('#wc-loadmsg');
        var elErr=root.querySelector('#wc-error'), elRes=root.querySelector('#wc-results');
        var CTA='<a href="/contact/">get in touch</a>';
        var loadTimer=null;
        root.querySelectorAll('.wc-strat button').forEach(function(b){
          b.onclick=function(){ strat=b.getAttribute('data-strat');
            root.querySelectorAll('.wc-strat button').forEach(function(x){x.classList.toggle('is-active',x===b);x.setAttribute('aria-selected',x===b);}); };
        });
        function normURL(v){ v=(v||'').trim(); if(!v) return ''; if(!/^https?:\/\//i.test(v)) v='https://'+v; return v; }
        var LOAD=['Fetching the page…','Measuring load speed…','Checking SEO & meta tags…','Testing mobile-friendliness…','Reviewing accessibility…','Checking security & best practices…','Crunching the results…'];
        function startLoad(){ var i=0; elMsg.textContent=LOAD[0]; loadTimer=setInterval(function(){ i=(i+1)%LOAD.length; elMsg.textContent=LOAD[i]; },3200); }
        function stopLoad(){ if(loadTimer){clearInterval(loadTimer);loadTimer=null;} }
        function api(u){
          if(PSI_ENDPOINT) return PSI_ENDPOINT+(PSI_ENDPOINT.indexOf('?')<0?'?':'&')+'url='+encodeURIComponent(u)+'&strategy='+strat;
          var b='https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url='+encodeURIComponent(u)+'&strategy='+strat+'&category=performance&category=seo&category=accessibility&category=best-practices';
          if(PSI_KEY) b+='&key='+PSI_KEY; return b;
        }
        function esc(s){var d=document.createElement('div');d.textContent=(s==null?'':s);return d.innerHTML;}
        function band(s){ return s>=90?'wc-good':(s>=50?'wc-avg':'wc-poor'); }
        function listWords(a){ if(a.length===1)return a[0]; return a.slice(0,-1).join(', ')+' and '+a[a.length-1]; }
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var u=normURL(urlInput.value); if(!u){ urlInput.focus(); return; }
          elRes.hidden=true; elErr.hidden=true; elLoad.hidden=false; startLoad();
          var btn=form.querySelector('.wc-go'); btn.disabled=true;
          fetch(api(u)).then(function(r){ if(r.status===429) throw new Error('busy'); if(!r.ok) throw new Error('http'+r.status); return r.json(); })
          .then(function(d){ if(d.error) throw new Error(d.error.message||'api'); render(d,u); })
          .catch(function(err){ showErr(err); })
          .then(function(){ stopLoad(); elLoad.hidden=true; btn.disabled=false; });
        });
        function showErr(err){
          var m=String((err&&err.message)||err), msg;
          if(m==='busy') msg='Our checker is very busy right now (Google’s free testing limit). Please try again in a minute &mdash; or '+CTA+' and we’ll run a full audit for you.';
          else if(/lighthouse|unable|fetch|FAILED|DNS|http4|http5|invalid/i.test(m)) msg='We couldn’t analyse that address. Check it’s a full, public website (for example https://example.co.uk) and try again.';
          else msg='Something went wrong analysing that site. Please check the address and try again — or '+CTA+'.';
          elErr.innerHTML=msg; elErr.hidden=false;
        }
        function gauge(score,label){
          var c=339.292, off=c*(1-score/100);
          return '<div class="wc-gauge '+band(score)+'"><div class="wc-g-ring"><svg viewBox="0 0 120 120">'+
            '<circle class="wc-g-track" cx="60" cy="60" r="54"></circle>'+
            '<circle class="wc-g-val" cx="60" cy="60" r="54" stroke-dasharray="'+c+'" stroke-dashoffset="'+c+'" data-off="'+off+'"></circle>'+
            '</svg><span class="wc-g-num">'+score+'</span></div><p class="wc-g-lab">'+label+'</p></div>';
        }
        var CHECKS=[['is-on-https','Secure (HTTPS)'],['viewport','Mobile viewport set'],['document-title','Has a page title'],['meta-description','Has a meta description'],['image-alt','Images have alt text'],['is-crawlable','Search engines can index it'],['font-size','Legible font sizes'],['tap-targets','Tap targets sized for touch'],['errors-in-console','No console errors']];
        var CHECK_KEYS=CHECKS.map(function(c){return c[0];});
        function cwv(d,lh){
          var out=[], le=d.loadingExperience&&d.loadingExperience.metrics;
          function f(k,l,fmt){ if(le&&le[k]) return {l:l,v:fmt(le[k].percentile),c:le[k].category}; return null; }
          if(le){ [f('LARGEST_CONTENTFUL_PAINT_MS','Largest Contentful Paint',function(p){return (p/1000).toFixed(1)+' s';}),
                   f('INTERACTION_TO_NEXT_PAINT','Interaction to Next Paint',function(p){return Math.round(p)+' ms';}),
                   f('CUMULATIVE_LAYOUT_SHIFT_SCORE','Cumulative Layout Shift',function(p){return (p/100).toFixed(2);})
                 ].forEach(function(x){if(x)out.push(x);}); }
          if(!out.length&&lh){ function lab(id,l){var a=lh.audits[id]; if(a&&a.displayValue!=null&&a.displayValue!=='') return {l:l,v:a.displayValue,c:(a.score>=0.9?'FAST':(a.score>=0.5?'AVERAGE':'SLOW'))}; return null;}
            [lab('largest-contentful-paint','Largest Contentful Paint'),lab('total-blocking-time','Total Blocking Time'),lab('cumulative-layout-shift','Cumulative Layout Shift'),lab('speed-index','Speed Index')].forEach(function(x){if(x)out.push(x);}); }
          return out;
        }
        function metricBand(c){ return c==='FAST'?'wc-good':(c==='AVERAGE'?'wc-avg':'wc-poor'); }
        /* ---- live comparison vs our own site (lead by example, not claims) ---- */
        var SELF_URL='https://365techies.co.uk/';
        function scoresFrom(d){
          var lh=d&&d.lighthouseResult; if(!lh||!lh.categories) return null;
          function sc(k){ var c=lh.categories[k]; return c&&c.score!=null?Math.round(c.score*100):null; }
          return {performance:sc('performance'),seo:sc('seo'),accessibility:sc('accessibility'),bp:sc('best-practices')};
        }
        function selfCache(read,val){
          var k='tt_wc_self_'+strat;
          try{
            if(read){ var raw=localStorage.getItem(k); if(!raw) return null; var o=JSON.parse(raw);
              if(!o||!o.t||(Date.now()-o.t)>86400000) return null; return o.S; }
            localStorage.setItem(k, JSON.stringify({t:Date.now(),S:val}));
          }catch(e){ return null; }
        }
        function fetchSelf(){
          var cached=selfCache(true); if(cached) return Promise.resolve(cached);
          return fetch(api(SELF_URL)).then(function(r){ if(r.status===429) throw new Error('cmp429'); if(!r.ok) throw new Error('cmp'); return r.json(); })
            .then(function(d){ var S=scoresFrom(d); if(!S) throw new Error('cmp'); selfCache(false,S); return S; });
        }
        function cmpBar(who,score){
          if(score==null) return '';
          return '<div class="wc-cmp-bar '+band(score)+'"><span class="wc-cmp-who">'+who+'</span><span class="wc-cmp-track"><span class="wc-cmp-fill" data-w="'+score+'"></span></span><span class="wc-cmp-num">'+score+'</span></div>';
        }
        function renderCompare(mine,ours,isSelf){
          var box=root.querySelector('#wc-compare'); if(!box) return;
          if(isSelf){
            box.innerHTML='<div class="wc-cmp"><h3>You&rsquo;re checking our website &mdash; good instinct.</h3><p class="wc-cmp-sub">These scores above <em>are</em> the benchmark this tool compares every site against. We build websites the same way we built this one &mdash; <a href="/web-design-hosting/">see our web design &amp; hosting</a>.</p></div>';
            return;
          }
          var rows='', any=false;
          [['performance','Performance'],['seo','SEO'],['accessibility','Accessibility'],['bp','Best Practices']].forEach(function(p){
            var m=mine[p[0]], o=ours[p[0]];
            if(m==null&&o==null) return; any=true;
            rows+='<div class="wc-cmp-row"><span class="wc-cmp-lab">'+p[1]+'</span><div class="wc-cmp-bars">'+cmpBar('This site',m)+cmpBar('365techies.co.uk',o)+'</div></div>';
          });
          if(!any){ box.innerHTML=''; return; }
          box.innerHTML='<div class="wc-cmp"><h3>How does it compare to ours?</h3>'+
            '<p class="wc-cmp-sub">365techies.co.uk scores below were measured <strong>live with this same tool</strong> ('+(strat==='mobile'?'mobile':'desktop')+') &mdash; we&rsquo;d rather show you than make claims.</p>'+
            rows+
            '<p class="wc-cmp-note">Lighthouse scores naturally vary a few points between runs. Our site is our portfolio &mdash; if we can make our own site this fast and findable, we can do it for yours. <a href="/web-design-hosting/">See our web design &amp; hosting</a>.</p></div>';
          requestAnimationFrame(function(){ box.querySelectorAll('.wc-cmp-fill').forEach(function(f){ f.style.width=f.getAttribute('data-w')+'%'; }); });
        }
        function startCompare(mine,testedUrl){
          var box=root.querySelector('#wc-compare'); if(!box) return;
          var host=''; try{ host=new URL(testedUrl).hostname.replace(/^www\./,''); }catch(e){}
          if(host==='365techies.co.uk'){ renderCompare(mine,mine,true); return; }
          box.innerHTML='<p class="wc-cmp-loading">Comparing with 365techies.co.uk (checked live)&hellip;</p>';
          fetchSelf().then(function(ours){ renderCompare(mine,ours,false); })
            .catch(function(err){
              if(String(err&&err.message)==='cmp429') box.innerHTML='<p class="wc-cmp-loading">Google&rsquo;s free testing limit is busy, so the live comparison will be back shortly &mdash; your results above are unaffected.</p>';
              else box.innerHTML='';
            });
        }
        /* one-click "test this site" buttons anywhere on the page */
        document.addEventListener('click',function(e){
          var b=e.target.closest('[data-wc-prefill]'); if(!b) return;
          e.preventDefault();
          urlInput.value=b.getAttribute('data-wc-prefill');
          try{ root.scrollIntoView({behavior:'smooth',block:'start'}); }catch(ex){}
          if(typeof form.requestSubmit==='function') form.requestSubmit();
          else form.dispatchEvent(new Event('submit',{cancelable:true}));
        });
        function render(d,u){
          var lh=d.lighthouseResult; if(!lh){ showErr(new Error('api')); return; }
          var cats=lh.categories;
          function sc(k){ return cats[k]&&cats[k].score!=null?Math.round(cats[k].score*100):null; }
          var S={performance:sc('performance'),seo:sc('seo'),accessibility:sc('accessibility'),bp:sc('best-practices')};
          var tu=lh.finalUrl||u, a=root.querySelector('#wc-tested-url'); a.textContent=tu.replace(/^https?:\/\//,''); a.href=tu; a.hidden=false;
          root.querySelector('#wc-tested-strat').textContent=(strat==='mobile'?'Mobile':'Desktop');
          var g='';
          [['performance','Performance'],['seo','SEO'],['accessibility','Accessibility'],['bp','Best Practices']].forEach(function(p){ if(S[p[0]]!=null) g+=gauge(S[p[0]],p[1]); });
          root.querySelector('#wc-gauges').innerHTML=g;
          var cw=cwv(d,lh), ch='';
          if(cw.length){ ch='<h3 class="wc-sub">Core Web Vitals</h3><div class="wc-cwv-grid">';
            cw.forEach(function(m){ ch+='<div class="wc-metric '+metricBand(m.c)+'"><p class="wc-metric-v">'+esc(m.v)+'</p><p class="wc-metric-l">'+m.l+'</p></div>'; }); ch+='</div>'; }
          root.querySelector('#wc-cwv').innerHTML=ch;
          var ck=CHECKS.map(function(c){ var au=lh.audits[c[0]]; if(!au||au.score===null||au.scoreDisplayMode==='notApplicable') return ''; var ok=au.score>=0.9; return '<span class="wc-chk '+(ok?'is-ok':'is-bad')+'">'+(ok?'✓':'✗')+' '+c[1]+'</span>'; }).join('');
          root.querySelector('#wc-checks').innerHTML=ck?('<h3 class="wc-sub">Quick checks</h3><div class="wc-chk-grid">'+ck+'</div>'):'';
          var iss=[];
          Object.keys(lh.audits).forEach(function(k){ var au=lh.audits[k];
            if(au.score===null||au.score>=0.9) return;
            if(['informative','notApplicable','manual'].indexOf(au.scoreDisplayMode)>=0) return;
            if(CHECK_KEYS.indexOf(k)>=0) return;
            iss.push({t:au.title,d:(au.description||'').replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/\s*\(https?:[^)]+\)/g,'').replace(/Learn.*$/i,'').trim(),s:au.score}); });
          iss.sort(function(x,y){return x.s-y.s;}); iss=iss.slice(0,8);
          var ih='';
          if(iss.length){ ih='<h3 class="wc-sub">Top things to improve</h3><ul class="wc-issue-list">';
            iss.forEach(function(it){ var dd=it.d.length>180?it.d.slice(0,178)+'…':it.d; ih+='<li class="'+(it.s<0.5?'wc-poor':'wc-avg')+'"><b>'+esc(it.t)+'</b>'+(dd?'<span>'+esc(dd)+'</span>':'')+'</li>'; }); ih+='</ul>'; }
          root.querySelector('#wc-issues').innerHTML=ih;
          var weak=[]; if(S.performance!=null&&S.performance<90)weak.push('speed'); if(S.seo!=null&&S.seo<90)weak.push('SEO'); if(S.accessibility!=null&&S.accessibility<90)weak.push('accessibility'); if(S.bp!=null&&S.bp<90)weak.push('security &amp; best practices');
          var fm=root.querySelector('#wc-fix-msg');
          fm.innerHTML=weak.length? ('We spotted room to improve '+listWords(weak)+'. Your local Dorset web &amp; IT team can sort the lot — faster pages, better Google rankings and a site that works beautifully on every device.') : ('Strong scores! If you’d like a second opinion or help keeping it that way, we’re a friendly local Dorset web &amp; IT team and we’re happy to help.');
          elRes.hidden=false;
          requestAnimationFrame(function(){ root.querySelectorAll('.wc-g-val').forEach(function(c){ c.style.strokeDashoffset=c.getAttribute('data-off'); }); });
          window.ttToolDone&&window.ttToolDone("website-checker");

          /* --- shareable / copyable report of THIS result -----------------
             The share button reuses the site-wide [data-ttshare] handler,
             which reads data-share-text at click time - so we just rewrite
             that attribute with the real scores. No second handler needed. */
          var host=tu.replace(/^https?:\/\//,'').replace(/\/$/,'');
          var strLabel=(strat==='mobile'?'Mobile':'Desktop');
          var line=[];
          if(S.performance!=null) line.push('Performance '+S.performance);
          if(S.seo!=null)         line.push('SEO '+S.seo);
          if(S.accessibility!=null) line.push('Accessibility '+S.accessibility);
          if(S.bp!=null)          line.push('Best practices '+S.bp);
          var oneLine=host+' ('+strLabel+'): '+line.join(', ')+' out of 100.';
          var sb=root.querySelector('#wc-share');
          if(sb){ sb.setAttribute('data-share-title','Website check: '+host);
                  sb.setAttribute('data-share-text',oneLine+' Checked free with'); }
          lastReport='Website check for '+host+' ('+strLabel+') - 365techies.co.uk\n'
            + line.map(function(x){return '  '+x+'/100';}).join('\n')
            + (cw.length? ('\n\nCore Web Vitals:\n'+cw.map(function(m){return '  '+m.l+': '+m.v;}).join('\n')) : '')
            + (iss.length? ('\n\nTop things to improve:\n'+iss.map(function(it,i){return '  '+(i+1)+'. '+it.t;}).join('\n')) : '')
            + '\n\nScores come from Google PageSpeed Insights (Lighthouse).'
            + '\nRe-run this check any time: https://365techies.co.uk/website-checker/';

          /* --- keep this result (signed-in customers only) ----------------
             Stash exactly what the portal will show - scores, vitals, the top
             issues - and nothing else. Posting the whole Lighthouse payload
             would put megabytes of JSON into the shared customer database for
             no gain; the endpoint whitelists these fields anyway. */
          lastCheck={ url:host, strat:strat,
                      s:{ p:S.performance, s:S.seo, a:S.accessibility, b:S.bp },
                      cwv:cw.slice(0,4).map(function(m){ return {l:m.l, v:m.v, c:m.c}; }),
                      iss:iss.slice(0,5).map(function(it){ return it.t; }) };
          wcSaveInit();

          try{ elRes.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){}
          startCompare(S,tu);
        }
        var lastReport='', lastCheck=null;

        /* Saving a check to the portal.
           The sign-in test mirrors the site header exactly (localStorage p365 =
           customer, sessionStorage p365s = staff/view-as): a staff member
           looking at the site must NOT be offered a save, because a view-as
           session would write the result onto the customer they are viewing.
           The device id is READ, never created - the portal minted it when the
           session was minted, and inventing a fresh one here would fail the
           server's machine binding and read to the customer as "expired". */
        function wcCust(){
          try{
            var a=JSON.parse(localStorage.getItem('p365')||'{}')||{};
            var b=JSON.parse(sessionStorage.getItem('p365s')||'{}')||{};
            if(a.staff||a.stoken||b.staff||b.stoken) return null;
            if(!a.wtoken) return null;
            var m=''; try{ m=localStorage.getItem('p365mid')||''; }catch(e){}
            return { wtoken:a.wtoken, machine:m };
          }catch(e){ return null; }
        }
        function wcSaveMsg(t,bad){
          var p=root.querySelector('#wc-savemsg'); if(!p) return;
          p.textContent=t; p.hidden=!t; p.className='wc-savemsg'+(bad?' is-bad':'');
        }
        function wcSaveInit(){
          var b=root.querySelector('#wc-save'); if(!b) return;
          var who=wcCust();
          b.hidden=!who;                      // anonymous or staff: no button at all
          wcSaveMsg('');
          if(!who) return;
          b.disabled=false; b.textContent='Save to my portal';
        }
        var saveBtn=root.querySelector('#wc-save');
        if(saveBtn) saveBtn.addEventListener('click',function(){
          var who=wcCust();
          if(!who||!lastCheck){ wcSaveMsg('Sign in to your portal first.',true); return; }
          saveBtn.disabled=true; saveBtn.textContent='Saving…';
          fetch('/api/pcm-wcheck.php',{ method:'POST', headers:{'Content-Type':'application/json'},
              body:JSON.stringify({ action:'save', wtoken:who.wtoken, machine:who.machine, check:lastCheck }) })
            .then(function(r){ return r.json(); })
            .then(function(d){
              if(d&&d.ok){
                saveBtn.textContent='✓ Saved to your portal';
                wcSaveMsg('Saved — it is on your portal dashboard, with the date, so you can see how this site changes over time.');
                try{ if(window.gtag) gtag('event','website_check_saved'); }catch(e){}
              } else if(d&&d.error==='expired'){
                /* restore the label/disabled state as well as hiding: if a later
                   check re-reveals the button it must not still read "Saving…"
                   and be dead to the touch */
                saveBtn.hidden=true; saveBtn.disabled=false; saveBtn.textContent='Save to my portal';
                wcSaveMsg('Your portal session has expired — sign in again and re-run the check to save it.',true);
              } else if(d&&d.error==='slow_down'){
                saveBtn.disabled=false; saveBtn.textContent='Save to my portal';
                wcSaveMsg('Just a moment between saves, then try again.',true);
              } else {
                saveBtn.disabled=false; saveBtn.textContent='Save to my portal';
                wcSaveMsg('Couldn’t save that just now. Your result is still on screen — try again in a moment.',true);
              }
            })
            .catch(function(){
              saveBtn.disabled=false; saveBtn.textContent='Save to my portal';
              wcSaveMsg('Couldn’t reach the server. Your result is still on screen.',true);
            });
        });
        var copyBtn=root.querySelector('#wc-copy');
        if(copyBtn) copyBtn.addEventListener('click',function(){
          if(!lastReport) return;
          function done(ok){ copyBtn.textContent=ok?'Copied — paste it anywhere':'Press Ctrl+C to copy';
                             setTimeout(function(){copyBtn.textContent='Copy my report';},2400); }
          try{ navigator.clipboard.writeText(lastReport).then(function(){done(true);},function(){done(false);}); }
          catch(e){ done(false); }
        });
      })();
      </script>
    </section>'''

# Shared email-security checker tool (SPF/DKIM/DMARC via DNS-over-HTTPS, no key) — embedded on /email-security-checker/
EMAILSEC_TOOL = r'''    <section class="section" aria-label="Email security checker" id="esectool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE EMAIL SECURITY CHECK</p>
          <h2 class="section-title section-title--center" data-title>Can scammers spoof your email?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Enter your domain and we&rsquo;ll check whether your email is protected against spoofing and impersonation &mdash; the SPF, DKIM and DMARC records that stop scammers sending fake emails in your name.</p>
        </div>
        <div id="esec" data-reveal>
          <form class="es-form" id="es-form" novalidate>
            <input type="text" id="es-domain" inputmode="url" autocomplete="off" spellcheck="false" placeholder="yourbusiness.co.uk" aria-label="Your domain" required>
            <button type="submit" class="button primary es-go">Check my email security</button>
          </form>
          <p class="es-hint">Free, no sign-up &mdash; just your domain (e.g. 365techies.co.uk), not your email address.</p>
          <div class="es-loading" id="es-loading" hidden>
            <div class="es-spinner" aria-hidden="true"></div>
            <p id="es-loadmsg">Checking your DNS records&hellip;</p>
          </div>
          <div class="es-error" id="es-error" hidden></div>
          <div class="es-results" id="es-results" hidden>
            <div id="es-spoof"></div>
            <div id="es-verdict"></div>
            <div class="es-actions" id="es-actions">
              <button type="button" class="button es-ghost" id="es-copy">Copy my report</button>
              <button type="button" class="button es-ghost" id="es-mailme">Email me a branded report</button>
              <button type="button" class="button es-ghost" data-ttshare data-share-title="Free Email Spoofing Check" data-share-text="Can a scammer send email that looks like it's from you? Check your domain free, no sign-up:">Share this free check</button>
            </div>
            <form class="es-mailform" id="es-mailform" hidden novalidate>
              <p class="es-mailform-lede">Pop in your email and we&rsquo;ll send you a tidy, branded PDF of this report &mdash; handy to forward to whoever looks after your IT. A real person sends it, so give us a short while.</p>
              <div class="es-mailform-row">
                <input type="email" id="es-mailaddr" autocomplete="email" placeholder="you@yourbusiness.co.uk" aria-label="Your email address" required>
                <button type="submit" class="button primary" id="es-mailsend">Send it over</button>
              </div>
              <input type="text" id="es-mail-hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
              <p class="es-mailform-note">We&rsquo;ll only email the address you enter, only this report, and we won&rsquo;t add you to any list. See our <a href="/privacy-policy/">privacy policy</a>.</p>
              <p class="es-mailform-status" id="es-mail-status" hidden></p>
            </form>
            <div class="es-checks" id="es-checks"></div>
            <div id="es-compare" hidden></div>
            <div class="es-fix">
              <h3>Want your email locked down?</h3>
              <p id="es-fix-msg"></p>
              <div class="es-fix-cta">
                <a class="button primary" href="/contact/">Get my email secured &#8594;</a>
                <a class="button es-ghost" href="/how-to-protect-your-business-email/">How we&rsquo;d fix it</a>
              </div>
            </div>
          </div>
        </div>
        <p class="es-powered">Checks your public DNS records (SPF, DKIM, DMARC) live via DNS-over-HTTPS. Nothing is stored, and we never see your email.</p>
      </div>
      <style>
      #esec{max-width:820px;margin:0 auto}
      #esec .es-form{display:flex;gap:.6rem;flex-wrap:wrap;align-items:stretch}
      #esec #es-domain{flex:1 1 260px;min-width:0;padding:.95rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #esec #es-domain:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #esec .es-go{white-space:nowrap}
      #esec .es-hint{font-size:.78rem;color:var(--muted,#9aa6c2);margin:.6rem 0 0}
      #esec .es-loading{text-align:center;padding:2.4rem 1rem}
      #esec .es-spinner{width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:es-spin 1s linear infinite}
      @keyframes es-spin{to{transform:rotate(360deg)}}
      #esec .es-error{margin-top:1.3rem;padding:1rem 1.2rem;border-radius:12px;border:1px solid rgba(231,76,60,.45);background:rgba(231,76,60,.1);font-size:.92rem;line-height:1.55}
      #esec .es-error a{color:var(--cyan,#37c2c2)}
      #esec .es-results{margin-top:1.8rem}
      #esec .es-verdict-box{text-align:center;padding:1.6rem;border-radius:16px;border:1px solid rgba(255,255,255,.12);margin-bottom:1.4rem}
      #esec .es-verdict-dom{margin:0;font-size:.85rem;color:var(--muted,#9aa6c2);word-break:break-all}
      #esec .es-verdict-grade{margin:.2rem 0 .5rem;font-size:1.9rem;font-weight:800}
      #esec .es-verdict-msg{margin:0 auto;max-width:52ch;font-size:.95rem;line-height:1.6;color:var(--muted,#9aa6c2)}
      #esec .es-checks{display:grid;gap:.8rem}
      #esec .es-check{padding:1rem 1.2rem;border-radius:12px;background:rgba(255,255,255,.03);border-left:4px solid var(--muted,#9aa6c2)}
      #esec .es-check-h{display:flex;align-items:center;gap:.6rem;margin-bottom:.3rem}
      #esec .es-check-ico{width:24px;height:24px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:.85rem;font-weight:800;color:#04161a;flex:none}
      #esec .es-check b{font-size:1rem}
      #esec .es-check p{margin:0;font-size:.9rem;color:var(--muted,#9aa6c2);line-height:1.55}
      #esec .es-rec{display:block;margin-top:.6rem;font-family:var(--font-mono,monospace);font-size:.72rem;color:var(--faint,#9fb5d3);word-break:break-all;background:rgba(0,0,0,.25);padding:.4rem .6rem;border-radius:7px}
      #esec .es-check.es-good{border-left-color:#2ecc71}
      #esec .es-check.es-avg{border-left-color:#f1c40f}
      #esec .es-check.es-poor{border-left-color:#e74c3c}
      #esec .es-check.es-good .es-check-ico{background:#2ecc71}
      #esec .es-check.es-avg .es-check-ico{background:#f1c40f}
      #esec .es-check.es-poor .es-check-ico{background:#e74c3c}
      #esec .es-verdict-box.es-good{border-color:rgba(46,204,113,.4);background:rgba(46,204,113,.08)}
      #esec .es-verdict-box.es-avg{border-color:rgba(241,196,15,.4);background:rgba(241,196,15,.08)}
      #esec .es-verdict-box.es-poor{border-color:rgba(231,76,60,.4);background:rgba(231,76,60,.08)}
      #esec .es-verdict-box.es-good .es-verdict-grade{color:#2ecc71}
      #esec .es-verdict-box.es-avg .es-verdict-grade{color:#f1c40f}
      #esec .es-verdict-box.es-poor .es-verdict-grade{color:#e74c3c}
      #esec .es-spoof{padding:1.5rem 1.4rem;border-radius:16px;margin-bottom:1.1rem;display:flex;gap:1.1rem;align-items:center;flex-wrap:wrap}
      #esec .es-spoof-ico{width:52px;height:52px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.7rem;flex:none}
      #esec .es-spoof-txt{flex:1 1 15rem;min-width:0}
      #esec .es-spoof-txt b{display:block;font-size:1.15rem;margin-bottom:.15rem}
      #esec .es-spoof-txt span{font-size:.9rem;line-height:1.55;color:var(--muted,#9aa6c2)}
      #esec .es-spoof-score{flex:none;text-align:center;padding-left:1rem;border-left:1px solid rgba(255,255,255,.14)}
      #esec .es-spoof-score b{display:block;font-size:1.7rem;font-weight:800;line-height:1}
      #esec .es-spoof-score span{font-size:.62rem;letter-spacing:.1em;text-transform:uppercase;color:var(--muted,#9aa6c2)}
      #esec .es-spoof--yes{border:1px solid rgba(231,76,60,.5);background:rgba(231,76,60,.1)}
      #esec .es-spoof--yes .es-spoof-ico{background:rgba(231,76,60,.16)}
      #esec .es-spoof--yes .es-spoof-txt b,#esec .es-spoof--yes .es-spoof-score b{color:#e74c3c}
      #esec .es-spoof--no{border:1px solid rgba(46,204,113,.5);background:rgba(46,204,113,.09)}
      #esec .es-spoof--no .es-spoof-ico{background:rgba(46,204,113,.16)}
      #esec .es-spoof--no .es-spoof-txt b,#esec .es-spoof--no .es-spoof-score b{color:#2ecc71}
      #esec .es-spoof--part{border:1px solid rgba(241,196,15,.5);background:rgba(241,196,15,.09)}
      #esec .es-spoof--part .es-spoof-ico{background:rgba(241,196,15,.16)}
      #esec .es-spoof--part .es-spoof-txt b,#esec .es-spoof--part .es-spoof-score b{color:#f1c40f}
      #esec .es-actions{display:flex;gap:.6rem;flex-wrap:wrap;justify-content:center;margin-bottom:1.1rem}
      #esec .es-mailform{max-width:520px;margin:0 auto 1.4rem;padding:1.1rem 1.2rem;border-radius:14px;border:1px solid rgba(55,194,194,.3);background:rgba(55,194,194,.05)}
      #esec .es-mailform-lede{margin:0 0 .8rem;font-size:.9rem;line-height:1.55;color:var(--muted,#9aa6c2)}
      #esec .es-mailform-row{display:flex;gap:.5rem;flex-wrap:wrap}
      #esec #es-mailaddr{flex:1 1 200px;min-width:0;padding:.8rem 1rem;border-radius:10px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #esec #es-mailaddr:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #esec .es-mailform-note{margin:.7rem 0 0;font-size:.72rem;color:var(--muted,#9aa6c2);opacity:.85}
      #esec .es-mailform-note a{color:var(--cyan,#37c2c2)}
      #esec .es-mailform-status{margin:.8rem 0 0;font-size:.9rem;padding:.6rem .8rem;border-radius:8px}
      #esec .es-mailform-status.ok{color:#2ecc71;background:rgba(46,204,113,.1)}
      #esec .es-mailform-status.err{color:#e74c3c;background:rgba(231,76,60,.1)}
      #esec .es-check.es-info{border-left-color:#5aa9e6}
      #esec .es-check.es-info .es-check-ico{background:#5aa9e6}
      #esec .es-scorenote{text-align:center;font-size:.7rem;color:var(--muted,#9aa6c2);opacity:.75;margin:.2rem 0 1.2rem}
      #esec .es-cmp{margin-top:1.6rem;padding:1.3rem 1.2rem;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.03)}
      #esec .es-cmp h3{margin:0 0 .9rem;font-size:1.05rem;text-align:center}
      #esec .es-cmp-row{display:flex;gap:1rem;align-items:stretch;justify-content:center;flex-wrap:wrap}
      #esec .es-cmp-card{flex:1 1 190px;max-width:260px;text-align:center;padding:1rem .9rem;border-radius:12px;border:1px solid rgba(255,255,255,.12);background:rgba(0,0,0,.18)}
      #esec .es-cmp-card b{display:block;font-size:2rem;font-weight:800;line-height:1}
      #esec .es-cmp-card span{display:block;font-size:.78rem;color:var(--muted,#9aa6c2);margin-top:.3rem;word-break:break-all}
      #esec .es-cmp-card.win{border-color:rgba(46,204,113,.45);background:rgba(46,204,113,.08)}
      #esec .es-cmp-card.win b{color:#2ecc71}
      #esec .es-cmp-card.mid{border-color:rgba(241,196,15,.45);background:rgba(241,196,15,.07)}
      #esec .es-cmp-card.mid b{color:#f1c40f}
      #esec .es-cmp-card.low{border-color:rgba(231,76,60,.45);background:rgba(231,76,60,.07)}
      #esec .es-cmp-card.low b{color:#e74c3c}
      #esec .es-cmp-msg{margin:1rem auto 0;max-width:52ch;text-align:center;font-size:.92rem;line-height:1.6;color:var(--muted,#9aa6c2)}
      #esec .es-fix{margin-top:2rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #esec .es-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #esec .es-fix p{margin:0 auto 1.1rem;max-width:48ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #esec .es-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #esec .es-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #esec .es-powered{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.4rem 0 0;opacity:.8}
      @media(max-width:560px){#esec .es-go{flex:1 1 100%}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('esec'); if(!root) return;
        var form=root.querySelector('#es-form'), input=root.querySelector('#es-domain');
        var elLoad=root.querySelector('#es-loading'), elMsg=root.querySelector('#es-loadmsg');
        var elErr=root.querySelector('#es-error'), elRes=root.querySelector('#es-results');
        var CTA='<a href="/contact/">get in touch</a>';
        var SELECTORS=['google','selector1','selector2','default','k1','s1','s2','mail','dkim','smtp','zoho','mandrill','protonmail','fm1','k2','dk','mxvault','pm','turbo-smtp','scph0819','scph1220','mesmtp'];
        var lastReport='';
        /* Scoring weights live HERE ONCE. Both the visitor's result and the
           "how do we compare" panel read them, so the two can never drift into
           scoring the same records differently - which would be indefensible on
           a page whose whole point is honesty. */
        var ESW={spfStrict:25,spfSoft:17,spfPlus:5,spfWeak:10,
                 dmarcReject:50,dmarcQuar:42,dmarcNone:15,dmarcOther:12,
                 dkim:25,mtaBoth:5,mtaOne:3,bimi:3};
        function esGrade(s){ s=Math.max(0,Math.min(100,s)); return s>=85?'A':s>=70?'B':s>=50?'C':s>=30?'D':'F'; }
        var loadTimer=null, LOAD=['Looking up your DNS records…','Checking SPF (who can send as you)…','Checking DMARC (anti-spoofing policy)…','Checking DKIM (email signing)…','Checking mail host &amp; encryption…','Working out your result…'];
        function esc(s){var d=document.createElement('div');d.textContent=(s==null?'':s);return d.innerHTML;}
        function normDomain(v){ v=(v||'').trim().toLowerCase().replace(/^https?:\/\//,'').replace(/^www\./,'').replace(/[\/?#].*$/,'').replace(/\s+/g,''); if(v.indexOf('@')>=0) v=v.split('@').pop(); return v; }
        /* cache:no-store + a per-run cache-buster so a domain you have JUST fixed
           reads live — without this the browser serves a stale DNS-over-HTTPS
           response and the result looks unchanged after a real fix. */
        var runId=(''+ (window.performance&&performance.now?performance.now():+new Date())).replace(/\D/g,'');
        function doh(name,type){ return fetch('https://dns.google/resolve?name='+encodeURIComponent(name)+'&type='+(type||'TXT')+'&_cb='+runId,{cache:'no-store'}).then(function(r){ if(!r.ok) throw new Error('dns'); return r.json(); }); }
        function txt(name){ return doh(name,'TXT').then(function(d){ if(!d.Answer) return []; return d.Answer.filter(function(a){return a.type===16;}).map(function(a){ return String(a.data).replace(/\\"/g,'"').replace(/^"|"$/g,'').replace(/"\s+"/g,''); }); }).catch(function(){return [];}); }
        function mx(name){ return doh(name,'MX').then(function(d){ if(!d.Answer) return []; return d.Answer.filter(function(a){return a.type===15;}).map(function(a){ return String(a.data).replace(/\.$/,'').replace(/^\d+\s+/,'').toLowerCase(); }); }).catch(function(){return [];}); }
        function findFirst(arr,re){ for(var i=0;i<arr.length;i++){ if(re.test(arr[i])) return arr[i]; } return null; }
        function hostName(mxs){ var j=mxs.join(' ');
          if(/outlook\.com|microsoft/.test(j)) return 'Microsoft 365 / Outlook';
          if(/google|googlemail|aspmx/.test(j)) return 'Google Workspace';
          if(/mailspamprotection|siteground/.test(j)) return 'SiteGround';
          if(/mimecast/.test(j)) return 'Mimecast';
          if(/proofpoint|pphosted/.test(j)) return 'Proofpoint';
          if(/zoho/.test(j)) return 'Zoho Mail';
          if(/protonmail|proton\.me/.test(j)) return 'Proton Mail';
          if(/secureserver|godaddy/.test(j)) return 'GoDaddy';
          if(/ionos|1and1|1und1/.test(j)) return 'IONOS';
          if(/fastmail|messagingengine/.test(j)) return 'Fastmail';
          return null; }
        function startLoad(){ var i=0; elMsg.innerHTML=LOAD[0]; loadTimer=setInterval(function(){ i=(i+1)%LOAD.length; elMsg.innerHTML=LOAD[i]; },1500); }
        function stopLoad(){ if(loadTimer){clearInterval(loadTimer);loadTimer=null;} }
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var d=normDomain(input.value); if(!d || d.indexOf('.')<0){ input.focus(); return; }
          elRes.hidden=true; elErr.hidden=true; elLoad.hidden=false; startLoad();
          var btn=form.querySelector('.es-go'); btn.disabled=true;
          Promise.all([ txt(d), txt('_dmarc.'+d),
            Promise.all(SELECTORS.map(function(s){ return txt(s+'._domainkey.'+d).then(function(t){return {s:s,t:t};}); })),
            mx(d), txt('_mta-sts.'+d), txt('_smtp._tls.'+d), txt('default._bimi.'+d) ])
            .then(function(r){ render(d,r[0],r[1],r[2],r[3],r[4],r[5],r[6]); })
            .catch(function(err){ elErr.innerHTML='We couldn’t look up that domain. Check it’s spelled correctly (just the domain, e.g. yourbusiness.co.uk) and try again — or '+CTA+'.'; elErr.hidden=false; })
            .then(function(){ stopLoad(); elLoad.hidden=true; btn.disabled=false; });
        });
        function render(domain, spfTxts, dmarcTxts, dkimProbes, mxs, mtaStsTxts, tlsRptTxts, bimiTxts){
          var spf=findFirst(spfTxts,/^v=spf1/i);
          var spfMulti=spfTxts.filter(function(x){return /^v=spf1/i.test(x);}).length>1;
          var dmarc=findFirst(dmarcTxts,/^v=DMARC1/i);
          var checks=[], score=0, spfStrict=false, spfSoft=false, dmarcEnforcing=false, dmarcMonitor=false, dkimOk=false;

          /* SCORING, and why it is weighted like this.
             The three records that actually stop someone spoofing you - SPF,
             DKIM and an enforcing DMARC - are worth 100 between them. A domain
             that gets those right IS properly protected and should score top
             marks. MTA-STS and BIMI are small bonuses on top (capped at 100),
             NOT gatekeepers: BIMI needs a paid certificate to be much use, and
             MTA-STS can be blocked by a host's bot protection - neither is a
             failing of the domain owner, so neither should hold back an A. */
          /* --- SPF (max 25) --- */
          if(!spf) checks.push({s:'poor',t:'SPF',m:'No SPF record found — the internet has no list of who is allowed to send email for your domain.'});
          else if(spfMulti) checks.push({s:'poor',t:'SPF',m:'More than one SPF record — this is a misconfiguration that breaks SPF entirely. There must be exactly one.',rec:spf});
          else { var all=(spf.match(/([~\-?+])all\b/)||[])[1];
            if(all==='-'){ spfStrict=true; score+=ESW.spfStrict; checks.push({s:'good',t:'SPF',m:'Set up and strict (-all) — only your approved servers can send email as you.',rec:spf}); }
            else if(all==='~'){ spfSoft=true; score+=ESW.spfSoft; checks.push({s:'avg',t:'SPF',m:'Exists, but soft-fail (~all) — spoofed mail is only flagged, not blocked. Ideally end it in -all.',rec:spf}); }
            else if(all==='+'){ score+=ESW.spfPlus; checks.push({s:'poor',t:'SPF',m:'Ends in +all — this actually lets anyone send as you. It should be -all.',rec:spf}); }
            else { score+=ESW.spfWeak; checks.push({s:'avg',t:'SPF',m:'Exists, but weak — it should end in -all to actually block spoofing.',rec:spf}); } }

          /* --- DMARC (max 40, the record that stops visible-From spoofing) --- */
          if(!dmarc) checks.push({s:'poor',t:'DMARC',m:'No DMARC record — nothing tells inboxes to reject email that fakes your address. This is the gap scammers exploit, and the single most important one to fix.'});
          else { var p=((dmarc.match(/[;\s]p\s*=\s*(\w+)/i)||[])[1]||'').toLowerCase();
            var pct=((dmarc.match(/[;\s]pct\s*=\s*(\d+)/i)||[])[1]);
            var hasRua=/[;\s]rua\s*=/i.test(dmarc);
            var pctNote=(pct&&pct!=='100')?' Note it only applies to '+esc(pct)+'% of mail (pct='+esc(pct)+') — raise it to 100.':'';
            if(p==='reject'){ dmarcEnforcing=true; score+=ESW.dmarcReject; checks.push({s:'good',t:'DMARC',m:'Enforcing (p=reject) — email faking your address is rejected outright. This is the gold standard.'+pctNote,rec:dmarc}); }
            else if(p==='quarantine'){ dmarcEnforcing=true; score+=ESW.dmarcQuar; checks.push({s:'good',t:'DMARC',m:'Enforcing (p=quarantine) — email faking your address is sent straight to spam.'+pctNote,rec:dmarc}); }
            else if(p==='none'){ dmarcMonitor=true; score+=ESW.dmarcNone; checks.push({s:'avg',t:'DMARC',m:'Monitor-only (p=none) — it watches but does not yet block spoofing, so fakes still reach the inbox. Move it to quarantine, then reject.'+(hasRua?'':' It has no reporting address (rua) either.'),rec:dmarc}); }
            else { score+=ESW.dmarcOther; checks.push({s:'avg',t:'DMARC',m:'Record found, but the policy is not clearly set to none, quarantine or reject.',rec:dmarc}); } }

          /* --- DKIM (max 18) --- */
          var hit=null; for(var i=0;i<dkimProbes.length;i++){ if(findFirst(dkimProbes[i].t,/(v=DKIM1|k=rsa|p=[A-Za-z0-9+\/]{20,})/i)){ hit=dkimProbes[i]; break; } }
          if(hit){ dkimOk=true; score+=ESW.dkim; checks.push({s:'good',t:'DKIM',m:'Email signing detected (selector “'+esc(hit.s)+'”) — your messages carry a cryptographic signature inboxes can verify.'}); }
          else checks.push({s:'avg',t:'DKIM',m:'Not found on the common selectors we test. Your provider may use a custom one we cannot see — worth confirming with them that your outgoing mail is DKIM-signed.'});

          /* --- Encryption in transit: MTA-STS + TLS-RPT (max 12, bonus — protects mail in transit, not against spoofing) --- */
          var mtaSts=findFirst(mtaStsTxts,/^v=STSv1/i);
          var tlsRpt=findFirst(tlsRptTxts,/^v=TLSRPTv1/i);
          /* We can only see the DNS record from here. Whether the policy is in
             testing or enforce mode lives in the policy FILE on the mta-sts
             subdomain, which a browser cannot read cross-origin - so say
             "published", never "enforced". */
          if(mtaSts&&tlsRpt){ score+=ESW.mtaBoth; checks.push({s:'good',t:'Encryption in transit',m:'MTA-STS and TLS reporting are both published — the setup for requiring encrypted delivery is in place, and failures get reported back to you. Advanced, and a good sign. (Whether it is enforcing or still in testing is set in your policy file.)'}); }
          else if(mtaSts){ score+=ESW.mtaOne; checks.push({s:'good',t:'Encryption in transit',m:'MTA-STS is published, so you have the setup for requiring encrypted delivery. Adding TLS reporting (TLS-RPT) would let you see any failures.'}); }
          else checks.push({s:'info',t:'Encryption in transit',m:'No MTA-STS found. This is an advanced extra (it forces mail to you to be encrypted in transit) rather than an anti-spoofing control — nice to have once the three above are sorted.'});

          /* --- BIMI (max 8, bonus — brand logo in the inbox, needs enforcing DMARC first) --- */
          var bimi=findFirst(bimiTxts,/^v=BIMI1/i);
          if(bimi){ score+=ESW.bimi; checks.push({s:'good',t:'BIMI (brand logo)',m:'A BIMI record is published — with enforcing DMARC in place, your logo can appear beside your emails in supporting inboxes. A genuinely premium touch.'}); }

          /* --- mail host (informational, no score) --- */
          var host=hostName(mxs);
          if(mxs.length&&host) checks.push({s:'info',t:'Mail host',m:'Your email looks to be hosted with '+esc(host)+' (from your MX records). Handy to know when we set the records up.'});
          else if(!mxs.length) checks.push({s:'info',t:'Mail host',m:'No MX records found — this domain may not be set up to receive email at all.'});

          score=Math.max(0,Math.min(100,score));
          var grade = esGrade(score);

          /* --- the headline: can this domain be spoofed RIGHT NOW? Keyed on DMARC enforcement,
                 because DMARC is what actually protects the visible From: address a person reads. --- */
          var spoof;
          if(dmarcEnforcing) spoof={cls:'no',ico:'🛡️',h:'No — your visible address is protected',m:'Your enforcing DMARC policy means inboxes reject or bin email that fakes your address. This is what you want.'};
          else if(dmarcMonitor||spfStrict||spfSoft||dkimOk) spoof={cls:'part',ico:'⚠️',h:'Partly — there is a gap a scammer can still use',m:'You have some protection, but without an enforcing DMARC policy a convincing fake of your exact address can still reach an inbox. The fix is finishing the job, not starting it.'};
          else spoof={cls:'yes',ico:'❗',h:'Yes — a scammer can send email as you right now',m:'Your domain has no working protection, so today someone could email your customers, staff or suppliers from an address that looks exactly like yours. This is how invoice fraud and fake-boss scams begin — and it is fixable.'};

          root.querySelector('#es-spoof').className='es-spoof--'+spoof.cls;
          root.querySelector('#es-spoof').innerHTML='<div class="es-spoof es-spoof--'+spoof.cls+'"><span class="es-spoof-ico" aria-hidden="true">'+spoof.ico+'</span><div class="es-spoof-txt"><b>Can '+esc(domain)+' be spoofed? '+spoof.h.split(' — ')[0]+'</b><span>'+spoof.m+'</span></div><div class="es-spoof-score"><b>'+grade+'</b><span>Safety score</span></div></div>';

          var verdict;
          if(dmarcEnforcing && (spfStrict||dkimOk)) verdict={g:'Protected',cls:'good',m:'Your domain is well protected against email spoofing. Nicely done — this is where every business should be.'};
          else if(!spf && !dmarc) verdict={g:'Exposed',cls:'poor',m:'Your domain has little or no protection. The good news: it is a quick, behind-the-scenes fix that does not disrupt how you send email.'};
          else verdict={g:'Partly protected',cls:'avg',m:'You have made a start, but the job is not finished — the gaps below are the ones worth closing.'};
          root.querySelector('#es-verdict').innerHTML='<div class="es-verdict-box es-'+verdict.cls+'"><p class="es-verdict-dom">'+esc(domain)+'</p><p class="es-verdict-grade">'+verdict.g+'</p><p class="es-verdict-msg">'+verdict.m+'</p></div>';
          window.ttToolDone&&window.ttToolDone("email-security-checker");

          var ch=''; checks.forEach(function(c){ var icon=c.s==='good'?'✓':(c.s==='avg'?'!':(c.s==='info'?'i':'✗'));
            ch+='<div class="es-check es-'+c.s+'"><div class="es-check-h"><span class="es-check-ico">'+icon+'</span><b>'+esc(c.t)+'</b></div><p>'+c.m+'</p>'+(c.rec?'<code class="es-rec">'+esc(c.rec.length>160?c.rec.slice(0,158)+'…':c.rec)+'</code>':'')+'</div>'; });
          ch+='<p class="es-scorenote">The safety score is 365 Techies&rsquo; own plain-English rating to make the result easy to read — it is not an official industry standard. The individual checks above are the facts.</p>';
          root.querySelector('#es-checks').innerHTML=ch;
          root.querySelector('#es-fix-msg').innerHTML = verdict.cls==='good'
            ? 'Your setup looks solid. If you’d like us to keep an eye on it — or look over the rest of your cybersecurity — we’re a friendly local Dorset team.'
            : 'We set up SPF, DKIM and DMARC properly for Dorset businesses all the time, usually within a day and with no disruption to your email — so scammers can’t send in your name.';

          /* plain-text report the visitor can copy and hand to whoever runs their IT */
          lastReport='Email security check for '+domain+' — 365techies.co.uk\\n'
            +'Can it be spoofed right now? '+spoof.h+'\\nSafety score: '+grade+' ('+score+'/100)\\n\\n'
            +checks.map(function(c){ return '['+(c.s==='good'?'OK':(c.s==='info'?'--':(c.s==='avg'?'!!':'XX')))+'] '+c.t+': '+c.m.replace(/<[^>]+>/g,''); }).join('\\n')
            +'\\n\\nChecked with the free tool at https://365techies.co.uk/email-security-checker/';

          elRes.hidden=false;
          try{ elRes.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){}
          compareToUs(domain, score, grade);
        }

        /* --- "How does it compare to ours?" -----------------------------
           Same idea as the website checker: we publish our own live result
           next to theirs rather than claiming to be good at this. Rules:
             - runs AFTER their result is on screen, never blocks it
             - 24h localStorage cache, so we do not re-run ~25 DNS lookups
               for our own domain on every single check
             - if OUR check fails, the panel simply does not appear
             - if the visitor scores HIGHER than us, we say so plainly. A
               comparison you only show when you win is an advert, not evidence.
           -------------------------------------------------------------- */
        var SELF='365techies.co.uk', SELFKEY='tt_es_self_v1';
        function selfCached(){
          try{ var j=JSON.parse(localStorage.getItem(SELFKEY)||'null');
               if(j && (Date.now()-j.t) < 86400000 && typeof j.score==='number') return j; }catch(e){}
          return null;
        }
        function scoreSelf(){
          return Promise.all([ txt(SELF), txt('_dmarc.'+SELF),
              Promise.all(['default','k1','google','selector1'].map(function(s){ return txt(s+'._domainkey.'+SELF); })),
              txt('_mta-sts.'+SELF), txt('_smtp._tls.'+SELF), txt('default._bimi.'+SELF) ])
            .then(function(r){
              var spf=findFirst(r[0],/^v=spf1/i), dmarc=findFirst(r[1],/^v=DMARC1/i);
              var s=0;
              if(spf){ var a=(spf.match(/([~\-?+])all\b/)||[])[1];
                s+= a==='-'?ESW.spfStrict : a==='~'?ESW.spfSoft : a==='+'?ESW.spfPlus : ESW.spfWeak; }
              if(dmarc){ var p=((dmarc.match(/[;\s]p\s*=\s*(\w+)/i)||[])[1]||'').toLowerCase();
                s+= p==='reject'?ESW.dmarcReject : p==='quarantine'?ESW.dmarcQuar : p==='none'?ESW.dmarcNone : ESW.dmarcOther; }
              var dk=false; for(var i=0;i<r[2].length;i++){ if(findFirst(r[2][i],/(v=DKIM1|k=rsa|p=[A-Za-z0-9+\/]{20,})/i)){ dk=true; break; } }
              if(dk) s+=ESW.dkim;
              var mta=findFirst(r[3],/^v=STSv1/i), tls=findFirst(r[4],/^v=TLSRPTv1/i);
              if(mta&&tls) s+=ESW.mtaBoth; else if(mta) s+=ESW.mtaOne;
              if(findFirst(r[5],/^v=BIMI1/i)) s+=ESW.bimi;
              s=Math.min(100,s);
              var out={score:s,grade:esGrade(s),t:Date.now()};
              try{ localStorage.setItem(SELFKEY,JSON.stringify(out)); }catch(e){}
              return out;
            });
        }
        function cls(g){ return (g==='A'||g==='B')?'win':(g==='C'?'mid':'low'); }
        function compareToUs(domain, theirScore, theirGrade){
          var el=root.querySelector('#es-compare'); if(!el) return;
          /* Always clear first. Without this, checking a second domain leaves
             the PREVIOUS comparison on screen while the new one loads - and
             checking our own domain (which shows no panel) would strand the
             last visitor's card next to an unrelated result. */
          el.hidden=true; el.innerHTML='';
          if(domain===SELF) return;                    /* checking us? no mirror */
          var cached=selfCached();
          var p = cached ? Promise.resolve(cached) : scoreSelf();
          p.then(function(us){
            var msg;
            if(theirScore > us.score){
              msg='Genuinely better than ours &mdash; nice work. We are at '+us.grade+' and finishing the last step ourselves.';
            } else if(theirScore === us.score){
              msg='Line ball &mdash; you are set up exactly as we are.';
            } else {
              msg='We fixed ours the same way we would fix yours: SPF, DKIM and an enforcing DMARC policy. It is a behind-the-scenes change that does not affect how you send email.';
            }
            el.innerHTML='<div class="es-cmp"><h3>How does that compare to ours?</h3>'
              +'<div class="es-cmp-row">'
              +'<div class="es-cmp-card '+cls(theirGrade)+'"><b>'+esc(theirGrade)+'</b><span>'+esc(domain)+'</span></div>'
              +'<div class="es-cmp-card '+cls(us.grade)+'"><b>'+esc(us.grade)+'</b><span>365techies.co.uk (us)</span></div>'
              +'</div><p class="es-cmp-msg">'+msg+'</p></div>';
            el.hidden=false;
          }).catch(function(){ /* our own check failed - show nothing rather than a broken panel */ });
        }

        var copyBtn=root.querySelector('#es-copy');
        if(copyBtn) copyBtn.addEventListener('click',function(){
          var txtOut=lastReport.replace(/\\n/g,'\n'); if(!txtOut) return;
          function done(ok){ copyBtn.textContent=ok?'Copied — paste it anywhere':'Press Ctrl+C to copy'; setTimeout(function(){copyBtn.textContent='Copy my report';},2400); }
          try{ navigator.clipboard.writeText(txtOut).then(function(){done(true);},function(){done(false);}); }catch(e){ done(false); }
        });
        /* "Email me a branded report" — this NEVER sends mail itself and never
           emails a third party. It hands the request to our team (the same
           Slack lead relay the contact form uses) so a person prepares and
           sends the branded PDF to the address the visitor entered. That
           keeps it a genuine, consented request, not an open mail relay. */
        var mailBtn=root.querySelector('#es-mailme'), mailForm=root.querySelector('#es-mailform');
        if(mailBtn&&mailForm){
          mailBtn.addEventListener('click',function(){
            var show=mailForm.hasAttribute('hidden');
            if(show){ mailForm.removeAttribute('hidden'); var a=root.querySelector('#es-mailaddr'); if(a) a.focus(); }
            else mailForm.setAttribute('hidden','');
          });
          mailForm.addEventListener('submit',function(e){
            e.preventDefault();
            var status=root.querySelector('#es-mail-status');
            var addr=(root.querySelector('#es-mailaddr').value||'').trim();
            if(root.querySelector('#es-mail-hp').value) return; /* honeypot: silently drop bots */
            if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(addr)){ status.hidden=false; status.className='es-mailform-status err'; status.textContent='That email doesn’t look right — please check it.'; return; }
            if(mailForm.dataset.sent){ status.hidden=false; status.className='es-mailform-status ok'; status.textContent='Already on its way — check your inbox shortly.'; return; }
            var sendBtn=root.querySelector('#es-mailsend'); sendBtn.disabled=true;
            status.hidden=false; status.className='es-mailform-status'; status.textContent='// Sending your request…';
            fetch('/api/slack-lead.php',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({
              name:'', email:addr, topic:'Email security report request',
              message:'Please send the branded email-security PDF report to '+addr+'.\n\n'+(lastReport||'').replace(/\\n/g,'\n'),
              page:location.href
            })}).then(function(r){ return r.ok? r : Promise.reject(); }).then(function(){
              mailForm.dataset.sent='1';
              status.className='es-mailform-status ok'; status.textContent='✓ Thanks — we’ll email your branded report to '+addr+' shortly.';
              try{ if(typeof window.gtag==='function') window.gtag('event','generate_lead',{form_page:location.pathname,form_topic:'email-report-request'}); }catch(g){}
            }).catch(function(){
              status.className='es-mailform-status err'; status.innerHTML='Sorry, that didn’t go through — please email help@365techies.co.uk or call 01202 775566 and we’ll send it over.';
            }).then(function(){ sendBtn.disabled=false; });
          });
        }
      })();
      </script>
    </section>'''

# Shared password-breach checker (Have I Been Pwned k-anonymity, no key) — embedded on /password-breach-checker/
PWNED_TOOL = r'''    <section class="section" aria-label="Password breach checker" id="pwntool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE BREACH CHECK</p>
          <h2 class="section-title section-title--center" data-title>Has your password been leaked?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Check any password against billions exposed in real data breaches. <strong>Your password never leaves your browser</strong> &mdash; only a tiny, anonymised fragment of a one-way fingerprint is ever sent.</p>
        </div>
        <div id="pwn" data-reveal>
          <form class="pw-form" id="pw-form" novalidate>
            <div class="pw-inwrap">
              <input type="password" id="pw-input" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Enter a password to check" aria-label="Password to check" required>
              <button type="button" class="pw-eye" id="pw-eye" aria-label="Show or hide password">show</button>
            </div>
            <button type="submit" class="button primary pw-go">Check password</button>
          </form>
          <p class="pw-hint">&#128274; Privacy-safe: your password is hashed in your browser and never sent &mdash; the same k-anonymity method security professionals trust.</p>
          <div class="pw-loading" id="pw-loading" hidden><div class="pw-spinner" aria-hidden="true"></div><p>Checking against breached passwords&hellip;</p></div>
          <div class="pw-error" id="pw-error" hidden></div>
          <div class="pw-results" id="pw-results" hidden>
            <div id="pw-verdict"></div>
            <div class="pw-fix">
              <h3>What to do next</h3>
              <p id="pw-fix-msg"></p>
              <div class="pw-fix-cta">
                <a class="button primary" href="/contact/">Get help staying secure &#8594;</a>
                <a class="button pw-ghost" href="/password-strength-checker/">Build a strong password</a>
              </div>
            </div>
          </div>
        </div>
        <p class="pw-powered">Checked against Have I Been Pwned&rsquo;s corpus of over a billion breached passwords using k-anonymity. Your password never leaves this page.</p>
      </div>
      <style>
      #pwn{max-width:680px;margin:0 auto}
      #pwn .pw-form{display:flex;gap:.6rem;flex-wrap:wrap;align-items:stretch}
      #pwn .pw-inwrap{position:relative;flex:1 1 260px;min-width:0;display:flex}
      #pwn #pw-input{flex:1;min-width:0;padding:.95rem 3.4rem .95rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #pwn #pw-input:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #pwn .pw-eye{position:absolute;right:.5rem;top:50%;transform:translateY(-50%);background:transparent;border:0;color:var(--muted,#9aa6c2);font:inherit;font-size:.78rem;cursor:pointer;padding:.3rem .5rem}
      #pwn .pw-go{white-space:nowrap}
      #pwn .pw-hint{font-size:.78rem;color:var(--muted,#9aa6c2);margin:.6rem 0 0;line-height:1.5}
      #pwn .pw-loading{text-align:center;padding:2.2rem 1rem}
      #pwn .pw-spinner{width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:pw-spin 1s linear infinite}
      @keyframes pw-spin{to{transform:rotate(360deg)}}
      #pwn .pw-error{margin-top:1.3rem;padding:1rem 1.2rem;border-radius:12px;border:1px solid rgba(231,76,60,.45);background:rgba(231,76,60,.1);font-size:.92rem}
      #pwn .pw-results{margin-top:1.8rem}
      #pwn .pw-verdict-box{text-align:center;padding:1.6rem;border-radius:16px;border:1px solid rgba(255,255,255,.12);margin-bottom:1.4rem}
      #pwn .pw-verdict-grade{margin:0 0 .3rem;font-size:1.3rem;font-weight:800}
      #pwn .pw-verdict-big{margin:.2rem 0;font-size:2.6rem;font-weight:800;line-height:1;font-variant-numeric:tabular-nums}
      #pwn .pw-verdict-msg{margin:.4rem auto 0;max-width:48ch;font-size:.95rem;line-height:1.6;color:var(--muted,#9aa6c2)}
      #pwn .pw-good{border-color:rgba(46,204,113,.4);background:rgba(46,204,113,.08)}
      #pwn .pw-good .pw-verdict-grade{color:#2ecc71}
      #pwn .pw-poor{border-color:rgba(231,76,60,.4);background:rgba(231,76,60,.1)}
      #pwn .pw-poor .pw-verdict-grade,#pwn .pw-poor .pw-verdict-big{color:#e74c3c}
      #pwn .pw-fix{margin-top:.4rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #pwn .pw-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #pwn .pw-fix p{margin:0 auto 1.1rem;max-width:48ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #pwn .pw-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #pwn .pw-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #pwn .pw-powered{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.4rem 0 0;opacity:.8}
      @media(max-width:560px){#pwn .pw-go{flex:1 1 100%}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('pwn'); if(!root) return;
        var form=root.querySelector('#pw-form'), input=root.querySelector('#pw-input'), eye=root.querySelector('#pw-eye');
        var elLoad=root.querySelector('#pw-loading'), elErr=root.querySelector('#pw-error'), elRes=root.querySelector('#pw-results');
        eye.addEventListener('click',function(){ var sh=input.type==='password'; input.type=sh?'text':'password'; eye.textContent=sh?'hide':'show'; input.focus(); });
        function fmt(n){ return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g,','); }
        function sha1hex(str){ return crypto.subtle.digest('SHA-1', new TextEncoder().encode(str)).then(function(buf){ return Array.from(new Uint8Array(buf)).map(function(b){return ('0'+b.toString(16)).slice(-2);}).join('').toUpperCase(); }); }
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var pw=input.value; if(!pw){ input.focus(); return; }
          if(!(window.crypto&&crypto.subtle&&window.TextEncoder)){ elErr.innerHTML='Your browser can&rsquo;t run the secure check (it needs a modern browser over HTTPS).'; elErr.hidden=false; return; }
          elRes.hidden=true; elErr.hidden=true; elLoad.hidden=false; var btn=form.querySelector('.pw-go'); btn.disabled=true;
          sha1hex(pw).then(function(hash){
            var prefix=hash.slice(0,5), suffix=hash.slice(5);
            return fetch('https://api.pwnedpasswords.com/range/'+prefix).then(function(r){ if(!r.ok) throw new Error('api'); return r.text(); }).then(function(text){
              var count=0, lines=text.split('\n');
              for(var i=0;i<lines.length;i++){ var parts=lines[i].trim().split(':'); if(parts[0]===suffix){ count=parseInt(parts[1],10)||0; break; } }
              render(count);
            });
          }).catch(function(){ elErr.innerHTML='We couldn&rsquo;t reach the breach database just now &mdash; please try again in a moment.'; elErr.hidden=false; })
            .then(function(){ elLoad.hidden=true; btn.disabled=false; });
        });
        function render(count){
          var v=root.querySelector('#pw-verdict'), fm=root.querySelector('#pw-fix-msg');
          if(count>0){
            v.innerHTML='<div class="pw-verdict-box pw-poor"><p class="pw-verdict-grade">&#9888;&#65039; Found in data breaches</p><p class="pw-verdict-big">'+fmt(count)+'</p><p class="pw-verdict-msg">This password has appeared <b>'+fmt(count)+' time'+(count===1?'':'s')+'</b> in known breaches. It&rsquo;s on the lists criminals use to break into accounts &mdash; stop using it anywhere.</p></div>';
            fm.innerHTML='If you use this password (or a close version) on any account, change it now, use a <b>unique</b> password for every login, and switch on two-factor authentication. A password manager makes this effortless &mdash; we can set you up.';
          } else {
            v.innerHTML='<div class="pw-verdict-box pw-good"><p class="pw-verdict-grade">&#10003; Not found in known breaches</p><p class="pw-verdict-msg">Good news &mdash; this exact password wasn&rsquo;t in the breach database. That doesn&rsquo;t automatically make it <em>strong</em>, though &mdash; length and never reusing it matter most.</p></div>';
            fm.innerHTML='Keep it that way: use a long, unique password for every account and never reuse one. Want to test its strength or get set up with a password manager? We&rsquo;re happy to help.';
          }
          elRes.hidden=false;
          window.ttToolDone&&window.ttToolDone("password-breach-checker");
          try{ elRes.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){}
        }
      })();
      </script>
    </section>'''

# Shared privacy checker (client-side + free IP lookup, no key) — embedded on /what-websites-know/
PRIVACY_TOOL = r'''    <section class="section" aria-label="Privacy checker" id="privtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE PRIVACY CHECK</p>
          <h2 class="section-title section-title--center" data-title>What can websites see about you?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Every website you visit can quietly learn a surprising amount about you &mdash; before you click a thing. Here&rsquo;s exactly what this page can see about your device right now.</p>
        </div>
        <div id="priv" data-reveal style="text-align:center">
          <button type="button" class="button primary priv-go" id="priv-go">Reveal what sites can see &#8594;</button>
          <div class="priv-loading" id="priv-loading" hidden><div class="priv-spinner" aria-hidden="true"></div><p>Reading what your browser gives away&hellip;</p></div>
          <div class="priv-results" id="priv-results" hidden>
            <div class="priv-grid" id="priv-grid"></div>
            <div class="priv-fix">
              <h3>Surprised how much shows up?</h3>
              <p>None of this is stored &mdash; but it shows how much you give away just by browsing. We help Dorset homes and businesses tighten their privacy and stay safe online, in plain English.</p>
              <div class="priv-fix-cta">
                <a class="button primary" href="/contact/">Get privacy &amp; security help &#8594;</a>
                <a class="button priv-ghost" href="/online-safety/">Online safety hub</a>
              </div>
            </div>
          </div>
          <p class="priv-powered">Everything here is read in your own browser. Your IP and rough location come from a public lookup &mdash; nothing is stored or sent to us.</p>
        </div>
      </div>
      <style>
      #priv{max-width:820px;margin:0 auto}
      #priv .priv-loading{padding:2.2rem 1rem}
      #priv .priv-spinner{width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:priv-spin 1s linear infinite}
      @keyframes priv-spin{to{transform:rotate(360deg)}}
      #priv .priv-loading p{color:var(--muted,#9aa6c2)}
      #priv .priv-results{margin-top:1.8rem;text-align:left}
      #priv .priv-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.7rem}
      #priv .priv-card{padding:.9rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.03)}
      #priv .priv-k{margin:0;font-size:.7rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted,#9aa6c2)}
      #priv .priv-v{margin:.2rem 0 0;font-size:1.02rem;font-weight:700;word-break:break-word}
      #priv .priv-n{margin:.3rem 0 0;font-size:.74rem;color:var(--muted,#9aa6c2);line-height:1.45}
      #priv .priv-fix{margin-top:2rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #priv .priv-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #priv .priv-fix p{margin:0 auto 1.1rem;max-width:52ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #priv .priv-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #priv .priv-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #priv .priv-powered{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.4rem 0 0;opacity:.8}
      </style>
      <script>
      (function(){
        var root=document.getElementById('priv'); if(!root) return;
        var go=root.querySelector('#priv-go'), load=root.querySelector('#priv-loading'), res=root.querySelector('#priv-results'), grid=root.querySelector('#priv-grid');
        function esc(s){var d=document.createElement('div');d.textContent=(s==null?'':s);return d.innerHTML;}
        function card(k,v,n){ return '<div class="priv-card"><p class="priv-k">'+k+'</p><p class="priv-v">'+v+'</p>'+(n?'<p class="priv-n">'+n+'</p>':'')+'</div>'; }
        go.addEventListener('click',function(){
          go.disabled=true; load.hidden=false; res.hidden=true;
          var n=navigator, s=screen, ua=n.userAgent||'';
          var tz=''; try{ tz=Intl.DateTimeFormat().resolvedOptions().timeZone; }catch(e){}
          var browser=/edg/i.test(ua)?'Microsoft Edge':(/opr|opera/i.test(ua)?'Opera':(/chrome/i.test(ua)?'Chrome':(/firefox/i.test(ua)?'Firefox':(/safari/i.test(ua)?'Safari':'Your browser'))));
          var os=/windows/i.test(ua)?'Windows':(/android/i.test(ua)?'Android':(/iphone|ipad/i.test(ua)?'iOS':(/mac/i.test(ua)?'macOS':(/linux/i.test(ua)?'Linux':'your device'))));
          function finish(ip){
            var out='';
            out+=card('Your IP address', esc((ip&&ip.ip)||'hidden / unavailable'), 'Identifies your internet connection &mdash; effectively your household.');
            if(ip&&ip.success!==false&&ip.ip){ var loc=[ip.city,ip.region,ip.country].filter(Boolean).join(', '); out+=card('Rough location', esc(loc||'—'), 'Estimated from your IP &mdash; not GPS, but often close.'); if(ip.connection&&ip.connection.isp) out+=card('Internet provider', esc(ip.connection.isp)); }
            out+=card('Browser &amp; system', esc(browser+' on '+os));
            out+=card('Screen', s.width+'&times;'+s.height+' &middot; '+(window.devicePixelRatio||1)+'&times; density');
            if(tz) out+=card('Time zone', esc(tz), 'Hints at where in the world you are.');
            out+=card('Language', esc((n.languages&&n.languages.join(', '))||n.language||'—'));
            out+=card('Cookies', n.cookieEnabled?'Enabled':'Blocked');
            out+=card('&ldquo;Do Not Track&rdquo;', (n.doNotTrack==='1'||n.doNotTrack==='yes')?'On':'Off / not set', 'Most sites ignore it anyway.');
            if(n.hardwareConcurrency) out+=card('CPU cores', String(n.hardwareConcurrency));
            if(n.deviceMemory) out+=card('Device memory', n.deviceMemory+' GB (approx)');
            if(n.connection&&n.connection.effectiveType) out+=card('Connection', esc(String(n.connection.effectiveType).toUpperCase()));
            grid.innerHTML=out; load.hidden=true; res.hidden=false; go.disabled=false; go.textContent='Check again';
            try{ res.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){}
          }
          fetch('https://ipwho.is/').then(function(r){return r.json();}).then(finish).catch(function(){ finish(null); });
        });
      })();
      </script>
    </section>'''

# Shared scam-link checker (in-browser phishing heuristics + optional Safe Browsing via SB_ENDPOINT Worker) — /link-safety-checker/
SCAM_TOOL = r'''    <section class="section" aria-label="Link safety checker" id="scamtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE LINK SAFETY CHECK</p>
          <h2 class="section-title section-title--center" data-title>Is that link safe to click?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Paste a link and we&rsquo;ll check the address for the warning signs scammers use &mdash; <strong>before</strong> you click. Perfect for that &ldquo;is this text or email real?&rdquo; moment.</p>
        </div>
        <div id="scam" data-reveal>
          <form class="sc-form" id="sc-form" novalidate>
            <input type="text" id="sc-url" inputmode="url" autocomplete="off" spellcheck="false" placeholder="Paste a link, e.g. https://..." aria-label="Link to check" required>
            <button type="submit" class="button primary sc-go">Check this link</button>
          </form>
          <p class="sc-hint">Tip: on a phone, press and hold the link and choose &ldquo;copy link&rdquo; first. We never open the link &mdash; we only examine the address.</p>
          <div class="sc-loading" id="sc-loading" hidden><div class="sc-spinner" aria-hidden="true"></div><p>Examining the link&hellip;</p></div>
          <div class="sc-error" id="sc-error" hidden></div>
          <div class="sc-results" id="sc-results" hidden>
            <div id="sc-verdict"></div>
            <div id="sc-flags"></div>
            <div class="sc-fix">
              <h3>Not sure about a message?</h3>
              <p>If a link, text or email feels off, don&rsquo;t click &mdash; check with us first. We help Dorset homes and businesses spot and stop scams, calmly and without judgement.</p>
              <div class="sc-fix-cta">
                <a class="button primary" href="/contact/">Ask us about a message &#8594;</a>
                <a class="button sc-ghost" href="/spot-the-scam/">Take the Spot-the-Scam quiz</a>
              </div>
            </div>
          </div>
        </div>
        <p class="sc-powered">Checks the link&rsquo;s address for common phishing tells, right in your browser. A clean result isn&rsquo;t a guarantee &mdash; when in doubt, don&rsquo;t click.</p>
      </div>
      <style>
      #scam{max-width:760px;margin:0 auto}
      #scam .sc-form{display:flex;gap:.6rem;flex-wrap:wrap;align-items:stretch}
      #scam #sc-url{flex:1 1 260px;min-width:0;padding:.95rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #scam #sc-url:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #scam .sc-go{white-space:nowrap}
      #scam .sc-hint{font-size:.78rem;color:var(--muted,#9aa6c2);margin:.6rem 0 0;line-height:1.5}
      #scam .sc-loading{text-align:center;padding:2rem 1rem}
      #scam .sc-spinner{width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:sc-spin 1s linear infinite}
      @keyframes sc-spin{to{transform:rotate(360deg)}}
      #scam .sc-error{margin-top:1.3rem;padding:1rem 1.2rem;border-radius:12px;border:1px solid rgba(231,76,60,.45);background:rgba(231,76,60,.1);font-size:.92rem}
      #scam .sc-results{margin-top:1.8rem}
      #scam .sc-verdict-box{text-align:center;padding:1.6rem;border-radius:16px;border:1px solid rgba(255,255,255,.12);margin-bottom:1.4rem}
      #scam .sc-verdict-dom{margin:0;font-size:.85rem;color:var(--muted,#9aa6c2);word-break:break-all}
      #scam .sc-verdict-grade{margin:.2rem 0 .5rem;font-size:1.7rem;font-weight:800}
      #scam .sc-verdict-msg{margin:0 auto;max-width:52ch;font-size:.95rem;line-height:1.6;color:var(--muted,#9aa6c2)}
      #scam .sc-sub{font-size:.95rem;font-weight:700;margin:1.6rem 0 .8rem;text-align:center}
      #scam .sc-flag{padding:.9rem 1.1rem;border-radius:12px;background:rgba(255,255,255,.03);border-left:4px solid var(--muted,#9aa6c2);margin-bottom:.7rem}
      #scam .sc-flag-h{display:flex;align-items:center;gap:.6rem;margin-bottom:.25rem}
      #scam .sc-flag-ico{width:22px;height:22px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:.8rem;font-weight:800;color:#04161a;flex:none}
      #scam .sc-flag b{font-size:.95rem}
      #scam .sc-flag p{margin:0;font-size:.88rem;color:var(--muted,#9aa6c2);line-height:1.55}
      #scam .sc-good{border-left-color:#2ecc71}
      #scam .sc-good .sc-flag-ico{background:#2ecc71}
      #scam .sc-avg{border-left-color:#f1c40f}
      #scam .sc-avg .sc-flag-ico{background:#f1c40f}
      #scam .sc-poor{border-left-color:#e74c3c}
      #scam .sc-poor .sc-flag-ico{background:#e74c3c}
      #scam .sc-verdict-box.sc-good{border-color:rgba(46,204,113,.4);background:rgba(46,204,113,.08)}
      #scam .sc-verdict-box.sc-avg{border-color:rgba(241,196,15,.4);background:rgba(241,196,15,.08)}
      #scam .sc-verdict-box.sc-poor{border-color:rgba(231,76,60,.4);background:rgba(231,76,60,.1)}
      #scam .sc-verdict-box.sc-good .sc-verdict-grade{color:#2ecc71}
      #scam .sc-verdict-box.sc-avg .sc-verdict-grade{color:#f1c40f}
      #scam .sc-verdict-box.sc-poor .sc-verdict-grade{color:#e74c3c}
      #scam .sc-fix{margin-top:2rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #scam .sc-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #scam .sc-fix p{margin:0 auto 1.1rem;max-width:52ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #scam .sc-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #scam .sc-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #scam .sc-powered{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.4rem 0 0;opacity:.8}
      @media(max-width:560px){#scam .sc-go{flex:1 1 100%}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('scam'); if(!root) return;
        var SB_ENDPOINT=""; /* optional: a Cloudflare Worker URL (safe-browsing-proxy.js) that checks Google Safe Browsing. When set, adds a definitive "known dangerous" check on top of the built-in heuristics. */
        var form=root.querySelector('#sc-form'), input=root.querySelector('#sc-url');
        var elLoad=root.querySelector('#sc-loading'), elErr=root.querySelector('#sc-error'), elRes=root.querySelector('#sc-results');
        function esc(s){var d=document.createElement('div');d.textContent=(s==null?'':s);return d.innerHTML;}
        var SHORT=['bit.ly','tinyurl.com','goo.gl','t.co','ow.ly','is.gd','buff.ly','rebrand.ly','cutt.ly','rb.gy','shorturl.at','tiny.cc','bit.do','soo.gd','t.ly'];
        var BADTLD=['zip','mov','tk','gq','ml','cf','ga','xyz','top','work','click','link','country','kim','science','review','loan','men','date','stream','gdn'];
        function analyze(raw){
          var url=(raw||'').trim(); if(!/^[a-z][a-z0-9+.\-]*:\/\//i.test(url)) url='http://'+url;
          var u; try{ u=new URL(url); }catch(e){ return null; }
          var host=u.hostname.toLowerCase(), flags=[];
          if(u.protocol!=='https:') flags.push({s:'poor',t:'Not a secure (HTTPS) link',m:'This address isn&rsquo;t encrypted &mdash; never enter passwords or card details on it.'});
          if(/^\d{1,3}(\.\d{1,3}){3}$/.test(host)||host.indexOf(':')>=0) flags.push({s:'poor',t:'Uses an IP address, not a domain',m:'Real businesses use a proper domain name. A raw IP address is a classic phishing sign.'});
          if(u.username||(raw.split('#')[0]||'').replace(/^[a-z]+:\/\//i,'').indexOf('@')>=0) flags.push({s:'poor',t:'Hides the real destination with &ldquo;@&rdquo;',m:'Anything before an @ in a web address is ignored by browsers &mdash; scammers use it to disguise where a link truly goes.'});
          if(/(^|\.)xn--/.test(host)) flags.push({s:'poor',t:'Uses disguised (&ldquo;punycode&rdquo;) characters',m:'The address contains encoded letters that can make a fake site look identical to a real one.'});
          if(SHORT.indexOf(host.replace(/^www\./,''))>=0) flags.push({s:'avg',t:'It&rsquo;s a shortened link',m:'Short links hide their true destination &mdash; you can&rsquo;t see where it actually leads, so take care.'});
          var labels=host.split('.'); if(labels.length>=5) flags.push({s:'avg',t:'A long chain of subdomains',m:'Lots of dots ('+esc(host)+') is often used to make a scam link look official.'});
          var tld=labels[labels.length-1]; if(BADTLD.indexOf(tld)>=0) flags.push({s:'avg',t:'Unusual domain ending (.'+esc(tld)+')',m:'This ending is used far more by scam and spam sites than legitimate ones. Not always bad &mdash; just take extra care.'});
          if(url.length>100) flags.push({s:'avg',t:'A very long web address',m:'Unusually long links can hide the real destination or heavy tracking.'});
          return {host:host, flags:flags, url:u.href};
        }
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var raw=input.value; if(!raw.trim()){ input.focus(); return; }
          var a=analyze(raw);
          if(!a){ elErr.innerHTML='That doesn&rsquo;t look like a valid web address. Paste the whole link, including the part before the first &ldquo;/&rdquo;.'; elErr.hidden=false; elRes.hidden=true; return; }
          elErr.hidden=true; elRes.hidden=true; elLoad.hidden=false; var btn=form.querySelector('.sc-go'); btn.disabled=true;
          var done=function(threat){ render(a,threat); elLoad.hidden=true; btn.disabled=false; };
          if(SB_ENDPOINT){ fetch(SB_ENDPOINT+(SB_ENDPOINT.indexOf('?')<0?'?':'&')+'url='+encodeURIComponent(a.url)).then(function(r){return r.json();}).then(function(d){ done(d&&d.threat||null); }).catch(function(){ done(null); }); }
          else { setTimeout(function(){ done(null); }, 250); }
        });
        function render(a, threat){
          var flags=a.flags, hasBad=false; for(var i=0;i<flags.length;i++){ if(flags[i].s==='poor'){ hasBad=true; break; } }
          var v;
          if(threat) v={g:'Known dangerous site',cls:'poor',m:'Google Safe Browsing lists this link as '+esc(String(threat).toLowerCase().replace(/_/g,' '))+'. Do not click it, and never enter any details.'};
          else if(hasBad) v={g:'Looks suspicious',cls:'poor',m:'This link shows warning signs scammers commonly use. Treat it with real caution &mdash; when in doubt, don&rsquo;t click.'};
          else if(flags.length) v={g:'A few warning signs',cls:'avg',m:'Nothing definite, but a couple of things are worth a second look before you click.'};
          else v={g:'No obvious red flags',cls:'good',m:'The address doesn&rsquo;t show the usual phishing tells &mdash; reassuring, but not a cast-iron guarantee. Only continue if you were expecting this link.'};
          root.querySelector('#sc-verdict').innerHTML='<div class="sc-verdict-box sc-'+v.cls+'"><p class="sc-verdict-dom">'+esc(a.host)+'</p><p class="sc-verdict-grade">'+v.g+'</p><p class="sc-verdict-msg">'+v.m+'</p></div>';
          var f='';
          if(flags.length){ f='<h3 class="sc-sub">What we spotted</h3>'; flags.forEach(function(c){ var icon=c.s==='poor'?'✗':'!'; f+='<div class="sc-flag sc-'+c.s+'"><div class="sc-flag-h"><span class="sc-flag-ico">'+icon+'</span><b>'+c.t+'</b></div><p>'+c.m+'</p></div>'; }); }
          else { f='<div class="sc-flag sc-good"><div class="sc-flag-h"><span class="sc-flag-ico">✓</span><b>No common phishing signs found</b></div><p>Secure connection, a normal domain, and no address-disguising tricks.</p></div>'; }
          root.querySelector('#sc-flags').innerHTML=f;
          elRes.hidden=false;
          try{ elRes.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){}
        }
      })();
      </script>
    </section>'''

# Shared password / passphrase generator (client-side, crypto.getRandomValues, no key) — /password-generator/
PWGEN_TOOL = r'''    <section class="section" aria-label="Password generator" id="pgtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE PASSWORD GENERATOR</p>
          <h2 class="section-title section-title--center" data-title>Make a strong password in one click<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Create a strong random password &mdash; or a memorable passphrase you can actually remember. Generated securely in your browser and <strong>never sent anywhere</strong>.</p>
        </div>
        <div id="pg" data-reveal>
          <div class="pg-out"><code id="pg-value">Click Generate&hellip;</code><button type="button" class="pg-copy" id="pg-copy">Copy</button></div>
          <div class="pg-bar-wrap"><div class="pg-bar" id="pg-bar"></div></div>
          <p class="pg-strlabel" id="pg-strlabel">&nbsp;</p>
          <div class="pg-tabs" role="tablist">
            <button type="button" data-mode="random" class="is-active" role="tab">Random password</button>
            <button type="button" data-mode="phrase" role="tab">Memorable passphrase</button>
            <button type="button" data-mode="own" role="tab">My own words</button>
          </div>
          <div class="pg-controls" id="pg-random">
            <div class="pg-field"><label>Length <output id="pg-len">16</output></label><input type="range" id="pg-len-r" min="8" max="40" value="16" aria-label="Password length"></div>
            <div class="pg-opts">
              <label><input type="checkbox" id="pg-upper" checked> Capitals A&ndash;Z</label>
              <label><input type="checkbox" id="pg-lower" checked> Letters a&ndash;z</label>
              <label><input type="checkbox" id="pg-num" checked> Numbers 0&ndash;9</label>
              <label><input type="checkbox" id="pg-sym" checked> Symbols !@#</label>
              <label><input type="checkbox" id="pg-ambig"> Avoid look-alikes (0/O, 1/l)</label>
            </div>
          </div>
          <div class="pg-controls" id="pg-phrase" hidden>
            <div class="pg-field"><label>Words <output id="pg-words">4</output></label><input type="range" id="pg-words-r" min="3" max="6" value="4" aria-label="Number of words"></div>
            <div class="pg-opts">
              <label><input type="checkbox" id="pg-cap" checked> Capitalise words</label>
              <label><input type="checkbox" id="pg-pnum" checked> Add a number</label>
              <label>Separator <select id="pg-sep"><option value="-">- (dash)</option><option value=".">. (dot)</option><option value="_">_ (underscore)</option><option value=" ">space</option></select></label>
            </div>
          </div>
          <div class="pg-controls" id="pg-own" hidden>
            <div class="pg-field"><label for="pg-own-in">Type two or three words you&rsquo;ll remember</label></div>
            <input type="text" id="pg-own-in" class="pg-own-in" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="80" placeholder="e.g. kettle harbour tango">
            <p class="pg-own-tip">Pick words that mean something to you but that nobody could guess: not your name, a pet, your street or a date. They stay on this page: nothing is sent.</p>
            <p class="pg-own-warn" id="pg-own-warn" hidden></p>
            <div class="pg-opts">
              <label><input type="checkbox" id="pg-oadd" checked> Add a random word to them (recommended)</label>
              <label><input type="checkbox" id="pg-omix" checked> Mix up the order</label>
              <label><input type="checkbox" id="pg-ocap" checked> Capitalise words</label>
              <label><input type="checkbox" id="pg-onum" checked> Add a number</label>
              <label><input type="checkbox" id="pg-osym"> Add a symbol (for sites that insist on one)</label>
              <label>Separator <select id="pg-osep"><option value="-">- (dash)</option><option value=".">. (dot)</option><option value="_">_ (underscore)</option><option value=" ">space</option></select></label>
            </div>
          </div>
          <div style="text-align:center;margin-top:1.2rem"><button type="button" class="button primary pg-go" id="pg-go">Generate</button></div>
          <p class="pg-hint">&#128274; Generated right here in your browser with secure randomness &mdash; never sent anywhere or stored.</p>
        </div>
        <div class="pg-fix">
          <h3>Too many passwords to remember?</h3>
          <p>That&rsquo;s exactly what a password manager is for &mdash; one strong password unlocks the rest, and it fills them in for you. We set them up for Dorset homes and businesses and show you how to use them, in plain English.</p>
          <div class="pg-fix-cta"><a class="button primary" href="/contact/">Get a password manager set up &#8594;</a><a class="button pg-ghost" href="/password-breach-checker/">Has yours been leaked?</a></div>
        </div>
      </div>
      <style>
      #pg{max-width:640px;margin:0 auto}
      #pg .pg-out{display:flex;gap:.5rem;align-items:stretch;background:rgba(0,0,0,.28);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:.5rem .5rem .5rem .9rem}
      #pg #pg-value{flex:1;min-width:0;display:flex;align-items:center;font-family:var(--font-mono,monospace);font-size:1.15rem;color:#fff;word-break:break-all;overflow-wrap:anywhere}
      #pg .pg-copy{white-space:nowrap;font:inherit;font-weight:600;padding:.6rem 1rem;border-radius:9px;border:1px solid var(--cyan,#37c2c2);background:transparent;color:var(--cyan,#37c2c2);cursor:pointer}
      #pg .pg-copy.done{background:#2ecc71;border-color:#2ecc71;color:#04161a}
      #pg .pg-bar-wrap{height:7px;border-radius:999px;background:rgba(255,255,255,.1);margin:.9rem 0 .3rem;overflow:hidden}
      #pg .pg-bar{height:100%;width:0;border-radius:999px;transition:width .3s,background .3s}
      #pg .pg-strlabel{text-align:right;font-size:.78rem;margin:0 0 1.2rem;min-height:1em;color:var(--muted,#9aa6c2)}
      #pg .pg-tabs{display:flex;gap:.4rem;margin-bottom:1.1rem}
      #pg .pg-tabs button{flex:1;font:inherit;font-weight:600;padding:.65rem;border-radius:11px;border:1px solid rgba(255,255,255,.12);background:transparent;color:inherit;cursor:pointer}
      #pg .pg-tabs button.is-active{background:var(--cyan,#37c2c2);color:#04161a;border-color:var(--cyan,#37c2c2)}
      #pg .pg-field label{display:flex;justify-content:space-between;font-size:.9rem;margin-bottom:.4rem}
      #pg .pg-field output{font-weight:700;color:var(--cyan,#37c2c2)}
      #pg input[type=range]{width:100%;accent-color:var(--cyan,#37c2c2);cursor:pointer;margin-bottom:1rem}
      #pg .pg-opts{display:flex;flex-direction:column;gap:.55rem;font-size:.92rem}
      #pg .pg-opts label{display:flex;align-items:center;gap:.5rem}
      #pg .pg-opts select{font:inherit;margin-left:auto;background:rgba(255,255,255,.06);color:inherit;border:1px solid rgba(255,255,255,.15);border-radius:7px;padding:.25rem .4rem}
      #pg .pg-opts input[type=checkbox]{accent-color:var(--cyan,#37c2c2);width:1.05rem;height:1.05rem}
      #pg .pg-own-in{display:block;width:100%;box-sizing:border-box;font:inherit;font-size:1.05rem;padding:.7rem .85rem;margin:0 0 .6rem;border-radius:10px;border:1px solid rgba(255,255,255,.22);background:rgba(0,0,0,.28);color:#fff}
      #pg .pg-own-in:focus{outline:2px solid var(--cyan,#37c2c2);outline-offset:1px}
      #pg .pg-own-tip{font-size:.85rem;line-height:1.5;color:var(--muted,#9aa6c2);margin:0 0 .8rem}
      #pg .pg-own-warn{font-size:.85rem;line-height:1.5;color:#f1c40f;margin:-.3rem 0 .8rem}
      #pg .pg-copy:disabled{opacity:.45;cursor:default}
      #pg .pg-hint{text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);margin:1rem 0 0;line-height:1.5}
      #pgtool .pg-fix{max-width:640px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #pgtool .pg-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #pgtool .pg-fix p{margin:0 auto 1.1rem;max-width:52ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #pgtool .pg-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #pgtool .pg-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      </style>
      <script>
      (function(){
        var root=document.getElementById('pg'); if(!root) return;
        var WORDS=['apple','amber','anchor','apron','arrow','autumn','badge','banana','basket','beacon','blossom','bottle','branch','breeze','bridge','bronze','bubble','button','cabin','cactus','candle','canyon','carbon','castle','cedar','cherry','circle','clover','cobalt','comet','copper','coral','cotton','cricket','crown','crystal','daisy','dolphin','dragon','ember','engine','falcon','feather','ginger','glacier','granite','harbour','hazel','helmet','hollow','ivory','jacket','jasmine','jungle','kettle','lagoon','lantern','lemon','lily','lobster','lotus','magnet','mango','maple','marble','meadow','melon','meteor','mirror','mocha','monsoon','mountain','mushroom','nectar','needle','oasis','ocean','olive','onyx','orbit','otter','oyster','palace','pebble','pepper','pigeon','pillow','pirate','planet','pocket','pumpkin','quartz','rabbit','raccoon','ranch','ribbon','river','rocket','saddle','salmon','sapphire','shadow','shrimp','silver','sparrow','spruce','squirrel','sunset','temple','thunder','tiger','timber','tulip','turtle','velvet','violet','walnut','willow','wombat','zephyr','badger','beaver','bison','buffalo','camel','cheetah','chipmunk','cobra','condor','cougar','coyote','crane','donkey','dragonfly','eagle','ferret','finch','flamingo','gazelle','gecko','gerbil','giraffe','goose','gorilla','hamster','hedgehog','heron','hippo','hornet','husky','iguana','impala','jackal','jaguar','kangaroo','kestrel','kitten','koala','ladybird','lemur','leopard','lion','lizard','llama','magpie','mallard','mammoth','manatee','meerkat','moose','moth','mouse','narwhal','newt','ocelot','octopus','ostrich','panda','panther','parrot','peacock','pelican','penguin','pheasant','piglet','pony','poodle','puffin','puma','python','quail','raven','reindeer','robin','rooster','seagull','seal','shark','sheep','skylark','sloth','snail','spider','squid','starling','stoat','stork','swallow','swan','tadpole','terrier','toucan','tortoise','trout','turkey','walrus','weasel','whale','wolf','wren','zebra','beagle','collie','spaniel','lamb','foal','bunny','duckling','hare','deer','stag','owlet','fawn','cygnet','hound','mink','vole','lynx','bear','moorhen','kingfisher','woodpecker','bluebird','blackbird','thrush','lapwing','curlew','plover','osprey','buzzard','almond','apricot','avocado','bagel','barley','basil','biscuit','blueberry','bread','brownie','butter','cabbage','cake','carrot','cashew','celery','cheese','chestnut','chilli','chutney','cinnamon','clementine','cocoa','coconut','coffee','cookie','crumpet','cucumber','cupcake','currant','custard','damson','doughnut','dumpling','fudge','garlic','grape','gravy','hazelnut','honey','hummus','jelly','kiwi','lentil','lettuce','lime','marmalade','meringue','muffin','mustard','noodle','nutmeg','oatcake','onion','orange','pancake','papaya','parsnip','pasta','pastry','peach','peanut','pear','pickle','pistachio','pizza','plum','popcorn','porridge','potato','pretzel','pudding','quiche','radish','raisin','raspberry','rhubarb','risotto','saffron','sage','satsuma','scone','sesame','shortbread','sorbet','spinach','sponge','sprout','strawberry','sugar','sultana','sundae','swede','syrup','tangerine','toffee','tomato','trifle','truffle','turnip','vanilla','waffle','yoghurt','crumble','flapjack','gingerbread','teacake','kipper','sardine','mackerel','haddock','scampi','crouton','pesto','paprika','oregano','thyme','mint','lavender','honeycomb','marzipan','nougat','praline','caramel','lemonade','espresso','latte','cobnut','gooseberry','blackberry','cranberry','bramley','pippin','russet','granola','omelette','crepe','brioche','ciabatta','baguette','bloomer','muesli','acorn','avalanche','bamboo','beach','birch','blizzard','boulder','bramble','brook','buttercup','cascade','cloud','coast','cove','crater','creek','dawn','desert','drizzle','dune','dusk','earth','eclipse','estuary','fern','fjord','flower','forest','frost','galaxy','geyser','glade','gorge','grass','gravel','heather','hedge','hill','holly','horizon','iceberg','island','lake','larch','lava','leaf','lichen','magnolia','marsh','mist','moon','moss','nebula','orchard','orchid','petal','pine','pollen','pond','poppy','prairie','rain','rainbow','reef','ridge','rose','sand','sapling','savanna','shore','snow','snowdrop','spring','star','storm','stream','summer','sunrise','sunflower','thistle','tide','tundra','twig','valley','volcano','waterfall','wave','wind','winter','woodland','bluebell','primrose','foxglove','daffodil','crocus','bracken','heath','moorland','cliff','headland','rockpool','seashell','driftwood','starfish','tornado','hailstone','puddle','rainfall','sunbeam','moonlight','starlight','snowflake','icicle','meadowsweet','hawthorn','rowan','alder','aspen','poplar','sycamore','beech','elder','juniper','laurel','myrtle','cypress','redwood','seaweed','riverbank','waterlily','harebell','cowslip','clifftop','sandbank','shingle','armchair','atlas','backpack','balloon','banner','barrel','bell','bench','bicycle','blanket','bookcase','bracelet','brick','broom','bucket','buckle','cabinet','camera','canoe','canvas','carpet','chair','chalk','chimney','clock','compass','cushion','crayon','cupboard','curtain','desk','diamond','doorbell','drum','easel','envelope','fiddle','flag','flute','fountain','frame','funnel','garden','gate','glove','goblet','guitar','hammer','hammock','harp','hourglass','jigsaw','kite','ladder','lamp','locket','medal','mitten','napkin','necklace','notebook','paddle','paintbrush','parasol','pencil','piano','pinwheel','plate','postcard','pottery','puppet','quilt','radio','rucksack','ruler','sail','satchel','scarf','scissors','shovel','sledge','slipper','spoon','stamp','statue','suitcase','sweater','teapot','telescope','tent','thimble','ticket','toaster','torch','towel','trumpet','tuba','umbrella','vase','violin','wagon','wallet','whistle','windmill','teacup','saucer','trowel','wheelbarrow','rowboat','ferry','tram','train','tractor','scooter','skateboard','snowboard','surfboard','yacht','raft','glider','airship','carousel','lighthouse','cottage','bungalow','barn','chalet','igloo','pavilion','pier','tower','tunnel','market','museum','library','theatre','vineyard','bandstand','boathouse','treehouse','greenhouse','beehive','birdhouse','dovecote','haystack','signpost','postbox','phonebox','doorstep','porch','attic','cellar','pantry','larder','hallway','staircase','banister','skylight','bold','brave','bright','brisk','calm','cheerful','clever','cosy','crimson','crisp','curly','dapper','eager','emerald','fancy','fluffy','frosty','gentle','giant','glossy','golden','graceful','happy','humble','jolly','jumbo','keen','kind','lively','lucky','lunar','mellow','merry','mighty','misty','modest','nimble','noble','pastel','patient','plucky','polar','proud','purple','quick','quiet','radiant','rapid','rosy','royal','ruby','rustic','sandy','scarlet','shiny','silky','smooth','snug','solar','sparkly','speedy','spicy','steady','sturdy','sunny','swift','tidy','tiny','toasty','tranquil','vivid','warm','wise','witty','woolly','zesty','indigo','jade','lilac','maroon','mauve','navy','ochre','pearl','teal','topaz','turquoise','umber','beige','cheery','chirpy','dainty','fearless','friendly','gleaming','glowing','hearty','honest','hopeful','joyful','loyal','peaceful','perky','playful','plump','precious','rugged','sleepy','sparkling','spotty','stripy','sunlit','tender','thrifty','trusty','upbeat','vibrant','wavy','whimsical','wiggly','zippy','amble','bounce','build','carry','chase','climb','dance','dash','dive','doodle','drift','explore','fetch','float','giggle','glide','gallop','juggle','jump','knit','laugh','leap','march','mend','munch','nibble','paint','plant','potter','ramble','roam','scribble','sing','skate','skip','slide','splash','sprint','stroll','swim','swing','tiptoe','travel','tumble','twirl','wander','wiggle','yodel','bake','brew','cycle','hike','sketch','snooze','stretch','wobble','zoom','whittle','polish','gather','harvest','picnic','rummage','scamper','shuffle','sparkle','stomp','toddle','twinkle','waltz','whizz','yawn','adventure','anthem','ballad','banjo','bingo','cartoon','carnival','chorus','circus','concert','festival','fiesta','football','harmony','holiday','jubilee','legend','lullaby','marathon','melody','mystery','poem','puzzle','rhythm','riddle','rugby','safari','sonnet','story','symphony','tennis','treasure','trophy','voyage','whisper','wizard','knight','unicorn','phoenix','goblin','robot','astronaut','captain','sailor','farmer','baker','painter','poet','explorer','inventor','juggler','gardener','dancer','drummer','pilot','ranger','scholar','chef','cobbler','tailor','weaver','thatcher','blacksmith','shepherd','ferryman','lifeguard','postman','milkman','beekeeper','boatman','cricketer','bowler','skipper','referee','goalie','snooker','darts','croquet','badminton','netball','hockey','rounders','archery','fencing','rowing','sailing','gliding','kayak','marquee','bunting','sandcastle','seaside','promenade','boardwalk','deckchair','windbreak','cream','lolly','sherbet','bonbon','humbug','liquorice'];
        var mode='random';
        var val=root.querySelector('#pg-value'), copy=root.querySelector('#pg-copy'), bar=root.querySelector('#pg-bar'), strlabel=root.querySelector('#pg-strlabel');
        var lenR=root.querySelector('#pg-len-r'), lenO=root.querySelector('#pg-len'), wordsR=root.querySelector('#pg-words-r'), wordsO=root.querySelector('#pg-words');
        function q(id){ return root.querySelector(id); }
        function secRand(max){ var a=new Uint32Array(1); var lim=Math.floor(4294967296/max)*max; do{ crypto.getRandomValues(a); }while(a[0]>=lim); return a[0]%max; }
        root.querySelectorAll('.pg-tabs button').forEach(function(b){ b.onclick=function(){ mode=b.getAttribute('data-mode'); root.querySelectorAll('.pg-tabs button').forEach(function(x){x.classList.toggle('is-active',x===b);}); q('#pg-random').hidden=(mode!=='random'); q('#pg-phrase').hidden=(mode!=='phrase'); q('#pg-own').hidden=(mode!=='own'); if(mode==='own') newOwn(); generate(); }; });
        lenR.addEventListener('input',function(){ lenO.textContent=lenR.value; generate(); });
        wordsR.addEventListener('input',function(){ wordsO.textContent=wordsR.value; generate(); });
        root.querySelectorAll('#pg-random input, #pg-phrase input, #pg-phrase select, #pg-own input[type=checkbox], #pg-own select').forEach(function(el){ el.addEventListener('change',generate); });
        q('#pg-own-in').addEventListener('input',generate);
        function genRandom(){
          var U='ABCDEFGHIJKLMNOPQRSTUVWXYZ',L='abcdefghijklmnopqrstuvwxyz',N='0123456789',S='!@#$%^&*-_=+?';
          if(q('#pg-ambig').checked){ U=U.replace(/[IO]/g,''); L=L.replace(/[lo]/g,''); N=N.replace(/[01]/g,''); }
          var sets=[]; if(q('#pg-upper').checked)sets.push(U); if(q('#pg-lower').checked)sets.push(L); if(q('#pg-num').checked)sets.push(N); if(q('#pg-sym').checked)sets.push(S);
          if(!sets.length){ sets.push(L); }
          var all=sets.join(''), len=+lenR.value, out=[];
          sets.forEach(function(s){ out.push(s.charAt(secRand(s.length))); });
          while(out.length<len) out.push(all.charAt(secRand(all.length)));
          for(var i=out.length-1;i>0;i--){ var j=secRand(i+1); var t=out[i]; out[i]=out[j]; out[j]=t; }
          return {v:out.join(''), bits:Math.round(len*Math.log(all.length)/Math.log(2))};
        }
        function genPhrase(){
          var n=+wordsR.value, sep=q('#pg-sep').value, cap=q('#pg-cap').checked, out=[];
          for(var i=0;i<n;i++){ var w=WORDS[secRand(WORDS.length)]; if(cap) w=w.charAt(0).toUpperCase()+w.slice(1); out.push(w); }
          var s=out.join(sep), bits=Math.round(n*Math.log(WORDS.length)/Math.log(2));
          if(q('#pg-pnum').checked){ s+=sep+(secRand(90)+10); bits+=6; }
          return {v:s, bits:bits};
        }
        var own=null;
        function newOwn(){ own={w:WORDS[secRand(WORDS.length)], pos:secRand(1000), keys:[secRand(1000),secRand(1000),secRand(1000),secRand(1000),secRand(1000),secRand(1000)], n:secRand(90)+10, s:'!?#*+='.charAt(secRand(6))}; }
        function genOwn(){
          if(!own) newOwn();
          var raw=(q('#pg-own-in').value||'').toLowerCase().match(/[a-z0-9\u00e0-\u00ff]+/g)||[];
          raw=raw.slice(0,5);
          var warn=q('#pg-own-warn'), msg='';
          if(raw.some(function(w){ return /^\d+$/.test(w)||w.length<4; })) msg='Short words, years and numbers are easy to guess: swap them for longer words.';
          warn.textContent=msg; warn.hidden=!msg;
          if(raw.length<2) return {v:'', bits:0, empty:'Type two or three of your own words below'};
          var words=raw.slice(), bits=raw.length*10;
          if(q('#pg-oadd').checked){ words.splice(own.pos%(words.length+1),0,own.w); bits+=Math.log(WORDS.length)/Math.log(2); }
          if(q('#pg-omix').checked){ words=words.map(function(w,i){ return [own.keys[i%6]+i/10,w]; }).sort(function(a,b){ return a[0]-b[0]; }).map(function(x){ return x[1]; }); }
          if(q('#pg-ocap').checked) words=words.map(function(w){ return w.charAt(0).toUpperCase()+w.slice(1); });
          var sep=q('#pg-osep').value, out=words.join(sep);
          if(q('#pg-onum').checked){ out+=sep+own.n; bits+=6.5; }
          if(q('#pg-osym').checked){ out+=own.s; bits+=2.6; }
          return {v:out, bits:Math.round(bits)};
        }
        function showStrength(bits){
          var pct=Math.max(6,Math.min(100,Math.round(bits/1.28))), col, lab;
          if(bits<40){ col='#e74c3c'; lab='Weak'; } else if(bits<60){ col='#f1c40f'; lab='Fair'; } else if(bits<80){ col='#2ecc71'; lab='Strong'; } else { col='#2ecc71'; lab='Excellent'; }
          bar.style.width=pct+'%'; bar.style.background=col; strlabel.textContent=lab+' &middot; ~'+bits+' bits'; strlabel.innerHTML=lab+' &middot; ~'+bits+' bits of entropy';
        }
        function generate(){ var r=mode==='random'?genRandom():(mode==='phrase'?genPhrase():genOwn()); copy.textContent='Copy'; copy.classList.remove('done');
          if(!r.v){ val.textContent=r.empty; copy.disabled=true; bar.style.width='0'; strlabel.innerHTML='&nbsp;'; return; }
          copy.disabled=false; val.textContent=r.v; showStrength(r.bits); }
        copy.addEventListener('click',function(){ var t=val.textContent; function ok(){ copy.textContent='Copied!'; copy.classList.add('done'); setTimeout(function(){ copy.textContent='Copy'; copy.classList.remove('done'); },1600); }
          if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(t).then(ok).catch(function(){}); } else { var ta=document.createElement('textarea'); ta.value=t; document.body.appendChild(ta); ta.select(); try{document.execCommand('copy'); ok();}catch(e){} document.body.removeChild(ta); } });
        q('#pg-go').addEventListener('click',function(){ if(mode==='own') newOwn(); generate(); });
        generate();
      })();
      </script>
    </section>'''

# Shared Wi-Fi QR code generator (client-side QR render, password never leaves the browser) — /wifi-qr-code-generator/
WIFIQR_TOOL = r'''    <section class="section" aria-label="Wi-Fi QR code generator" id="wqtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE WI-FI QR CODE</p>
          <h2 class="section-title section-title--center" data-title>Let guests join your Wi-Fi with a scan<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Make a QR code your guests scan to connect instantly &mdash; no more reading out the password. Perfect for cafés, offices, holiday lets and homes. <strong>Your password never leaves your browser.</strong></p>
        </div>
        <div id="wq" data-reveal>
          <div class="wq-grid">
            <form class="wq-form" id="wq-form" novalidate>
              <label class="wq-f"><span>Wi-Fi network name (SSID)</span><input id="wq-ssid" autocomplete="off" spellcheck="false" placeholder="e.g. 365 Techies Guest" required></label>
              <label class="wq-f" id="wq-pwrap"><span>Wi-Fi password</span><input id="wq-pass" type="text" autocomplete="off" spellcheck="false" placeholder="Your Wi-Fi password"></label>
              <label class="wq-f"><span>Security</span><select id="wq-sec"><option value="WPA">WPA / WPA2 / WPA3 (most common)</option><option value="WEP">WEP (older networks)</option><option value="nopass">None (open network)</option></select></label>
              <label class="wq-check"><input type="checkbox" id="wq-hidden"> This is a hidden network</label>
              <button type="submit" class="button primary wq-go">Create QR code</button>
            </form>
            <div class="wq-out">
              <div class="wq-placeholder" id="wq-ph">Your QR code will appear here &#128241;</div>
              <div class="wq-card" id="wq-card" hidden>
                <div class="wq-qr" id="wq-qr"></div>
                <p class="wq-scan">Scan to join Wi-Fi</p>
                <p class="wq-ssid" id="wq-ssidlabel"></p>
              </div>
              <button type="button" class="button wq-dl" id="wq-dl" hidden>Download as image &#8595;</button>
            </div>
          </div>
          <p class="wq-hint">&#128274; Made entirely in your browser &mdash; your Wi-Fi password is never sent anywhere or stored. Download it, print it, and pop it on the wall.</p>
        </div>
        <div class="wq-fix">
          <h3>Sorting out guest Wi-Fi for a business?</h3>
          <p>We set up fast, secure guest networks (kept separate from your business systems), fix Wi-Fi black-spots with mesh, and make it all just work &mdash; for cafés, offices and holiday lets across Dorset.</p>
          <div class="wq-fix-cta"><a class="button primary" href="/contact/">Get better Wi-Fi &#8594;</a><a class="button wq-ghost" href="/wifi-support/">Wi-Fi support</a></div>
        </div>
      </div>
      <style>
      #wq{max-width:820px;margin:0 auto}
      #wq .wq-grid{display:grid;grid-template-columns:1fr 1fr;gap:1.6rem;align-items:start}
      #wq .wq-form{display:flex;flex-direction:column;gap:.9rem}
      #wq .wq-f{display:flex;flex-direction:column;gap:.35rem;font-size:.88rem}
      #wq .wq-f input,#wq .wq-f select{font:inherit;padding:.75rem .9rem;border-radius:10px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit}
      #wq .wq-f input:focus,#wq .wq-f select:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #wq .wq-check{display:flex;align-items:center;gap:.5rem;font-size:.88rem}
      #wq .wq-check input{accent-color:var(--cyan,#37c2c2);width:1.05rem;height:1.05rem}
      #wq .wq-go{margin-top:.3rem}
      #wq .wq-out{display:flex;flex-direction:column;align-items:center;gap:1rem;justify-content:center;min-height:220px}
      #wq .wq-placeholder{color:var(--muted,#9aa6c2);font-size:.9rem;text-align:center;border:1px dashed rgba(255,255,255,.18);border-radius:14px;padding:2.5rem 1rem;width:100%}
      #wq .wq-card{background:#fff;border-radius:16px;padding:1.1rem 1.1rem 1.3rem;text-align:center;max-width:260px}
      #wq .wq-qr svg{display:block;width:100%;height:auto;border-radius:8px}
      #wq .wq-scan{margin:.7rem 0 .1rem;font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;color:#5a6b86}
      #wq .wq-ssid{margin:0;font-weight:700;color:#070d22;word-break:break-word}
      #wq .wq-dl{background:transparent;border:1px solid var(--cyan,#37c2c2);color:var(--cyan,#37c2c2)}
      #wq .wq-hint{text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);margin:1.2rem 0 0;line-height:1.5}
      #wqtool .wq-fix{max-width:820px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #wqtool .wq-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #wqtool .wq-fix p{margin:0 auto 1.1rem;max-width:54ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #wqtool .wq-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #wqtool .wq-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      @media(max-width:640px){#wq .wq-grid{grid-template-columns:1fr}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('wq'); if(!root) return;
        var LIB='/js/vendor/qrcode-generator-1.4.4-qrcode.js?v=1', libp=null;
        var form=root.querySelector('#wq-form'), ssid=root.querySelector('#wq-ssid'), pass=root.querySelector('#wq-pass'), sec=root.querySelector('#wq-sec'), hid=root.querySelector('#wq-hidden'), pwrap=root.querySelector('#wq-pwrap');
        var ph=root.querySelector('#wq-ph'), card=root.querySelector('#wq-card'), qrbox=root.querySelector('#wq-qr'), ssidlabel=root.querySelector('#wq-ssidlabel'), dl=root.querySelector('#wq-dl');
        sec.addEventListener('change',function(){ pwrap.style.display = sec.value==='nopass'?'none':''; });
        function ensureLib(){ if(window.qrcode) return Promise.resolve(); if(libp) return libp; libp=new Promise(function(res,rej){ var s=document.createElement('script'); s.src=LIB; s.onload=res; s.onerror=rej; document.head.appendChild(s); }); return libp; }
        function escw(s){ return String(s).replace(/([\\;,":])/g,'\\$1'); }
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var name=ssid.value.trim(); if(!name){ ssid.focus(); return; }
          var t=sec.value, str='WIFI:T:'+t+';S:'+escw(name)+';';
          if(t!=='nopass') str+='P:'+escw(pass.value)+';';
          if(hid.checked) str+='H:true;';
          str+=';';
          var btn=form.querySelector('.wq-go'); btn.disabled=true;
          ensureLib().then(function(){
            var qr=window.qrcode(0,'M'); qr.addData(str); qr.make();
            var n=qr.getModuleCount(), cell=8, m=4, size=(n+m*2)*cell;
            var sv='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+size+' '+size+'" role="img" aria-label="Wi-Fi QR code"><rect width="'+size+'" height="'+size+'" fill="#ffffff"/>';
            for(var r=0;r<n;r++){ for(var c=0;c<n;c++){ if(qr.isDark(r,c)) sv+='<rect x="'+((c+m)*cell)+'" y="'+((r+m)*cell)+'" width="'+cell+'" height="'+cell+'" fill="#070d22"/>'; } }
            sv+='</svg>';
            qrbox.innerHTML=sv; ssidlabel.textContent=name; ph.hidden=true; card.hidden=false; dl.hidden=false; btn.disabled=false;
          }).catch(function(){ ph.textContent='Couldn’t load the QR generator — please check your connection and try again.'; btn.disabled=false; });
        });
        dl.addEventListener('click',function(){
          var svg=qrbox.querySelector('svg'); if(!svg) return;
          var xml=new XMLSerializer().serializeToString(svg);
          var img=new Image();
          img.onload=function(){ var cv=document.createElement('canvas'); cv.width=640; cv.height=640; var ctx=cv.getContext('2d'); ctx.fillStyle='#fff'; ctx.fillRect(0,0,640,640); ctx.drawImage(img,0,0,640,640); var a=document.createElement('a'); a.download='wifi-qr-code.png'; a.href=cv.toDataURL('image/png'); a.click(); };
          img.src='data:image/svg+xml;base64,'+btoa(unescape(encodeURIComponent(xml)));
        });
      })();
      </script>
    </section>'''

# Shared DNS / domain lookup (Google DNS-over-HTTPS, no key) — /dns-lookup/
DNS_TOOL = r'''    <section class="section" aria-label="DNS lookup" id="dnstool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE DNS LOOKUP</p>
          <h2 class="section-title section-title--center" data-title>Look up any domain&rsquo;s DNS records<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>See the DNS records behind any domain &mdash; the settings that point your website and email to the right place. Handy for checking your own setup, or troubleshooting.</p>
        </div>
        <div id="dns" data-reveal>
          <form class="dns-form" id="dns-form" novalidate>
            <input type="text" id="dns-domain" inputmode="url" autocomplete="off" spellcheck="false" placeholder="yourdomain.co.uk" aria-label="Domain to look up" required>
            <button type="submit" class="button primary dns-go">Look up records</button>
          </form>
          <p class="dns-hint">Reads the public DNS records for any domain, live &mdash; nothing is stored.</p>
          <div class="dns-loading" id="dns-loading" hidden><div class="dns-spinner" aria-hidden="true"></div><p>Looking up DNS records&hellip;</p></div>
          <div class="dns-error" id="dns-error" hidden></div>
          <div class="dns-results" id="dns-results" hidden>
            <p class="dns-for">Records for <span id="dns-dom"></span></p>
            <div id="dns-cards"></div>
          </div>
        </div>
        <div class="dns-fix">
          <h3>Website or email pointing to the wrong place?</h3>
          <p>DNS is the plumbing behind your website and email &mdash; and it&rsquo;s easy to get wrong. We set up domains, move websites, sort business email and fix DNS problems for homes and businesses across Dorset.</p>
          <div class="dns-fix-cta"><a class="button primary" href="/contact/">Get DNS &amp; domain help &#8594;</a><a class="button dns-ghost" href="/email-security-checker/">Check your email security</a></div>
        </div>
      </div>
      <style>
      #dns{max-width:720px;margin:0 auto}
      #dns .dns-form{display:flex;gap:.6rem;flex-wrap:wrap;align-items:stretch}
      #dns #dns-domain{flex:1 1 240px;min-width:0;padding:.95rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #dns #dns-domain:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #dns .dns-go{white-space:nowrap}
      #dns .dns-hint{font-size:.78rem;color:var(--muted,#9aa6c2);margin:.6rem 0 0}
      #dns .dns-loading{text-align:center;padding:2rem 1rem}
      #dns .dns-spinner{width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:dns-spin 1s linear infinite}
      @keyframes dns-spin{to{transform:rotate(360deg)}}
      #dns .dns-error{margin-top:1.3rem;padding:1rem 1.2rem;border-radius:12px;border:1px solid rgba(231,76,60,.45);background:rgba(231,76,60,.1);font-size:.92rem}
      #dns .dns-results{margin-top:1.8rem}
      #dns .dns-for{text-align:center;color:var(--muted,#9aa6c2);font-size:.9rem;margin:0 0 1.2rem}
      #dns .dns-for span{color:var(--cyan,#37c2c2);font-weight:700;word-break:break-all}
      #dns .dns-card{padding:.9rem 1.1rem;border-radius:12px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1);margin-bottom:.7rem}
      #dns .dns-k{margin:0 0 .5rem;font-size:.82rem;font-weight:700;color:#fff}
      #dns .dns-k span{font-family:var(--font-mono,monospace);font-size:.7rem;color:var(--cyan,#37c2c2);border:1px solid rgba(55,194,194,.4);border-radius:5px;padding:.05rem .35rem;margin-left:.4rem}
      #dns .dns-card ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.35rem}
      #dns .dns-card li{font-family:var(--font-mono,monospace);font-size:.82rem;color:var(--faint,#9fb5d3);word-break:break-all;background:rgba(0,0,0,.22);padding:.4rem .6rem;border-radius:7px}
      #dns .dns-none{margin:0;font-size:.82rem;color:var(--muted,#9aa6c2);opacity:.75}
      #dnstool .dns-fix{max-width:720px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #dnstool .dns-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #dnstool .dns-fix p{margin:0 auto 1.1rem;max-width:54ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #dnstool .dns-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #dnstool .dns-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      @media(max-width:560px){#dns .dns-go{flex:1 1 100%}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('dns'); if(!root) return;
        var form=root.querySelector('#dns-form'), input=root.querySelector('#dns-domain');
        var load=root.querySelector('#dns-loading'), err=root.querySelector('#dns-error'), res=root.querySelector('#dns-results'), cards=root.querySelector('#dns-cards'), domEl=root.querySelector('#dns-dom');
        var TMAP={A:1,AAAA:28,CNAME:5,MX:15,NS:2,TXT:16};
        var LIST=[['A','Website server (IPv4)'],['AAAA','Website server (IPv6)'],['CNAME','Alias (CNAME)'],['MX','Mail servers'],['NS','Nameservers'],['TXT','TXT records (SPF, verification…)']];
        function esc(s){var d=document.createElement('div');d.textContent=(s==null?'':s);return d.innerHTML;}
        function norm(v){ v=(v||'').trim().toLowerCase().replace(/^https?:\/\//,'').replace(/^www\./,'').replace(/[\/?#].*$/,'').replace(/\s+/g,''); if(v.indexOf('@')>=0) v=v.split('@').pop(); return v; }
        function lookup(name,type){ return fetch('https://dns.google/resolve?name='+encodeURIComponent(name)+'&type='+type).then(function(r){return r.json();}).then(function(d){ var num=TMAP[type]; return (d.Answer||[]).filter(function(a){return a.type===num;}).map(function(a){ return String(a.data).replace(/^"|"$/g,'').replace(/"\s+"/g,''); }); }).catch(function(){ return []; }); }
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var d=norm(input.value); if(!d||d.indexOf('.')<0){ input.focus(); return; }
          res.hidden=true; err.hidden=true; load.hidden=false; var btn=form.querySelector('.dns-go'); btn.disabled=true;
          Promise.all(LIST.map(function(t){ return lookup(d,t[0]).then(function(v){ return {code:t[0],label:t[1],vals:v}; }); })).then(function(rows){
            load.hidden=true; btn.disabled=false;
            if(!rows.some(function(r){return r.vals.length;})){ err.innerHTML='No DNS records found for that domain &mdash; check the spelling and try again.'; err.hidden=false; res.hidden=true; return; }
            domEl.textContent=d;
            var h=''; rows.forEach(function(r){ h+='<div class="dns-card"><p class="dns-k">'+r.label+' <span>'+r.code+'</span></p>'; if(r.vals.length){ h+='<ul>'; r.vals.forEach(function(v){ h+='<li>'+esc(v)+'</li>'; }); h+='</ul>'; } else h+='<p class="dns-none">None found</p>'; h+='</div>'; });
            cards.innerHTML=h; res.hidden=false;
            try{ res.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){}
          }).catch(function(){ load.hidden=true; btn.disabled=false; err.innerHTML='We couldn&rsquo;t reach the DNS service just now &mdash; please try again in a moment.'; err.hidden=false; });
        });
      })();
      </script>
    </section>'''

# ---- Central free-tools registry + contextual strip -------------------------
# One source of truth for every interactive tool: key -> (name, href, blurb).
# Used by the /free-tools/ hub and by tools_strip() cross-links on service pages.
TOOLS = {
  "website":      ("Website Checker", "/website-checker/", "Test any site&rsquo;s speed, SEO, security &amp; mobile-friendliness with Google&rsquo;s Lighthouse engine."),
  "emailsec":     ("Email Security Checker", "/email-security-checker/", "Could scammers spoof your email? Check your SPF, DKIM &amp; DMARC in seconds."),
  "breach":       ("Password Breach Checker", "/password-breach-checker/", "Has your password leaked? Check privately against over a billion leaked passwords."),
  "pwgen":        ("Password Generator", "/password-generator/", "Create a strong random password or a memorable passphrase in one click."),
  "pwstrength":   ("Password Strength Checker", "/password-strength-checker/", "Test a password&rsquo;s strength privately, right in your browser."),
  "privacy":      ("Privacy Checker", "/what-websites-know/", "See exactly what any website can learn about you the moment you land on it."),
  "scamlink":     ("Link Safety Checker", "/link-safety-checker/", "Got a dodgy-looking link in a text or email? Paste it to spot the phishing signs &mdash; safely."),
  "scamquiz":     ("Spot the Scam Quiz", "/spot-the-scam/", "Can you tell a scam from the real thing? Take the free 6-round quiz."),
  "speed":        ("Live Broadband Speed Test", "/broadband-speed-checker/", "Measure your real download, upload and ping right now on a live animated gauge."),
  "wifisig":      ("365 WiFi Optimizer", "/wifi-signal-test/", "Walk around your home and watch the signal get stronger or weaker live &mdash; find your best spot, then get honest advice."),
  "vanmap":       ("Campervan Signal Map", "/van-signal-map/", "Real 4G/5G speeds our own campervan measured around Bournemouth &mdash; and the spots that tested fastest for working on the road."),
  "fuel":         ("UK Fuel Prices", "/fuel-prices/", "The cheapest petrol and diesel near you from every UK forecourt, which supermarket is cheapest today, and whether prices are going up or down."),
  "livemap":      ("Bournemouth Live Map", "/bournemouth/live-map/", "Live buses, traffic and road closures, flood warnings and today&rsquo;s sea water status for every beach, on one free map of Bournemouth, Christchurch and Poole &mdash; the 3D city loads on request."),
  "sigcheck":     ("Mobile Signal Check", "/mobile-signal-check/", "Test your phone&rsquo;s mobile data right where you&rsquo;re standing and see how it compares with other readings from your area."),
  "wifiqr":       ("Wi-Fi QR Code Generator", "/wifi-qr-code-generator/", "Make a QR code guests scan to join your Wi-Fi &mdash; no typing the password."),
  "qrgen":        ("QR Code Generator", "/qr-code-generator/", "Turn any link, text, email or phone number into a scannable QR code &mdash; download &amp; print."),
  "emailsig":     ("Email Signature Generator", "/email-signature-generator/", "Create a professional email signature in one minute &mdash; live preview, copy straight into Outlook or Gmail."),
  "ssl":          ("SSL Certificate Checker", "/ssl-checker/", "Is your website&rsquo;s padlock healthy? Check any SSL certificate &mdash; and when it expires."),
  "domainexp":    ("Domain Expiry Checker", "/domain-expiry-checker/", "When does your domain expire? Check the official registry record before you lose it."),
  "solarcalc":    ("Battery &amp; Solar Calculator", "/solar-battery-calculator/", "Campervan, boat or off-grid? Tick what you run and get an honest battery &amp; solar panel sizing."),
  "avtest":       ("Webcam &amp; Mic Test", "/webcam-mic-test/", "Video call in ten minutes? Test your camera, microphone and speakers &mdash; privately, on your device."),
  "kbtest":       ("Keyboard &amp; Mouse Test", "/keyboard-test/", "Press every key and watch it light up &mdash; see which keys and mouse buttons don&rsquo;t work."),
  "spktest":      ("Speaker &amp; Headphone Test", "/speaker-and-headphone-test/", "Play a sound on the left, the right and both &mdash; find out which side isn&rsquo;t working, and why."),
  "rrtest":       ("Refresh Rate Test", "/refresh-rate-test/", "What Hz is your screen really running at? Check a 144 Hz monitor isn&rsquo;t stuck at 60."),
  "deadpixel":    ("Dead Pixel Test", "/dead-pixel-test/", "Fill your screen with one colour at a time to spot dead or stuck pixels, light bleed and banding."),
  "vtimer":       ("Visual Timer", "/visual-timer/", "A coloured circle that shrinks as time runs out &mdash; full screen, for homework, focus and cooking."),
  "dclock":       ("Dementia Clock", "/dementia-clock/", "A free day and date clock in big, clear words &mdash; full screen on a spare laptop, a tablet or a care home&rsquo;s wall screen."),
  "vbuilder":     ("Victron System Builder", "/victron-system-builder/", "Four questions &#8594; a complete, honestly-sized Victron kit list with links to buy every part."),
  "pcbuild":      ("Custom PC Builder", "/custom-pc-builder/", "Your budget, split the way experienced builders do it &mdash; what to spend per part, and live links to buy."),
  "dns":          ("DNS Lookup", "/dns-lookup/", "Check any domain&rsquo;s A, MX, NS &amp; TXT records &mdash; the settings behind your website and email."),
  "pcruncost":    ("PC Running Cost Calculator", "/how-much-does-it-cost-to-run-a-pc-uk/", "What your PC or gaming PC costs to run at today&rsquo;s UK electricity price cap &mdash; an hour, a day, a month and a year."),
  "pcbench":      ("PC Benchmark", "/pc-benchmark/", "How fast is your computer, really? Six live tests &mdash; CPU, encryption, memory, graphics &amp; storage &mdash; with a score you can share."),
  "healthcheck":  ("IT Health Check Tool", "/it-health-check-tool/", "Get an instant IT &amp; security score out of 100, plus a plain-English action plan."),
  "pcmapp":       ("365 PC Manager app", "/free-pc-health-check/", "365 PC Manager &mdash; our free little Windows app. An honest PC health check &mdash; health score, one-tap boost, no fake errors &mdash; from real local techies. <strong>Digitally signed</strong>, it installs in a couple of clicks and uninstalls just as easily."),
  "tpdfapp":      ("Techies PDF app", "/techies-pdf/", "Techies PDF &mdash; our free Windows PDF program. Fill in and sign forms, join, shrink and rearrange PDFs and turn photos into a PDF, all on your own PC: nothing is uploaded. <strong>Digitally signed</strong>."),   # 18 Oct 2026
  "tmoveapp":     ("Techies Move app", "/techies-move/", "Techies Move &mdash; our free Windows program for moving to a new PC. Copies your photos, documents, favourites and Outlook files across on a USB stick, says what size of stick you need, then keeps it as your backup. <strong>Digitally signed</strong>."),   # 22 Oct 2026
  "t1app":        ("Techies One app", "/techies-one-mail/", "Techies One &mdash; our free Windows program for email, photos, letters and sums, with plain-English scam warnings. <strong>Digitally signed</strong>."),   # 24 Oct 2026 (Microsoft Store strip on /free-tools/)
  "faultcheck":   ("Computer Fault Checker", "/computer-fault-checker/", "Tell us what&rsquo;s playing up and get the likely cause and best next step."),
  "repairreplace":("Repair or Replace?", "/repair-or-replace-advisor/", "Answer four questions for an honest verdict on your ageing computer."),
  "w10":          ("Windows 10 End of Life", "/windows-10-end-of-life/", "Support has ended &mdash; find out in 30 seconds if you&rsquo;re affected, and your options."),
  "costcalc":     ("Cost Calculator", "/cost-calculator/", "Build your plan with live sliders and see your monthly IT support cost as you go."),
  "planfinder":   ("Plan Finder", "/plan-finder/", "Answer three quick questions and we&rsquo;ll recommend the right plan for you."),
  "quickquote":   ("Quick Quote", "/quick-quote/", "Get a free, no-obligation quote or cost comparison in under a minute."),
  "downtime":     ("Downtime Cost Calculator", "/downtime-cost-calculator/", "See what IT downtime could really be costing your business &mdash; from your own numbers."),
  "m365picker":   ("Which Microsoft 365 Plan?", "/which-microsoft-365-plan/", "Personal, Family or Business? Find the right licence in 30 seconds."),
  "coverage":     ("Coverage Checker", "/coverage-checker/", "Pop in your postcode to see if we cover your area for on-site visits."),
  "broadbandcheck":("Broadband Switch Checker", "/broadband-checker/", "Could you get faster broadband for less? See what your line can really do."),
  "whatlose":     ("What Would You Lose?", "/what-would-you-lose/", "A 20-second check of how safe your photos, files and records really are."),
  "aicalc":       ("AI ROI Calculator", "/ai-roi-calculator/", "Could AI genuinely save your business time and money? Work it out."),
  "servercloud":  ("Server or Cloud?", "/server-or-cloud-picker/", "Get a clear, jargon-free steer on the right setup for your business."),
  "isitdown":     ("Is It Down?", "/is-it-down/", "Facebook quiet? Email dead? Live status for 30+ big services &mdash; and whether it&rsquo;s them or your connection."),
  "battcheck":    ("Laptop Battery Health Check", "/how-to-check-laptop-battery-health/", "How worn is your laptop battery? Our free app shows its health and charge cycles with nothing to type &mdash; or drop Windows&rsquo; own battery report into our checker, read in your browser and never uploaded."),   # 19 Oct 2026
  "speccheck":    ("PC Hardware Checker", "/computer-spec-checker/", "What&rsquo;s inside your computer? OS, graphics card, screen, memory and more &mdash; revealed instantly, nothing installed."),
  "gpubench":     ("Graphics Card Benchmark", "/graphics-card-benchmark/", "How powerful is your GPU? A live 3D WebGL benchmark &mdash; graphics score, live FPS, advanced stress tests and honest advice."),
  "safetycourse": ("Free Online Safety Course", "/online-safety-course/", "Spot scam emails, texts &amp; calls, use safe passwords and shop safely &mdash; a free, friendly 6-lesson course with a certificate."),
  "freecourses":  ("Free Online Courses (" + str(_CRS_COUNT) + ")", "/free-courses/", "Free, friendly courses for beginners and older learners &mdash; computer basics, email, WhatsApp, AI, staying safe online and more. Short lessons, a certificate for every course, no sign-up ever."),
}

# 365 PC Manager launch state - the ONE switch. build_extra.py reads it for the landing
# page; tool_cards() reads it for the hub cards. Flipped True 2026-08-18 when the first
# code-signed build ("365 Techies Ltd", Azure Artifact Signing) shipped.
# NOTE: which build the page offers is NOT set here - build_extra.py derives it from
# downloads/pcm/version.json, the same manifest the app self-updates from. Do not
# reintroduce a hardcoded version anywhere; that drift shipped v18 to new customers
# while the existing fleet was already on v20 (2026-08-19).
PCM_LIVE = True
PCM_SOON = not PCM_LIVE

# The free app, sold from the plan pages. The audit (2026-08-20) found the app was
# invisible on every plan and pricing page, despite its plan-only features being a
# genuine reason to be ON a plan. PCM_LIVE gates it so it cannot reappear if the
# app is ever pulled.
PCM_BAND = '''    <section class="section section--alt" aria-label="365 PC Manager on your plan">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">// FREE WITH EVERY PLAN &middot; UPDATES ITSELF</p>
          <h2 class="section-title" data-title>365 PC Manager, on your PC<span class="title-underline"></span></h2>
          <p>Our own free Windows app &mdash; digitally signed in our name &mdash; shows your PC&rsquo;s health in plain English: drive condition, memory, protection, backup, Windows updates, risky programs and network settings, and an honest verdict. Anyone can use it, and we think every Windows PC should have it. <strong>On a plan it does more: it keeps your computer up to date and secure.</strong></p>
          <p>At every service we run a real <a href="/free-pc-health-check/#broadband">broadband speed test</a> from your machine and keep it with your record. Next visit, we can see whether your line has quietly got worse. No other local IT firm we can find will even show you your broadband speed &mdash; let alone track it visit to visit.</p>
          <p>On a plan, every six-weekly service updates <strong>every program on the computer, not just Windows and Office</strong> &mdash; an out-of-date program is the back door criminals now hunt for with AI &mdash; checks your network&rsquo;s safety, and ends with a written <a href="/your-first-6-weekly-service/">Service Report</a>: what we did, how the machine scored, and anything worth planning. It is emailed to you, saved in your portal and left on your Desktop. And we keep an eye on the machines we look after between visits, so problems get caught before they bite. We can&rsquo;t find another IT support company in Dorset that gives its customers an app of its own.</p>
          <div class="hero__actions" style="margin-top:1.2rem">
            <a class="button primary" href="/free-pc-health-check/">Get the free app &#8594;</a>
            <a class="button secondary" href="/portal/">See your dashboard</a>
          </div>
        </div>
        <div data-reveal>
          <img src="/images/pcm-window-home-v48.webp" alt="365 PC Manager: the health score and your PC&rsquo;s service" width="1012" height="736" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px;margin-bottom:1rem">
        <ul class="checklist" data-stagger>
          <li>Free forever, no sign-up, uninstall any time</li>
          <li>Every program kept up to date, not just Windows</li>
          <li>Your network&rsquo;s safety checked at every service</li>
          <li>Broadband speed measured at every visit</li>
          <li>Every written Service Report in one place</li>
          <li>Your next visit &mdash; move or cancel it yourself</li>
          <li>Optional: let us run safe maintenance remotely</li>
          <li>No fake errors, no scare tactics, ever</li>
        </ul>
        </div>
      </div>
    </section>''' if PCM_LIVE else ""

def tool_cards(keys):
    out = ""
    for k in keys:
        name, href, blurb = TOOLS[k]
        soon = (k == "pcmapp" and PCM_SOON)
        cat = "Coming soon" if soon else "Free tool"
        cta = "Join the waitlist &#8594;" if soon else "Try it &#8594;"
        hr = (href + "#waitlist") if soon else href
        out += (f'          <a class="post-card" href="{hr}"><p class="post-card__cat">{cat}</p><h3>{name}</h3>'
                f'<p>{blurb}</p><span class="post-card__more">{cta}</span></a>\n')
    return out

# ===================================================== GUIDED FIX FLOWS (engine shared by every builder)
FIX_FLOW_STYLE = r"""      <style>
      #fixflow .ff{max-width:860px;margin:0 auto}
      #fixflow .ff-rev{display:block;margin-top:.5rem;font-size:.72rem;letter-spacing:.06em;color:var(--cyan-soft,#6cc4f5)}
      #fixflow .ff-top{display:flex;align-items:center;gap:.8rem;flex-wrap:wrap;margin-bottom:1rem;font-size:.85rem;color:var(--muted,#9fb5d3)}
      #fixflow .ff-os{font-weight:600;color:var(--ink,#eaf4ff)}
      #fixflow .ff-oslink{background:none;border:0;padding:0;color:var(--cyan-soft,#6cc4f5);font:inherit;font-size:.8rem;cursor:pointer;text-decoration:underline}
      #fixflow .ff-prog{margin-left:auto;font-family:var(--font-mono,monospace);font-size:.72rem;letter-spacing:.06em}
      #fixflow .ff-steps{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.55rem}
      #fixflow .ff-step{border:1px solid var(--line,rgba(125,170,220,.16));border-radius:14px;background:rgba(255,255,255,.03);overflow:hidden}
      #fixflow .ff-step[hidden]{display:none}
      #fixflow .ff-head{display:flex;align-items:center;gap:.8rem;padding:.9rem 1.1rem;font-weight:700;font-size:1.02rem}
      #fixflow .ff-num{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-family:var(--font-mono,monospace);font-size:.75rem;border:1px solid rgba(108,196,245,.5);color:var(--cyan-soft,#6cc4f5)}
      #fixflow .ff-step.is-done .ff-num{border-color:rgba(46,204,113,.6);color:#2ecc71}
      #fixflow .ff-step.is-done .ff-head{opacity:.7;font-weight:600}
      #fixflow .ff-step.is-skip .ff-num{opacity:.45}
      #fixflow .ff-body{display:none;padding:0 1.1rem 1.1rem;font-size:.93rem;line-height:1.6;color:var(--ink-2,#dfe9f7)}
      #fixflow .ff-step.is-on{border-color:rgba(108,196,245,.55);background:rgba(29,151,227,.07)}
      #fixflow .ff-step.is-on .ff-body{display:block}
      #fixflow .ff-body p{margin:0 0 .6rem}
      #fixflow .ff-body ol{margin:0 0 .6rem 1.2rem;padding:0}
      #fixflow .ff-body li{margin:.25rem 0}
      #fixflow .ff-cmd{display:flex;align-items:center;gap:.6rem;flex-wrap:wrap;margin:.5rem 0;padding:.5rem .7rem;border-radius:9px;background:rgba(7,13,34,.7);border:1px solid rgba(125,170,220,.22)}
      #fixflow .ff-cmd code{font-family:var(--font-mono,monospace);font-size:.82rem;color:#eaf4ff;word-break:break-all}
      #fixflow .ff-cmd small{width:100%;font-size:.72rem;color:var(--muted,#9fb5d3)}
      #fixflow .ff-copy{margin-left:auto;border:1px solid rgba(108,196,245,.45);background:transparent;color:var(--cyan-soft,#6cc4f5);border-radius:7px;padding:.28rem .6rem;font:inherit;font-size:.74rem;cursor:pointer;min-height:32px}
      #fixflow .ff-copy.done{border-color:rgba(46,204,113,.6);color:#2ecc71}
      #fixflow .ff-open{display:inline-block;margin:.2rem .4rem .5rem 0;padding:.5rem .8rem;border-radius:9px;border:1px solid rgba(108,196,245,.45);color:var(--cyan-soft,#6cc4f5);text-decoration:none;font-size:.85rem;font-weight:600}
      #fixflow .ff:not(.is-win) .ff-open{display:none}
      #fixflow .ff-p10{display:none} #fixflow .ff.is-w10 .ff-p10{display:inline} #fixflow .ff.is-w10 .ff-p11{display:none}
      #fixflow .ff-fig{margin:.8rem 0 .4rem;max-width:460px}
      #fixflow .ff-fig img{display:block;width:100%;height:auto;border-radius:10px;border:1px solid rgba(125,170,220,.28)}
      #fixflow .ff-fig figcaption{font-size:.72rem;color:var(--muted,#9fb5d3);margin-top:.35rem;line-height:1.5}
      #fixflow .ff-ask{display:flex;align-items:center;gap:.6rem;flex-wrap:wrap;margin-top:.8rem;padding-top:.8rem;border-top:1px dashed rgba(125,170,220,.25)}
      #fixflow .ff-ask b{font-size:.95rem}
      #fixflow .ff-ask .button{min-height:44px}
      #fixflow .ff-end{margin-top:1rem;padding:1.3rem 1.4rem;border-radius:16px;border:1px solid rgba(46,204,113,.45);background:rgba(46,204,113,.07)}
      #fixflow .ff-end[hidden]{display:none}
      #fixflow .ff-end.is-bad{border-color:rgba(255,180,0,.5);background:rgba(255,180,0,.07)}
      #fixflow .ff-end h3{margin:0 0 .5rem;font-size:1.25rem}
      #fixflow .ff-end p{margin:0 0 .6rem;line-height:1.6}
      #fixflow .ff-end .ff-cta{display:flex;gap:.7rem;flex-wrap:wrap;margin-top:.8rem}
.ff-areas{margin:1rem .2rem 0;font-size:.86rem;line-height:1.55;color:var(--ink-2,#dfe9f7);opacity:.88}
      #fixflow .ff a:not(.ff-open):not(.button),#fixflow .lede a{color:var(--cyan-soft,#6cc4f5);text-decoration:underline;text-underline-offset:2px} #fixflow .ff a:not(.ff-open):not(.button):hover,#fixflow .lede a:hover{color:#fff}
      #fixflow .ff-end .ff-cta .button{min-height:44px}
      #fixflow .ff-plan{margin-top:1rem;padding:1rem 1.1rem;border-radius:12px;border:1px solid rgba(125,170,220,.25);background:rgba(255,255,255,.03);font-size:.9rem;line-height:1.6}
      #fixflow .ff-plan b{color:var(--cyan-soft,#6cc4f5)}
      @media(max-width:560px){#fixflow .ff-ask .button,#fixflow .ff-end .ff-cta .button{width:100%}#fixflow .ff-prog{margin-left:0}}
      </style>"""

# Generic: steps and endings come from the page (templates in the DOM), so one script serves every flow.
FIX_FLOW_SCRIPT = r"""      <script>
      (function(){
        var root=document.getElementById('ff'); if(!root) return;
        var steps=Array.prototype.slice.call(root.querySelectorAll('.ff-step')), N=steps.length, endEl=root.querySelector('#ff-end'), prog=root.querySelector('#ff-prog');
        var osEl=root.querySelector('#ff-os'), tog=root.querySelector('#ff-ostoggle'), t0=null, w10=false, isWin=/Windows/i.test(navigator.userAgent);
        root.classList.toggle('is-win',isWin);
        function setOS(ten,label){ w10=ten; root.classList.toggle('is-w10',ten); osEl.textContent=label; tog.hidden=!isWin; tog.textContent=ten?'Not right? Switch to Windows 11':'Not right? Switch to Windows 10'; }
        if(root.getAttribute('data-os')==='1'){
          if(!isWin){ setOS(false,'These steps are for Windows; you seem to be on another device, so keep them for the PC.'); }
          else if(navigator.userAgentData&&navigator.userAgentData.getHighEntropyValues){
            navigator.userAgentData.getHighEntropyValues(['platformVersion']).then(function(v){ var maj=parseInt(String(v.platformVersion||'').split('.')[0],10);
              if(maj>=13) setOS(false,'You are on Windows 11, so the paths below match your Settings app.'); else if(maj>0) setOS(true,'You are on Windows 10, so the paths below match your Settings app.'); else setOS(false,'Windows 10 or 11: paths shown for Windows 11.'); }).catch(function(){ setOS(false,'Windows 10 or 11: paths shown for Windows 11.'); });
          } else setOS(false,'Windows 10 or 11: paths shown for Windows 11.');
          tog.addEventListener('click',function(){ setOS(!w10,w10?'Showing the Windows 11 paths.':'Showing the Windows 10 paths.'); });
        } else { osEl.hidden=true; tog.hidden=true; }
        function tpl(id,text){ var t=root.querySelector('#'+id); if(!t) return ''; return text?(t.content?t.content.textContent:t.textContent):t.innerHTML; }
        function show(n){ steps.forEach(function(s){ var k=parseInt(s.getAttribute('data-step'),10); s.hidden=k>n; s.classList.toggle('is-on',k===n); if(k<n&&!s.classList.contains('is-done')) s.classList.add('is-skip'); }); prog.textContent='STEP '+n+' OF '+N; var cur=steps[n-1]; if(cur) cur.scrollIntoView({behavior:'smooth',block:'nearest'}); }
        /* 14 Sep 2026 (a11y audit item 4): the answered button disappears, so focus follows the flow instead of falling to the page body */
        function focusStep(n){ var s=steps.filter(function(x){ return parseInt(x.getAttribute('data-step'),10)===n; })[0]; if(!s) return; var h=s.querySelector('.ff-head')||s; h.setAttribute('tabindex','-1'); try{ h.focus(); }catch(e){} }
        function finish(kind){
          steps.forEach(function(s){ s.classList.remove('is-on'); });
          var mins=t0?Math.max(1,Math.round((Date.now()-t0)/60000)):null, minsTxt=mins?(' in about '+mins+' minute'+(mins===1?'':'s')):'';
          endEl.className='ff-end'+(kind==='stuck'?' is-bad':''); endEl.innerHTML=tpl(kind==='fixed'?'ff-tpl-fixed':'ff-tpl-stuck').split('{mins}').join(minsTxt);
          prog.textContent=kind==='fixed'?'DONE':'NEEDS A TECHIE'; endEl.hidden=false; endEl.scrollIntoView({behavior:'smooth',block:'nearest'});
          endEl.setAttribute('tabindex','-1'); try{ endEl.focus({preventScroll:true}); }catch(e){}
          var c=endEl.querySelector('#ff-copyall'); if(c) c.addEventListener('click',function(){ copyText(tpl('ff-tpl-text',true).replace(/^\s+|\s+$/g,''),c,'Copy these steps'); });
        }
        function copyText(txt,btn,label){ function ok(){ btn.textContent='Copied'; btn.classList.add('done'); setTimeout(function(){ btn.textContent=label; btn.classList.remove('done'); },1800); }
          if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(ok).catch(function(){}); }
          else{ var ta=document.createElement('textarea'); ta.value=txt; document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); ok(); }catch(e){} document.body.removeChild(ta); } }
        /* measurement: which ending links get clicked (plans, app, remote, phone) - the October funnel review reads this */
        root.addEventListener('click',function(e){ var a=e.target.closest('#ff-end a'); if(!a) return;
          try{ if(window.gtag&&localStorage.getItem('tt_internal')!=='1') gtag('event','plan_cta',{place:'fixflow',target:a.getAttribute('href'),ending:endEl.className.indexOf('is-bad')>-1?'stuck':'fixed',page:location.pathname}); }catch(x){} });
        root.addEventListener('click',function(e){
          var b=e.target.closest('button'); if(!b) return;
          if(b.classList.contains('ff-copy')){ copyText(b.getAttribute('data-copy'),b,'Copy'); return; }
          var go=b.getAttribute('data-go'); if(!go) return;
          if(!t0) t0=Date.now();
          var cur=b.closest('.ff-step'); if(cur){ cur.classList.add('is-done'); }
          if(go==='fixed'||go==='stuck'){ finish(go); return; }
          var n=parseInt(go,10); var note=b.getAttribute('data-note'); var noteEl=root.querySelector('#ff-note'+n); if(noteEl){ noteEl.hidden=!note; noteEl.innerHTML=note?'<b>'+note+'</b>':''; }
          endEl.hidden=true; show(n); focusStep(n);
        });
      })();
      </script>"""

# The visible line under every PC flow (jobs pass, 13 Sep 2026): the town pages sit at
# positions 2-13 for "it support <town>" with no clicks and almost no internal links, and
# the flow pages are where the traffic is. Rendered in the DOM, not in the hidden ending,
# so the links count. Phone flows opt out with cfg['areas'] = False (no on-site promise).
FIX_FLOW_AREAS = ('Rather have it done for you? Remote help, usually &pound;60, or in person across <a href="/it-support-bournemouth/">Bournemouth</a>, <a href="/it-support-christchurch/">Christchurch</a>, <a href="/it-support-poole/">Poole</a>, <a href="/it-support-ringwood/">Ringwood</a> and the <a href="/it-support-new-forest/">New Forest</a>, with no call-out fee.')

def _fix_flow_section(cfg):
    """One guided flow section. cfg: eyebrow, h2, lede, rev_suffix, os (bool), count, steps_html (the <li>s),
    fixed_html / stuck_html (endings; '{mins}' becomes ' in about N minutes'), steps_text (plain, for Copy),
    areas (default True: the visible towns line under the steps; a string replaces the line)."""
    os_attr = ' data-os="1"' if cfg.get('os') else ''
    return ('    <section class="section" aria-label="Fix it with me" id="fixflow">\n      <div class="wrap">\n' + FIX_FLOW_STYLE + '\n'
            '        <div class="section-head">\n'
            '          <p class="eyebrow eyebrow--center mono" data-reveal>' + cfg['eyebrow'] + '</p>\n'
            '          <h2 class="section-title section-title--center" data-title>' + cfg['h2'] + '<span class="title-underline title-underline--center"></span></h2>\n'
            '          <p class="lede lede--center" data-reveal>' + cfg['lede'] + '<span class="ff-rev mono">Last reviewed __LASTMOD_HUMAN__' + cfg.get('rev_suffix', '') + '</span></p>\n'
            '        </div>\n'
            '        <div class="ff" id="ff"' + os_attr + '>\n'
            '          <div class="ff-top"><span class="ff-os" id="ff-os">Checking which Windows you have&hellip;</span><button type="button" class="ff-oslink" id="ff-ostoggle" hidden>Not right? Switch to Windows 10</button><span class="ff-prog" id="ff-prog" aria-live="polite">STEP 1 OF ' + str(cfg['count']) + '</span></div>\n'
            '          <ol class="ff-steps" id="ff-steps">' + cfg['steps_html'] + '          </ol>\n'
            '          <div class="ff-end" id="ff-end" hidden></div>\n'
            + (('          <p class="ff-areas">' + (cfg['areas'] if isinstance(cfg.get('areas'), str) else FIX_FLOW_AREAS) + '</p>\n') if cfg.get('areas', True) else '') +
            '          <template id="ff-tpl-fixed">' + cfg['fixed_html'] + '</template>\n'
            '          <template id="ff-tpl-stuck">' + cfg['stuck_html'] + '</template>\n'
            '          <template id="ff-tpl-text">' + cfg['steps_text'] + '</template>\n'
            '        </div>\n      </div>\n' + FIX_FLOW_SCRIPT + '\n    </section>\n')

def _ff_plan_card(lead, business=False):
    """business=True on the flows that go to the business plans page (13 Sep 2026): the office wording and the office price."""
    if business:
        return ('<div class="ff-plan"><b>' + lead + '</b> On a 365 business plan every computer in the office gets a full service every six weeks: Windows, driver and app '
                'updates applied and checked, security and backup looked at, and a written Service Report each time, with remote support for the day-to-day. '
                'From &pound;24.38 per computer a month, no lock-in.</div>')
    return ('<div class="ff-plan"><b>' + lead + '</b> On a 365 support plan every computer gets a full service every six weeks: Windows, driver and app '
            'updates applied and checked, security and backup looked at, and a written Service Report each time. Home &pound;18.25 per computer a month, '
            'business from &pound;24.38, rolling monthly.</div>')
_FIX_FLOW_BIZ_RE = re.compile(r'sage|quickbooks|shared-folder|shared-mailbox|business-|restrict-staff|office-wifi|nas-drive|scan-to-folder|network-credentials|domain')

def _ff_fixed_ending(h3, tip, plan_lead, plans_href='/monthly-it-support/'):
    """plan_lead=None means no plan pitch at all (diagnosis playbooks, a swollen battery): just the copy button.
    plans_href: the business plans page for business-shaped problems, the home plans page otherwise."""
    plans = ('<a class="button primary" href="' + plans_href + '">' + ('See Business Plans' if 'business' in plans_href else 'See Plans') + ' &amp; Prices &#8594;</a><a class="button secondary" href="/free-pc-health-check/">Get the free app</a>' if plan_lead else '')
    return ('<h3>' + h3 + '</h3><p>' + tip + '</p>' + (_ff_plan_card(plan_lead, plans_href == '/business-it-support-plans/') if plan_lead else '') +
            '<div class="ff-cta">' + plans + '<button type="button" class="button ' + ('bm-ghost' if plan_lead else 'primary') + '" id="ff-copyall">Copy these steps</button></div>')
def _ff_stuck_ending(h3, what, tail=' Usually the same day, remote help, usually &pound;60, and no fix, no fee.', link=('/remote-support/', 'How remote help works')):
    """link: the third button. Remote help by default; phone pages point at the service that actually covers a phone
    (email support, the lessons) because screen-share remote support is Windows only."""
    return ('<h3>' + h3 + '</h3><p>' + what + tail + '</p>'
            '<div class="ff-cta"><a class="button primary" href="tel:+441202775566">Call 01202 775566</a><a class="button secondary" href="sms:+447520615332">Text 07520 615332</a><a class="button bm-ghost" href="' + link[0] + '">' + link[1] + '</a><button type="button" class="button bm-ghost" id="ff-copyall">Copy these steps</button></div>')

def _ff_steps_html(steps, yes_label, no_label, seq=False, last_yes=None):
    """steps: list of (title, body_html, ask). Fix mode (default): every Yes ends the flow as fixed, No goes on
    and the last No is 'stuck'. Sequence mode (seq=True, for a set-up walk-through): Yes goes on to the next step
    and the last Yes is 'fixed'; No is always 'stuck'."""
    out = []
    for i, st in enumerate(steps):
        title, body, ask = st[0], st[1], st[2]
        opts = st[3] if len(st) > 3 and st[3] else {}   # 20 Oct 2026: a step's own buttons (yes/yes_go/no/no_go)
        n = i + 1; last = (n == len(steps))
        if seq:
            yes_go = 'fixed' if last else str(n + 1); no_go = 'stuck'
        else:
            yes_go = 'fixed'; no_go = 'stuck' if last else str(n + 1)
        yes_go = str(opts.get('yes_go', yes_go)); no_go = str(opts.get('no_go', no_go))
        out.append('\n            <li class="ff-step' + (' is-on' if i == 0 else '') + '" data-step="' + str(n) + '"' + ('' if i == 0 else ' hidden') + '>\n'
                   '              <div class="ff-head"><span class="ff-num">' + ('%02d' % n) + '</span>' + title + '</div>\n'
                   '              <div class="ff-body">' + body +
                   '<div class="ff-ask"><b>' + ask + '</b><button type="button" class="button primary" data-go="' + yes_go + '">' + opts.get('yes', (last_yes if (seq and last and last_yes) else yes_label)) + '</button><button type="button" class="button secondary" data-go="' + no_go + '">' + opts.get('no', no_label) + '</button></div>\n'
                   '              </div>\n            </li>')
    return "".join(out) + "\n"

def _ff_plain(html_, decode=False):
    """Tags stripped, whitespace collapsed. decode=True also turns entities into characters (for the copy text)."""
    import re as _re, html as _h
    t = _re.sub(r'<[^>]+>', ' ', html_); t = _re.sub(r'\s+', ' ', t).strip()
    t = _re.sub(r'\s+([,.;:!?])', r'\1', t)          # "<strong>lead</strong>, rest" must not become "lead , rest"
    return _h.unescape(t) if decode else t
def _ff_first_sentences(html_, n=2, cap=300):
    t = _ff_plain(html_)
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9])', t)
    out = " ".join(parts[:n])
    if len(out) > cap: out = out[:cap].rsplit(' ', 1)[0] + '&hellip;'
    return out


# ---- "Stop it happening again" band (25 Sep 2026) --------------------------------------------------------------
# Owner: recommend proper servicing on the busiest symptom and tool pages - kept up to date for the security
# threats AI is bringing, and kept running at its best. One design for every page; the words come from
# keep_bands_data.KEEP_BANDS. Rules: the quote is the NCSC's own key judgement, verbatim and linked; the AI line is
# the one already on /free-pc-health-check/; plan lines are what the plan pages and the page itself already say;
# prices are the real ones; the app is never called an antivirus and never claimed to check printers or licences.
KEEP_BAND_STYLE = r"""      <style>
      .kb{background:linear-gradient(180deg,rgba(29,151,227,.07),rgba(29,151,227,0) 70%);border-top:1px solid rgba(125,170,220,.14)}
      .kb .kb-grid{max-width:1120px;margin:1.5rem auto 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1rem;align-items:stretch}
      .kb .kb-card{padding:1.25rem 1.35rem;border-radius:16px;border:1px solid var(--line,rgba(125,170,220,.16));background:rgba(255,255,255,.03);display:flex;flex-direction:column;gap:.65rem}
      .kb .kb-q{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:1rem 1.6rem;border-color:rgba(231,76,60,.35);background:linear-gradient(160deg,rgba(231,76,60,.12),rgba(7,13,34,.35) 75%)}
      .kb .kb-q__l{display:flex;flex-direction:column;gap:.6rem}
      .kb .kb-plan{border-color:rgba(46,204,113,.38);background:linear-gradient(165deg,rgba(46,204,113,.11),rgba(255,255,255,.02) 60%)}
      .kb .kb-app{border-color:rgba(108,196,245,.42);background:linear-gradient(165deg,rgba(29,151,227,.13),rgba(255,255,255,.02) 60%)}
      .kb .kb-tag{margin:0;font-family:var(--font-mono,monospace);font-size:.68rem;letter-spacing:.08em;color:var(--cyan-soft,#6cc4f5)}
      .kb .kb-q .kb-tag{color:#ff8b7c}
      .kb .kb-plan .kb-tag{color:#5fe39a}
      .kb .kb-card h3{margin:0;font-size:1.2rem;line-height:1.3}
      .kb .kb-ai{margin:0;font-size:1.12rem;line-height:1.45;font-weight:700;color:var(--ink,#eaf4ff)}
      .kb .kb-ncsc{margin:0;font-size:.92rem;line-height:1.6;color:var(--ink-2,#dfe9f7)}
      .kb .kb-ncsc q{color:#ffd2cb}
      .kb .kb-why{margin:0;padding-top:.6rem;border-top:1px solid rgba(255,255,255,.08);font-size:.88rem;line-height:1.6;color:var(--ink-2,#dfe9f7)}
      .kb .kb-src{margin:auto 0 0;font-size:.74rem;line-height:1.5;color:var(--muted,#9fb5d3)}
      .kb .kb-doors{list-style:none;margin:0;padding:0;display:grid;gap:.5rem;align-content:start}
      .kb .kb-doors li{padding:.7rem .85rem;border-radius:12px;border:1px solid rgba(255,255,255,.08);background:rgba(7,13,34,.4)}
      .kb .kb-doors b{display:block;font-size:.9rem;line-height:1.35}
      .kb .kb-doors span{display:block;margin-top:.15rem;font-size:.8rem;line-height:1.5;color:var(--muted,#9fb5d3)}
      .kb .kb-doors i{font-style:normal}
      .kb .kb-doors em{font-style:normal;font-weight:600;color:var(--ink-2,#dfe9f7)}
      .kb .kb-list{list-style:none;margin:0;padding:0;display:grid;gap:.45rem;font-size:.9rem;line-height:1.5;color:var(--ink-2,#dfe9f7)}
      .kb .kb-list li{padding-left:1.35rem;position:relative}
      .kb .kb-list li::before{content:"\2713";position:absolute;left:0;top:0;font-weight:700;color:var(--cyan-soft,#6cc4f5)}
      .kb .kb-plan .kb-list li::before{color:#5fe39a}
      .kb .kb-price{margin:0;font-size:.92rem;line-height:1.5;color:var(--ink-2,#dfe9f7)}
      .kb .kb-price b{font-size:1.2rem;color:var(--ink,#eaf4ff);font-variant-numeric:tabular-nums}
      .kb .kb-fine{margin:0;font-size:.78rem;line-height:1.55;color:var(--muted,#9fb5d3)}
      .kb .kb-card a:not(.button){color:var(--cyan-soft,#6cc4f5)}
      .kb .kb-cta{margin:auto 0 0;padding-top:.35rem;display:flex;flex-wrap:wrap;gap:.55rem}
      .kb .kb-cta .button{margin:0}
      .kb .kb-shot,.kb .kb-rep a{display:block;position:relative;border-radius:11px;overflow:hidden;border:1px solid rgba(125,170,220,.28);background:#0a1226}
      .kb .kb-shot{aspect-ratio:2080/1180;box-shadow:0 14px 34px rgba(0,0,0,.4)}
      .kb .kb-shot img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 30%}
      .kb .kb-rep{margin:0}
      .kb .kb-rep a{aspect-ratio:1230/520;background:#0c1733}
      .kb .kb-rep a::after{content:"";position:absolute;left:0;right:0;bottom:0;height:34%;background:linear-gradient(to top,#0c1733,rgba(12,23,51,0))}
      .kb .kb-rep img{display:block;width:100%;height:auto}
      .kb .kb-rep figcaption{margin-top:.4rem;font-family:var(--font-mono,monospace);font-size:.62rem;letter-spacing:.06em;line-height:1.5;color:var(--muted,#9fb5d3)}
      @media(max-width:900px){.kb .kb-grid{grid-template-columns:1fr}.kb .kb-q{grid-template-columns:1fr}}
      @media(max-width:700px){.kb .kb-rep,.kb .kb-shot{display:none}.kb .kb-cta .button{width:100%;text-align:center}.kb .kb-card{padding:1.1rem}.kb .kb-doors li{padding:.55rem .7rem}.kb .kb-dx{display:none}}
      </style>"""

KEEP_BAND_SCRIPT = """      <script>
      /* plan_cta: which link people take out of this band (same event as the fix-flow endings and the benchmark panel) */
      (function(){ var s=document.currentScript&&document.currentScript.parentNode; if(!s) return;
        s.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('a[href]'); if(!a) return;
          try{ if(typeof gtag==='function'&&localStorage.getItem('tt_internal')!=='1') gtag('event','plan_cta',{place:'keep_band',target:a.getAttribute('href'),page:location.pathname}); }catch(x){} }); })();
      </script>"""

KEEP_BAND_NCSC = ('<p class="kb-ncsc">The UK&rsquo;s National Cyber Security Centre expects AI to mean <q>increasing the volume of attacks against '
                  'systems that have not been updated with security fixes</q>.</p>')
KEEP_BAND_SRC = ('<p class="kb-src">NCSC, <a href="https://www.ncsc.gov.uk/report/impact-ai-cyber-threat-now-2027" rel="noopener" target="_blank">'
                 'Impact of AI on cyber threat from now to 2027</a>, May 2025</p>')
KEEP_BAND_DOORS = [
    ("A program that missed its updates", "Not just Windows: the browser, the PDF reader, the printer software.", "every program updated, every six weeks"),
    ("A message that looks genuine", "Scam emails and texts written with AI no longer give themselves away with clumsy spelling.", "someone to check with before you click"),
    ("A backup that quietly stopped", "When ransomware or a dead drive strikes, a working backup is the difference.", "a backup that is checked, not assumed"),
]
KEEP_BAND_REPORT = ('<figure class="kb-rep"><a href="/free-pc-health-check/#six-weekly-service"><img src="/images/pcm-report-computer-v1.webp" width="1230" height="1008" '
                    'alt="The This computer section of a 365 Service Report: make and model, guarantee, Windows 11 Home 24H2, Intel Core i5-1145G7, Iris Xe graphics, 8 GB at 3200 MHz" '
                    'loading="lazy" decoding="async"></a><figcaption>// SAMPLE SERVICE REPORT &middot; REAL TEMPLATE, EXAMPLE DATA</figcaption></figure>')
KEEP_BAND_PLAN = [
    "Every program on it updated every six weeks, not just Windows and Microsoft 365",
    "Antivirus, firewall, drive encryption and backup checked and written down in a dated Service Report",
    "Unlimited remote support in between",
]
KEEP_BAND_APP = [
    "Exact memory, drive health and free space",
    "Whether antivirus is on and a backup actually exists",
    "Battery wear, and when Windows is waiting for a restart",
    "Risky programs, network openings and missed Windows updates",
]


def keep_band(cfg):
    """The "stop it happening again" band. cfg: id, eyebrow, h2 (html), lede (html), why (html, optional line under the
    quote), plan_h3, plan (list of bullet html, defaults to KEEP_BAND_PLAN), price (html, optional override), plan_fine
    (html, optional), business (bool: business prices and link first), app (bool, default True), app_h3, app_list,
    alt (bool: section--alt)."""
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    biz = cfg.get("business")
    price = cfg.get("price") or ("Business from <b>&pound;24.38</b> a month per computer &middot; home <b>&pound;18.25</b>. Rolling monthly, no lock-in."
                                 if biz else "<b>&pound;18.25</b> a month per computer at home &middot; business from <b>&pound;24.38</b>. Rolling monthly, no lock-in.")
    btns = ('<a class="button primary" href="/business-it-support-plans/">Business plans</a><a class="button secondary" href="/home-it-support-plans/">Home plans</a>'
            if biz else '<a class="button primary" href="/home-it-support-plans/">Home plans</a><a class="button secondary" href="/business-it-support-plans/">Business plans</a>')
    why = f'\n            <p class="kb-why">{cfg["why"]}</p>' if cfg.get("why") else ""
    fine = f'\n            <p class="kb-fine">{cfg["plan_fine"]}</p>' if cfg.get("plan_fine") else ""
    doors = "".join(f'<li><b>{t}</b><span><i class="kb-dx">{x} </i><em>Closed by: {c}.</em></span></li>' for t, x, c in cfg.get("doors", KEEP_BAND_DOORS))
    app = ""
    if cfg.get("app", True):
        app = f'''
          <div class="kb-card kb-app" data-reveal>
            <a class="kb-shot" href="/free-pc-health-check/" aria-label="See 365 PC Manager, the free app"><img src="/images/pcm-window-home-v48.webp" width="1012" height="736" alt="365 PC Manager Home - the health score and your PC&rsquo;s service" loading="lazy" decoding="async"></a>
            <p class="kb-tag">FREE APP &middot; WINDOWS &middot; REAL SCREENSHOT</p>
            <h3>{cfg.get("app_h3", "See how this PC is really doing")}</h3>
            <ul class="kb-list">{li(cfg.get("app_list", KEEP_BAND_APP))}</ul>
            <p class="kb-fine">365 PC Manager, digitally signed by 365 Techies Ltd. No fake errors, no scare tactics. It shows you where you stand; it isn&rsquo;t an antivirus.</p>
            <p class="kb-cta"><a class="button secondary" href="/free-pc-health-check/#download">Get the free app &#8594;</a></p>
          </div>'''
    cls = "section section--alt kb" if cfg.get("alt") else "section kb"
    return f'''    <section class="{cls}" id="{cfg.get("id", "keep-it")}" aria-label="Stop it happening again">
{KEEP_BAND_STYLE}
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>{cfg.get("eyebrow", "// STOP IT HAPPENING AGAIN")}</p>
          <h2 class="section-title section-title--center" data-title>{cfg["h2"]}<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>{cfg["lede"]}</p>
        </div>
        <div class="kb-grid">
          <div class="kb-card kb-q" data-reveal>
            <div class="kb-q__l">
            <p class="kb-tag">// WHY IT MATTERS MORE NOW</p>
            <p class="kb-ai">Criminals now use AI to hunt for a single out-of-date program to use as a back door.</p>
            {KEEP_BAND_NCSC}{why}
            {KEEP_BAND_SRC}
            </div>
            <ul class="kb-doors">{doors}</ul>
          </div>
          <div class="kb-card kb-plan" data-reveal>
            <p class="kb-tag">SUPPORT PLAN &middot; EVERY SIX WEEKS</p>
            <h3>{cfg.get("plan_h3", "We keep it updated and checked for you")}</h3>
            <ul class="kb-list">{li(cfg.get("plan", KEEP_BAND_PLAN))}</ul>
            {KEEP_BAND_REPORT}
            <p class="kb-price">{price}</p>{fine}
            <p class="kb-cta">{btns}</p>
          </div>{app}
        </div>
      </div>
{KEEP_BAND_SCRIPT}
    </section>'''


def tools_strip(keys, title="Try our free tools", lede_text="No sign-up, no catch — free tools built by our techies.", alt=True):
    """Compact cross-link band of relevant free tools for service pages."""
    cls = "blog-section section--alt" if alt else "blog-section"
    return f'''    <section class="{cls}" aria-label="Free tools">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE TOOLS</p>
          <h2 class="section-title section-title--center" data-title>{title}<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>{lede_text} <a href="/free-tools/">See all our free tools &#8594;</a></p>
        </div>
        <div class="blog-grid" data-stagger>
{tool_cards(keys)}        </div>
      </div>
    </section>'''

# Shared PC benchmark (ULTIMATE: 6 tests — CPU single/multi via Web Workers, SHA-256 crypto, memory, WebGL graphics, Cache-API storage —
# with live readouts, comparison spectrum, run history, battery detection and a downloadable share card. All in-browser, no key).
# Score bands calibrated against a real 11th-gen i5-1135G7 (8 threads): 305M iter/s single, 1791M multi, 911 MB/s SHA-256, ~11.8GB/s copy = score 70.
PCBENCH_TOOL = r'''    <section class="section" aria-label="PC benchmark" id="benchtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE PC BENCHMARK</p>
          <h2 class="section-title section-title--center" data-title>How fast is your computer, really?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Six real tests &mdash; <strong>processor (single &amp; all cores), encryption, memory, graphics and storage</strong> &mdash; run live in your browser with a clear score, honest advice and a share card. No downloads, no sign-up.</p>
        </div>
        <div id="bm" data-reveal>
          <div class="bm-device" id="bm-device"></div>
          <div style="text-align:center"><button type="button" class="button primary bm-start" id="bm-start">Start benchmark</button></div>
          <p class="bm-hint">Takes about 20 seconds and will make your computer work hard (the fan may spin up briefly) &mdash; that&rsquo;s normal, and it does no harm. Close other heavy programs, and plug laptops in, for the fairest score.</p>
          <div class="bm-running" id="bm-running" hidden>
            <p class="bm-phase" id="bm-phase">Warming up&hellip;</p>
            <p class="bm-live mono" id="bm-live">&nbsp;</p>
            <div class="bm-prog-wrap"><div class="bm-prog" id="bm-prog"></div></div>
            <canvas id="bm-canvas" width="640" height="360" hidden></canvas>
          </div>
          <div class="bm-results" id="bm-results" hidden>
            <div class="bm-top">
              <div class="bm-ring-wrap">
                <div class="bm-ring"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bm-ring-track" cx="60" cy="60" r="54"></circle><circle class="bm-ring-val" id="bm-ring" cx="60" cy="60" r="54" stroke-dasharray="339.292" stroke-dashoffset="339.292"></circle></svg><span class="bm-ring-num" id="bm-score">0</span></div>
                <p class="bm-ring-lab">365 Benchmark Score</p>
              </div>
              <div class="bm-verdict" id="bm-verdict"></div>
            </div>
            <div class="bm-fix" id="bm-fix"></div>
            <div class="bm-app" id="bm-app" hidden>
              <p class="bm-app__tag mono">FREE APP &middot; WINDOWS 10 &amp; 11 &middot; NO SIGN-UP</p>
              <h3 class="bm-app__h">See inside it, free</h3>
              <p class="bm-app__p">A browser can only time your computer. Our free Windows app, <b>365 PC Manager</b>, checks the rest.</p>
              <div class="bm-fix-cta"><a class="button primary" href="__PCMSETUP__" download>Download 365 PC Manager free &#8595;</a><a class="button bm-ghost" href="/free-pc-health-check/">What else it checks</a></div>
              <p class="bm-app__fine">Made by us, a family IT firm in Bournemouth since 1995, and digitally signed by 365 Techies Ltd. No fake errors, no scare tactics.</p>
            </div>
            <div class="bm-scale-wrap">
              <p class="bm-scale-title">Where you land <span>(indicative bands &middot; &#9670; measured by us)</span></p>
              <div class="bm-scale"><div class="bm-scale-fill" id="bm-scale-fill"></div><i class="bm-scale-me" id="bm-scale-me"><b>You</b></i>__BENCH_REF_MARKS__</div>
              <div class="bm-scale-ticks">
                <span style="left:15%">Older laptop<br>&amp; hard drive</span>
                <span style="left:50%">Typical office<br>PC (~2017)</span>
                <span style="left:72%">Modern<br>mid-range</span>
                <span style="left:95%">High-end<br>desktop</span>
              </div>
            </div>
            <div class="bm-chart" id="bm-chart" hidden>
              <p class="bm-scale-title">Against everyone tested here <span id="bm-chart-sub"></span></p>
              <div class="bm-hist" id="bm-hist" hidden></div>
              <div class="bm-hist-axis" id="bm-hist-axis" hidden><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
              <p class="bm-chart-line" id="bm-chart-line"></p>
            </div>
            <div class="bm-refs">__BENCH_REF_LIST__</div>
            <div class="bm-submit" id="bm-submit">
              <button type="button" class="button bm-ghost" id="bm-add">Add my score to the chart</button>
              <span class="bm-submit-note" id="bm-add-note">Anonymous: your score, the six sub-scores, thread count, browser, operating system and the graphics card name where your browser shares it. Nothing personal is sent or kept, and each computer counts once.</span>
            </div>
            <div class="bm-rows" id="bm-rows"></div>
            <div id="bm-history"></div>
            <div id="bm-notes"></div>
            <div class="bm-actions">
              <button type="button" class="button bm-ghost" id="bm-dl">Download score card &#8595;</button>
              <button type="button" class="button bm-ghost" id="bm-copy">Copy my results</button>
              <button type="button" class="button primary bm-share" id="bm-share">Share my score</button>
              <button type="button" class="button bm-ghost" data-ttshare data-share-title="Free PC Benchmark" data-share-text="Test how fast your computer really is - free, in your browser, no download:">Share this free tool</button>
            </div>
          </div>
        </div>
        <p class="bm-powered">An indicative browser benchmark &mdash; real-world speed also depends on startup programs, disk health, updates and malware. Scores are our own 0&ndash;100 scale and aren&rsquo;t comparable with native benchmark suites.</p>
      </div>
      <style>
      #bm{max-width:760px;margin:0 auto}
      #bm .bm-device{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center;margin-bottom:1.2rem}
      #bm .bm-chip{font-size:.76rem;padding:.35rem .7rem;border-radius:999px;border:1px solid rgba(255,255,255,.14);color:var(--muted,#9aa6c2)}
      #bm .bm-chip b{color:#fff;font-weight:600}
      #bm .bm-hint{text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);margin:.9rem auto 0;max-width:56ch;line-height:1.5}
      #bm .bm-running{text-align:center;padding:1.6rem 0 0}
      #bm .bm-phase{font-size:1rem;font-weight:600;margin:0 0 .2rem;min-height:1.3em}
      #bm .bm-live{font-size:1.7rem;font-weight:700;color:var(--cyan,#37c2c2);margin:0 0 .9rem;min-height:1.3em;font-variant-numeric:tabular-nums}
      #bm .bm-prog-wrap{height:8px;border-radius:999px;background:rgba(255,255,255,.1);overflow:hidden;max-width:440px;margin:0 auto 1.2rem}
      #bm .bm-prog{height:100%;width:0;border-radius:999px;background:linear-gradient(90deg,#1d97e3,#00ce1b);transition:width .5s}
      #bm #bm-canvas{width:100%;max-width:440px;border-radius:12px;border:1px solid rgba(255,255,255,.14);margin:0 auto;display:block}
      #bm .bm-results{margin-top:1.6rem}
      #bm .bm-top{display:grid;grid-template-columns:auto 1fr;gap:1.6rem;align-items:center;margin-bottom:1.6rem}
      #bm .bm-ring{position:relative;width:132px;aspect-ratio:1;margin:0 auto}
      #bm .bm-ring svg{width:100%;display:block;transform:rotate(-90deg)}
      #bm .bm-ring-track{fill:none;stroke:rgba(255,255,255,.1);stroke-width:10}
      #bm .bm-ring-val{fill:none;stroke-width:10;stroke-linecap:round;transition:stroke-dashoffset 1.2s cubic-bezier(.3,.8,.3,1)}
      #bm .bm-ring-num{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:2.1rem;font-weight:800;font-variant-numeric:tabular-nums}
      #bm .bm-ring-lab{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:.5rem 0 0;text-transform:uppercase;letter-spacing:.06em}
      #bm .bm-good .bm-ring-val{stroke:#2ecc71}#bm .bm-good .bm-ring-num{color:#2ecc71}
      #bm .bm-avg .bm-ring-val{stroke:#f1c40f}#bm .bm-avg .bm-ring-num{color:#f1c40f}
      #bm .bm-poor .bm-ring-val{stroke:#e74c3c}#bm .bm-poor .bm-ring-num{color:#e74c3c}
      #bm .bm-verdict-g{margin:0 0 .35rem;font-size:1.45rem;font-weight:800}
      #bm .bm-verdict p{margin:0;color:var(--muted,#9aa6c2);font-size:.93rem;line-height:1.6}
      #bm .bm-good .bm-verdict-g{color:#2ecc71}#bm .bm-avg .bm-verdict-g{color:#f1c40f}#bm .bm-poor .bm-verdict-g{color:#e74c3c}
      #bm .bm-scale-wrap{margin:0 0 1.8rem;padding:1.1rem 1.2rem 3.1rem;border-radius:12px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08)}
      #bm .bm-scale-title{margin:0 0 .9rem;font-size:.85rem;font-weight:700;color:#fff}
      #bm .bm-scale-title span{font-weight:400;color:var(--muted,#9aa6c2);font-size:.74rem}
      #bm .bm-scale{position:relative;height:10px;border-radius:999px;background:linear-gradient(90deg,#e74c3c,#f1c40f 45%,#2ecc71 75%)}
      #bm .bm-scale-fill{display:none}
      #bm .bm-scale-me{position:absolute;top:-9px;width:4px;height:28px;background:#fff;border-radius:2px;transform:translateX(-50%);transition:left 1.2s cubic-bezier(.3,.8,.3,1)}
      #bm .bm-scale-me b{position:absolute;top:-20px;left:50%;transform:translateX(-50%);font-size:.68rem;color:#fff;letter-spacing:.04em}
      #bm .bm-scale-ticks{position:relative;height:0}
      #bm .bm-scale-ticks span{position:absolute;top:14px;transform:translateX(-50%);font-size:.64rem;color:var(--muted,#9aa6c2);text-align:center;line-height:1.35;white-space:nowrap}
      #bm .bm-rows{display:flex;flex-direction:column;gap:.75rem}
      #bm .bm-row{padding:.8rem 1rem;border-radius:12px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08)}
      #bm .bm-row-h{display:flex;justify-content:space-between;gap:1rem;font-size:.88rem;margin-bottom:.45rem}
      #bm .bm-row-h b{color:#fff}
      #bm .bm-row-h span{color:var(--muted,#9aa6c2);font-variant-numeric:tabular-nums;white-space:nowrap}
      #bm .bm-bar-wrap{height:7px;border-radius:999px;background:rgba(255,255,255,.08);overflow:hidden}
      #bm .bm-bar{height:100%;width:0;border-radius:999px;transition:width 1s ease}
      #bm .bm-bar.g{background:#2ecc71}#bm .bm-bar.a{background:#f1c40f}#bm .bm-bar.p{background:#e74c3c}
      #bm .bm-note{margin:.9rem 0 0;padding:.75rem 1rem;border-radius:10px;background:rgba(255,255,255,.03);border-left:4px solid #f1c40f;font-size:.86rem;color:var(--muted,#9aa6c2);line-height:1.55}
      #bm .bm-note b{color:#fff}
      #bm .bm-note.bm-note-good{border-left-color:#2ecc71}
      #bm .bm-scale-ref{position:absolute;top:-7px;transform:translateX(-50%);width:0;height:0;pointer-events:none}
      #bm .bm-scale-ref::before{content:"◆";position:absolute;left:-6px;top:-4px;font-size:12px;color:#ffb400;line-height:1}
      #bm .bm-scale-ref b{position:absolute;left:-30px;top:-26px;width:60px;text-align:center;font-size:.66rem;font-weight:600;color:#ffb400;white-space:nowrap}
      #bm .bm-chart{margin-top:1.3rem}
      #bm .bm-chart[hidden]{display:none}
      #bm .bm-hist{display:flex;align-items:flex-end;gap:2px;height:96px;padding:0 2px;border-bottom:1px solid rgba(125,170,220,.25)}
      #bm .bm-hist[hidden],#bm .bm-hist-axis[hidden]{display:none}
      #bm .bm-hist i{flex:1;min-height:2px;background:rgba(108,196,245,.35);border-radius:3px 3px 0 0;position:relative}
      #bm .bm-hist i.me{background:#2ecc71}
      #bm .bm-hist i.me::after{content:"You";position:absolute;top:-18px;left:50%;transform:translateX(-50%);font-size:.66rem;font-weight:700;color:#2ecc71}
      #bm .bm-hist-axis{display:flex;justify-content:space-between;font-family:var(--font-mono,monospace);font-size:.66rem;color:var(--muted,#9fb5d3);margin-top:.25rem}
      #bm .bm-chart-line{margin:.7rem 0 0;font-size:.95rem;font-weight:600}
      #bm .bm-chart-line small{display:block;font-weight:400;font-size:.78rem;color:var(--muted,#9fb5d3);margin-top:.2rem}
      #bm .bm-refs{margin-top:.9rem;font-size:.8rem;color:var(--muted,#9fb5d3);line-height:1.6}
      #bm .bm-refs:empty{display:none}
      #bm .bm-refs b{color:#ffb400}
      #bm .bm-submit{display:flex;gap:.8rem;align-items:center;flex-wrap:wrap;margin-top:1rem;padding:.8rem 1rem;border-radius:12px;border:1px dashed rgba(125,170,220,.3)}
      #bm .bm-submit-note{flex:1;min-width:220px;font-size:.74rem;line-height:1.5;color:var(--muted,#9fb5d3)}
      #bm .bm-submit.done{border-style:solid;border-color:rgba(46,204,113,.45)}
      #bm .bm-actions{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center;margin-top:1.6rem}
      #bm .bm-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #bm .bm-ghost.done{border-color:#2ecc71;color:#2ecc71}
      #bm .bm-fix{margin-top:1.6rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #bm .bm-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #bm .bm-fix p{margin:0 auto 1.1rem;max-width:52ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #bm .bm-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #bm .bm-app{margin-top:1rem;padding:1.3rem 1.4rem;border-radius:16px;border:1px solid rgba(29,151,227,.42);background:linear-gradient(135deg,rgba(29,151,227,.10),rgba(255,255,255,.02));text-align:center}
      #bm .bm-app__tag{margin:0 0 .4rem;font-size:.7rem;letter-spacing:.08em;color:var(--cyan-soft,#5cb8f0)}
      #bm .bm-app h3{margin:0 0 .5rem;font-size:1.2rem}
      #bm .bm-app__p{margin:0 auto 1.1rem;max-width:56ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #bm .bm-app__p b{color:var(--ink,#fff)}
      #bm .bm-app__fine{margin:.8rem auto 0;max-width:56ch;font-size:.78rem;line-height:1.5;color:var(--muted,#9aa6c2)}
      .bm-powered{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.4rem auto 0;opacity:.8;max-width:64ch;line-height:1.5}
      @media(max-width:560px){#bm .bm-top{grid-template-columns:1fr}#bm .bm-verdict{text-align:center}#bm .bm-scale-ticks span{white-space:normal;max-width:70px}}
      </style>
      <script src="/js/pcbench.min.js?v=__BENCHV__" defer></script>
    </section>'''

# Machines we have actually run this benchmark on, on the 12 Sep 2026 scale. Only real runs go here: the
# scale's bands are indicative, these markers are measured. Add a line when a reference machine is run.
BENCH_REFS = [
    {"label": "365 workstation", "spec": "Threadripper PRO 5965WX, RTX 3090, 128 GB", "score": 95, "date": "12 Sep 2026"},
]
def _bench_ref_marks():
    return "".join('<i class="bm-scale-ref" style="left:%d%%" title="%s &middot; %d"><b>%d</b></i>' % (r["score"], r["label"], r["score"], r["score"]) for r in BENCH_REFS)
def _bench_ref_list():
    if not BENCH_REFS: return ""
    items = " &middot; ".join('<b>%d</b> %s (%s, %s)' % (r["score"], r["label"], r["spec"], r["date"]) for r in BENCH_REFS)
    return "&#9670; Measured by us on this scale: " + items + "."
PCBENCH_TOOL = PCBENCH_TOOL.replace("__BENCH_REF_MARKS__", _bench_ref_marks()).replace("__BENCH_REF_LIST__", _bench_ref_list()).replace("__BENCHV__", BENCHV)


# Shared QR code generator (client-side render, any link/text/email/phone/sms, no key) — /qr-code-generator/
QRGEN_TOOL = r'''    <section class="section" aria-label="QR code generator" id="qgtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE QR CODE GENERATOR</p>
          <h2 class="section-title section-title--center" data-title>Make a QR code in seconds<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Turn any link, text, email or phone number into a scannable QR code &mdash; great for menus, posters, business cards, review links and more. Free, made in your browser, download as an image.</p>
        </div>
        <div id="qg" data-reveal>
          <div class="qg-grid">
            <form class="qg-form" id="qg-form" novalidate>
              <label class="qg-f"><span>What should the QR code do?</span>
                <select id="qg-type">
                  <option value="url">Open a website / link</option>
                  <option value="text">Show some text</option>
                  <option value="email">Start an email</option>
                  <option value="phone">Dial a phone number</option>
                  <option value="sms">Send a text message</option>
                </select>
              </label>
              <label class="qg-f" id="qg-main-wrap"><span id="qg-main-label">Website address</span><input id="qg-main" autocomplete="off" spellcheck="false" placeholder="yourbusiness.co.uk"></label>
              <label class="qg-f" id="qg-extra-wrap" hidden><span id="qg-extra-label">Subject (optional)</span><input id="qg-extra" autocomplete="off" placeholder="Enquiry from your poster"></label>
              <label class="qg-f qg-colour"><span>QR colour</span><input type="color" id="qg-fg" value="#070d22"></label>
              <p class="qg-presets">Quick start: <button type="button" class="qg-chip" data-preset="review">&#11088; A &ldquo;review us on Google&rdquo; code</button></p>
            </form>
            <div class="qg-out">
              <div class="qg-placeholder" id="qg-ph">Your QR code appears here &#128241;</div>
              <div class="qg-card" id="qg-card" hidden><div class="qg-qr" id="qg-qr"></div></div>
              <button type="button" class="button qg-dl" id="qg-dl" hidden>Download as image &#8595;</button>
            </div>
          </div>
          <p class="qg-hint">&#128274; Made entirely in your browser &mdash; nothing is sent or stored. Tip: print it big enough to scan from where people stand.</p>
        </div>
        <div class="qg-fix">
          <h3>Want QR codes working for your business?</h3>
          <p>From Google-review codes on your receipts to Wi-Fi codes for guests and smart links on your marketing, we help Dorset businesses use the little things that make a big difference &mdash; and sort the tech behind them.</p>
          <div class="qg-fix-cta"><a class="button primary" href="/contact/">Talk to a techie &#8594;</a><a class="button qg-ghost" href="/wifi-qr-code-generator/">Wi-Fi QR generator</a></div>
        </div>
      </div>
      <style>
      #qg{max-width:820px;margin:0 auto}
      #qg .qg-grid{display:grid;grid-template-columns:1fr 1fr;gap:1.6rem;align-items:start}
      #qg .qg-form{display:flex;flex-direction:column;gap:.9rem}
      #qg .qg-f{display:flex;flex-direction:column;gap:.35rem;font-size:.88rem}
      #qg .qg-f input,#qg .qg-f select{font:inherit;padding:.75rem .9rem;border-radius:10px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit}
      #qg .qg-f input:focus,#qg .qg-f select:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #qg .qg-colour{flex-direction:row;align-items:center;justify-content:space-between}
      #qg .qg-colour input[type=color]{width:52px;height:34px;padding:2px;border-radius:8px;background:transparent;border:1px solid rgba(255,255,255,.2);cursor:pointer}
      #qg .qg-presets{margin:.2rem 0 0;font-size:.8rem;color:var(--muted,#9aa6c2)}
      #qg .qg-chip{font:inherit;font-size:.8rem;cursor:pointer;background:rgba(55,194,194,.1);border:1px solid rgba(55,194,194,.35);color:var(--cyan,#37c2c2);border-radius:999px;padding:.3rem .7rem;margin-left:.3rem}
      #qg .qg-out{display:flex;flex-direction:column;align-items:center;gap:1rem;justify-content:center;min-height:220px}
      #qg .qg-placeholder{color:var(--muted,#9aa6c2);font-size:.9rem;text-align:center;border:1px dashed rgba(255,255,255,.18);border-radius:14px;padding:2.5rem 1rem;width:100%}
      #qg .qg-card{background:#fff;border-radius:16px;padding:1.1rem;max-width:260px}
      #qg .qg-qr svg{display:block;width:100%;height:auto;border-radius:6px}
      #qg .qg-dl{background:transparent;border:1px solid var(--cyan,#37c2c2);color:var(--cyan,#37c2c2)}
      #qg .qg-hint{text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);margin:1.2rem 0 0;line-height:1.5}
      #qgtool .qg-fix{max-width:820px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #qgtool .qg-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #qgtool .qg-fix p{margin:0 auto 1.1rem;max-width:54ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #qgtool .qg-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #qgtool .qg-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      @media(max-width:640px){#qg .qg-grid{grid-template-columns:1fr}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('qg'); if(!root) return;
        var LIB='/js/vendor/qrcode-generator-1.4.4-qrcode.js?v=1', libp=null;
        var REVIEW='https://search.google.com/local/writereview?placeid=ChIJlTb8YRuic0gRCRczduB8OFI';
        var typ=root.querySelector('#qg-type'), main=root.querySelector('#qg-main'), mainLbl=root.querySelector('#qg-main-label');
        var extraWrap=root.querySelector('#qg-extra-wrap'), extra=root.querySelector('#qg-extra'), extraLbl=root.querySelector('#qg-extra-label');
        var fg=root.querySelector('#qg-fg'), ph=root.querySelector('#qg-ph'), card=root.querySelector('#qg-card'), qrbox=root.querySelector('#qg-qr'), dl=root.querySelector('#qg-dl');
        var META={ url:{lbl:'Website address',ph:'yourbusiness.co.uk',extra:null},
          text:{lbl:'Your text',ph:'Anything you like',extra:null},
          email:{lbl:'Email address',ph:'you@business.co.uk',extra:'Subject (optional)'},
          phone:{lbl:'Phone number',ph:'01202 775566',extra:null},
          sms:{lbl:'Phone number',ph:'07520 615332',extra:'Message (optional)'} };
        function ensureLib(){ if(window.qrcode) return Promise.resolve(); if(libp) return libp; libp=new Promise(function(res,rej){ var s=document.createElement('script'); s.src=LIB; s.onload=res; s.onerror=rej; document.head.appendChild(s); }); return libp; }
        function build(){
          var t=typ.value, v=main.value.trim(), x=extra.value.trim(), out='';
          if(t==='url'){ if(!v) return ''; out=/^[a-z][a-z0-9+.\-]*:\/\//i.test(v)?v:('https://'+v); }
          else if(t==='text'){ out=main.value; }
          else if(t==='email'){ if(!v) return ''; out='mailto:'+v+(x?('?subject='+encodeURIComponent(x)):''); }
          else if(t==='phone'){ if(!v) return ''; out='tel:'+v.replace(/[^\d+]/g,''); }
          else if(t==='sms'){ if(!v) return ''; out='sms:'+v.replace(/[^\d+]/g,'')+(x?('?body='+encodeURIComponent(x)):''); }
          return out;
        }
        function render(){
          var data=build();
          if(!data){ ph.hidden=false; card.hidden=true; dl.hidden=true; ph.textContent='Your QR code appears here 📱'; return; }
          ensureLib().then(function(){
            var qr; try{ qr=window.qrcode(0,'M'); qr.addData(data); qr.make(); }
            catch(e){ for(var t=1;t<=25;t++){ try{ qr=window.qrcode(t,'M'); qr.addData(data); qr.make(); break; }catch(e2){} } }
            if(!qr){ ph.hidden=false; ph.textContent='That’s a bit too long for one QR code — try a shorter link.'; card.hidden=true; dl.hidden=true; return; }
            var n=qr.getModuleCount(), cell=8, m=4, size=(n+m*2)*cell, col=fg.value||'#070d22';
            var sv='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+size+' '+size+'" role="img" aria-label="QR code"><rect width="'+size+'" height="'+size+'" fill="#ffffff"/>';
            for(var r=0;r<n;r++){ for(var c=0;c<n;c++){ if(qr.isDark(r,c)) sv+='<rect x="'+((c+m)*cell)+'" y="'+((r+m)*cell)+'" width="'+cell+'" height="'+cell+'" fill="'+col+'"/>'; } }
            sv+='</svg>'; qrbox.innerHTML=sv; ph.hidden=true; card.hidden=false; dl.hidden=false;
          }).catch(function(){ ph.hidden=false; ph.textContent='Couldn’t load the QR generator — check your connection and try again.'; });
        }
        function syncType(){ var t=typ.value, meta=META[t]; mainLbl.textContent=meta.lbl; main.placeholder=meta.ph;
          if(meta.extra){ extraLbl.textContent=meta.extra; extraWrap.hidden=false; } else { extraWrap.hidden=true; extra.value=''; } render(); }
        typ.addEventListener('change',syncType);
        main.addEventListener('input',render); extra.addEventListener('input',render); fg.addEventListener('input',render);
        root.querySelectorAll('.qg-chip').forEach(function(b){ b.addEventListener('click',function(){ if(b.getAttribute('data-preset')==='review'){ typ.value='url'; syncType(); main.value=REVIEW; render(); } }); });
        dl.addEventListener('click',function(){
          var svg=qrbox.querySelector('svg'); if(!svg) return;
          var xml=new XMLSerializer().serializeToString(svg), img=new Image();
          img.onload=function(){ var cv=document.createElement('canvas'); cv.width=640; cv.height=640; var ctx=cv.getContext('2d'); ctx.fillStyle='#fff'; ctx.fillRect(0,0,640,640); ctx.drawImage(img,0,0,640,640); var a=document.createElement('a'); a.download='qr-code.png'; a.href=cv.toDataURL('image/png'); a.click(); };
          img.src='data:image/svg+xml;base64,'+btoa(unescape(encodeURIComponent(xml)));
        });
        syncType();
      })();
      </script>
    </section>'''

# Shared email signature generator (client-side, table-based email-safe HTML, no key) — /email-signature-generator/
SIGGEN_TOOL = r'''    <section class="section" aria-label="Email signature generator" id="sgtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE SIGNATURE GENERATOR</p>
          <h2 class="section-title section-title--center" data-title>A professional email signature in one minute<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Fill in your details, watch the live preview, then copy it straight into Outlook, Gmail or Apple Mail. Built the proper way (email-safe HTML), made in your browser, nothing stored.</p>
        </div>
        <div id="sg" data-reveal>
          <div class="sg-grid">
            <form class="sg-form" id="sg-form" novalidate>
              <label class="sg-f"><span>Full name</span><input id="sg-name" autocomplete="off" placeholder="Sam Taylor"></label>
              <label class="sg-f"><span>Job title</span><input id="sg-title" autocomplete="off" placeholder="Office Manager"></label>
              <label class="sg-f"><span>Company</span><input id="sg-co" autocomplete="off" placeholder="Taylor &amp; Co Ltd"></label>
              <label class="sg-f"><span>Phone</span><input id="sg-tel" autocomplete="off" placeholder="01202 000000"></label>
              <label class="sg-f"><span>Mobile (optional)</span><input id="sg-mob" autocomplete="off" placeholder="07000 000000"></label>
              <label class="sg-f"><span>Email</span><input id="sg-em" autocomplete="off" spellcheck="false" placeholder="sam@taylorco.co.uk"></label>
              <label class="sg-f"><span>Website (optional)</span><input id="sg-web" autocomplete="off" spellcheck="false" placeholder="taylorco.co.uk"></label>
              <label class="sg-f"><span>Extra line (optional &mdash; e.g. company no., opening hours)</span><input id="sg-extra" autocomplete="off" placeholder="Registered in England &amp; Wales No. 1234567"></label>
              <div class="sg-row">
                <label class="sg-f sg-colour"><span>Accent colour</span><input type="color" id="sg-col" value="#1d6fe3"></label>
                <label class="sg-f"><span>Style</span><select id="sg-style"><option value="bar">Classic (accent bar)</option><option value="compact">Compact (one-liner)</option></select></label>
              </div>
            </form>
            <div class="sg-out">
              <p class="sg-out-label">Live preview</p>
              <div class="sg-card"><div id="sg-preview"></div></div>
              <div class="sg-btns">
                <button type="button" class="button primary" id="sg-copy">Copy signature</button>
                <button type="button" class="button sg-ghost" id="sg-copyhtml">Copy HTML code</button>
              </div>
              <p class="sg-hint" id="sg-hint">&#128274; Made in your browser &mdash; nothing is sent or stored. Paste it into your email app&rsquo;s signature settings (guides below).</p>
            </div>
          </div>
        </div>
        <div class="sg-fix">
          <h3>Want signatures rolled out for the whole team?</h3>
          <p>We set up consistent, professional signatures across Microsoft 365 and Google Workspace &mdash; centrally managed so every email leaving your business looks the part, and nobody can break them.</p>
          <div class="sg-fix-cta"><a class="button primary" href="/contact/">Sort my team&rsquo;s email &#8594;</a><a class="button sg-ghost" href="/microsoft-365-support/">Microsoft 365 support</a></div>
        </div>
      </div>
      <style>
      #sg{max-width:900px;margin:0 auto}
      #sg .sg-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:1.6rem;align-items:start}
      #sg .sg-form{display:flex;flex-direction:column;gap:.7rem}
      #sg .sg-f{display:flex;flex-direction:column;gap:.3rem;font-size:.85rem}
      #sg .sg-f input,#sg .sg-f select{font:inherit;padding:.65rem .85rem;border-radius:10px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit}
      #sg .sg-f input:focus,#sg .sg-f select:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #sg .sg-row{display:flex;gap:.8rem}
      #sg .sg-row .sg-f{flex:1}
      #sg .sg-colour input[type=color]{width:100%;height:42px;padding:2px;border-radius:8px;background:transparent;border:1px solid rgba(255,255,255,.2);cursor:pointer}
      #sg .sg-out{position:sticky;top:90px}
      #sg .sg-out-label{font-size:.7rem;text-transform:uppercase;letter-spacing:.07em;color:var(--muted,#9aa6c2);margin:0 0 .5rem}
      #sg .sg-card{background:#fff;border-radius:14px;padding:1.4rem;min-height:140px;overflow-x:auto}
      #sg .sg-btns{display:flex;gap:.7rem;flex-wrap:wrap;margin-top:1rem}
      #sg .sg-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #sg .button.done{border-color:#2ecc71;color:#2ecc71}
      #sg .sg-hint{font-size:.76rem;color:var(--muted,#9aa6c2);margin:.9rem 0 0;line-height:1.5}
      #sgtool .sg-fix{max-width:900px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #sgtool .sg-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #sgtool .sg-fix p{margin:0 auto 1.1rem;max-width:56ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #sgtool .sg-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #sgtool .sg-fix .sg-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      @media(max-width:700px){#sg .sg-grid{grid-template-columns:1fr}#sg .sg-out{position:static}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('sg'); if(!root) return;
        function q(id){ return root.querySelector(id); }
        var F={name:q('#sg-name'),title:q('#sg-title'),co:q('#sg-co'),tel:q('#sg-tel'),mob:q('#sg-mob'),em:q('#sg-em'),web:q('#sg-web'),extra:q('#sg-extra'),col:q('#sg-col'),style:q('#sg-style')};
        var prev=q('#sg-preview');
        function esc(s){ var d=document.createElement('div'); d.textContent=(s==null?'':s); return d.innerHTML; }
        function telHref(v){ return 'tel:'+String(v).replace(/[^\d+]/g,''); }
        function webHref(v){ return /^[a-z][a-z0-9+.\-]*:\/\//i.test(v)?v:('https://'+v); }
        function webLabel(v){ return String(v).replace(/^https?:\/\//i,'').replace(/\/$/,''); }
        function build(){
          var col=F.col.value||'#1d6fe3';
          var name=esc(F.name.value.trim()), title=esc(F.title.value.trim()), co=esc(F.co.value.trim());
          var tel=F.tel.value.trim(), mob=F.mob.value.trim(), em=F.em.value.trim(), web=F.web.value.trim(), extra=esc(F.extra.value.trim());
          if(!name&&!title&&!co&&!tel&&!mob&&!em&&!web) return '';
          var base='font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#222222;line-height:1.5;';
          var link='color:'+col+';text-decoration:none;';
          var bits=[];
          if(tel) bits.push('<a href="'+telHref(tel)+'" style="'+link+'">'+esc(tel)+'</a>');
          if(mob) bits.push('<a href="'+telHref(mob)+'" style="'+link+'">'+esc(mob)+'</a>');
          if(em) bits.push('<a href="mailto:'+esc(em)+'" style="'+link+'">'+esc(em)+'</a>');
          if(web) bits.push('<a href="'+esc(webHref(web))+'" style="'+link+'">'+esc(webLabel(web))+'</a>');
          var contact=bits.join('<span style="color:#bbbbbb">&nbsp;&nbsp;&middot;&nbsp;&nbsp;</span>');
          var roleLine=[title,co].filter(Boolean).join('<span style="color:#bbbbbb">&nbsp;&middot;&nbsp;</span>');
          if(F.style.value==='compact'){
            var parts=[];
            if(name) parts.push('<span style="font-weight:bold;color:'+col+'">'+name+'</span>');
            if(roleLine) parts.push('<span style="color:#555555">'+roleLine+'</span>');
            var top=parts.join('<span style="color:#bbbbbb">&nbsp;&nbsp;|&nbsp;&nbsp;</span>');
            return '<table cellpadding="0" cellspacing="0" border="0" style="'+base+'"><tr><td>'+
              (top?('<div>'+top+'</div>'):'')+(contact?('<div style="margin-top:2px">'+contact+'</div>'):'')+
              (extra?('<div style="margin-top:4px;font-size:11px;color:#999999">'+extra+'</div>'):'')+'</td></tr></table>';
          }
          return '<table cellpadding="0" cellspacing="0" border="0" style="'+base+'"><tr>'+
            '<td style="border-left:3px solid '+col+';padding-left:14px">'+
            (name?('<div style="font-size:16px;font-weight:bold;color:'+col+'">'+name+'</div>'):'')+
            (roleLine?('<div style="color:#555555">'+roleLine+'</div>'):'')+
            (contact?('<div style="margin-top:7px">'+contact+'</div>'):'')+
            (extra?('<div style="margin-top:7px;font-size:11px;color:#999999">'+extra+'</div>'):'')+
            '</td></tr></table>';
        }
        function render(){ prev.innerHTML=build()||'<span style="color:#999">Start typing to see your signature&hellip;</span>'; }
        Object.keys(F).forEach(function(k){ F[k].addEventListener('input',render); F[k].addEventListener('change',render); });
        function flash(btn,txt){ var old=btn.textContent; btn.textContent=txt; btn.classList.add('done'); setTimeout(function(){ btn.textContent=old; btn.classList.remove('done'); },1800); }
        q('#sg-copy').addEventListener('click',function(){
          var btn=this, html=build(); if(!html) return;
          function fallback(){ try{ var r=document.createRange(); r.selectNodeContents(prev); var sel=window.getSelection(); sel.removeAllRanges(); sel.addRange(r); document.execCommand('copy'); sel.removeAllRanges(); flash(btn,'Copied!'); }catch(e){} }
          if(navigator.clipboard&&window.ClipboardItem){
            try{ navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([html],{type:'text/html'}),'text/plain':new Blob([prev.innerText],{type:'text/plain'})})]).then(function(){ flash(btn,'Copied!'); }).catch(fallback); }catch(e){ fallback(); }
          } else fallback();
        });
        q('#sg-copyhtml').addEventListener('click',function(){
          var btn=this, html=build(); if(!html) return;
          if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(html).then(function(){ flash(btn,'Copied!'); }).catch(function(){}); }
          else{ var ta=document.createElement('textarea'); ta.value=html; document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); flash(btn,'Copied!'); }catch(e){} document.body.removeChild(ta); }
        });
        render();
      })();
      </script>
    </section>'''

# Shared SSL certificate checker (server-side lookup via api/ssl-check.php) — /ssl-checker/
SSLCHECK_TOOL = r'''    <section class="section" aria-label="SSL certificate checker" id="ssltool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE SSL CHECK</p>
          <h2 class="section-title section-title--center" data-title>Is your website&rsquo;s padlock healthy?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Check any website&rsquo;s SSL certificate &mdash; is it valid, who issued it, and crucially <strong>when does it expire</strong>. An expired certificate scares every visitor away overnight.</p>
        </div>
        <div id="sslc" data-reveal>
          <form class="sl-form" id="sl-form" novalidate>
            <input type="text" id="sl-domain" inputmode="url" autocomplete="off" spellcheck="false" placeholder="yourbusiness.co.uk" aria-label="Domain to check">
            <button type="submit" class="button primary sl-go">Check certificate</button>
          </form>
          <p class="sl-hint">Free and instant &mdash; we read the certificate your site presents to every visitor. Nothing is stored.</p>
          <div class="sl-loading" id="sl-loading" hidden><div class="sl-spinner" aria-hidden="true"></div><p>Reading the certificate&hellip;</p></div>
          <div class="sl-error" id="sl-error" hidden></div>
          <div class="sl-results" id="sl-results" hidden>
            <div id="sl-verdict"></div>
            <div class="sl-rows" id="sl-rows"></div>
            <div class="sl-fix">
              <h3>Never think about certificates again</h3>
              <p>Our managed hosting renews certificates automatically and we watch them so you don&rsquo;t have to &mdash; alongside fast hosting, backups and real local support.</p>
              <div class="sl-fix-cta"><a class="button primary" href="/web-design-hosting/">Managed hosting &#8594;</a><a class="button sl-ghost" href="/contact/">Ask a techie</a></div>
            </div>
          </div>
        </div>
      </div>
      <style>
      #sslc{max-width:720px;margin:0 auto}
      #sslc .sl-form{display:flex;gap:.6rem;flex-wrap:wrap}
      #sslc #sl-domain{flex:1 1 240px;min-width:0;padding:.95rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #sslc #sl-domain:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #sslc .sl-hint{font-size:.78rem;color:var(--muted,#9aa6c2);margin:.6rem 0 0}
      #sslc .sl-loading{text-align:center;padding:2rem 1rem}
      #sslc .sl-spinner{width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:sl-spin 1s linear infinite}
      @keyframes sl-spin{to{transform:rotate(360deg)}}
      #sslc .sl-error{margin-top:1.3rem;padding:1rem 1.2rem;border-radius:12px;border:1px solid rgba(231,76,60,.45);background:rgba(231,76,60,.1);font-size:.92rem;line-height:1.55}
      #sslc .sl-results{margin-top:1.8rem}
      #sslc .sl-verdict-box{text-align:center;padding:1.6rem;border-radius:16px;border:1px solid rgba(255,255,255,.12);margin-bottom:1.2rem}
      #sslc .sl-v-dom{margin:0;font-size:.85rem;color:var(--muted,#9aa6c2);word-break:break-all}
      #sslc .sl-v-g{margin:.2rem 0 .4rem;font-size:1.7rem;font-weight:800}
      #sslc .sl-v-m{margin:0 auto;max-width:52ch;font-size:.94rem;line-height:1.6;color:var(--muted,#9aa6c2)}
      #sslc .good{border-color:rgba(46,204,113,.4);background:rgba(46,204,113,.08)} #sslc .good .sl-v-g{color:#2ecc71}
      #sslc .avg{border-color:rgba(241,196,15,.4);background:rgba(241,196,15,.08)} #sslc .avg .sl-v-g{color:#f1c40f}
      #sslc .poor{border-color:rgba(231,76,60,.4);background:rgba(231,76,60,.1)} #sslc .poor .sl-v-g{color:#e74c3c}
      #sslc .sl-rows{display:flex;flex-direction:column;gap:.55rem}
      #sslc .sl-row{display:flex;justify-content:space-between;gap:1rem;padding:.7rem 1rem;border-radius:10px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08);font-size:.88rem}
      #sslc .sl-row b{color:#fff;font-weight:600}
      #sslc .sl-row span{color:var(--muted,#9aa6c2);text-align:right;word-break:break-word}
      #sslc .sl-fix{margin-top:1.8rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #sslc .sl-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #sslc .sl-fix p{margin:0 auto 1.1rem;max-width:52ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #sslc .sl-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #sslc .sl-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      @media(max-width:560px){#sslc .sl-go{flex:1 1 100%}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('sslc'); if(!root) return;
        var form=root.querySelector('#sl-form'), input=root.querySelector('#sl-domain');
        var load=root.querySelector('#sl-loading'), err=root.querySelector('#sl-error'), res=root.querySelector('#sl-results');
        function esc(s){ var d=document.createElement('div'); d.textContent=(s==null?'':s); return d.innerHTML; }
        var ERRS={'bad-domain':'That doesn&rsquo;t look like a valid domain &mdash; just the domain, e.g. yourbusiness.co.uk.','no-dns':'That domain doesn&rsquo;t point anywhere (no DNS record found).','unreachable':'We couldn&rsquo;t reach that site on the secure port (443) &mdash; it may not have HTTPS at all.','rate':'The checker is busy &mdash; try again in a minute.','parse':'We reached the site but couldn&rsquo;t read its certificate.'};
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var v=input.value.trim(); if(!v){ input.focus(); return; }
          res.hidden=true; err.hidden=true; load.hidden=false; var btn=form.querySelector('.sl-go'); btn.disabled=true;
          fetch('/api/ssl-check.php?domain='+encodeURIComponent(v),{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){
            load.hidden=true; btn.disabled=false;
            if(!j||!j.ok){ err.innerHTML=ERRS[(j&&j.error)||'']||'Something went wrong &mdash; please try again.'; err.hidden=false; return; }
            var v2;
            if(j.expired) v2={g:'Certificate EXPIRED',c:'poor',m:'This certificate expired &mdash; visitors are seeing security warnings instead of the website. This needs fixing today.'};
            else if(j.notYet) v2={g:'Not yet valid',c:'poor',m:'The certificate&rsquo;s start date is in the future &mdash; usually a server clock or setup problem.'};
            else if(!j.trusted||j.selfSigned) v2={g:'Not trusted',c:'poor',m:(j.selfSigned?'It&rsquo;s a self-signed certificate':'Browsers don&rsquo;t trust this certificate&rsquo;s chain')+' &mdash; visitors will see a security warning.'};
            else if(!j.matches) v2={g:'Wrong certificate',c:'avg',m:'The certificate doesn&rsquo;t cover this exact domain name &mdash; some visitors will hit warnings.'};
            else if(j.daysLeft<=21) v2={g:'Expiring soon &mdash; '+j.daysLeft+' day'+(j.daysLeft===1?'':'s'),c:'avg',m:'Still working, but renewal time. If auto-renewal is set up properly you&rsquo;ll be fine &mdash; worth confirming now, not after it lapses.'};
            else v2={g:'Valid &amp; trusted',c:'good',m:'The padlock is healthy: trusted issuer, correct domain, and '+j.daysLeft+' days before renewal is due.'};
            root.querySelector('#sl-verdict').innerHTML='<div class="sl-verdict-box '+v2.c+'"><p class="sl-v-dom">'+esc(j.host)+'</p><p class="sl-v-g">'+v2.g+'</p><p class="sl-v-m">'+v2.m+'</p></div>';
            window.ttToolDone&&window.ttToolDone("ssl-checker");
            function row(k,val){ return '<div class="sl-row"><b>'+k+'</b><span>'+val+'</span></div>'; }
            root.querySelector('#sl-rows').innerHTML=
              row('Issued to',esc(j.subject))+
              row('Issued by',esc(j.issuer))+
              row('Valid',esc(j.validFrom)+' &#8594; '+esc(j.validTo))+
              row('Days remaining',(j.daysLeft>=0?j.daysLeft+' days':'expired '+Math.abs(j.daysLeft)+' days ago'))+
              row('Trusted by browsers',j.trusted?'Yes':'No')+
              row('Names covered',j.sanCount||1);
            res.hidden=false;
            try{ res.scrollIntoView({behavior:'smooth',block:'start'}); }catch(x){}
          }).catch(function(){ load.hidden=true; btn.disabled=false; err.innerHTML='We couldn&rsquo;t run the check just now &mdash; please try again.'; err.hidden=false; });
        });
      })();
      </script>
    </section>'''

# Shared domain expiry checker (RDAP via api/domain-check.php) — /domain-expiry-checker/
DOMEXP_TOOL = r'''    <section class="section" aria-label="Domain expiry checker" id="dxtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE DOMAIN CHECK</p>
          <h2 class="section-title section-title--center" data-title>When does your domain expire?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Businesses really do lose their domain &mdash; and with it their website and email &mdash; because a renewal slipped by. Check any domain&rsquo;s renewal date straight from the official registry.</p>
        </div>
        <div id="dx" data-reveal>
          <form class="dx-form" id="dx-form" novalidate>
            <input type="text" id="dx-domain" inputmode="url" autocomplete="off" spellcheck="false" placeholder="yourbusiness.co.uk" aria-label="Domain to check">
            <button type="submit" class="button primary dx-go">Check expiry date</button>
          </form>
          <p class="dx-hint">Live from the registry&rsquo;s official records (RDAP) &mdash; free, nothing stored.</p>
          <div class="dx-loading" id="dx-loading" hidden><div class="dx-spinner" aria-hidden="true"></div><p>Asking the registry&hellip;</p></div>
          <div class="dx-error" id="dx-error" hidden></div>
          <div class="dx-results" id="dx-results" hidden>
            <div id="dx-verdict"></div>
            <div class="dx-rows" id="dx-rows"></div>
            <div class="dx-fix">
              <h3>Domains, quietly looked after</h3>
              <p>We manage domains, DNS and renewals for Dorset businesses so nothing ever lapses &mdash; and if your domain is with a registrar you&rsquo;ve lost track of, we&rsquo;ll untangle it.</p>
              <div class="dx-fix-cta"><a class="button primary" href="/contact/">Look after my domain &#8594;</a><a class="button dx-ghost" href="/dns-lookup/">DNS lookup</a></div>
            </div>
          </div>
        </div>
      </div>
      <style>
      #dx{max-width:720px;margin:0 auto}
      #dx .dx-form{display:flex;gap:.6rem;flex-wrap:wrap}
      #dx #dx-domain{flex:1 1 240px;min-width:0;padding:.95rem 1.1rem;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:inherit;font:inherit}
      #dx #dx-domain:focus{outline:none;border-color:var(--cyan,#37c2c2)}
      #dx .dx-hint{font-size:.78rem;color:var(--muted,#9aa6c2);margin:.6rem 0 0}
      #dx .dx-loading{text-align:center;padding:2rem 1rem}
      #dx .dx-spinner{width:44px;height:44px;border-radius:50%;border:3px solid rgba(255,255,255,.14);border-top-color:var(--cyan,#37c2c2);margin:0 auto 1rem;animation:dx-spin 1s linear infinite}
      @keyframes dx-spin{to{transform:rotate(360deg)}}
      #dx .dx-error{margin-top:1.3rem;padding:1rem 1.2rem;border-radius:12px;border:1px solid rgba(231,76,60,.45);background:rgba(231,76,60,.1);font-size:.92rem;line-height:1.55}
      #dx .dx-results{margin-top:1.8rem}
      #dx .dx-verdict-box{text-align:center;padding:1.6rem;border-radius:16px;border:1px solid rgba(255,255,255,.12);margin-bottom:1.2rem}
      #dx .dx-v-dom{margin:0;font-size:.85rem;color:var(--muted,#9aa6c2);word-break:break-all}
      #dx .dx-v-g{margin:.2rem 0 .4rem;font-size:1.7rem;font-weight:800}
      #dx .dx-v-m{margin:0 auto;max-width:52ch;font-size:.94rem;line-height:1.6;color:var(--muted,#9aa6c2)}
      #dx .good{border-color:rgba(46,204,113,.4);background:rgba(46,204,113,.08)} #dx .good .dx-v-g{color:#2ecc71}
      #dx .avg{border-color:rgba(241,196,15,.4);background:rgba(241,196,15,.08)} #dx .avg .dx-v-g{color:#f1c40f}
      #dx .poor{border-color:rgba(231,76,60,.4);background:rgba(231,76,60,.1)} #dx .poor .dx-v-g{color:#e74c3c}
      #dx .dx-rows{display:flex;flex-direction:column;gap:.55rem}
      #dx .dx-row{display:flex;justify-content:space-between;gap:1rem;padding:.7rem 1rem;border-radius:10px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08);font-size:.88rem}
      #dx .dx-row b{color:#fff;font-weight:600}
      #dx .dx-row span{color:var(--muted,#9aa6c2);text-align:right;word-break:break-word}
      #dx .dx-fix{margin-top:1.8rem;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #dx .dx-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #dx .dx-fix p{margin:0 auto 1.1rem;max-width:52ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #dx .dx-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #dx .dx-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      @media(max-width:560px){#dx .dx-go{flex:1 1 100%}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('dx'); if(!root) return;
        var form=root.querySelector('#dx-form'), input=root.querySelector('#dx-domain');
        var load=root.querySelector('#dx-loading'), err=root.querySelector('#dx-error'), res=root.querySelector('#dx-results');
        function esc(s){ var d=document.createElement('div'); d.textContent=(s==null?'':s); return d.innerHTML; }
        var STATUS={ 'client transfer prohibited':'Transfer-locked (good)','clienttransferprohibited':'Transfer-locked (good)','client delete prohibited':'Delete-locked (good)','clientdeleteprohibited':'Delete-locked (good)','client update prohibited':'Update-locked','clientupdateprohibited':'Update-locked','active':'Active','registered until expiry date':'Registered','server hold':'&#9888; On hold','serverhold':'&#9888; On hold' };
        form.addEventListener('submit',function(e){
          e.preventDefault();
          var v=input.value.trim(); if(!v){ input.focus(); return; }
          res.hidden=true; err.hidden=true; load.hidden=false; var btn=form.querySelector('.dx-go'); btn.disabled=true;
          fetch('/api/domain-check.php?domain='+encodeURIComponent(v),{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){
            load.hidden=true; btn.disabled=false;
            if(!j||!j.ok){ var m={'bad-domain':'That doesn&rsquo;t look like a valid domain name.','not-found':'The registry has no record of that domain &mdash; check the spelling (some country domains don&rsquo;t publish records).','rate':'The checker is busy &mdash; try again in a minute.'}[(j&&j.error)||'']; err.innerHTML=m||'Something went wrong &mdash; please try again.'; err.hidden=false; return; }
            var d=j.daysLeft, v2;
            if(d==null) v2={g:'Registered',c:'good',m:'This registry doesn&rsquo;t publish an expiry date, but the domain is registered'+(j.registrar?(' with '+esc(j.registrar)):'')+'.'};
            else if(d<0) v2={g:'EXPIRED',c:'poor',m:'This domain&rsquo;s registration has lapsed &mdash; if it&rsquo;s yours, contact the registrar immediately; there&rsquo;s often a short grace period to save it.'};
            else if(d<30) v2={g:'Renew NOW &mdash; '+d+' days left',c:'poor',m:'Under a month to renewal. If auto-renew isn&rsquo;t on (or the card on file has expired), the website and email on this domain will stop.'};
            else if(d<60) v2={g:'Renewal coming up &mdash; '+d+' days',c:'avg',m:'Renewal is close. Two minutes now to confirm auto-renew is on saves a very bad week later.'};
            else v2={g:'Safe &mdash; '+d+' days to renewal',c:'good',m:'No action needed for a while. Still worth having auto-renew on and card details current with your registrar.'};
            root.querySelector('#dx-verdict').innerHTML='<div class="dx-verdict-box '+v2.c+'"><p class="dx-v-dom">'+esc(j.domain)+'</p><p class="dx-v-g">'+v2.g+'</p><p class="dx-v-m">'+v2.m+'</p></div>';
            function row(k,val){ return val?('<div class="dx-row"><b>'+k+'</b><span>'+val+'</span></div>'):''; }
            var sts=(j.statuses||[]).map(function(s){ var k=String(s).toLowerCase(); return STATUS[k]||esc(s); }).join(' &middot; ');
            root.querySelector('#dx-rows').innerHTML=
              row('Expires',esc(j.expires))+
              row('Registrar',esc(j.registrar))+
              row('Registered since',esc(j.created))+
              row('Status',sts);
            res.hidden=false;
            window.ttToolDone&&window.ttToolDone("domain-expiry-checker");
            try{ res.scrollIntoView({behavior:'smooth',block:'start'}); }catch(x){}
          }).catch(function(){ load.hidden=true; btn.disabled=false; err.innerHTML='We couldn&rsquo;t run the check just now &mdash; please try again.'; err.hidden=false; });
        });
      })();
      </script>
    </section>'''

# Shared off-grid battery & solar calculator (client-side maths, calibrated & labelled indicative) — /solar-battery-calculator/
SOLARCALC_TOOL = r'''    <section class="section" aria-label="Battery and solar calculator" id="soltool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE OFF-GRID CALCULATOR</p>
          <h2 class="section-title section-title--center" data-title>What battery &amp; solar do you actually need?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Tick what you run, say how long each day, and get an honest sizing for your leisure battery and solar panels &mdash; for campervans, boats, cabins and off-grid setups.</p>
        </div>
        <div id="solc" data-reveal>
          <div class="so-grid">
            <div class="so-loads" id="so-loads"></div>
            <div class="so-side">
              <label class="so-f"><span>Days of autonomy (cloudy-day buffer) <output id="so-auto-out">1.5</output></span><input type="range" id="so-auto" min="1" max="3" step="0.5" value="1.5"></label>
              <div class="so-custom">
                <p class="so-custom-t">Add your own device</p>
                <div class="so-custom-row"><input id="so-cw" type="number" min="1" max="3000" placeholder="Watts"><input id="so-ch" type="number" min="0.1" max="24" step="0.1" placeholder="Hours/day"><button type="button" class="button so-add" id="so-add">Add</button></div>
              </div>
              <div class="so-results" id="so-results">
                <div class="so-big"><span class="so-big-v" id="so-wh">0</span><span class="so-big-l">Wh per day (incl. 15% system losses)</span></div>
                <div class="so-row"><b>Daily draw at 12V</b><span id="so-ah">0 Ah</span></div>
                <div class="so-row"><b>Lithium battery</b><span id="so-li">&mdash;</span></div>
                <div class="so-row"><b>(AGM equivalent)</b><span id="so-agm">&mdash;</span></div>
                <div class="so-row"><b>Solar &mdash; summer</b><span id="so-pvs">&mdash;</span></div>
                <div class="so-row"><b>Solar &mdash; spring/autumn</b><span id="so-pvw">&mdash;</span></div>
              </div>
            </div>
          </div>
          <p class="so-note">Indicative sizing at 12V with 15% system losses, lithium ~90% / AGM ~50% usable capacity, and UK peak-sun averages (~4.2h summer, ~2.5h spring/autumn). <strong>UK winter sun is closer to 1 hour</strong> &mdash; plan on hook-up or charging from the engine (B2B) if you&rsquo;re out in winter. Every setup is different; we&rsquo;ll size yours properly before anything is fitted.</p>
          <div class="so-fix">
            <h3>Sized. Supplied. Fitted. Monitored.</h3>
            <p>We design and install Victron-based off-grid power &mdash; lithium, solar, B2B charging and remote monitoring &mdash; for boats, homes and off-grid buildings across Dorset. Our own support van runs on it (watch it live).</p>
            <div class="so-fix-cta"><a class="button primary" href="/off-grid-victron-energy/">See our off-grid work &#8594;</a><a class="button so-ghost" href="/contact/">Get a quote</a></div>
          </div>
        </div>
      </div>
      <style>
      #solc{max-width:920px;margin:0 auto}
      #solc .so-grid{display:grid;grid-template-columns:1.15fr 1fr;gap:1.6rem;align-items:start}
      #solc .so-loads{display:flex;flex-direction:column;gap:.5rem}
      #solc .so-load{display:flex;align-items:center;gap:.7rem;padding:.6rem .9rem;border-radius:11px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08)}
      #solc .so-load input[type=checkbox]{accent-color:var(--cyan,#37c2c2);width:1.1rem;height:1.1rem;flex:none}
      #solc .so-load .so-name{flex:1;font-size:.9rem}
      #solc .so-load .so-w{font-size:.72rem;color:var(--muted,#9aa6c2);white-space:nowrap}
      #solc .so-load input[type=number]{width:64px;font:inherit;font-size:.85rem;padding:.35rem .5rem;border-radius:8px;border:1px solid rgba(255,255,255,.15);background:rgba(255,255,255,.04);color:inherit}
      #solc .so-load .so-h-l{font-size:.7rem;color:var(--muted,#9aa6c2)}
      #solc .so-f{display:flex;flex-direction:column;gap:.4rem;font-size:.85rem;margin-bottom:1rem}
      #solc .so-f span{display:flex;justify-content:space-between}
      #solc .so-f output{color:var(--cyan,#37c2c2);font-weight:700}
      #solc input[type=range]{width:100%;accent-color:var(--cyan,#37c2c2);cursor:pointer}
      #solc .so-custom{padding: .9rem;border-radius:12px;border:1px dashed rgba(255,255,255,.18);margin-bottom:1rem}
      #solc .so-custom-t{margin:0 0 .5rem;font-size:.78rem;color:var(--muted,#9aa6c2)}
      #solc .so-custom-row{display:flex;gap:.5rem}
      #solc .so-custom-row input{flex:1;min-width:0;font:inherit;font-size:.85rem;padding:.5rem .6rem;border-radius:8px;border:1px solid rgba(255,255,255,.15);background:rgba(255,255,255,.04);color:inherit}
      #solc .so-add{padding:.5rem .9rem}
      #solc .so-results{padding:1.1rem;border-radius:14px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1)}
      #solc .so-big{text-align:center;margin-bottom:.9rem}
      #solc .so-big-v{display:block;font-size:2.3rem;font-weight:800;color:var(--cyan,#37c2c2);font-variant-numeric:tabular-nums}
      #solc .so-big-l{display:block;font-size:.68rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted,#9aa6c2);margin-top:.2rem}
      #solc .so-row{display:flex;justify-content:space-between;gap:.8rem;padding:.55rem 0;border-top:1px solid rgba(255,255,255,.07);font-size:.88rem}
      #solc .so-row b{color:#fff;font-weight:600}
      #solc .so-row span{color:var(--muted,#9aa6c2);text-align:right;font-variant-numeric:tabular-nums}
      #solc .so-note{margin:1.4rem auto 0;max-width:72ch;text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);line-height:1.6}
      #soltool .so-fix{max-width:920px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #soltool .so-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #soltool .so-fix p{margin:0 auto 1.1rem;max-width:56ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #soltool .so-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      #soltool .so-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      @media(max-width:700px){#solc .so-grid{grid-template-columns:1fr}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('solc'); if(!root) return;
        var PRESETS=[
          ['Compressor fridge',45,8,true],
          ['LED lights',10,4,true],
          ['Phone &amp; tablet charging',15,2,true],
          ['Laptop',60,3,false],
          ['TV / monitor',35,3,false],
          ['Wi-Fi router / 4G',10,12,false],
          ['Water pump',50,0.3,false],
          ['Diesel heater (fan &amp; pump)',15,6,false],
          ['CPAP machine',40,8,false],
          ['Microwave (via inverter)',800,0.2,false]
        ];
        var loadsEl=root.querySelector('#so-loads'), extra=[];
        function esc(s){ var d=document.createElement('div'); d.innerHTML=s; return d.innerHTML; }
        loadsEl.innerHTML=PRESETS.map(function(p,i){
          return '<label class="so-load"><input type="checkbox" data-i="'+i+'"'+(p[3]?' checked':'')+'><span class="so-name">'+p[0]+'</span><span class="so-w">'+p[1]+'W &times;</span><input type="number" data-h="'+i+'" value="'+p[2]+'" min="0" max="24" step="0.1"><span class="so-h-l">h/day</span></label>';
        }).join('');
        var auto=root.querySelector('#so-auto'), autoOut=root.querySelector('#so-auto-out');
        function fmtAh(ah){
          var sizes=[50,100,150,200,300,400,600,800];
          for(var i=0;i<sizes.length;i++){ if(ah<=sizes[i]) return ah+' Ah &mdash; e.g. '+(sizes[i]<=200?('1&times; '+sizes[i]+' Ah'):(Math.ceil(sizes[i]/200)+'&times; 200 Ah'))+' ';
          }
          return ah+' Ah (serious system &mdash; talk to us)';
        }
        function calc(){
          var wh=0;
          PRESETS.forEach(function(p,i){
            var cb=loadsEl.querySelector('[data-i="'+i+'"]'), hEl=loadsEl.querySelector('[data-h="'+i+'"]');
            if(cb&&cb.checked){ var h=parseFloat(hEl.value)||0; wh+=p[1]*Math.min(24,Math.max(0,h)); }
          });
          extra.forEach(function(x){ wh+=x.w*x.h; });
          var whLoss=wh*1.15, ahDay=whLoss/12, a=parseFloat(auto.value)||1.5;
          autoOut.textContent=a;
          root.querySelector('#so-wh').textContent=Math.round(whLoss);
          root.querySelector('#so-ah').textContent=(Math.round(ahDay*10)/10)+' Ah';
          if(wh<=0){ ['#so-li','#so-agm','#so-pvs','#so-pvw'].forEach(function(s){ root.querySelector(s).innerHTML='&mdash;'; }); return; }
          var li=Math.ceil(ahDay*a/0.9), agm=Math.ceil(ahDay*a/0.5);
          root.querySelector('#so-li').innerHTML=fmtAh(li);
          root.querySelector('#so-agm').innerHTML=agm+' Ah';
          root.querySelector('#so-pvs').innerHTML='~'+Math.ceil(whLoss/4.2*1.25)+' W of panels';
          root.querySelector('#so-pvw').innerHTML='~'+Math.ceil(whLoss/2.5*1.25)+' W of panels';
        }
        loadsEl.addEventListener('change',calc); loadsEl.addEventListener('input',calc); auto.addEventListener('input',calc);
        root.querySelector('#so-add').addEventListener('click',function(){
          var w=parseFloat(root.querySelector('#so-cw').value), h=parseFloat(root.querySelector('#so-ch').value);
          if(!(w>0)||!(h>0)) return;
          extra.push({w:Math.min(3000,w),h:Math.min(24,h)});
          var div=document.createElement('label'); div.className='so-load';
          div.innerHTML='<input type="checkbox" checked disabled><span class="so-name">Custom device</span><span class="so-w">'+Math.round(w)+'W &times; '+h+'h</span>';
          loadsEl.appendChild(div);
          root.querySelector('#so-cw').value=''; root.querySelector('#so-ch').value='';
          calc();
        });
        calc();
      })();
      </script>
    </section>'''

# Shared webcam / mic / speaker tester (getUserMedia + WebAudio, fully on-device) — /webcam-mic-test/
AVTEST_TOOL = r'''    <section class="section" aria-label="Webcam and microphone test" id="avtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE CAMERA &amp; MIC TEST</p>
          <h2 class="section-title section-title--center" data-title>Test your webcam, mic &amp; speakers<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Video call in ten minutes and nothing works? Test everything here first. <strong>Everything stays on your device</strong> &mdash; nothing is recorded, streamed or sent anywhere.</p>
        </div>
        <div id="av" data-reveal>
          <div class="av-grid">
            <div class="av-card">
              <h3>&#127909; Camera</h3>
              <video id="av-video" autoplay muted playsinline hidden></video>
              <p class="av-status" id="av-cam-status">Click to see what your camera sees.</p>
              <button type="button" class="button primary" id="av-cam-btn">Test my camera</button>
            </div>
            <div class="av-card">
              <h3>&#127908; Microphone</h3>
              <canvas id="av-meter" width="280" height="56" hidden></canvas>
              <p class="av-status" id="av-mic-status">Click, then speak normally.</p>
              <button type="button" class="button primary" id="av-mic-btn">Test my microphone</button>
            </div>
            <div class="av-card">
              <h3>&#128266; Speakers</h3>
              <p class="av-status" id="av-spk-status">Play a tone through each side.</p>
              <div class="av-spk-btns">
                <button type="button" class="button av-ghost" data-pan="-1">&#9664; Left</button>
                <button type="button" class="button av-ghost" data-pan="0">Both</button>
                <button type="button" class="button av-ghost" data-pan="1">Right &#9654;</button>
              </div>
            </div>
          </div>
          <p class="av-note">&#128274; 100% private: the video and audio never leave your computer &mdash; this page has no recording and no uploading. When you leave the page, everything stops.</p>
          <div class="av-fix">
            <h3>Still not working in Teams or Zoom?</h3>
            <p>If it works here but not in your meeting app, it&rsquo;s usually permissions or the wrong device selected &mdash; a five-minute fix. We sort cameras, mics, Teams and Zoom for home workers and businesses every week, remotely.</p>
            <div class="av-fix-cta"><a class="button primary" href="/contact/">Fix my video calls &#8594;</a><a class="button av-ghost" href="/it-support-for-home-workers/">Home worker IT support</a></div>
          </div>
        </div>
      </div>
      <style>
      #av{max-width:920px;margin:0 auto}
      #av .av-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem}
      #av .av-card{padding:1.2rem;border-radius:14px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1);text-align:center;display:flex;flex-direction:column;gap:.8rem;align-items:center}
      #av .av-card h3{margin:0;font-size:1.05rem}
      #av #av-video{width:100%;border-radius:10px;background:#000;aspect-ratio:4/3;object-fit:cover}
      #av #av-meter{width:100%;max-width:280px;border-radius:8px;background:rgba(0,0,0,.3)}
      #av .av-status{margin:0;font-size:.82rem;color:var(--muted,#9aa6c2);line-height:1.5;min-height:2.4em}
      #av .av-status.ok{color:#2ecc71}
      #av .av-status.bad{color:#e74c3c}
      #av .av-spk-btns{display:flex;gap:.5rem;flex-wrap:wrap;justify-content:center}
      #av .av-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #av .av-note{margin:1.4rem auto 0;max-width:64ch;text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);line-height:1.6}
      #avtool .av-fix{max-width:920px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #avtool .av-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #avtool .av-fix p{margin:0 auto 1.1rem;max-width:56ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #avtool .av-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      </style>
      <script>
      (function(){
        var root=document.getElementById('av'); if(!root) return;
        var camStream=null, micStream=null, ac=null, raf=null;
        function errMsg(e){
          if(e&&(e.name==='NotAllowedError'||e.name==='PermissionDeniedError')) return 'Permission blocked. Click the camera icon in the address bar (or the padlock) and allow access, then try again.';
          if(e&&(e.name==='NotFoundError'||e.name==='DevicesNotFoundError')) return 'No device found. Check it&rsquo;s plugged in and not disabled in Windows Settings &#8594; Privacy.';
          if(e&&e.name==='NotReadableError') return 'The device is busy &mdash; another app (Teams? Zoom?) is using it. Close that app and try again.';
          return 'Couldn’t start the device — try a different browser, or ask us.';
        }
        var camBtn=root.querySelector('#av-cam-btn'), vid=root.querySelector('#av-video'), camSt=root.querySelector('#av-cam-status');
        camBtn.addEventListener('click',function(){
          if(camStream){ camStream.getTracks().forEach(function(t){t.stop();}); camStream=null; vid.hidden=true; camBtn.textContent='Test my camera'; camSt.textContent='Stopped.'; camSt.className='av-status'; return; }
          if(!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia)){ camSt.innerHTML='Your browser can&rsquo;t do this test &mdash; try Chrome or Edge.'; camSt.className='av-status bad'; return; }
          camSt.textContent='Asking for permission…';
          navigator.mediaDevices.getUserMedia({video:{width:{ideal:1280}}}).then(function(s){
            camStream=s; vid.srcObject=s; vid.hidden=false; camBtn.textContent='Stop camera';
            var t=s.getVideoTracks()[0], set=t&&t.getSettings?t.getSettings():{};
            camSt.innerHTML='&#10003; Camera working'+(set.width?(' &mdash; '+set.width+'&times;'+set.height):'')+'. If you can see yourself, you&rsquo;re meeting-ready.';
            camSt.className='av-status ok';
          }).catch(function(e){ camSt.innerHTML=errMsg(e); camSt.className='av-status bad'; });
        });
        var micBtn=root.querySelector('#av-mic-btn'), meter=root.querySelector('#av-meter'), micSt=root.querySelector('#av-mic-status');
        var heard=false;
        micBtn.addEventListener('click',function(){
          if(micStream){ micStream.getTracks().forEach(function(t){t.stop();}); micStream=null; if(raf)cancelAnimationFrame(raf); meter.hidden=true; micBtn.textContent='Test my microphone'; micSt.textContent='Stopped.'; micSt.className='av-status'; return; }
          if(!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia)){ micSt.innerHTML='Your browser can&rsquo;t do this test &mdash; try Chrome or Edge.'; micSt.className='av-status bad'; return; }
          micSt.textContent='Asking for permission…'; heard=false;
          navigator.mediaDevices.getUserMedia({audio:true}).then(function(s){
            micStream=s; meter.hidden=false; micBtn.textContent='Stop microphone';
            micSt.textContent='Speak normally…';
            if(!ac) ac=new (window.AudioContext||window.webkitAudioContext)();
            var src=ac.createMediaStreamSource(s), an=ac.createAnalyser(); an.fftSize=512; src.connect(an);
            var data=new Uint8Array(an.frequencyBinCount), ctx=meter.getContext('2d');
            (function draw(){
              raf=requestAnimationFrame(draw);
              an.getByteFrequencyData(data);
              var sum=0; for(var i=0;i<data.length;i++) sum+=data[i];
              var lvl=sum/data.length/255;
              ctx.clearRect(0,0,meter.width,meter.height);
              var bars=24;
              for(var b=0;b<bars;b++){
                var on=(b/bars)<lvl*2.2;
                ctx.fillStyle=on?(b>bars*0.75?'#e74c3c':(b>bars*0.5?'#f1c40f':'#2ecc71')):'rgba(255,255,255,0.12)';
                ctx.fillRect(b*(meter.width/bars)+2,10,(meter.width/bars)-4,meter.height-20);
              }
              if(lvl>0.09&&!heard){ heard=true; micSt.innerHTML='&#10003; We can hear you &mdash; your microphone works.'; micSt.className='av-status ok'; }
            })();
          }).catch(function(e){ micSt.innerHTML=errMsg(e); micSt.className='av-status bad'; });
        });
        var spkSt=root.querySelector('#av-spk-status');
        root.querySelectorAll('[data-pan]').forEach(function(b){
          b.addEventListener('click',function(){
            try{
              if(!ac) ac=new (window.AudioContext||window.webkitAudioContext)();
              if(ac.state==='suspended') ac.resume();
              var o=ac.createOscillator(), g=ac.createGain(); o.frequency.value=440; g.gain.value=0.15;
              var pan=parseFloat(b.getAttribute('data-pan')), node=o;
              if(ac.createStereoPanner){ var p=ac.createStereoPanner(); p.pan.value=pan; o.connect(p); node=p; }
              node.connect(g); g.connect(ac.destination);
              o.start(); setTimeout(function(){ o.stop(); },900);
              spkSt.innerHTML='Playing '+(pan<0?'LEFT':(pan>0?'RIGHT':'BOTH'))+'&hellip; heard it? &#10003;';
              spkSt.className='av-status ok';
            }catch(e){ spkSt.textContent='Couldn’t play a tone in this browser.'; spkSt.className='av-status bad'; }
          });
        });
        window.addEventListener('pagehide',function(){ try{ if(camStream)camStream.getTracks().forEach(function(t){t.stop();}); if(micStream)micStream.getTracks().forEach(function(t){t.stop();}); }catch(e){} });
      })();
      </script>
    </section>'''

# Shared Victron system builder (ULTIMATE v3: sizing engine -> component spec + per-circuit cables/lugs/fusing, tools,
# golden rules, INDICATIVE PRICE BANDS (typical UK retail, clearly labelled guide — live links show today's price),
# "buy it in this order" budget phasing, and a branded downloadable build sheet) — /victron-system-builder/
# Retail links are SEARCH links. AMZN_TAG empty = plain links + "we don't earn" disclosure.
VBUILDER_TOOL = r'''    <section class="section" aria-label="Victron system builder" id="vbtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE SYSTEM BUILDER</p>
          <h2 class="section-title section-title--center" data-title>Build your Victron system<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Answer four questions and get the <strong>complete build</strong> &mdash; every component with a realistic price guide, the exact cables, lugs and fuses per circuit, the smart order to buy it all in, and a build sheet you can download. Or one button to have us fit the lot.</p>
        </div>
        <div id="vb" data-reveal>
          <div class="vb-q">
            <p class="vb-q-t">1 &middot; How much energy do you use per day?</p>
            <div class="vb-chips">
              <button type="button" class="vb-chip" data-wh="350">Weekender ~350 Wh</button>
              <button type="button" class="vb-chip is-on" data-wh="800">Regular trips ~800 Wh</button>
              <button type="button" class="vb-chip" data-wh="1500">Full-timer ~1500 Wh</button>
            </div>
            <label class="vb-slider"><span>Fine-tune: <output id="vb-wh-out">800</output> Wh/day &middot; <a href="/solar-battery-calculator/">work yours out &#8594;</a></span>
            <input type="range" id="vb-wh" min="200" max="3000" step="50" value="800"></label>
          </div>
          <div class="vb-q">
            <p class="vb-q-t">2 &middot; Biggest mains (230V) appliance you&rsquo;ll run?</p>
            <div class="vb-chips" id="vb-inv">
              <button type="button" class="vb-chip is-on" data-inv="none">None &mdash; all 12V</button>
              <button type="button" class="vb-chip" data-inv="small">Laptop / TV (&le;800W)</button>
              <button type="button" class="vb-chip" data-inv="micro">Microwave (~900W)</button>
              <button type="button" class="vb-chip" data-inv="kettle">Kettle / induction (2kW+)</button>
            </div>
          </div>
          <div class="vb-q">
            <p class="vb-q-t">3 &middot; Charge from the engine while driving?</p>
            <div class="vb-chips" id="vb-b2b">
              <button type="button" class="vb-chip is-on" data-b2b="yes">Yes &mdash; sensible</button>
              <button type="button" class="vb-chip" data-b2b="no">No engine / static setup</button>
            </div>
          </div>
          <div class="vb-q">
            <p class="vb-q-t">4 &middot; Monitoring?</p>
            <div class="vb-chips" id="vb-mon">
              <button type="button" class="vb-chip is-on" data-mon="basic">Bluetooth basics</button>
              <button type="button" class="vb-chip" data-mon="full">Full remote (VRM &mdash; like our van)</button>
            </div>
          </div>
          <div class="vb-summary" id="vb-summary"></div>
          <h3 class="vb-sec-t">&#9889; The kit</h3>
          <div class="vb-spec" id="vb-spec"></div>
          <p class="vb-price-note">Price guides are typical UK retail as of mid-2026 &mdash; a planning aid, not a quote. The live links always show today&rsquo;s real price, and sales happen.</p>
          <h3 class="vb-sec-t">&#128268; Cables, lugs &amp; fuses &mdash; per circuit</h3>
          <p class="vb-sec-sub">Sized for short runs (&le;3m one way) at 12V &mdash; longer runs need upsizing for voltage drop. Use tinned (marine) cable and adhesive-lined heatshrink on every lug. <strong>A fuse protects its cable</strong> &mdash; never fit a bigger fuse than the cable is rated for.</p>
          <div class="vb-spec" id="vb-wiring"></div>
          <h3 class="vb-sec-t">&#128176; On a budget? Buy it in this order</h3>
          <p class="vb-sec-sub">You don&rsquo;t need it all on day one. This is the order that keeps you safe and useful at every stage &mdash; each phase works on its own.</p>
          <div class="vb-spec" id="vb-phases"></div>
          <h3 class="vb-sec-t">&#128736;&#65039; Tools for the job</h3>
          <div class="vb-tools-grid">
            <div class="vb-tools-col"><p class="vb-tools-h">Essential</p><div id="vb-tools-ess"></div></div>
            <div class="vb-tools-col"><p class="vb-tools-h">Nice to have</p><div id="vb-tools-nice"></div></div>
          </div>
          <h3 class="vb-sec-t">&#128161; Golden rules (read before you build)</h3>
          <ul class="vb-rules">
            <li><b>Fuse every positive</b> as close to the battery as practical &mdash; the fuse is there to protect the cable, not the gadget.</li>
            <li><b>Fat and short beats long and thin.</b> Keep inverter cables as short as possible, and if you parallel batteries, keep the pair&rsquo;s leads equal length.</li>
            <li><b>Crimp, don&rsquo;t solder.</b> Soldered joints crack with vehicle vibration; a properly crimped lug with adhesive heatshrink lasts decades.</li>
            <li><b>Put a battery isolator switch</b> on the main positive &mdash; one twist to make the whole system safe to work on.</li>
            <li><b>Everything negative goes through the shunt.</b> One cable from the battery negative to the shunt, and every load&rsquo;s negative on the far side &mdash; or your state-of-charge reading is fiction.</li>
            <li><b>Torque terminals to the manual&rsquo;s spec</b> and re-check them after your first weekend away &mdash; connections bed in.</li>
            <li><b>Ventilate and protect from temperature.</b> Lithium won&rsquo;t charge below 0&deg;C (the SuperPack protects itself) &mdash; inside the living space beats an unheated garage box.</li>
            <li><b>Know where DIY ends.</b> 12V is friendly; the 230V side (hook-up, sockets, RCDs) is qualified-electrician territory, and gas is Gas Safe territory. No exceptions.</li>
          </ul>
          <p class="vb-links-note" id="vb-links-note"></p>
          <div class="vb-actions">
            <button type="button" class="button primary" id="vb-dl">Download build sheet &#8595;</button>
            <button type="button" class="button vb-ghost" id="vb-copy">Copy full build list</button>
            <button type="button" class="button vb-ghost" data-ttshare data-share-title="Free Victron System Builder" data-share-text="Size a campervan solar and battery system honestly - free tool:">Share this free tool</button>
          </div>
          <p class="vb-note">Indicative starter build, not a full design &mdash; battery bank size, alternator limits, run lengths and ventilation all change the answer, and every van, boat and building is different. We check everything before we fit anything.</p>
          <div class="vb-fix">
            <h3>Or skip the spanner: we design, supply &amp; fit</h3>
            <p>This is exactly the kit we install &mdash; our own support van runs on it, streaming live on this website right now. Designed properly, fitted safely, monitored remotely, and one local number when you want a hand.</p>
            <div class="vb-fix-cta"><a class="button primary" href="/contact/">Design &amp; fit mine &#8594;</a><a class="button vb-ghost" href="/off-grid-victron-energy/">See our van live</a></div>
          </div>
        </div>
      </div>
      <style>
      #vb{max-width:860px;margin:0 auto}
      #vb .vb-q{margin-bottom:1.3rem}
      #vb .vb-q-t{font-size:.95rem;font-weight:700;margin:0 0 .6rem;color:#fff}
      #vb .vb-chips{display:flex;gap:.5rem;flex-wrap:wrap}
      #vb .vb-chip{font:inherit;font-size:.85rem;cursor:pointer;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.16);color:inherit;border-radius:999px;padding:.5rem 1rem;transition:all .15s}
      #vb .vb-chip.is-on{background:rgba(55,194,194,.15);border-color:var(--cyan,#37c2c2);color:var(--cyan,#37c2c2);font-weight:600}
      #vb .vb-slider{display:block;margin-top:.7rem;font-size:.8rem;color:var(--muted,#9aa6c2)}
      #vb .vb-slider output{color:var(--cyan,#37c2c2);font-weight:700}
      #vb .vb-slider a{color:var(--cyan,#37c2c2)}
      #vb input[type=range]{width:100%;margin-top:.4rem;accent-color:var(--cyan,#37c2c2);cursor:pointer}
      #vb .vb-summary{display:flex;gap:.5rem;flex-wrap:wrap;justify-content:center;margin:1.6rem 0 .6rem}
      #vb .vb-sum-chip{font-size:.78rem;padding:.4rem .8rem;border-radius:999px;border:1px solid rgba(57,211,83,.35);background:rgba(57,211,83,.08);color:#9fe8b0}
      #vb .vb-sum-chip b{color:#39d353}
      #vb .vb-sec-t{font-size:1.05rem;margin:1.8rem 0 .4rem;color:#fff}
      #vb .vb-sec-sub{font-size:.78rem;color:var(--muted,#9aa6c2);line-height:1.55;margin:0 0 .8rem}
      #vb .vb-price-note{font-size:.72rem;color:var(--muted,#9aa6c2);margin:.7rem 0 0;opacity:.85;text-align:center}
      #vb .vb-spec{display:flex;flex-direction:column;gap:.7rem}
      #vb .vb-item{padding:1rem 1.1rem;border-radius:13px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1)}
      #vb .vb-item-top{display:flex;justify-content:space-between;gap:.8rem;align-items:baseline;flex-wrap:wrap}
      #vb .vb-item-cat{font-size:.66rem;text-transform:uppercase;letter-spacing:.07em;color:var(--cyan,#37c2c2)}
      #vb .vb-item-name{font-size:1rem;font-weight:700;color:#fff;margin:.15rem 0}
      #vb .vb-item-price{font-size:.92rem;font-weight:800;color:#39d353;white-space:nowrap}
      #vb .vb-item-why{font-size:.82rem;color:var(--muted,#9aa6c2);line-height:1.5;margin:.2rem 0 .6rem}
      #vb .vb-buy{display:flex;gap:.5rem;flex-wrap:wrap}
      #vb .vb-buy a{font-size:.78rem;font-weight:600;text-decoration:none;padding:.4rem .85rem;border-radius:9px;border:1px solid rgba(255,255,255,.22);color:inherit;transition:all .15s}
      #vb .vb-buy a:hover{border-color:var(--cyan,#37c2c2);color:var(--cyan,#37c2c2)}
      #vb .vb-wire-specs{display:flex;gap:.4rem;flex-wrap:wrap;margin:.4rem 0 .6rem}
      #vb .vb-wire-chip{font-size:.72rem;font-weight:600;padding:.25rem .6rem;border-radius:7px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);color:#dbe7ff}
      #vb .vb-phase{display:flex;gap:.9rem;align-items:flex-start;padding:.9rem 1.1rem;border-radius:13px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1)}
      #vb .vb-phase-n{flex:none;width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:.9rem;background:rgba(57,211,83,.12);border:1px solid rgba(57,211,83,.4);color:#39d353}
      #vb .vb-phase-b{flex:1}
      #vb .vb-phase-t{margin:0;font-size:.95rem;font-weight:700;color:#fff}
      #vb .vb-phase-t span{font-weight:800;color:#39d353;font-size:.85rem;margin-left:.5rem;white-space:nowrap}
      #vb .vb-phase-d{margin:.2rem 0 0;font-size:.8rem;color:var(--muted,#9aa6c2);line-height:1.5}
      #vb .vb-tools-grid{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
      #vb .vb-tools-col{padding:1rem 1.1rem;border-radius:13px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1)}
      #vb .vb-tools-h{margin:0 0 .6rem;font-size:.72rem;text-transform:uppercase;letter-spacing:.07em;color:var(--cyan,#37c2c2)}
      #vb .vb-tool{padding:.45rem 0;border-top:1px solid rgba(255,255,255,.06);font-size:.84rem}
      #vb .vb-tool:first-child{border-top:0}
      #vb .vb-tool b{color:#fff;font-weight:600;display:block}
      #vb .vb-tool span{color:var(--muted,#9aa6c2);font-size:.76rem;line-height:1.45;display:block;margin:.1rem 0 .3rem}
      #vb .vb-tool a{font-size:.72rem;font-weight:600;text-decoration:none;color:var(--cyan,#37c2c2);margin-right:.7rem}
      #vb .vb-rules{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.55rem}
      #vb .vb-rules li{padding:.7rem 1rem .7rem 2.2rem;border-radius:11px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08);font-size:.85rem;color:var(--muted,#9aa6c2);line-height:1.55;position:relative}
      #vb .vb-rules li::before{content:"\2713";position:absolute;left:.85rem;color:#39d353;font-weight:800}
      #vb .vb-rules b{color:#fff}
      #vb .vb-links-note{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.2rem 0 0;opacity:.85}
      #vb .vb-actions{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center;margin-top:1rem}
      #vb .vb-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #vb .vb-ghost.done{border-color:#2ecc71;color:#2ecc71}
      #vb .vb-note{margin:1.4rem auto 0;max-width:72ch;text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);line-height:1.6}
      #vbtool .vb-fix{max-width:860px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #vbtool .vb-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #vbtool .vb-fix p{margin:0 auto 1.1rem;max-width:56ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #vbtool .vb-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      @media(max-width:640px){#vb .vb-tools-grid{grid-template-columns:1fr}}
      </style>
      <script>
      (function(){
        var root=document.getElementById('vb'); if(!root) return;
        var AMZN_TAG='365techies0d-21';   /* Amazon Associates tag - live since 24 Sep 2026; empty = plain links */
        function amzn(q){ return 'https://www.amazon.co.uk/s?k='+encodeURIComponent(q)+(AMZN_TAG?('&tag='+AMZN_TAG):''); }
        function bimble(q){ return 'https://www.bimblesolar.com/index.php?route=product/search&search='+encodeURIComponent(q); }
        function buyBtns(q){ return '<div class="vb-buy"><a href="'+amzn(q)+'" target="_blank" rel="noopener'+(AMZN_TAG?' sponsored':'')+'">Amazon UK &#8599;</a><a href="'+bimble(q)+'" target="_blank" rel="noopener">Bimble Solar &#8599;</a></div>'; }
        function gb(lo,hi){ return lo==null?null:('&pound;'+lo+'&ndash;&pound;'+hi); }
        var state={wh:800,inv:'none',b2b:'yes',mon:'basic'};
        function chipGroup(sel,attr,key){
          root.querySelectorAll(sel+' .vb-chip').forEach(function(b){
            b.addEventListener('click',function(){
              root.querySelectorAll(sel+' .vb-chip').forEach(function(x){x.classList.remove('is-on');});
              b.classList.add('is-on'); state[key]=b.getAttribute(attr); calc();
            });
          });
        }
        var whR=root.querySelector('#vb-wh'), whOut=root.querySelector('#vb-wh-out');
        root.querySelectorAll('[data-wh]').forEach(function(b){
          b.addEventListener('click',function(){
            root.querySelectorAll('[data-wh]').forEach(function(x){x.classList.remove('is-on');});
            b.classList.add('is-on'); whR.value=b.getAttribute('data-wh'); state.wh=+whR.value; whOut.textContent=state.wh; calc();
          });
        });
        whR.addEventListener('input',function(){ state.wh=+whR.value; whOut.textContent=state.wh;
          root.querySelectorAll('[data-wh]').forEach(function(x){x.classList.remove('is-on');}); calc(); });
        chipGroup('#vb-inv','data-inv','inv'); chipGroup('#vb-b2b','data-b2b','b2b'); chipGroup('#vb-mon','data-mon','mon');
        /* price bands: typical UK retail, mid-2026 — a labelled GUIDE; live links show today's price */
        var MPPTS=[
          {max:220, name:'Victron SmartSolar MPPT 75/15',  lo:70, hi:95,  battmm:'6mm&sup2;',  fuse:'20A blade/MIDI', lug:'ferrule (screw terminal)', fq:'20A midi fuse'},
          {max:290, name:'Victron SmartSolar MPPT 100/20', lo:100,hi:130, battmm:'6mm&sup2;',  fuse:'25A MIDI',       lug:'ferrule (screw terminal)', fq:'25A midi fuse'},
          {max:440, name:'Victron SmartSolar MPPT 100/30', lo:140,hi:180, battmm:'10mm&sup2;', fuse:'40A MIDI',       lug:'ferrule (screw terminal)', fq:'40A midi fuse'},
          {max:700, name:'Victron SmartSolar MPPT 100/50', lo:200,hi:250, battmm:'16mm&sup2;', fuse:'60A MIDI',       lug:'ferrule (screw terminal)', fq:'60A midi fuse'},
          {max:1000,name:'Victron SmartSolar MPPT 150/70', lo:380,hi:460, battmm:'25mm&sup2;', fuse:'100A MEGA',      lug:'25mm&sup2; lugs at the fuse/busbar end', fq:'100A mega fuse'}
        ];
        var INV={
          small:{name:'Victron Phoenix 12/800',q:'Victron Phoenix inverter 12 800',lo:180,hi:230,why:'Clean 230V for laptops, TVs and chargers up to ~650W continuous.',
                 mm:'25mm&sup2;',fuse:'100A MEGA',lug:'25mm&sup2; M8 lugs',cq:'25mm2 tinned battery cable',lq:'25mm2 M8 copper tube lug',fq:'100A mega fuse'},
          micro:{name:'Victron MultiPlus 12/2000/80',q:'Victron MultiPlus 12 2000',lo:700,hi:880,why:'Runs a ~900W microwave with headroom, and doubles as an 80A mains charger on hook-up.',
                 mm:'70mm&sup2; (or 2&times; 35mm&sup2;)',fuse:'300A MEGA',lug:'70mm&sup2; M8 lugs',cq:'70mm2 flexible battery cable',lq:'70mm2 M8 copper tube lug',fq:'300A mega fuse'},
          kettle:{name:'Victron MultiPlus 12/3000/120',q:'Victron MultiPlus 12 3000',lo:1000,hi:1250,why:'Kettles and induction hobs pull 2&ndash;3kW &mdash; this handles them, and charges at 120A on hook-up.',
                 mm:'2&times; 70mm&sup2; per pole',fuse:'400A (Class-T with lithium)',lug:'70mm&sup2; M8 lugs',cq:'70mm2 flexible battery cable',lq:'70mm2 M8 copper tube lug',fq:'Class-T fuse 400A'}
        };
        function calc(){
          var whLoss=state.wh*1.15, ahDay=whLoss/12;
          var liAh=Math.ceil(ahDay*1.5/0.9/10)*10;
          var pvW=Math.ceil(whLoss/2.5*1.25/10)*10;
          var pvSummer=Math.ceil(whLoss/4.2*1.25/10)*10;
          var panels=Math.max(1,Math.ceil(pvW/175)), pvTot=panels*175;
          var items=[], wiring=[];
          /* ---- kit (with price bands) ---- */
          if(liAh<=100) items.push({cat:'Battery',name:'Victron SuperPack 12.8V 100Ah',q:'Victron SuperPack 100Ah lithium',lo:650,hi:850,why:'Covers your '+Math.round(ahDay)+' Ah/day with a 1.5-day buffer, using lithium&rsquo;s ~90% usable capacity. Built-in BMS &mdash; the DIY-friendly one.'});
          else if(liAh<=200) items.push({cat:'Battery',name:'Victron SuperPack 12.8V 200Ah (or 2&times; 100Ah)',q:'Victron SuperPack 200Ah lithium',lo:1200,hi:1600,why:'Covers your '+Math.round(ahDay)+' Ah/day with a 1.5-day buffer. Built-in BMS &mdash; the DIY-friendly one.'});
          else if(liAh<=400) items.push({cat:'Battery',name:'2&times; Victron SuperPack 12.8V 200Ah',q:'Victron SuperPack 200Ah lithium',lo:2400,hi:3100,why:'You need ~'+liAh+' Ah of lithium for '+Math.round(ahDay)+' Ah/day with buffer &mdash; paired SuperPacks keep it simple (equal-length pair leads!).'});
          else items.push({cat:'Battery',name:'Victron Smart LiFePO4 bank ('+liAh+' Ah) &mdash; talk to us',q:'Victron Smart LiFePO4 330Ah',lo:null,hi:null,why:'At this size you&rsquo;re into external-BMS territory with Class-T fusing &mdash; great systems, but they deserve proper design (and a proper quote).'});
          items.push({cat:'Solar panels',name:panels+'&times; 175W rigid panel ('+pvTot+'W total)',q:'175W rigid solar panel',lo:panels*100,hi:panels*140,why:'Sized for spring/autumn (~'+pvW+'W needed); summer needs only ~'+pvSummer+'W. UK winter is ~1 sun-hour &mdash; plan on engine or hook-up charging then.'});
          var m=null; for(var i=0;i<MPPTS.length;i++){ if(pvTot<=MPPTS[i].max){ m=MPPTS[i]; break; } }
          if(m) items.push({cat:'Solar controller',name:m.name,q:m.name,lo:m.lo,hi:m.hi,why:'Matched to '+pvTot+'W of panels on a 12V system, with Bluetooth built in.'});
          else items.push({cat:'Solar controller',name:'Dual controllers &mdash; talk to us',q:'Victron SmartSolar MPPT 150/70',lo:null,hi:null,why:'Over 1kW of solar on 12V wants splitting across two controllers &mdash; worth designing properly.'});
          if(state.b2b==='yes') items.push({cat:'Engine charging',name:'Victron Orion XS 12/12-50',q:'Victron Orion XS 12 12 50',lo:180,hi:230,why:'Up to 50A into the battery while you drive &mdash; smart-alternator safe, and your reliable winter charger.'});
          var inv=INV[state.inv]||null;
          if(inv) items.push({cat:state.inv==='small'?'Inverter':'Inverter/charger',name:inv.name,q:inv.q,lo:inv.lo,hi:inv.hi,why:inv.why});
          if(state.mon==='full'){ items.push({cat:'Monitoring',name:'Victron SmartShunt 500A + Cerbo GX + GX Touch 50',q:'Victron Cerbo GX',lo:440,hi:560,why:'The full remote-monitoring stack (VRM) &mdash; the exact setup streaming our own van live on this site.'}); }
          else items.push({cat:'Monitoring',name:'Victron SmartShunt 500A',q:'Victron SmartShunt 500A',lo:90,hi:115,why:'Proper state-of-charge on your phone via Bluetooth &mdash; the gauge every lithium system needs.'});
          /* ---- totals ---- */
          var tLo=0,tHi=0,unpriced=false;
          items.forEach(function(it){ if(it.lo==null){ unpriced=true; } else { tLo+=it.lo; tHi+=it.hi; } });
          var cabLo=Math.round(tLo*0.10/10)*10, cabHi=Math.round(tHi*0.15/10)*10;
          /* ---- wiring per circuit ---- */
          var mainFuse = inv ? inv.fuse : '100A MEGA';
          var mainFq   = inv ? inv.fq   : '100A mega fuse';
          var mainMm   = inv ? inv.mm   : '25mm&sup2;';
          var mainCq   = inv ? inv.cq   : '25mm2 tinned battery cable';
          var mainLq   = inv ? inv.lq   : '25mm2 M8 copper tube lug';
          wiring.push({cat:'Main battery circuit',name:'Isolator switch + main fuse on the positive',specs:[mainMm+' cable',mainFuse,'M8 lugs','isolator 275A+'],
            why:'The backbone: battery positive &#8594; isolator &#8594; main fuse &#8594; busbar. Sized to the biggest load ('+(inv?'your inverter':'the 12V system')+').',
            links:[['Battery isolator switch 275A','battery isolator switch'],[mainFuse.indexOf('Class-T')>=0?'Class-T fuse + holder':'MEGA fuse + holder',mainFq],['Cable: '+mainCq,mainCq],['Lugs',mainLq]]});
          wiring.push({cat:'Battery negative',name:'Battery &minus; &#8594; SmartShunt &#8594; system',specs:[mainMm+' cable','M10 lugs at the shunt','M8 at busbar'],
            why:'One cable from battery negative to the shunt&rsquo;s BATTERY-ONLY side; everything else on the far side. The SmartShunt&rsquo;s studs are M10 &mdash; don&rsquo;t squeeze M8 lugs on.',
            links:[['Cable: '+mainCq,mainCq],['Lugs: M10','70mm2 M10 copper tube lug']]});
          if(m) wiring.push({cat:'Solar &#8594; battery',name:m.name+' battery side',specs:[m.battmm+' cable',m.fuse,m.lug],
            why:'Fuse between controller and busbar. The controller&rsquo;s screw terminals take bare/ferruled cable &mdash; lugs only at the fuse/busbar end.',
            links:[['Cable: '+m.battmm.replace(/&sup2;/g,'2')+' tinned',m.battmm.replace(/mm&sup2;/,'mm2')+' tinned cable'],['Fuse: '+m.fuse,m.fq]]});
          wiring.push({cat:'Panels &#8594; controller',name:'PV wiring',specs:['6mm&sup2; solar cable','MC4 connectors','roof gland'],
            why:'UV-stable twin solar cable through a waterproof roof gland. Panels in series keeps current low &mdash; check the controller&rsquo;s max PV voltage on cold mornings.',
            links:[['6mm&sup2; solar cable','6mm2 solar cable'],['MC4 connectors','MC4 connectors'],['Cable roof gland','solar cable entry gland']]});
          if(state.b2b==='yes') wiring.push({cat:'Engine &#8594; battery',name:'Orion XS circuit',specs:['16mm&sup2; (&le;3m) / 25mm&sup2; longer','60A MIDI fuse at BOTH ends','16mm&sup2; M8 lugs'],
            why:'Fused at the starter battery AND the leisure battery &mdash; this cable runs the length of the vehicle, so protect both ends.',
            links:[['Cable: 16mm2 tinned','16mm2 tinned battery cable'],['Fuses: 60A MIDI','60A midi fuse'],['Lugs: 16mm&sup2; M8','16mm2 M8 copper tube lug']]});
          wiring.push({cat:'12V distribution',name:'Blade fuse box for the small stuff',specs:['10mm&sup2; feed','40A MIDI feed fuse','12-way fuse box'],
            why:'Lights, pumps, USB and fridge each get their own blade fuse. Label every circuit &mdash; future-you says thanks.',
            links:[['12-way blade fuse box','12 way blade fuse box negative bus'],['Cable: 10mm2','10mm2 tinned cable'],['Feed fuse: 40A MIDI','40A midi fuse']]});
          /* ---- buy-order phases (only what's in THIS build) ---- */
          var phases=[];
          var batt=items[0];
          phases.push({t:'The backbone: battery, shunt &amp; safety',p:gb(batt.lo?batt.lo+90:null,batt.hi?batt.hi+115:null),d:'Battery + SmartShunt + isolator and main fuse. Storage and an honest gauge come first &mdash; you can charge on hook-up (or your existing charger) while you save for the rest.'});
          if(state.b2b==='yes') phases.push({t:'Charging while driving',p:gb(180,230),d:'The Orion XS. Pound for pound the most dependable charge you can add &mdash; and it carries you through the UK winter, before solar even enters the chat.'});
          phases.push({t:'Solar for freedom',p:gb((m?m.lo:0)+panels*100,(m?m.hi:0)+panels*140),d:'Panels + controller. Now you park anywhere and the batteries fill themselves three seasons of the year.'});
          if(inv) phases.push({t:'230V comfort',p:gb(inv.lo,inv.hi),d:'The inverter'+(state.inv==='small'?'':'/charger')+' is the last of the big buys &mdash; unless mains appliances are the whole point of your build, it can happily wait a season.'});
          if(state.mon==='full') phases.push({t:'The brain (any time)',p:gb(350,445),d:'Cerbo GX + Touch 50 can join whenever &mdash; the moment they do, your system is watchable from anywhere, like our van on this site.'});
          /* ---- render ---- */
          root.querySelector('#vb-summary').innerHTML=
            '<span class="vb-sum-chip"><b>'+Math.round(whLoss)+'</b> Wh/day (incl. losses)</span>'+
            '<span class="vb-sum-chip"><b>'+liAh+'</b> Ah lithium</span>'+
            '<span class="vb-sum-chip"><b>'+pvTot+'</b> W solar</span>'+
            '<span class="vb-sum-chip">Kit guide: <b>'+(unpriced?('from &pound;'+tLo.toLocaleString()):('&pound;'+tLo.toLocaleString()+'&ndash;&pound;'+tHi.toLocaleString()))+'</b></span>'+
            '<span class="vb-sum-chip">+ <b>&pound;'+cabLo+'&ndash;&pound;'+cabHi+'</b> cabling &amp; fusing</span>';
          root.querySelector('#vb-spec').innerHTML=items.map(function(it){
            var price=gb(it.lo,it.hi);
            return '<div class="vb-item"><div class="vb-item-top"><div><div class="vb-item-cat">'+it.cat+'</div><div class="vb-item-name">'+it.name+'</div></div>'+(price?('<div class="vb-item-price">~'+price+'</div>'):'')+'</div>'+
              '<p class="vb-item-why">'+it.why+'</p>'+buyBtns(it.q)+'</div>';
          }).join('');
          root.querySelector('#vb-wiring').innerHTML=wiring.map(function(w){
            var chips=w.specs.map(function(s){return '<span class="vb-wire-chip">'+s+'</span>';}).join('');
            var links=w.links.map(function(l){return '<a href="'+amzn(l[1])+'" target="_blank" rel="noopener'+(AMZN_TAG?' sponsored':'')+'">'+l[0]+' &#8599;</a>';}).join('');
            return '<div class="vb-item"><div class="vb-item-cat">'+w.cat+'</div><div class="vb-item-name">'+w.name+'</div>'+
              '<div class="vb-wire-specs">'+chips+'</div><p class="vb-item-why">'+w.why+'</p><div class="vb-buy">'+links+'</div></div>';
          }).join('');
          root.querySelector('#vb-phases').innerHTML=phases.map(function(p,i){
            return '<div class="vb-phase"><div class="vb-phase-n">'+(i+1)+'</div><div class="vb-phase-b"><p class="vb-phase-t">'+p.t+(p.p?('<span>~'+p.p+'</span>'):'')+'</p><p class="vb-phase-d">'+p.d+'</p></div></div>';
          }).join('');
          root.__kit=items; root.__wiring=wiring; root.__phases=phases;
          if(root.__ttarm)window.ttToolDone&&window.ttToolDone("victron-system-builder");root.__ttarm=1;
          root.__totals={tLo:tLo,tHi:tHi,unpriced:unpriced,cabLo:cabLo,cabHi:cabHi,whLoss:Math.round(whLoss),liAh:liAh,pvTot:pvTot};
        }
        var TOOLS_ESS=[
          ['Hydraulic lug crimper (8&ndash;70mm&sup2;)','One proper crimp beats ten dodgy ones &mdash; the single most important tool for battery cable.','hydraulic crimping tool 8-70mm2'],
          ['Ratchet crimper (0.5&ndash;6mm&sup2;)','For all the small-terminal 12V circuits &mdash; spades, rings and butt splices.','ratchet crimping tool set'],
          ['Heavy cable cutters','Clean square cuts on 25&ndash;70mm&sup2; cable; side-cutters won&rsquo;t do it.','heavy duty cable cutter 70mm2'],
          ['Wire strippers','Clean strips without nicking strands.','automatic wire strippers'],
          ['Heat gun + adhesive heatshrink','Seal every lug and joint against damp and vibration.','adhesive lined heatshrink kit'],
          ['Multimeter','Voltage, continuity and polarity &mdash; check twice, connect once.','digital multimeter auto ranging'],
          ['Insulated screwdriver set','For terminal blocks and busbars near live DC.','VDE insulated screwdriver set']
        ];
        var TOOLS_NICE=[
          ['MC4 spanner + crimp kit','If you&rsquo;re making your own panel leads rather than buying ready-made.','MC4 crimping tool kit'],
          ['Ferrule crimper + ferrules','Tidy, gas-tight ends for the MPPT&rsquo;s screw terminals.','ferrule crimping tool kit'],
          ['Clamp meter','Reads current without breaking a circuit &mdash; brilliant for commissioning.','DC clamp meter'],
          ['Torque screwdriver','Victron terminals have torque specs; this takes the guesswork out.','torque screwdriver set'],
          ['Grommets, split loom &amp; cable ties','Every hole through metal gets a grommet. No exceptions.','grommet assortment split loom kit'],
          ['Label printer','Label both ends of every cable &mdash; future-you (or your electrician) will love you.','label printer']
        ];
        function renderTools(){
          function row(t){ return '<div class="vb-tool"><b>'+t[0]+'</b><span>'+t[1]+'</span><a href="'+amzn(t[2])+'" target="_blank" rel="noopener'+(AMZN_TAG?' sponsored':'')+'">Amazon UK &#8599;</a><a href="'+bimble(t[2])+'" target="_blank" rel="noopener">Bimble &#8599;</a></div>'; }
          root.querySelector('#vb-tools-ess').innerHTML=TOOLS_ESS.map(row).join('');
          root.querySelector('#vb-tools-nice').innerHTML=TOOLS_NICE.map(row).join('');
          root.querySelector('#vb-links-note').innerHTML = AMZN_TAG
            ? 'Retail buttons open live searches. As an Amazon Associate we earn from qualifying purchases &mdash; at no extra cost to you. Bimble Solar links are not affiliated.'
            : 'Retail buttons open live searches on each store &mdash; we don&rsquo;t earn anything from them; it&rsquo;s simply the kit we rate and fit.';
        }
        function plain(h){ var d=document.createElement('div'); d.innerHTML=h; return d.textContent; }
        /* ---- branded downloadable build sheet ---- */
        root.querySelector('#vb-dl').addEventListener('click',function(){
          var items=root.__kit||[], wiring=root.__wiring||[], phases=root.__phases||[], T=root.__totals||{};
          var W=1080, rowH=46, y=0;
          var H=250 + items.length*rowH + 70 + wiring.length*rowH + 70 + phases.length*rowH + 210;
          var cv=document.createElement('canvas'); cv.width=W; cv.height=H; var x=cv.getContext('2d');
          x.fillStyle='#070d22'; x.fillRect(0,0,W,H);
          x.strokeStyle='rgba(125,170,220,0.25)'; x.lineWidth=2; x.strokeRect(14,14,W-28,H-28);
          x.fillStyle='#1d97e3'; x.font='700 26px "IBM Plex Mono", Consolas, monospace'; x.fillText('365 TECHIES',60,72);
          x.fillStyle='#9fb5d3'; x.font='16px "IBM Plex Mono", Consolas, monospace'; x.fillText('// MY VICTRON BUILD SHEET  ·  '+new Date().toLocaleDateString(),60,100);
          x.fillStyle='#eaf4ff'; x.font='800 40px Archivo, Arial, sans-serif'; x.fillText('Off-grid system plan',60,150);
          x.fillStyle='#39d353'; x.font='700 20px Archivo, Arial, sans-serif';
          x.fillText(T.whLoss+' Wh/day  ·  '+T.liAh+' Ah lithium  ·  '+T.pvTot+' W solar  ·  kit '+(T.unpriced?('from £'+T.tLo.toLocaleString()):('£'+T.tLo.toLocaleString()+'–£'+T.tHi.toLocaleString()))+' + £'+T.cabLo+'–£'+T.cabHi+' cabling',60,184);
          y=230;
          function section(title){ x.fillStyle='#37c2c2'; x.font='700 17px "IBM Plex Mono", Consolas, monospace'; x.fillText(title,60,y); y+=14; x.strokeStyle='rgba(255,255,255,0.12)'; x.beginPath(); x.moveTo(60,y); x.lineTo(W-60,y); x.stroke(); y+=32; }
          section('THE KIT');
          items.forEach(function(it){
            x.fillStyle='#9fb5d3'; x.font='12px Archivo, Arial, sans-serif'; x.fillText(plain(it.cat).toUpperCase(),60,y-14);
            x.fillStyle='#eaf4ff'; x.font='600 19px Archivo, Arial, sans-serif'; x.fillText(plain(it.name).slice(0,58),60,y+6);
            if(it.lo!=null){ x.fillStyle='#39d353'; x.font='700 18px Archivo, Arial, sans-serif'; x.textAlign='right'; x.fillText('~£'+it.lo+'–£'+it.hi,W-60,y+6); x.textAlign='left'; }
            y+=rowH;
          });
          y+=24; section('CABLES, LUGS & FUSES');
          wiring.forEach(function(w){
            x.fillStyle='#eaf4ff'; x.font='600 17px Archivo, Arial, sans-serif'; x.fillText(plain(w.cat)+': '+plain(w.name).slice(0,44),60,y-6);
            x.fillStyle='#9fb5d3'; x.font='14px Archivo, Arial, sans-serif'; x.fillText(w.specs.map(plain).join('  ·  ').slice(0,92),60,y+14);
            y+=rowH;
          });
          y+=24; section('ON A BUDGET — BUY IT IN THIS ORDER');
          phases.forEach(function(p,i){
            x.fillStyle='#39d353'; x.font='800 18px Archivo, Arial, sans-serif'; x.fillText((i+1)+'.',60,y);
            x.fillStyle='#eaf4ff'; x.font='600 17px Archivo, Arial, sans-serif'; x.fillText(plain(p.t).slice(0,54)+(p.p?('   ~'+plain(p.p)):''),88,y);
            y+=rowH-8;
          });
          y+=30;
          x.fillStyle='#9fb5d3'; x.font='13px Archivo, Arial, sans-serif';
          x.fillText('Indicative guide (typical UK retail, mid-2026) — not a quote. Fuses protect cables; sizes assume short runs at 12V.',60,y); y+=22;
          x.fillText('Golden rules: fuse every positive · crimp don’t solder · all negatives through the shunt · 230V = electrician.',60,y); y+=40;
          x.fillStyle='#eaf4ff'; x.font='700 24px Archivo, Arial, sans-serif'; x.fillText('Designed, supplied & fitted — or we’ll check your build, free.',60,y); y+=32;
          x.fillStyle='#1d97e3'; x.font='700 24px Archivo, Arial, sans-serif'; x.fillText('365techies.co.uk/victron-system-builder  ·  01202 775566',60,y);
          try{ var a=document.createElement('a'); a.download='365-victron-build-sheet.png'; a.href=cv.toDataURL('image/png'); a.click(); }catch(e){}
        });
        root.querySelector('#vb-copy').addEventListener('click',function(){
          var btn=this, items=root.__kit||[], wiring=root.__wiring||[], phases=root.__phases||[], T=root.__totals||{};
          var txt='My Victron build (via 365techies.co.uk/victron-system-builder/):\n'+
            'Kit guide: '+(T.unpriced?('from £'+T.tLo):('£'+T.tLo+'–£'+T.tHi))+' + £'+T.cabLo+'–£'+T.cabHi+' cabling & fusing (typical UK retail — check live prices)\n\nKIT\n'+
            items.map(function(it){ return '• '+plain(it.cat)+': '+plain(it.name)+(it.lo!=null?(' — ~£'+it.lo+'–£'+it.hi):''); }).join('\n')+
            '\n\nCABLES, LUGS & FUSES\n'+
            wiring.map(function(w){ return '• '+plain(w.cat)+': '+plain(w.name)+' — '+w.specs.map(plain).join(', '); }).join('\n')+
            '\n\nBUY IT IN THIS ORDER\n'+
            phases.map(function(p,i){ return (i+1)+'. '+plain(p.t)+(p.p?(' ~'+plain(p.p)):''); }).join('\n');
          function ok(){ btn.textContent='Copied!'; btn.classList.add('done'); setTimeout(function(){ btn.textContent='Copy full build list'; btn.classList.remove('done'); },1800); }
          if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(ok).catch(function(){}); }
          else { var ta=document.createElement('textarea'); ta.value=txt; document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); ok(); }catch(e){} document.body.removeChild(ta); }
        });
        renderTools();
        calc();
      })();
      </script>
    </section>'''

# Shared custom PC builder (v2: budget-allocation engine — YOUR budget split by build wisdom, estimated total,
# buy-first/trim advice and a branded downloadable build sheet; live prices come from the retailer links,
# never hardcoded/scraped — accuracy policy) — /custom-pc-builder/
PCBUILD_TOOL = r'''    <section class="section" aria-label="Custom PC builder" id="pcbtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE PC BUILDER</p>
          <h2 class="section-title section-title--center" data-title>Plan your custom PC, properly<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Already own a gaming PC that has gone slow? Before you budget for a new one, see our <a href="/gaming-pc-tune-up/">remote gaming PC tune-up</a> &mdash; nothing wiped, price agreed first.</p>
          <p class="lede lede--center" data-reveal>Tell us the budget and what it&rsquo;s for, and we&rsquo;ll split your money across the parts the way experienced builders do &mdash; what to spend on each component, what class of part that buys, a live Scan.co.uk search for each one, and a build sheet to download.</p>
        </div>
        <div id="pcb" data-reveal>
          <div class="pb-q">
            <p class="pb-q-t">1 &middot; What&rsquo;s this PC for?</p>
            <div class="pb-chips" id="pb-use">
              <button type="button" class="pb-chip is-on" data-use="gaming">Gaming</button>
              <button type="button" class="pb-chip" data-use="creative">Video / photo / streaming</button>
              <button type="button" class="pb-chip" data-use="office">Office &amp; everyday</button>
              <button type="button" class="pb-chip" data-use="cad">CAD / 3D / engineering</button>
            </div>
          </div>
          <div class="pb-q">
            <p class="pb-q-t">2 &middot; Total budget (excluding monitor &amp; peripherals)</p>
            <div class="pb-chips">
              <button type="button" class="pb-chip" data-budget="700">~&pound;700 entry</button>
              <button type="button" class="pb-chip is-on" data-budget="1200">~&pound;1200 sweet spot</button>
              <button type="button" class="pb-chip" data-budget="2000">&pound;2000 high end</button>
            </div>
            <label class="pb-slider"><span>Fine-tune: <output id="pb-b-out">&pound;1200</output></span>
            <input type="range" id="pb-b" min="500" max="3500" step="50" value="1200"></label>
          </div>
          <div class="pb-q">
            <p class="pb-q-t">3 &middot; Extras</p>
            <div class="pb-chips">
              <label class="pb-check"><input type="checkbox" id="pb-win" checked> Include a genuine Windows 11 licence (set aside ~&pound;110)</label>
              <label class="pb-check"><input type="checkbox" id="pb-wifi"> I need built-in Wi-Fi</label>
              <label class="pb-check"><input type="checkbox" id="pb-quiet"> Quiet build matters to me</label>
            </div>
          </div>
          <div class="pb-summary" id="pb-summary"></div>
          <div class="pb-warn" id="pb-warn" hidden></div>
          <h3 class="pb-sec-t">&#128295; Your build &mdash; where the money goes</h3>
          <div class="pb-spec" id="pb-spec"></div>
          <h3 class="pb-sec-t">&#128176; Tight budget? What to buy first &mdash; and what can wait</h3>
          <ul class="pb-rules">
            <li><b>The power supply never gets trimmed.</b> Buy the quality 80+ Gold unit on day one &mdash; it protects everything you add later, and a good one outlives two builds.</li>
            <li><b>Motherboard, CPU, PSU and case first.</b> That&rsquo;s a machine that boots (on integrated graphics if your CPU has them) and a platform you&rsquo;ll never have to rip apart.</li>
            <li><b>The graphics card can come last.</b> GPU prices swing more than any other part &mdash; bridge with integrated graphics or a cheap used card, then pounce when the sales hit.</li>
            <li><b>Storage and memory are the easy laters.</b> Start at 1TB and one 2&times;8GB kit if you must &mdash; both drop in later in minutes. Just always buy RAM as a matched pair, never a single stick &ldquo;to add to&rdquo;.</li>
            <li><b>Case bling and RGB wait at the back of the queue.</b> A &pound;60 mesh case cools as well as a &pound;150 showpiece &mdash; looks are the one upgrade with zero performance.</li>
            <li><b>Under ~&pound;600 all-in?</b> Be honest with yourself: a <a href="/dell-hardware/">refurbished business-grade Dell desktop from &pound;545</a> usually beats a compromised new build (choose a tower model if you want to add a graphics card later).</li>
          </ul>
          <h3 class="pb-sec-t">&#128161; Golden rules of PC building</h3>
          <ul class="pb-rules">
            <li><b>Never cheap out on the power supply.</b> A quality 80+ Gold unit from a reputable brand protects every other part &mdash; a bad one can take them with it.</li>
            <li><b>Balance beats bragging.</b> A monster graphics card with a weak processor (or vice versa) wastes money &mdash; that&rsquo;s exactly what the split above prevents.</li>
            <li><b>Always two sticks of RAM</b> (dual channel) &mdash; 2&times;16GB beats 1&times;32GB every time.</li>
            <li><b>Check the three clearances</b> before ordering: graphics-card length, CPU-cooler height, and radiator space &mdash; all listed on the case&rsquo;s spec page.</li>
            <li><b>Match the platform:</b> AMD Ryzen (AM5 socket) and Intel Core each need their own motherboard, and both are DDR5 now &mdash; the board&rsquo;s spec page is the truth.</li>
            <li><b>Buy the storage you&rsquo;ll actually need.</b> Migrating a full Windows drive later is a faff &mdash; 1TB minimum, 2TB if you record or edit.</li>
            <li><b>Airflow before aesthetics.</b> A mesh-front case with two good fans quietly outperforms a pretty glass box that cooks.</li>
            <li><b>First build? Take your time.</b> Build on the motherboard box, touch the case metal before handling parts, and follow the manual&rsquo;s order. It&rsquo;s Lego with one rule: don&rsquo;t force anything.</li>
          </ul>
          <h3 class="pb-sec-t">&#128736;&#65039; Tools (you need less than you think)</h3>
          <ul class="pb-rules">
            <li><b>A #2 Phillips screwdriver</b> &mdash; magnetic tip ideally. That&rsquo;s genuinely most of it.</li>
            <li><b>A USB stick (8GB+)</b> for the Windows installer, made with Microsoft&rsquo;s free Media Creation Tool.</li>
            <li><b>Nice to have:</b> a magnetic parts tray, zip ties for cable tidying, and a torch. Thermal paste comes pre-applied on most coolers.</li>
          </ul>
          <p class="pb-links-note" id="pb-links-note"></p>
          <div class="pb-actions">
            <button type="button" class="button primary" id="pb-dl">Download build sheet &#8595;</button>
            <button type="button" class="button pb-ghost" id="pb-copy">Copy build plan</button>
            <button type="button" class="button pb-ghost" data-ttshare data-share-title="Free Custom PC Builder" data-share-text="Plan a custom PC build for your budget - free tool:">Share this free tool</button>
          </div>
          <p class="pb-note">Honest guidance, not gospel: component generations move fast, so we point you at the right <em>class</em> of part for your money and link to live listings rather than quoting prices that would be stale by Friday. Sales (and GPU price swings!) can move the sweet spots.</p>
          <div class="pb-fix">
            <h3>Want a second pair of eyes?</h3>
            <p>Send us your parts basket before you hit buy and we&rsquo;ll sanity-check it free &mdash; compatibility, balance and honest &ldquo;spend less here, more there&rdquo; advice. And if the budget&rsquo;s tight: our refurbished business-grade Dells from &pound;510 beat most sub-&pound;500 new builds.</p>
            <div class="pb-fix-cta"><a class="button primary" href="/contact/">Sanity-check my build &#8594;</a><a class="button pb-ghost" href="/dell-hardware/">Refurbished Dells</a></div>
          </div>
        </div>
      </div>
      <style>
      #pcb{max-width:860px;margin:0 auto}
      #pcb .pb-q{margin-bottom:1.3rem}
      #pcb .pb-q-t{font-size:.95rem;font-weight:700;margin:0 0 .6rem;color:#fff}
      #pcb .pb-chips{display:flex;gap:.5rem;flex-wrap:wrap}
      #pcb .pb-chip{font:inherit;font-size:.85rem;cursor:pointer;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.16);color:inherit;border-radius:999px;padding:.5rem 1rem;transition:all .15s}
      #pcb .pb-chip.is-on{background:rgba(55,194,194,.15);border-color:var(--cyan,#37c2c2);color:var(--cyan,#37c2c2);font-weight:600}
      #pcb .pb-check{display:flex;align-items:center;gap:.5rem;font-size:.85rem;padding:.4rem .2rem;color:var(--muted,#9aa6c2)}
      #pcb .pb-check input{accent-color:var(--cyan,#37c2c2);width:1.05rem;height:1.05rem}
      #pcb .pb-slider{display:block;margin-top:.7rem;font-size:.8rem;color:var(--muted,#9aa6c2)}
      #pcb .pb-slider output{color:var(--cyan,#37c2c2);font-weight:700}
      #pcb input[type=range]{width:100%;margin-top:.4rem;accent-color:var(--cyan,#37c2c2);cursor:pointer}
      #pcb .pb-summary{display:flex;gap:.5rem;flex-wrap:wrap;justify-content:center;margin:1.6rem 0 .6rem}
      #pcb .pb-sum-chip{font-size:.78rem;padding:.4rem .8rem;border-radius:999px;border:1px solid rgba(57,211,83,.35);background:rgba(57,211,83,.08);color:#9fe8b0}
      #pcb .pb-sum-chip b{color:#39d353}
      #pcb .pb-warn{margin:.6rem 0 0;padding:.8rem 1rem;border-radius:11px;border:1px solid rgba(241,196,15,.4);background:rgba(241,196,15,.08);font-size:.84rem;color:#f5d97e;line-height:1.5;text-align:center}
      #pcb .pb-sec-t{font-size:1.05rem;margin:1.8rem 0 .6rem;color:#fff}
      #pcb .pb-spec{display:flex;flex-direction:column;gap:.7rem}
      #pcb .pb-item{padding:1rem 1.1rem;border-radius:13px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.1)}
      #pcb .pb-item-top{display:flex;justify-content:space-between;gap:.8rem;align-items:baseline;flex-wrap:wrap}
      #pcb .pb-item-cat{font-size:.66rem;text-transform:uppercase;letter-spacing:.07em;color:var(--cyan,#37c2c2)}
      #pcb .pb-item-name{font-size:1rem;font-weight:700;color:#fff;margin:.15rem 0}
      #pcb .pb-item-spend{font-size:.95rem;font-weight:800;color:#39d353;white-space:nowrap}
      #pcb .pb-item-why{font-size:.82rem;color:var(--muted,#9aa6c2);line-height:1.55;margin:.2rem 0 .6rem}
      #pcb .pb-buy{display:flex;gap:.5rem;flex-wrap:wrap}
      #pcb .pb-buy a{font-size:.78rem;font-weight:600;text-decoration:none;padding:.4rem .85rem;border-radius:9px;border:1px solid rgba(255,255,255,.22);color:inherit;transition:all .15s}
      #pcb .pb-buy a:hover{border-color:var(--cyan,#37c2c2);color:var(--cyan,#37c2c2)}
      #pcb .pb-rules{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.55rem}
      #pcb .pb-rules li{padding:.7rem 1rem .7rem 2.2rem;border-radius:11px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08);font-size:.85rem;color:var(--muted,#9aa6c2);line-height:1.55;position:relative}
      #pcb .pb-rules li::before{content:"\2713";position:absolute;left:.85rem;color:#39d353;font-weight:800}
      #pcb .pb-rules b{color:#fff}
      #pcb .pb-rules a{color:var(--cyan,#37c2c2)}
      #pcb .pb-links-note{text-align:center;font-size:.72rem;color:var(--muted,#9aa6c2);margin:1.2rem 0 0;opacity:.85}
      #pcb .pb-actions{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center;margin-top:1rem}
      #pcb .pb-ghost{background:transparent;border:1px solid rgba(255,255,255,.25);color:inherit}
      #pcb .pb-ghost.done{border-color:#2ecc71;color:#2ecc71}
      #pcb .pb-note{margin:1.4rem auto 0;max-width:72ch;text-align:center;font-size:.76rem;color:var(--muted,#9aa6c2);line-height:1.6}
      #pcbtool .pb-fix{max-width:860px;margin:2rem auto 0;padding:1.6rem;border-radius:16px;border:1px solid rgba(55,194,194,.35);background:rgba(55,194,194,.07);text-align:center}
      #pcbtool .pb-fix h3{margin:0 0 .5rem;font-size:1.2rem}
      #pcbtool .pb-fix p{margin:0 auto 1.1rem;max-width:56ch;color:var(--muted,#9aa6c2);font-size:.95rem;line-height:1.6}
      #pcbtool .pb-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;justify-content:center}
      </style>
      <script>
      (function(){
        var root=document.getElementById('pcb'); if(!root) return;
        var AMZN_TAG='365techies0d-21';   /* Amazon Associates tag - live since 24 Sep 2026 */
        function scan(q){ return 'https://www.scan.co.uk/search?q='+encodeURIComponent(q); }
        function amzn(q){ return 'https://www.amazon.co.uk/s?k='+encodeURIComponent(q)+(AMZN_TAG?('&tag='+AMZN_TAG):''); }
        function buy(q){ return '<div class="pb-buy"><a href="'+scan(q)+'" target="_blank" rel="noopener">Scan.co.uk &#8599;</a><a href="'+amzn(q)+'" target="_blank" rel="noopener'+(AMZN_TAG?' sponsored':'')+'">Amazon UK &#8599;</a></div>'; }
        var state={use:'gaming',b:1200};
        var PROFILES={
          gaming:  {gpu:.38,cpu:.18,mobo:.09,ram:.07,ssd:.08,psu:.07,kase:.08,cool:.05},
          creative:{gpu:.24,cpu:.26,mobo:.09,ram:.12,ssd:.12,psu:.07,kase:.05,cool:.05},
          office:  {gpu:0,  cpu:.30,mobo:.13,ram:.11,ssd:.16,psu:.11,kase:.12,cool:.07},
          cad:     {gpu:.28,cpu:.26,mobo:.08,ram:.14,ssd:.10,psu:.06,kase:.04,cool:.04}
        };
        var b=root.querySelector('#pb-b'), bOut=root.querySelector('#pb-b-out');
        root.querySelectorAll('#pb-use .pb-chip').forEach(function(c){ c.addEventListener('click',function(){
          root.querySelectorAll('#pb-use .pb-chip').forEach(function(x){x.classList.remove('is-on');});
          c.classList.add('is-on'); state.use=c.getAttribute('data-use'); calc(); }); });
        root.querySelectorAll('[data-budget]').forEach(function(c){ c.addEventListener('click',function(){
          root.querySelectorAll('[data-budget]').forEach(function(x){x.classList.remove('is-on');});
          c.classList.add('is-on'); b.value=c.getAttribute('data-budget'); state.b=+b.value; bOut.textContent='£'+state.b; calc(); }); });
        b.addEventListener('input',function(){ state.b=+b.value; bOut.textContent='£'+state.b;
          root.querySelectorAll('[data-budget]').forEach(function(x){x.classList.remove('is-on');}); calc(); });
        ['#pb-win','#pb-wifi','#pb-quiet'].forEach(function(s){ root.querySelector(s).addEventListener('change',calc); });
        function r10(x){ return Math.round(x/10)*10; }
        function gpuAdvice(x){
          if(x<160) return ['Graphics &mdash; step carefully','At this spend, integrated graphics or the used market often make more sense than a weak new card. Consider shifting budget here from the case, or ask us.','graphics card'];
          if(x<320) return ['Graphics card &mdash; 1080p class','Entry current-gen gaming class (the xx60 / RX x60 tier). Great 1080p, sensible 1440p on medium.','graphics card'];
          if(x<560) return ['Graphics card &mdash; 1440p class','The sweet-spot tier (xx60 Ti / xx70 class). Excellent 1440p and strong high-refresh 1080p.','graphics card 16GB'];
          return ['Graphics card &mdash; 4K / high-refresh class','Upper tier (xx70 Ti / xx80 class). 4K gaming and serious rendering acceleration.','graphics card'];
        }
        function cpuAdvice(x,use){
          if(x<130) return ['Processor &mdash; budget 6-core','Previous-gen Ryzen 5 / Core i5 class keeps things smooth without stealing budget from elsewhere.','Ryzen 5 processor'];
          if(x<240) return ['Processor &mdash; current 6-core sweet spot','Current-gen Ryzen 5 / Core i5 class: the best value in PC building, gaming or working.','Ryzen 5 9600X'];
          if(x<380) return [use==='gaming'?'Processor &mdash; gaming 8-core':'Processor &mdash; creator 8-core',use==='gaming'?'Ryzen 7 / Core i7 class; for pure gaming, the X3D gaming-cache variants are the kings.':'8-core Ryzen 7 / Core i7 class chews through exports and multitasking.',use==='gaming'?'Ryzen 7 X3D processor':'Ryzen 7 processor'];
          return ['Processor &mdash; flagship','Ryzen 9 / Core i9 class (or the top X3D for gaming) — for heavy creative and CAD workloads it pays for itself.','Ryzen 9 processor'];
        }
        function calc(){
          var win=root.querySelector('#pb-win').checked, wifi=root.querySelector('#pb-wifi').checked, quiet=root.querySelector('#pb-quiet').checked;
          var pool=state.b-(win?110:0);
          var P=PROFILES[state.use], items=[];
          var warn=root.querySelector('#pb-warn');
          if(state.b<600&&state.use!=='office'){ warn.innerHTML='Honestly? Below ~&pound;600 for a gaming/creative build, a <a href="/dell-hardware/" style="color:#f5d97e"><b>refurbished business-grade Dell from &pound;510</b></a> plus a modest graphics card usually beats an all-new build. Worth a chat before you spend.'; warn.hidden=false; }
          else if(state.use==='office'&&state.b>1200){ warn.innerHTML='For office work, &pound;'+state.b+' is more than you need &mdash; a &pound;700&ndash;&pound;900 build is already superb. Bank the rest or upgrade your monitor (the part you actually look at).'; warn.hidden=false; }
          else warn.hidden=true;
          var spend={}; Object.keys(P).forEach(function(k){ spend[k]=r10(pool*P[k]); });
          if(P.gpu>0){ var g=gpuAdvice(spend.gpu); items.push({cat:'Graphics',name:g[0],sp:spend.gpu,why:g[1],q:g[2]}); }
          var c=cpuAdvice(spend.cpu,state.use); items.push({cat:'Processor',name:c[0],sp:spend.cpu,why:c[1],q:c[2]});
          items.push({cat:'Motherboard',name:'Motherboard'+(wifi?' with built-in Wi-Fi':''),sp:spend.mobo,why:'Match the socket to your CPU (AMD AM5 or Intel current socket) — the mid-range B-series chipset boards are the value pick.'+(wifi?' Filter for a &ldquo;WiFi&rdquo; model — cheaper than adding a card.':''),q:wifi?'B650 WiFi motherboard':'B650 motherboard'});
          var ramBig=(state.use==='creative'||state.use==='cad'||spend.ram>=100);
          items.push({cat:'Memory',name:ramBig?'32GB DDR5 (2× 16GB)':'16GB DDR5 (2× 8GB)',sp:spend.ram,why:'Always a two-stick kit for dual channel. 6000MT/s is the sweet spot on AMD.'+(ramBig?' 32GB earns its keep in editing, tabs-everywhere and 3D.':''),q:ramBig?'32GB DDR5 6000 kit':'16GB DDR5 6000 kit'});
          var ssdBig=(state.use==='creative'||spend.ssd>=110);
          items.push({cat:'Storage',name:ssdBig?'2TB NVMe SSD (Gen4)':'1TB NVMe SSD (Gen4)',sp:spend.ssd,why:'Fast NVMe for Windows, apps and games. Buy the size you&rsquo;ll need &mdash; migrating later is a faff.',q:ssdBig?'2TB NVMe Gen4 SSD':'1TB NVMe Gen4 SSD'});
          var w=(P.gpu===0)?'550W':(spend.gpu>500?'850W':(spend.gpu>250?'750W':'650W'));
          items.push({cat:'Power supply',name:w+' 80+ Gold PSU',sp:spend.psu,why:'The one part that protects all the others — quality brand, 80+ Gold, semi/fully modular for tidy cables. Headroom included for upgrades.',q:w+' 80 plus gold modular PSU'});
          items.push({cat:'Case',name:'Airflow case (mesh front)'+(quiet?' &mdash; quiet-focused':''),sp:spend.kase,why:(quiet?'Look at the quiet-optimised ranges (sound-damped panels, big slow fans). ':'Mesh front + two included fans beats glass-box looks. ')+'Check graphics-card length and cooler-height clearance on the spec page.',q:quiet?'quiet PC case':'airflow mid tower case mesh'});
          items.push({cat:'CPU cooler',name:(spend.cool>=90?'240mm AIO liquid cooler':(quiet?'Large quiet tower air cooler':'Tower air cooler')),sp:spend.cool,why:(spend.cool>=90?'Liquid cooling for the hotter flagship chips.':'A good tower air cooler is the value king — quieter and more reliable than cheap liquid cooling.')+' Check case clearance.',q:(spend.cool>=90?'240mm AIO CPU cooler':'tower CPU air cooler')});
          if(win) items.push({cat:'Operating system',name:'Windows 11 Home (genuine licence)',sp:110,why:'Budget ~&pound;110&ndash;&pound;120 for a genuine retail licence — dodgy &pound;3 keys get revoked. Install free via Microsoft&rsquo;s Media Creation Tool, add the key.',q:'Windows 11 Home retail licence'});
          var total=items.reduce(function(a,i){return a+i.sp;},0);
          root.querySelector('#pb-summary').innerHTML=
            '<span class="pb-sum-chip">Budget <b>&pound;'+state.b+'</b></span>'+
            '<span class="pb-sum-chip">Estimated build total <b>~&pound;'+total+'</b></span>'+
            '<span class="pb-sum-chip"><b>'+items.length+'</b> parts</span>'+
            (Math.abs(state.b-total)>30?'<span class="pb-sum-chip">~&pound;'+Math.abs(state.b-total)+' '+(state.b>total?'headroom for sales &amp; shipping':'over — trim the case or cooler')+'</span>':'');
          root.querySelector('#pb-spec').innerHTML=items.map(function(it){
            return '<div class="pb-item"><div class="pb-item-top"><div><div class="pb-item-cat">'+it.cat+'</div><div class="pb-item-name">'+it.name+'</div></div><div class="pb-item-spend">~&pound;'+it.sp+'</div></div>'+
              '<p class="pb-item-why">'+it.why+'</p>'+buy(it.q)+'</div>';
          }).join('');
          root.querySelector('#pb-links-note').innerHTML = AMZN_TAG
            ? 'Buttons open live searches — prices always come from the retailer, never from us. As an Amazon Associate we earn from qualifying purchases; Scan links are not affiliated.'
            : 'Buttons open live searches on each store — prices always come from the retailer, never from us, and we don&rsquo;t earn anything from these links.';
          root.__build=items; root.__meta={b:state.b,use:state.use,total:total};
          if(root.__ttarm)window.ttToolDone&&window.ttToolDone("custom-pc-builder");root.__ttarm=1;
        }
        function plain(h){ var d=document.createElement('div'); d.innerHTML=h; return d.textContent; }
        var BUYFIRST=[
          'PSU quality never gets trimmed — buy it right on day one',
          'Board + CPU + PSU + case first: a platform you never rip apart',
          'GPU last — bridge on integrated/used, pounce on the sales',
          'Storage & RAM drop in later (always matched RAM pairs)',
          'Case bling and RGB wait at the back of the queue'
        ];
        root.querySelector('#pb-dl').addEventListener('click',function(){
          var items=root.__build||[], M=root.__meta||{};
          var W=1080, rowH=52;
          var H=250 + items.length*rowH + 60 + BUYFIRST.length*36 + 190;
          var cv=document.createElement('canvas'); cv.width=W; cv.height=H; var x=cv.getContext('2d');
          x.fillStyle='#070d22'; x.fillRect(0,0,W,H);
          x.strokeStyle='rgba(125,170,220,0.25)'; x.lineWidth=2; x.strokeRect(14,14,W-28,H-28);
          x.fillStyle='#1d97e3'; x.font='700 26px "IBM Plex Mono", Consolas, monospace'; x.fillText('365 TECHIES',60,72);
          x.fillStyle='#9fb5d3'; x.font='16px "IBM Plex Mono", Consolas, monospace'; x.fillText('// MY PC BUILD PLAN  ·  '+new Date().toLocaleDateString(),60,100);
          var useLabel={gaming:'Gaming build',creative:'Creative build',office:'Office build',cad:'CAD / 3D build'}[M.use]||'Custom build';
          x.fillStyle='#eaf4ff'; x.font='800 40px Archivo, Arial, sans-serif'; x.fillText(useLabel,60,150);
          x.fillStyle='#39d353'; x.font='700 20px Archivo, Arial, sans-serif';
          x.fillText('Budget £'+M.b+'  ·  estimated build total ~£'+M.total+'  ·  '+items.length+' parts',60,184);
          var y=234;
          x.fillStyle='#37c2c2'; x.font='700 17px "IBM Plex Mono", Consolas, monospace'; x.fillText('THE BUILD',60,y); y+=14;
          x.strokeStyle='rgba(255,255,255,0.12)'; x.beginPath(); x.moveTo(60,y); x.lineTo(W-60,y); x.stroke(); y+=34;
          items.forEach(function(it){
            x.fillStyle='#9fb5d3'; x.font='12px Archivo, Arial, sans-serif'; x.fillText(plain(it.cat).toUpperCase(),60,y-16);
            x.fillStyle='#eaf4ff'; x.font='600 19px Archivo, Arial, sans-serif'; x.fillText(plain(it.name).slice(0,60),60,y+6);
            x.fillStyle='#39d353'; x.font='700 19px Archivo, Arial, sans-serif'; x.textAlign='right'; x.fillText('~£'+it.sp,W-60,y+6); x.textAlign='left';
            y+=rowH;
          });
          y+=18;
          x.fillStyle='#37c2c2'; x.font='700 17px "IBM Plex Mono", Consolas, monospace'; x.fillText('TIGHT BUDGET? BUY IN THIS ORDER',60,y); y+=14;
          x.strokeStyle='rgba(255,255,255,0.12)'; x.beginPath(); x.moveTo(60,y); x.lineTo(W-60,y); x.stroke(); y+=30;
          BUYFIRST.forEach(function(r,i){
            x.fillStyle='#39d353'; x.font='800 17px Archivo, Arial, sans-serif'; x.fillText((i+1)+'.',60,y);
            x.fillStyle='#dbe7ff'; x.font='15px Archivo, Arial, sans-serif'; x.fillText(r,88,y);
            y+=36;
          });
          y+=18;
          x.fillStyle='#9fb5d3'; x.font='13px Archivo, Arial, sans-serif';
          x.fillText('Allocations from your own budget — live prices come from the retailer. Golden rules: PSU quality · 2 RAM sticks · check the 3 clearances.',60,y); y+=38;
          x.fillStyle='#eaf4ff'; x.font='700 24px Archivo, Arial, sans-serif'; x.fillText('Free basket sanity-check before you buy — just send it over.',60,y); y+=32;
          x.fillStyle='#1d97e3'; x.font='700 24px Archivo, Arial, sans-serif'; x.fillText('365techies.co.uk/custom-pc-builder  ·  01202 775566',60,y);
          try{ var a=document.createElement('a'); a.download='365-pc-build-plan.png'; a.href=cv.toDataURL('image/png'); a.click(); }catch(e){}
        });
        root.querySelector('#pb-copy').addEventListener('click',function(){
          var btn=this, items=root.__build||[], M=root.__meta||{};
          var txt='My PC build plan — £'+M.b+' '+M.use+' (via 365techies.co.uk/custom-pc-builder/):\n'+
            'Estimated build total ~£'+M.total+'\n'+
            items.map(function(it){ return '• '+it.cat+': '+plain(it.name)+' — budget ~£'+it.sp; }).join('\n')+
            '\n\nBuy-first order: '+BUYFIRST.join(' → ');
          function ok(){ btn.textContent='Copied!'; btn.classList.add('done'); setTimeout(function(){ btn.textContent='Copy build plan'; btn.classList.remove('done'); },1800); }
          if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(ok).catch(function(){}); }
          else { var ta=document.createElement('textarea'); ta.value=txt; document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); ok(); }catch(e){} document.body.removeChild(ta); }
        });
        calc();
      })();
      </script>
    </section>'''

# "Your PC, from anywhere" — flagship support-plan feature band (Splashtop Business remote access).
# Soft claim by design: "we set you up" as part of support — no per-plan inclusion/pricing stated (unconfirmed).
REMOTE_ACCESS_BAND = f'''    <section class="section" aria-label="Remote access with support">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">// A FLAGSHIP SUPPORT FEATURE</p>
          <h2 class="section-title" data-title>Your PC, from anywhere<span class="title-underline"></span></h2>
          <p>As a support customer, we set you up with <strong>secure remote access to your own home or work PC</strong> &mdash; powered by Splashtop Business. Your real desktop, files and programs on any device, from anywhere, encrypted end to end.</p>
          <p>We install it, secure it with two-factor sign-in, keep your PC reachable and support the lot &mdash; you just tap your computer and you&rsquo;re at your desk.</p>
          <div class="hero__actions" style="margin-top:1.2rem">
            <a class="button primary" href="/splashtop-business-guide/">How it works &mdash; the guide &#8594;</a>
            <a class="button secondary" href="/contact/">Set me up</a>
          </div>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Your work or home PC on any device","Bank-grade encryption + two-factor","Multi-monitor, file transfer &amp; remote print","Blanks the screen &amp; locks behind you","Installed, configured &amp; supported by us","Feels like sitting at your own desk"])}
        </ul>
      </div>
    </section>'''

PAGES = []
def howto_node(slug, name, steps):
    return {"@type": "HowTo", "@id": f"{SITE}/{slug}/#howto", "name": name,
            "step": [{"@type": "HowToStep", "position": i + 1, "name": n, "text": t} for i, (n, t) in enumerate(steps)]}

def _faq_q(q, a):
    return {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}

def tool_seo_html(slug, enh):
    """Visible 'how it works' block appended to a tool page: answer-first sentence,
    optional key-facts HTML, ordered how-to steps and a mini-FAQ. Matches the injected schema."""
    ans = enh.get("answer", "")
    ht = enh.get("howto") or {}
    name = ht.get("name", "How it works")
    steps = ht.get("steps", [])
    kf = enh.get("keyfacts", "")
    faqs = enh.get("faqs", [])
    ans_html = f'\n        <p class="lede"><strong>{ans}</strong></p>' if ans else ""
    kf_html = f'\n        {kf}' if kf else ""
    steps_html = ""
    if steps:
        lis = "\n".join(f'          <li><strong>{n}</strong> &mdash; {t}</li>' for n, t in steps)
        steps_html = f'\n        <h3>Step by step</h3>\n        <ol data-stagger>\n{lis}\n        </ol>'
    faq_html_inner = ""
    if faqs:
        qa = "\n".join(f'          <h3>{q}</h3>\n          <p>{a}</p>' for q, a in faqs)
        faq_html_inner = f'\n        <h3 class="mono" style="opacity:.7">Good to know</h3>\n{qa}'
    return f'''    <section class="section section--alt" aria-label="How this tool works">
      <div class="wrap prose" data-reveal>
        <p class="eyebrow mono">// HOW IT WORKS</p>
        <h2 class="section-title" data-title>{name}<span class="title-underline"></span></h2>{ans_html}{kf_html}{steps_html}{faq_html_inner}
      </div>
    </section>'''

# 26 Sep 2026: tools get the shared first screen (tiles in tool_tiles_data.py). The page's own breadcrumb,
# eyebrow, H1, lede and first two buttons are lifted out of its standard hero, so nothing the page says changes;
# only the layout and the four choices are new. A page without the standard hero is left as it was.
from tool_tiles_data import TOOL_HERO_TILES
from other_tiles_data import OTHER_HERO_TILES   # 26 Sep 2026: the remaining guides, service and AI pages, same hook
import software_offers as _SWO                   # 3 Oct 2026: products and prices we supply (Pax8), placed by add()
from local_tiles_data import LOCAL_HERO_TILES   # 26 Sep 2026: the 66 local town pages (templated per page type)
_HERO_RE = re.compile(r'    <section class="page-hero[^"]*"[^>]*>.*?</section>', re.S)


def _tool_intent_hero(content, tiles, rating_note=None):
    m = _HERO_RE.search(content)
    if not m:
        return content
    h = m.group(0)
    crumbs = re.search(r'<nav class="breadcrumb"[^>]*>(.*?)</nav>', h, re.S)
    eyebrow = re.search(r'<p class="eyebrow[^"]*"[^>]*>(.*?)</p>', h, re.S)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    lede = re.search(r'<p class="lede[^"]*"[^>]*>(.*?)</p>', h, re.S)
    btns = re.findall(r'<a href="([^"]+)" class="button[^"]*"[^>]*>(.*?)</a>', h, re.S)
    if not (crumbs and eyebrow and h1 and lede and len(btns) >= 2):
        return content
    # a hero that linked its rating to the Google Business listing (the town pages' trust bar) keeps that link: on a local
    # page the listing and its reviews are what rank, so it beats /reviews/ there (26 Sep 2026)
    gbp = re.search(r'href="(https://www\.google\.com/maps/[^"]+)"', h)
    new = intent_hero(crumbs.group(1).strip(), eyebrow.group(1).strip(), h1.group(1).strip(), lede.group(1).strip(),
                      (btns[0][1].strip(), btns[0][0]), (btns[1][1].strip(), btns[1][0]), tiles,
                      **({"rating_note": rating_note} if rating_note else {}),
                      **({"rating_href": gbp.group(1).replace("&amp;", "&")} if gbp else {}))
    return content[:m.start()] + new + content[m.end():]


# 28 Sep 2026 (owner: "yes, do them all in that order" - site-wide check, item 3). On a phone the shared first screen
# filled the whole screen on every tool page, and the tool started 1,200-2,300 px down under a second copy of the
# heading. Tools now open like the task pages: the short task header, the tool straight under it, then a "What next?"
# row with the page's other choices - its tiles minus any that only jumped to the tool, plus any top button not already
# among them - so no link is lost. The Free Tools hub keeps the tiles first screen: choosing a tool is its job.
TOOL_TASK_FIRST = set(TOOL_HERO_TILES) - {"free-tools"}
# Item 4, same day: the free courses the same way - the course itself (#oscourse) straight under the header. The
# Free Courses hub keeps its first screen (picking a course is its job).
COURSE_TASK_FIRST = {"ai-for-beginners-course", "android-phone-course-for-beginners", "computer-basics-course",
                     "digital-photos-course", "email-basics-course", "nhs-app-course", "online-banking-safely-course",
                     "online-safety-course", "online-shopping-safely-course", "whatsapp-course-for-beginners",
                     "word-basics-course", "windows-11-course-for-beginners", "video-calling-course-for-beginners"}
_TOOL_TRUST = ['<a href="/reviews/">&#9733; Rated 4.9 on Google</a>', "Family-run since 1995", "No fix, no fee"]
_TOOLNEXT_CSS = """      <style>
        .toolnext{padding-block:1.6rem 2.4rem}
        .toolnext__in{max-width:1180px;margin:0 auto}
        .toolnext .hp-intents__q{font-size:1.15rem;margin:0 0 .75rem}
        @media (min-width:900px){.dh .toolnext__grid--3{grid-template-columns:repeat(3,minmax(0,1fr))}.dh .toolnext__grid--4{grid-template-columns:repeat(4,minmax(0,1fr))}}
        .toolnext__also{margin:.95rem 0 0;color:var(--hp-soft);font-size:.95rem;line-height:1.7}
        .toolnext__also a{color:var(--cyan-soft)}
        .toolfirst__head{margin-bottom:1.3rem}
        .toolfirst__head .toolfirst__h2{font-size:clamp(1.35rem,2.6vw,1.85rem);margin:0 0 .45rem}
        .toolfirst__head .toolfirst__lede{font-size:1rem;margin-top:0}
      </style>"""


# What a tool's own heading block keeps (default: nothing - it re-said the header). Read page by page, 28 Sep 2026.
_TOOL_HEAD_KEEP = {
    "custom-pc-builder": ("lede",),          # the gaming PC tune-up pointer (a link) is not in the header
    "is-it-down": ("h2", "lede"),            # "First: is your connection OK?" is step 1 of the tool itself
    "computer-spec-checker": ("h2",),        # "Scanning your computer... live" labels the live scan
    "website-checker": ("lede",),            # only its last sentence is new (below)
}
_TOOL_LEDE_FROM = {"website-checker": "Every check also shows"}   # "...compares to our own website - we lead by example"


def _section_end(s, start):
    """Index just past the </section> closing the <section> that starts at `start` (sections may nest)."""
    depth = 0
    for m in re.finditer(r"<section\b|</section>", s[start:]):
        depth += -1 if m.group(0) == "</section>" else 1
        if depth == 0:
            return start + m.end()
    return -1


def _tool_task_first(content, tiles, slug=None, trust=None):
    m = _HERO_RE.search(content)
    if not m:
        return content
    h = m.group(0)
    crumbs = re.search(r'<nav class="breadcrumb"[^>]*>(.*?)</nav>', h, re.S)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    lede = re.search(r'<p class="lede[^"]*"[^>]*>(.*?)</p>', h, re.S)
    btns = re.findall(r'<a href="([^"]+)" class="button[^"]*"[^>]*>(.*?)</a>', h, re.S)
    s0 = content.find("<section", m.end())
    e0 = _section_end(content, s0) if s0 >= 0 else -1
    if not (crumbs and h1 and lede) or e0 < 0:
        return content
    tool = content[s0:e0]
    ids = set(re.findall(r'\bid="([^"]+)"', tool))
    # the tool's own heading block (eyebrow, heading, lede) mostly re-said the page's H1 and lede in other words, so
    # right under the header it goes - except the lines only it carries (_TOOL_HEAD_KEEP, checked page by page)
    sh = re.search(r'<div class="section-head">(.*?)</div>', tool, re.S)
    if sh and sh.start() < 400:
        keep_what = _TOOL_HEAD_KEEP.get(slug, ())
        inner = sh.group(1)
        h2 = re.search(r'<h2[^>]*>(.*?)</h2>', inner, re.S)
        tl = re.search(r'<p class="lede[^"]*"[^>]*>(.*?)</p>', inner, re.S)
        parts = []
        if h2 and "h2" in keep_what:
            h2txt = re.sub(r'<span class="title-underline[^"]*"></span>', "", h2.group(1)).strip()
            parts.append(f'<h2 class="section-title section-title--center toolfirst__h2">{h2txt}</h2>')
        if tl and "lede" in keep_what:
            ltxt = tl.group(1).strip()
            frm = _TOOL_LEDE_FROM.get(slug)
            if frm and frm in ltxt:
                ltxt = ltxt[ltxt.index(frm):]
            parts.append(f'<p class="lede lede--center toolfirst__lede">{ltxt}</p>')
        new_head = ('<div class="section-head toolfirst__head">' + "".join(parts) + '</div>') if parts else ""
        tool = tool[:sh.start()] + new_head + tool[sh.end():]
    keep = [t for t in tiles if not (t[5].startswith("#") and t[5][1:] in ids)]
    have = {t[5] for t in keep}
    also = [(txt.strip(), href) for href, txt in btns if not (href.startswith("#") and href[1:] in ids) and href not in have]
    also_html = ("\n        <p class=\"toolnext__also\">Also: " + " &middot; ".join(f'<a href="{hr}">{tx}</a>' for tx, hr in also) + "</p>") if also else ""
    nxt = f'''
    <section class="dh dh-sec toolnext" aria-label="What next">
      <div class="toolnext__in">
        <nav class="hp-intents" aria-label="What next?">
          <p class="hp-intents__q">What next?</p>
          <div class="hp-intents__grid toolnext__grid toolnext__grid--{len(keep)}">
{intent_tiles(keep)}
          </div>
        </nav>{also_html}
      </div>
{_TOOLNEXT_CSS}
    </section>''' if keep or also else ""
    if trust == "chips":   # the courses: the Google rating, then the hero's own dot-chips ("100% free", "7 short lessons"...)
        trust = [_TOOL_TRUST[0]] + [c.strip() for c in re.findall(r'<li>&#9679; (.*?)</li>', h, re.S)]
    head = task_head(crumbs.group(1).strip(), h1.group(1).strip(), lede.group(1).strip(), trust=trust or _TOOL_TRUST)
    return content[:m.start()] + head + content[m.end():s0] + tool + nxt + content[e0:]


def add(**kw):
    _slug = kw.get("slug")
    if _slug in TOOL_TASK_FIRST and isinstance(kw.get("content"), str):
        kw["content"] = _tool_task_first(kw["content"], TOOL_HERO_TILES[_slug], _slug)
    elif _slug in TOOL_HERO_TILES and isinstance(kw.get("content"), str):
        kw["content"] = _tool_intent_hero(kw["content"], TOOL_HERO_TILES[_slug])
    elif _slug in COURSE_TASK_FIRST and isinstance(kw.get("content"), str):
        kw["content"] = _tool_task_first(kw["content"], OTHER_HERO_TILES.get(_slug, []), _slug, trust="chips")
    elif _slug in LOCAL_HERO_TILES and isinstance(kw.get("content"), str):
        kw["content"] = _tool_intent_hero(kw["content"], LOCAL_HERO_TILES[_slug],
                                          "Family-run since 1995 &middot; real people, no call centre")
    elif _slug in OTHER_HERO_TILES and isinstance(kw.get("content"), str):
        kw["content"] = _tool_intent_hero(kw["content"], OTHER_HERO_TILES[_slug],
                                          "Family-run since 1995 &middot; real people, no call centre")
    if _slug in TOOL_TITLES:
        kw["title"] = TOOL_TITLES[_slug]
    _enh = TOOL_SEO.get(_slug)
    if _enh:
        if _enh.get("meta"):
            kw["desc"] = _enh["meta"]
        _orig = kw.get("schema")
        def _wrap(s, _orig=_orig, _e=_enh, _sl=_slug):
            obj = json.loads(_orig(s) if _orig else graph([]))
            g = obj["@graph"]
            ht = _e.get("howto")
            if ht and ht.get("steps"):
                g.append(howto_node(_sl, ht["name"], ht["steps"]))
            if _e.get("faqs"):
                items = [_faq_q(q, a) for q, a in _e["faqs"]]
                fp = next((n for n in g if isinstance(n, dict) and n.get("@type") == "FAQPage"), None)
                if fp is not None:
                    fp.setdefault("mainEntity", []).extend(items)
                else:
                    g.append({"@type": "FAQPage", "@id": f"{SITE}/{_sl}/#faq", "mainEntity": items})
            if _e.get("webapp") and not any(isinstance(n, dict) and n.get("@type") == "WebApplication" for n in g):
                g.append({"@type": "WebApplication", "name": _e.get("appName", "365 Techies free tool"),
                          "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web (all browsers)",
                          "url": f"{SITE}/{_sl}/", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
                          "provider": {"@id": SITE + "/#business"}})
            return json.dumps(obj, indent=2, ensure_ascii=False)
        kw["schema"] = _wrap
        if kw.get("content") is not None:
            kw["content"] = kw["content"] + "\n" + tool_seo_html(_slug, _enh)
    # CTR repair table wins over every data module and over TOOL_TITLES/TOOL_SEO -
    # it is the one place snippets get tuned. See snippets_data.py.
    _sn = SNIPPETS.get(_slug)
    if _sn:
        if _sn.get("title"):
            # og_title is its own field and some pages set it deliberately
            # different from the <title>. Only carry the override across when it
            # was merely mirroring the title, so a real social title survives.
            if kw.get("og_title") == kw.get("title"):
                kw["og_title"] = _sn["title"]
            kw["title"] = _sn["title"]
        if _sn.get("desc"):
            kw["desc"] = _sn["desc"]
    # 3 Oct 2026: software we supply (software_offers.py - the ONE place its products and prices live), just above the FAQs
    if _slug in _SWO.PAGE_OFFERS and isinstance(kw.get("content"), str):
        kw["content"] = _SWO.insert(_slug, kw["content"])
    PAGES.append(kw)

# ============================================================ MONTHLY IT SUPPORT
add(
 slug="monthly-it-support",
 title="Monthly IT Support Subscriptions | 365 Techies",
 desc="Monthly IT support for homes and businesses across Dorset — £18.25/month per computer, cancel anytime, no call-out fee. Rated 4.9 on Google, friendly and family-run since 1995.",
 og_title="Monthly IT Support Subscriptions | 365 Techies",
 schema=lambda s: graph([
   crumb(s, "Monthly IT Support"), webpage(s, "Monthly IT Support Subscriptions", "Monthly IT support subscriptions for homes and small businesses across Dorset."),
   service(s, "Monthly IT Support", "Subscription IT support with regular maintenance, security checks and unlimited remote help.", "IT support subscription"),
   faqpage(s, [
     ("What is monthly IT support?", "Monthly IT support is a subscription: ongoing help, regular maintenance, security checks and priority response for one predictable monthly cost. You stop paying per repair when something breaks."),
     ("How much does monthly IT support cost?", "Home support is £18.25/month per person, per computer, and business support starts from £24.38/month per person, per computer. Each price is for one person on one computer. If someone else uses the same computer with their own login, that's the same price again, because each person's accounts, email and settings are set up and looked after separately. Microsoft 365 can be added to a home plan for £4.85/month per user. Every plan includes a full computer service every six weeks, finished with a <a href=\"/free-pc-health-check/#six-weekly-service\">written Service Report</a>. It is emailed to you, saved in your portal and left on your Desktop, covering what we did, how the computer scored, and anything worth planning."),
     ("Can I cancel my plan?", "Yes. Plans are monthly and cancel-anytime with no lock-in contract."),
     ("Do you support homes and businesses?", "Yes — we support home users, home workers, sole traders and small businesses across Bournemouth, Poole and Dorset."),
     ("What is it like dealing with you day to day?", "Friendly and unhurried. We phone before we connect for a remote session or a full computer service, we call ahead with an estimated arrival time when we're visiting you, and if you'd like, we can send you a text reminder when your backup is due. Because we're a family team, you deal with the same familiar people who get to know how you like things set up."),
   ]),
 ]),
 content="\n".join([
   # 27 Sep 2026 task-first pass: the plans straight under a short heading (they were 6,919 px down on a phone)
   task_head(bc("Monthly IT Support"), 'Monthly IT support <em class="grad grad--cyan">subscriptions</em>',
        "Reliable monthly IT support for homes and businesses: remote help, regular maintenance, security checks and a friendly techie whenever you need one, from &pound;18.25 a month per computer. We visit across Bournemouth, Poole and Dorset, and <a href=\"/remote-it-support/\">help remotely</a> anywhere in the UK."),
   f'''    <section class="section section--alt" id="plans" aria-label="Home or business">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// PICK A PLAN</p>
          <h2 class="section-title section-title--center" data-title>Home or business support<span class="title-underline title-underline--center"></span></h2>
        </div>
        <style>
        /* Most of our customers are homes and retired users, so HOME is the featured card here (owner,
           25 Sep 2026). .plan-card--business carries the featured look site-wide and main.js uses the
           --home/--business classes only for slide-in direction, so the swap is scoped to this section. */
        #plans .plan-card--home.is-featured{{border:1px solid transparent;background:linear-gradient(165deg,rgba(13,27,52,.86),rgba(7,15,32,.92)) padding-box,linear-gradient(135deg,rgba(29,151,227,.85),rgba(0,206,27,.85),rgba(29,151,227,.85)) border-box;box-shadow:var(--shadow-2),0 0 32px rgba(29,151,227,.2)}}
        #plans .plan-card--home.is-featured .plan-card__tag{{color:var(--green)}}
        #plans .plan-card--business.is-plain{{border:1px solid rgba(125,170,220,.16);background:linear-gradient(165deg,rgba(13,27,52,.72),rgba(7,15,32,.82));box-shadow:var(--shadow-2)}}
        #plans .plan-card--business.is-plain .plan-card__tag{{color:var(--cyan)}}
        #plans .section-head{{margin-bottom:1.2rem}}
        #plans .section-title{{font-size:clamp(1.7rem,3.2vw,2.3rem)}}
        </style>
        <div class="plan-grid">
          <article class="plan-card plan-card--home is-featured" data-reveal>
            <p class="plan-card__badge mono">&#9733; MOST POPULAR</p>
            <p class="plan-card__tag mono">FOR HOMES</p>
            <h3>Home IT Support</h3>
            <p class="plan-card__desc">Friendly monthly computer support for homes, families, home workers and retired users.</p>
            <p class="plan-card__price">&pound;18.25<span class="per">/mo per person, per computer</span></p>
            <ul class="plan-card__features">
              <li>Unlimited remote support</li>
              <li>Full service every 6 weeks + written Service Report</li>
              <li>Wi-Fi, printer &amp; email help</li>
              <li>Microsoft 365 &amp; security</li>
              <li>Loyalty discount on any fault work</li>
            </ul>
            <a href="/home-it-support-plans/" class="button primary plan-card__cta">See Home Plans &amp; Prices</a>
            <p class="mono" style="text-align:center;margin-top:.7rem;color:var(--faint);font-size:.75rem;letter-spacing:.1em">DIRECT DEBIT BY GOCARDLESS &middot; CANCEL ANYTIME</p>
          </article>
          <article class="plan-card plan-card--business is-plain" data-reveal>
            <p class="plan-card__tag mono">FOR BUSINESS</p>
            <h3>Business IT Support</h3>
            <p class="plan-card__desc">Reliable monthly IT support for sole traders and small businesses across Dorset.</p>
            <p class="plan-card__price"><span class="from mono">FROM</span> &pound;24.38<span class="per">/mo per person, per computer</span></p>
            <ul class="plan-card__features">
              <li>Priority response</li>
              <li>Microsoft 365 management</li>
              <li>Cybersecurity &amp; backups</li>
              <li>Staff onboarding &amp; advice</li>
              <li><strong>Remote fixes included</strong></li>
            </ul>
            <a href="/business-it-support-plans/" class="button primary plan-card__cta">See Business Plans &amp; Prices</a>
            <p class="mono" style="text-align:center;margin-top:.7rem;color:var(--faint);font-size:.75rem;letter-spacing:.1em">DIRECT DEBIT BY GOCARDLESS &middot; CANCEL ANYTIME</p>
          </article>
        </div>
        <p class="plans-note mono" data-reveal>// NO LOCK-IN &middot; CANCEL ANYTIME &middot; FULL COMPUTER SERVICE EVERY 6 WEEKS &middot; BUSINESS: REMOTE FIXES INCLUDED &middot; HOME: LOYALTY DISCOUNT ON FAULT WORK</p>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="What is included">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// EVERY MONTH</p>
          <h2 class="section-title section-title--center" data-title>What&rsquo;s included every month<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>One predictable monthly cost instead of a bill every time something breaks: problems are caught early, devices last longer, and a single emergency repair can cost more than a year of support.</p>
        </div>
        <ul class="security-grid" data-stagger>
{grid_cards([("Regular maintenance","A full computer service every six weeks to keep devices fast, clean and healthy. Each one ends with a <a href=\"/free-pc-health-check/#six-weekly-service\">written Service Report</a>, emailed to you and saved in your portal: what we did, how the machine scored, what to plan for."),("Unlimited remote support","Secure help over Splashtop SOS, usually within minutes during opening hours."),("Security &amp; protection","Antivirus, web protection, patching and a real human to ask &lsquo;is this email safe?&rsquo;"),("Microsoft 365 help","Outlook, Teams, OneDrive and licensing — set up and kept working for you."),("Backup checks","Backups verified regularly &mdash; and we can text you a reminder to plug in your backup drive when one&rsquo;s due."),("Friendly advice","Plain-English guidance on new devices, software and staying safe online."),("Our loyalty promise","Once you&rsquo;re up and running we keep it that way &mdash; and if a fault ever does crop up, any work you need is <strong>discounted</strong> because you&rsquo;re on support. On a business plan, <strong>remote fixes are included</strong>.")])}
        </ul>
        <p class="mono" style="text-align:center;margin-top:1.6rem"><a href="/preventative-maintenance/" style="color:var(--cyan)">See exactly what our 6-weekly preventative maintenance includes &#8594;</a></p>
      </div>
    </section>''',
   f'''    <section class="how section--alt" aria-label="How remote support works">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>// HOW IT WORKS</p>
        <h2 class="section-title section-title--center" data-title>Up and running in 15 minutes<span class="title-underline title-underline--center"></span></h2>
        <ol class="how__steps">
{steps([("Pick your plan","Choose a home or business plan. Monthly rolling, no contracts, cancel anytime."),("We call, then connect","We phone to check you&rsquo;re ready, then connect securely via Splashtop SOS &mdash; you watch everything on screen."),("Covered every month","Maintenance, protection and a friendly techie on hand, every single month.")])}
        </ol>
      </div>
    </section>''',
   faq_html([
     ("What is monthly IT support?", "Monthly IT support is a subscription: ongoing help, regular maintenance, security checks and priority response for one predictable monthly cost. You stop paying per repair when something breaks."),
     ("How much does it cost?", "Home support is &pound;18.25/month per person, per computer, and business support starts from &pound;24.38/month per person, per computer. Each price is for one person on one computer. If someone else uses the same computer with their own login, that&rsquo;s the same price again, because each person&rsquo;s accounts, email and settings are set up and looked after separately. Microsoft 365 can be added to a home plan for &pound;4.85/month per user. Every plan includes a full computer service every six weeks, finished with a <a href=\"/free-pc-health-check/#six-weekly-service\">written Service Report</a>. It is emailed to you, saved in your portal and left on your Desktop, covering what we did, how the computer scored, and anything worth planning."),
     ("Can I cancel my plan?", "Yes — plans are monthly and cancel-anytime with no lock-in contract."),
     ("Do you support both homes and businesses?", "Yes. We support home users, home workers, sole traders and small businesses across Bournemouth, Poole and the rest of Dorset."),
     ("What is it like dealing with you day to day?", "Friendly and unhurried. We phone before we connect for a remote session or a full computer service, and we call ahead with an arrival time when we&rsquo;re visiting. If you&rsquo;d like, we can text you a reminder when your backup&rsquo;s due. Because we&rsquo;re a family team, you deal with the same familiar people who get to know how you like things set up."),
   ]),
   '''    <p class="taskmore">Also on every plan: your own 365 dashboard (<a href="/join/">try it free</a>, or see the demos for <a href="/next-gen-home-dashboards/">homes</a> and <a href="/custom-wifi-dashboards/">businesses</a>), the free <a href="/free-pc-health-check/">365 PC Manager app</a>, your <a href="/portal/">customer portal</a> and, if you want it, <a href="/splashtop-business-guide/">your own PC from anywhere</a>. New to it? See <a href="/your-first-6-weekly-service/">what your first 6-weekly service looks like</a>, or <a href="/contact/">talk to a techie first</a>.</p>''',
 ]),
)

# ============================================================ PLAN CARDS (home + business plans and subscriptions pages)
def plan_card(variant, badge, tag, name, desc, price, per, feats, cta_label, cta_href, cta_note=""):
    badge_html = f'\n            <p class="plan-card__badge mono">{badge}</p>' if badge else ""
    # Only promise "Set up Direct Debit" when there's a real GoCardless link; otherwise the button
    # routes to /contact/ to choose/start the plan, so label it honestly.
    is_link = str(cta_href).startswith("http")
    # Honest-label guard: a non-link CTA routes to /contact/, so it must never promise
    # a Direct Debit setup (subscribe_href falls back to /contact/ when no GoCardless
    # link exists yet). Passed labels are kept otherwise.
    if not is_link and (not cta_label or "Direct Debit" in cta_label):
        cta_label = "Get a quote"
    feats_html = "\n".join(f"              <li>{f}</li>" for f in feats)
    # A fixed per-1-computer Direct Debit link needs an honest "more than one?" note so a customer
    # with several computers doesn't set up the single-computer amount by mistake.
    note_html = (f'\n            <p class="plan-card__note mono" style="margin:.55rem 0 0;font-size:.72rem;color:var(--muted);text-align:center;line-height:1.4">{cta_note}</p>'
                 if (cta_note and is_link) else "")
    return f'''          <article class="plan-card plan-card--{variant}" data-reveal>{badge_html}
            <p class="plan-card__tag mono">{tag}</p>
            <h3>{name}</h3>
            <p class="plan-card__desc">{desc}</p>
            <p class="plan-card__price{'' if price else ' plan-card__price--flat'}"><span class="from mono">{per[0]}</span> {price}<span class="per">{per[1]}</span></p>
            <ul class="plan-card__features">
{feats_html}
            </ul>
            <a href="{cta_href}" class="button primary plan-card__cta"{' target="_blank" rel="noopener"' if is_link else ''}>{cta_label}</a>{note_html}
          </article>'''


# 28 Sep 2026: the plan cards live here ONCE - the plans pages and the subscriptions pages all print these, so a
# price or feature can never differ between them.
def home_plan_cards():
    return "\n".join([
      plan_card("home", None, "HOME SUPPORT", "Home IT Support", "Friendly cover for your computer &mdash; remote help, regular maintenance and security, all year round.", "&pound;18.25", ("","/mo per person, per computer"), ["Support for one person on one computer","Unlimited remote support","Full service every 6 weeks","Written Service Report each visit","Your own 365 dashboard","Security &amp; backup checks","Backup set up, with reminder texts if you like","Wi-Fi, printer &amp; email help","Loyalty discount on any fault work","Patient, jargon-free help"], "Set up Direct Debit", subscribe_href("home-support"), "Sets up <strong>one person on one computer</strong> at &pound;18.25/mo. Someone else uses it with their own login, or more than one computer? <a href=\"/contact/?topic=home-it-support\">Tell us</a> and we&rsquo;ll set the exact amount."),
      plan_card("business", "&#9733; MOST POPULAR", "+ MICROSOFT 365", "Home Support + Microsoft 365", "Everything in Home IT Support, plus Microsoft 365 set up and looked after for you.", "&pound;23.10", ("","/mo per person, per computer"), ["Everything in Home IT Support","Microsoft 365 set up &amp; supported","Outlook email &amp; Office apps","OneDrive backup help","One Microsoft 365 licence included","Extra licences &pound;4.85/mo each","Your own 365 dashboard"], "Set up Direct Debit", subscribe_href("home-support-365"), "Sets up <strong>one person on one computer</strong> at &pound;23.10/mo (one Microsoft 365 licence). More people, computers or licences? <a href=\"/contact/?topic=home-it-support\">Tell us</a> and we&rsquo;ll set the exact amount."),
    ])


def biz_plan_cards():
    # MOST POPULAR = Business Premium (owner, 29 Sep 2026; every business still gets a custom quote)
    return "\n".join([
      plan_card("business", None, "STARTER", "Business Starter", "For sole traders and very small businesses.", "&pound;24.38", ("FROM","/mo per person, per computer"), ["Support for 1&ndash;3 computers","<strong>Remote fixes included</strong>","Email support","Microsoft 365 help","Basic security checks","Loyalty discount on on-site &amp; hardware work","Computer maintenance with written Service Reports","Your own 365 estate dashboard"], "Set up Direct Debit", GOCARDLESS.get("business-starter") or "/contact/?topic=business-it-support"),   # no DD link: a quote, on the business topic
      plan_card("business", None, "STANDARD", "Business Standard", "For small businesses needing regular IT support.", "", ("SAME FROM-PRICE AS STARTER","&mdash; you choose the service level"), ["<strong>Steps up from Starter: Microsoft 365 administration, backup checks &amp; new-user setup</strong>","Support for multiple users","Outlook, Teams &amp; OneDrive","Cybersecurity guidance","Monthly maintenance","Written Service Report each service","Your own 365 estate dashboard"], "Get a Standard quote", "/contact/?topic=business-it-support"),
      plan_card("business", "&#9733; MOST POPULAR", "PREMIUM", "Business Premium", "For businesses that rely on IT every day.", "", ("SAME FROM-PRICE AS STARTER","&mdash; you choose the service level"), ["<strong>Steps up from Standard: priority response, on-site included &amp; full 365 management</strong>","Cybersecurity &amp; backup planning","Staff onboarding &amp; offboarding","Device setup &amp; technology planning","Your own 365 estate dashboard"], "Get a Premium quote", "/contact/?topic=business-it-support"),
    ])


# ============================================================ HOME IT SUPPORT SUBSCRIPTIONS
add(
 slug="home-it-support-subscriptions",
 title="Home IT Support Subscriptions | Monthly Computer Support",
 desc="Monthly home IT support subscriptions for home users, families, home workers and retired users in Dorset. Help with computers, laptops, printers, email, Wi-Fi, Microsoft 365 and security — £18.25/month per computer.",
 og_title="Home IT Support Subscriptions | 365 Techies",
 schema=lambda s: graph([
   crumb(s, "Home IT Support"), webpage(s, "Home IT Support Subscriptions", "Monthly home IT support for home users, families and home workers in Dorset."),
   service(s, "Home IT Support", "Friendly monthly computer support for homes, families, home workers and retired users.", "Home IT support"),
   faqpage(s, [
     ("Who is home IT support for?", "Home users, families, retired and disabled people, students and home workers who want patient, jargon-free help with their everyday technology. Supporting retired and disabled people is one of our specialisms."),
     ("What does home IT support cover?", "Computers and laptops, printers, Wi-Fi, email, Microsoft 365, Windows updates, security checks, slow-computer fixes, backups, new device setup and scam-prevention advice."),
     ("How quickly can you help?", "Most remote sessions start within minutes during opening hours (Mon–Fri, 9am–5pm), and subscribers always jump the queue."),
   ]),
 ]),
 content="\n".join([
   # 28 Sep 2026 (site-wide check, item 5): the plans straight under a short heading - on a phone there were no prices
   # until ~13,500 px, under three advert bands (their links are in the .taskmore line at the end)
   task_head(bc("Home IT Support"), 'Home IT support <em class="grad grad--cyan">subscriptions</em>',
        "Friendly monthly computer support for your home. Help with computers, laptops, printers, email, Wi-Fi, Microsoft 365, online accounts and security — patient, jargon-free and one message away.",
        trust=['<a href="/reviews/">&#9733; Rated 4.9 on Google</a>', "&pound;18.25/mo per person, per computer", "Patient, jargon-free help", "Full service every 6 weeks"]),
   f'''    <section class="support-options" id="plans" aria-label="Home support plans">
<h2 class="sr-only">Home support plans</h2>
      <div class="plan-grid">
{home_plan_cards()}
      </div>
      <p class="plans-note mono" data-reveal>// NO CONTRACT &middot; CANCEL ANYTIME &middot; MORE THAN ONE PERSON OR COMPUTER? JUST TELL US &middot; <a href="/home-it-support-plans/#compare" style="color:var(--cyan)">COMPARE THE PLANS</a></p>
    </section>''',
   f'''    <section class="section section--alt" aria-label="What is included">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">/02 — WHAT WE HELP WITH</p>
          <h2 class="section-title" data-title>Everyday tech, sorted<span class="title-underline"></span></h2>
          <p>From a slow laptop to a printer that won&rsquo;t connect, we handle the everyday technology headaches so you don&rsquo;t have to. Many things can be fixed remotely, without a visit.</p>
          <p><strong>Every plan includes a <a href="/preventative-maintenance/">full computer service every six weeks</a></strong> — updates, clean-up, security and health checks — so your devices stay in great shape all year round. And you can <em>see</em> it working. Every service finishes with a <strong>written Service Report</strong> on your Desktop: what we did, how your computer scored for health and performance, and anything worth planning.</p>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Remote computer support","Laptop &amp; desktop help","Email setup &amp; repair","Printer troubleshooting","Wi-Fi help","Microsoft 365 support","Windows updates","Security checks","Slow computer fixes","Backup advice","New device setup","Loyalty discount on any fault work","Scam &amp; fraud prevention"])}
        </ul>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Who it is for">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/01 — IDEAL FOR</p>
          <h2 class="section-title section-title--center" data-title>Help that feels human<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Perfect for anyone who wants reliable tech help without the jargon or the wait.</p>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("home","Home users","Everyday help keeping your computer fast, safe and working the way it should."),("users","Families","Everyone in the house looked after properly: each person who uses a computer has their own plan, so their email, accounts and settings are set up just for them."),("user","Home workers","Reliable email, Microsoft 365, Wi-Fi and devices so you can work without interruptions."),("clock","Retired users","Unhurried, friendly help with laptops, email, photos, video calls and online safety."),("shield","Less-confident users","No silly questions. We explain everything clearly and keep you protected."),("monitor","Students","Get assignments saved, backed up and devices running smoothly all term.")])}
        </div>
      </div>
    </section>''',
   f'''    <section class="how" aria-label="How it works">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>/03 — GETTING STARTED</p>
        <h2 class="section-title section-title--center" data-title>Help in three simple steps<span class="title-underline title-underline--center"></span></h2>
        <ol class="how__steps">
{steps([("Tell us your setup","Each computer is &pound;18.25/mo, with Microsoft 365 available for &pound;4.85/mo per user. Monthly, no contract, cancel anytime."),("We get you set up","A quick secure connection and a friendly welcome — usually within minutes."),("Relax — you&rsquo;re covered","Message us any time you&rsquo;re stuck, and we&rsquo;ll keep everything healthy each month.")])}
        </ol>
      </div>
    </section>''',
   reviews_block(pick("Alan Bevis", "Free Spirit", "Cordelia Cutler")),
   faq_html([
     ("Who is home IT support for?", "Home users, families, retired and disabled people, students and home workers who want patient, jargon-free help with their everyday technology. Supporting retired and disabled people is one of our specialisms."),
     ("What does it cover?", "Computers and laptops, printers, Wi-Fi, email, Microsoft 365, Windows updates, security checks, slow-computer fixes, backups, new device setup and scam-prevention advice."),
     ("How quickly can you help?", "Most remote sessions start within minutes during opening hours (Mon&ndash;Fri, 9am&ndash;5pm), and subscribers always jump the queue."),
     ("Do I need to be good with computers?", "Not at all. We explain everything in plain English and there&rsquo;s no such thing as a silly question."),
   ]),
   '''    <p class="taskmore">Also on every plan: your own 365 dashboard (<a href="/join/">try it free</a>, or <a href="/next-gen-home-dashboards/">see the home demo</a>), the free <a href="/free-pc-health-check/">365 PC Manager app</a>, your <a href="/portal/">customer portal</a> and, if you want it, <a href="/splashtop-business-guide/">your own PC from anywhere</a>. New to it? See <a href="/your-first-6-weekly-service/">what your first 6-weekly service looks like</a>, compare <a href="/home-it-support-plans/">the home plans in detail</a>, or <a href="/contact/">talk to a techie first</a> on <a href="tel:+441202775566">01202 775566</a>.</p>''',
 ]),
)

# ============================================================ BUSINESS IT SUPPORT SUBSCRIPTIONS
add(
 slug="business-it-support-subscriptions",
 title="Business IT Support Subscriptions Bournemouth | 365 Techies",
 desc="Monthly business IT support subscriptions for sole traders and small businesses in Bournemouth, Poole and Dorset. Microsoft 365, cybersecurity, backups, staff support and remote help — without employing in-house IT.",
 og_title="Business IT Support Subscriptions | 365 Techies",
 schema=lambda s: graph([
   crumb(s, "Business IT Support"), webpage(s, "Business IT Support Subscriptions", "Monthly business IT support for sole traders and small businesses in Dorset."),
   service(s, "Business IT Support", "Monthly IT support for small businesses — Microsoft 365, security, backups and staff support.", "Business IT support"),
   faqpage(s, [
     ("Who is business IT support for?", "Sole traders, home offices and small businesses — including estate agents, accountants, consultants, trades and retail — who need reliable IT without employing full-time staff."),
     ("What does business IT support include?", "Remote support, staff support, Microsoft 365 administration, Outlook/Teams/OneDrive/SharePoint help, cybersecurity checks, Windows updates, backup checks, new PC setup, user onboarding and leaver checks."),
     ("Do you offer on-site support?", "Yes — we provide on-site support across Bournemouth, Poole and the rest of Dorset alongside fast remote help."),
   ]),
 ]),
 content="\n".join([
   # 28 Sep 2026 (site-wide check, item 5): the plans straight under a short heading - on a phone there were no prices
   # until ~14,200 px, under four advert bands (their links are in the .taskmore line at the end)
   task_head(bc("Business IT Support"), 'Business IT support <em class="grad grad--green">subscriptions</em>',
        "Reliable monthly IT support for sole traders and small businesses — Microsoft 365, cybersecurity, backups and staff support, all proactively managed for you. Like having your own IT department, without the cost of employing one.",
        trust=['<a href="/reviews/">&#9733; Rated 4.9 on Google</a>', "Family-run since 1995", "From &pound;24.38/mo per person, per computer", "Remote &amp; on-site across Dorset"]),
   f'''    <section class="support-options" id="plans" aria-label="Business support plans">
<h2 class="sr-only">Business support plans</h2>
      <div class="plan-grid plan-grid--3">
{biz_plan_cards()}
      </div>
      <p class="plans-note mono" data-reveal>// FROM &pound;24.38/MO PER PERSON, PER COMPUTER &middot; NO LOCK-IN &middot; TELL US YOUR SETUP FOR A QUOTE &middot; <a href="/business-it-support-plans/#compare" style="color:var(--cyan)">COMPARE THE PLANS</a></p>
    </section>''',
   f'''    <section class="section section--alt" aria-label="What is included">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">/02 — WHAT&rsquo;S INCLUDED</p>
          <h2 class="section-title" data-title>Your outsourced IT department<span class="title-underline"></span></h2>
          <p>As your Managed Service Provider, we look after the technology so you can get on with running your business. From onboarding a new starter to locking down security, it&rsquo;s all proactively managed for you.</p>
          <p><strong>Microsoft 365, security and backups — managed, monitored and maintained</strong> — with a real techie on the end of the phone whenever your team needs one.</p>
          <p>Need a steer on the bigger decisions? Our <a href="/business-it-consultancy/">business IT consultancy</a> gives you a virtual IT manager and a clear, plain-English technology plan.</p>
          <p>Planning ahead? See our plain-English guides to <a href="/pstn-switch-off-business/">the PSTN switch-off for business</a> and <a href="/windows-10-esu-business-cost/">what Windows 10 ESU costs a business</a>.</p>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Remote IT support","Staff support","Microsoft 365 administration","Outlook &amp; email help","Teams, OneDrive &amp; SharePoint","Cybersecurity checks","Windows updates","Backup checks","New PC setup","User onboarding","Leaver account checks","Remote fixes included","Loyalty discount on on-site &amp; hardware work","Printer &amp; network support"])}
        </ul>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Who it is for">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/01 — IDEAL FOR</p>
          <h2 class="section-title section-title--center" data-title>Small business, serious support<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>For businesses that need dependable IT but don&rsquo;t want the cost of employing an in-house IT person.</p>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("briefcase","Sole traders","Keep your computer, email, phone and cloud systems working reliably for one low monthly cost."),("users","Small businesses","Full IT cover for your team — devices, email, security and backups, all looked after."),("home","Home offices","Professional support for the home-based business that can&rsquo;t afford downtime."),("monitor","Estate agents &amp; retail","Keep point-of-sale, Wi-Fi, email and devices running every trading day."),("user","Accountants &amp; consultants","Secure, compliant systems and Microsoft 365 kept in perfect order."),("bolt","Trades &amp; services","Practical, no-nonsense IT support that fits around how you actually work.")])}
        </div>
      </div>
    </section>''',
   f'''    <section class="how" aria-label="How it works">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>/03 — HOW WE WORK</p>
        <h2 class="section-title section-title--center" data-title>Onboarding made painless<span class="title-underline title-underline--center"></span></h2>
        <ol class="how__steps">
{steps([("Quick IT review","We learn your setup, devices and priorities — no jargon, no disruption."),("Secure setup","We connect your team&rsquo;s devices, tidy up Microsoft 365 and lock down security."),("Ongoing support","Priority help, monitoring and monthly maintenance keep your business running.")])}
        </ol>
      </div>
    </section>''',
   reviews_block(pick("JAR Accountants", "Hardie", "Sarah Austin")),
   faq_html([
     ("Who is business IT support for?", "Sole traders, home offices and small businesses — estate agents, accountants, consultants, trades and retail — who need reliable IT without employing full-time staff."),
     ("What does it include?", "Remote support, staff support, Microsoft 365 administration, Outlook/Teams/OneDrive/SharePoint help, cybersecurity checks, Windows updates, backup checks, new PC setup, user onboarding and leaver checks."),
     ("Do you offer on-site support?", "Yes — we provide on-site support across Bournemouth, Poole and the rest of Dorset alongside fast remote help."),
     ("Can you support Microsoft 365?", "Absolutely — licensing, migration, security and day-to-day administration of Outlook, Teams, OneDrive, SharePoint and Exchange Online. Not sure which plan you need? Our <a href=\"/which-microsoft-365-plan/\">Microsoft 365 plan picker</a> compares Business Basic, Standard and Premium in plain English."),
   ]),
   '''    <p class="taskmore">Also on every plan: your own 365 estate dashboard (<a href="/join/">try it free</a>, or <a href="/custom-wifi-dashboards/">see the business demo</a>), the free <a href="/free-pc-health-check/">365 PC Manager app</a> on every computer, your <a href="/portal/">customer portal</a> and <a href="/splashtop-business-guide/">your own PCs from anywhere</a>. We visit across Dorset and <a href="/remote-it-support/">help remotely anywhere in the UK</a>. New to it? See <a href="/your-first-6-weekly-service/">what your first 6-weekly service looks like</a>, compare <a href="/business-it-support-plans/">the business plans in detail</a>, <a href="/plan-finder/">let the Plan Finder pick one</a>, or <a href="/contact/">book a chat</a>.</p>''',
 ]),
)


# ============================================ HOME PLANS v2 (26 Sep 2026)
# The homepage "Look after it for me" tile lands here, and Home is the most popular plan (owner, 25 Sep).
# It opened with "Get Started" (the form) and "Compare Plans", no phone. Now the intent-first layout:
# H1 unchanged, call first, "Who is it for?" tiles, a proof strip, the plan cards straight after, how
# it works (the owner-approved steps from the old homepage), plan customers' reviews, then the rest.
def _home_plans_v2():
    tiles = [
        ("hp-c-care", "home", "Me and my family", "Every computer in the house, looked after", "FROM &pound;18.25/MONTH", "#plans"),
        ("hp-c-fix", "cloud", "With Microsoft 365", "Outlook, Word, Excel and OneDrive, looked after too", "&pound;23.10/MONTH", "#compare"),
        ("hp-c-buy", "user", "An older relative", "Patient, jargon-free help, and Family View for you", "NO JARGON, EVER", "/it-support-for-retired-users/"),
        ("hp-c-biz", "briefcase", "Working from home", "Keep the laptop, Wi-Fi and email reliable", "UNLIMITED REMOTE HELP", "/it-support-for-home-workers/"),
    ]
    tiles_html = "\n".join(
        f'            <a class="hp-intent {c}" href="{href}"><span class="hp-ico">{_dh_ico(i)}</span><span class="hp-intent__t">{t}</span>'
        f'<span class="hp-intent__d">{d}</span><span class="hp-intent__p">{p}</span></a>'
        for c, i, t, d, p, href in tiles)
    hero_html = f'''    <style>{" ".join(l.strip() for l in DELL_HUB_CSS.strip().splitlines())}</style>
    <section class="page-hero dh dh-hero" aria-label="Introduction">
      <div class="dh-hero__grid">
        <div>
          <nav class="breadcrumb" aria-label="Breadcrumb">{bc("Home Support Plans")}</nav>
          <p class="eyebrow mono">// HOME PLANS</p>
          <h1>Home IT support <em class="grad grad--cyan">plans</em></h1>
          <p class="lede">&pound;18.25 a month per person, per computer: a full service every six weeks with a written report, unlimited remote help, your security checked, and your backup set up and checked. Change or cancel any time.</p>
          <div class="page-hero__cta">
            <a href="tel:+441202775566" class="button primary button--lg">Call 01202 775566</a>
            <a href="#plans" class="button secondary button--lg">See the plans</a>
          </div>
          <a class="dh-rating" href="/reviews/"><span><span aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> <strong>Rated 4.9 on Google</strong></span><span>Family-run since 1995 &middot; no contract</span></a>
          <p class="page-hero__byline mono"><span class="page-hero__byline-by">By the </span><a href="/meet-the-team/">365 Techies team</a> &middot; Reviewed __LASTMOD_HUMAN__</p>
        </div>
        <nav class="hp-intents" aria-label="Who is it for?">
          <p class="hp-intents__q">Who is it for?</p>
          <div class="hp-intents__grid">
{tiles_html}
          </div>
        </nav>
      </div>
    </section>'''
    proof_html = '''    <section class="dh dh-sec dh-proof" aria-label="What every home plan includes">
      <div class="dh-in">
        <ul class="dh-facts">
          <li class="hp-c-care"><b>6&nbsp;weeks</b><span>between full services, each with a written report</span></li>
          <li class="hp-c-fix"><b>Unlimited</b><span>remote support, Monday to Friday</span></li>
          <li class="hp-c-buy"><b>&pound;0</b><span>call-out fee for remote help</span></li>
          <li class="hp-c-biz"><b>4.9<i aria-hidden="true">&#9733;</i></b><span>average rating on Google</span></li>
        </ul>
        <p class="dh-indep"><strong>No contract.</strong> Pay monthly by Direct Debit and cancel any time &mdash; people stay because it works, not because they&rsquo;re locked in.</p>
      </div>
    </section>'''
    steps_html = '''    <section class="dh dh-sec" aria-labelledby="hp-how-title">
      <div class="dh-in">
        <p class="dh-kicker">Getting started</p>
        <h2 class="dh-h2" id="hp-how-title">Up and running in three steps</h2>
        <ol class="dh-steps" style="margin-top:1.2rem">
          <li><b>Pick your plan</b><span>Monthly, no contract, cancel any time</span></li>
          <li><b>We call, then connect</b><span>We phone first, then set everything up securely &mdash; you watch it happen</span></li>
          <li><b>Covered, every month</b><span>A full service every six weeks, and a real person when you need one</span></li>
        </ol>
      </div>
    </section>'''
    reviews_html = f'''    <section class="dh dh-sec" aria-labelledby="hp-reviews-title">
      <div class="dh-in">
        <p class="dh-kicker">What plan customers say</p>
        <h2 class="dh-h2" id="hp-reviews-title">Rated 4.9 on Google</h2>
        <div class="dh-quotes">
{_dell_hub_quotes("Alan Bevis", "Rosemary Allen", "David Hagner")}
        </div>
        <p style="margin:1.1rem 0 0;display:flex;flex-wrap:wrap;gap:.5rem 1.6rem"><a class="dh-link" href="/reviews/">Read all our reviews &#8594;</a><a class="dh-link" href="https://www.google.com/maps/place/?q=place_id:ChIJlTb8YRuic0gRCRczduB8OFI" target="_blank" rel="noopener">See them on Google &#8594;</a></p>
      </div>
    </section>'''
    return hero_html, proof_html, steps_html, reviews_html
_HP_HERO, _HP_PROOF, _HP_STEPS, _HP_REVIEWS = _home_plans_v2()

add(
 slug="home-it-support-plans",
 title="Home IT Support Plans & Pricing | From £18.25/mo",
 desc="Simple monthly home IT support — £18.25/month per person, per computer, with Microsoft 365 available for £4.85/month per user. Remote support, regular maintenance, security and backups for home users and families in Dorset.",
 og_title="Home IT Support Plans | 365 Techies",
 schema=lambda s: graph([
   crumb(s, "Home Support Plans"), webpage(s, "Home IT Support Plans", "Monthly home IT support packages for home users and families."),
   service(s, "Home IT Support Plans", "Monthly home IT support at £18.25 per person, per computer, with optional Microsoft 365 at £4.85 per user.", "Home IT support"),
 ]),
 content="\n".join([
   # 27 Sep 2026 task-first pass: a short heading, then the plans; the tiles and proof strip repeated the plan facts
   task_head(bc("Home Support Plans"), 'Home IT support <em class="grad grad--cyan">plans</em>',
        "&pound;18.25 a month per person, per computer: a full service every six weeks with a written report, unlimited remote help, your security checked, and your backup set up and checked. Change or cancel any time.",
        trust=['<a href="/reviews/">&#9733; Rated 4.9 on Google</a>', "Family-run since 1995", "No contract"]),
   f'''    <section class="support-options" id="plans" aria-label="Home support plans">
<h2 class="sr-only">Home support plans</h2>
      <div class="plan-grid">
{home_plan_cards()}
      </div>
      <p class="plans-note mono" data-reveal>// &pound;18.25/MO PER PERSON, PER COMPUTER &middot; ADD MICROSOFT 365 FOR &pound;4.85/MO PER USER &middot; MORE THAN ONE PERSON OR COMPUTER? JUST TELL US</p>
      <p class="plans-note mono" data-reveal style="margin-top:.5rem"><a href="/our-guarantees/" style="color:var(--cyan)">&#10003; Cancel anytime, no contract &middot; No call-out fee for remote help &middot; Family-run since 1995 &mdash; see our guarantees</a></p>
    </section>''',
   _HP_STEPS,
   f'''    <section class="section" aria-label="Popular add-ons">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// POPULAR ADD-ONS</p>
          <h2 class="section-title section-title--center" data-title>Add extra protection any time<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("globe","Malwarebytes Premium &amp; VPN","Award-winning protection with a private VPN, set up &amp; managed by us. <a href=\"/malwarebytes-premium/\">See Malwarebytes &amp; VPN &#8594;</a>"),("shield","Managed cybersecurity","Layered, monitored protection &mdash; security, backups and peace of mind. <a href=\"/cybersecurity-support/\">See cybersecurity &#8594;</a>"),("monitor","Need a computer too?","Refurbished, business-grade Dell laptops &amp; PCs, set up and supported. <a href=\"/dell-hardware/\">See refurbished Dell &#8594;</a>")])}
        </div>
      </div>
    </section>''',
   f'''    <section class="section section--alt" id="compare" aria-label="What's included">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// COMPARE</p>
          <h2 class="section-title section-title--center" data-title>What&rsquo;s included<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Every home plan covers one person on one computer for &pound;18.25/month &mdash; add Microsoft 365 for &pound;4.85/month per user. Several computers, or someone else using the same computer with their own login? Each is the same price again, because everyone&rsquo;s accounts and settings are set up and looked after separately &mdash; just tell us your setup.</p>
        </div>
        <div class="price-table-wrap" tabindex="0" role="group" aria-label="Price table (scrolls sideways on a small screen)" data-reveal>
          <table class="price-table">
            <thead><tr><th scope="col">Feature</th><th scope="col">Home Support<span class="price">&pound;18.25</span><span class="per">/mo per person, per computer</span></th><th scope="col" class="pop">+ Microsoft 365<span class="price">&pound;23.10</span><span class="per">/mo per person, per computer</span></th></tr></thead>
            <tbody>
              <tr><th scope="row">Who it covers</th><td>One person on one computer</td><td>One person on one computer</td></tr>
              <tr><th scope="row">Unlimited remote support</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Full service every 6 weeks</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Written Service Report after every service</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Wi-Fi, printer &amp; email help</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Security &amp; backup checks</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Backup set up to run daily, weekly or monthly, with reminder texts if you like</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">New device setup help</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Loyalty discount on any fault work</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Microsoft 365 (Outlook &amp; Office apps)</th><td class="no">&ndash;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">OneDrive backup help</th><td>Advice</td><td class="yes">&#10003;</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>''',
   _HP_REVIEWS,
   GC_NOTE,
   '''    <p class="taskmore">Also on every plan: your own 365 dashboard (<a href="/join/">try it free</a>, or see <a href="/next-gen-home-dashboards/">the home demo</a>), the free <a href="/free-pc-health-check/">365 PC Manager app</a>, your <a href="/portal/">customer portal</a> and, if you want it, <a href="/splashtop-business-guide/">your own PC from anywhere</a>. See <a href="/your-first-6-weekly-service/">what your first 6-weekly service looks like</a>, and how we help <a href="/it-support-for-retired-users/">retired people</a> and <a href="/it-support-for-home-workers/">home workers</a>. Not sure which plan fits? <a href="/contact/">Tell us about your setup</a> or call <a href="tel:+441202775566">01202 775566</a>.</p>''',
 ]),
)

# ============================================================ BUSINESS IT SUPPORT PLANS
# ============================================ BUSINESS PLANS v2 (26 Sep 2026)
# Same intent-first layout as the home plans page. The hero words and buttons are the 13 Sep "jobs pass"
# version (call first, the real from-price, no lock-in) and stay as they are; the tiles, proof strip,
# steps (the small-business page's own) and business customers' reviews are added around them.
def _business_plans_v2():
    tiles = [
        ("hp-c-fix", "user", "Just me, or a few computers", "Sole traders and very small businesses", "FROM &pound;24.38/MONTH", "#plans"),
        ("hp-c-care", "briefcase", "A growing team", "Microsoft 365 admin, backup checks and new-user setup", "SAME FROM-PRICE", "#plans"),
        ("hp-c-biz", "cloud", "Microsoft 365, sorted", "Email, Teams and OneDrive set up and looked after", "PRICED PER PLAN", "/microsoft-365-support/"),
        ("hp-c-buy", "shield", "Switching provider", "We handle the move, with no downtime", "WE HANDLE IT", "/switching-it-provider/"),
    ]
    tiles_html = "\n".join(
        f'            <a class="hp-intent {c}" href="{href}"><span class="hp-ico">{_dh_ico(i)}</span><span class="hp-intent__t">{t}</span>'
        f'<span class="hp-intent__d">{d}</span><span class="hp-intent__p">{p}</span></a>'
        for c, i, t, d, p, href in tiles)
    hero_html = f'''    <style>{" ".join(l.strip() for l in DELL_HUB_CSS.strip().splitlines())}</style>
    <section class="page-hero dh dh-hero" aria-label="Introduction">
      <div class="dh-hero__grid">
        <div>
          <nav class="breadcrumb" aria-label="Breadcrumb">{bc("Business Support Plans")}</nav>
          <p class="eyebrow mono">// BUSINESS PLANS</p>
          <h1>Business IT support <em class="grad grad--green">plans</em></h1>
          <p class="lede">Monthly plans from &pound;24.38 per person, per computer, no lock-in. Remote fixes included and usually done in minutes, on-site across Dorset with no call-out fee, and Microsoft 365, backups and security looked after for you. From a single user to a busy team &mdash; choose the cover that fits, and grow when you&rsquo;re ready.</p>
          <div class="page-hero__cta">
            <a href="tel:+441202775566" class="button primary button--lg">Call 01202 775566</a>
            <a href="/contact/?topic=business-it-support" class="button secondary button--lg">Get a quote</a>
          </div>
          <a class="dh-rating" href="https://www.google.com/maps/place/?q=place_id:ChIJlTb8YRuic0gRCRczduB8OFI" target="_blank" rel="noopener"><span><span aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> <strong>Rated 4.9 on Google</strong></span><span>Family-run since 1995 &middot; no call-out fee</span></a>
          <p class="page-hero__byline mono"><span class="page-hero__byline-by">By the </span><a href="/meet-the-team/">365 Techies team</a> &middot; Reviewed __LASTMOD_HUMAN__</p>
        </div>
        <nav class="hp-intents" aria-label="What does your business need?">
          <p class="hp-intents__q">What does your business need?</p>
          <div class="hp-intents__grid">
{tiles_html}
          </div>
        </nav>
      </div>
    </section>'''
    proof_html = '''    <section class="dh dh-sec dh-proof" aria-label="What every business plan includes">
      <div class="dh-in">
        <ul class="dh-facts">
          <li class="hp-c-fix"><b>&pound;24.38</b><span>from, per person, per computer a month</span></li>
          <li class="hp-c-care"><b>6&nbsp;weeks</b><span>between full services, each with a written report</span></li>
          <li class="hp-c-buy"><b>&pound;0</b><span>call-out fee on-site across Dorset</span></li>
          <li class="hp-c-biz"><b>4.9<i aria-hidden="true">&#9733;</i></b><span>average rating on Google</span></li>
        </ul>
        <p class="dh-indep"><strong>No lock-in.</strong> Pay monthly by Direct Debit and cancel any time &mdash; from a home office to a supercar workshop, businesses stay because it works.</p>
      </div>
    </section>'''
    steps_html = '''    <section class="dh dh-sec" aria-labelledby="bpl-how-title">
      <div class="dh-in">
        <p class="dh-kicker">Getting started</p>
        <h2 class="dh-h2" id="bpl-how-title">Your IT, handled in three steps</h2>
        <ol class="dh-steps" style="margin-top:1.2rem">
          <li><b>We review</b><span>We map your setup, users and where the risks are</span></li>
          <li><b>We manage</b><span>We take over Microsoft 365, security, backups and support</span></li>
          <li><b>We plan ahead</b><span>Regular check-ins and technology planning as you grow</span></li>
        </ol>
      </div>
    </section>'''
    reviews_html = f'''    <section class="dh dh-sec" aria-labelledby="bpl-reviews-title">
      <div class="dh-in">
        <p class="dh-kicker">What business customers say</p>
        <h2 class="dh-h2" id="bpl-reviews-title">Rated 4.9 on Google</h2>
        <div class="dh-quotes">
{_dell_hub_quotes("JAR Accountants", "Sarah Austin", "Mark Lemon")}
        </div>
        <p style="margin:1.1rem 0 0;display:flex;flex-wrap:wrap;gap:.5rem 1.6rem"><a class="dh-link" href="/reviews/">Read all our reviews &#8594;</a><a class="dh-link" href="https://www.google.com/maps?cid=5924622613303465737" target="_blank" rel="noopener">See them on Google &#8594;</a></p>
      </div>
    </section>'''
    return hero_html, proof_html, steps_html, reviews_html
_BPL_HERO, _BPL_PROOF, _BPL_STEPS, _BPL_REVIEWS = _business_plans_v2()

add(
 slug="business-it-support-plans",
 title="Business IT Support Plans | Small Business IT Packages",
 desc="Monthly business IT support plans — Starter, Standard and Premium. Microsoft 365 management, cybersecurity, backups, onboarding and remote/on-site support for small businesses in Dorset.",
 og_title="Business IT Support Plans | 365 Techies",
 schema=lambda s: graph([
   crumb(s, "Business Support Plans"), webpage(s, "Business IT Support Plans", "Monthly business IT support packages for small businesses."),
   service(s, "Business IT Support Plans", "Starter, Standard and Premium monthly business IT support packages.", "Business IT support"),
 ]),
 content="\n".join([
   # 27 Sep 2026 task-first pass: a short heading, then the plans; the tiles and proof strip repeated the plan facts
   task_head(bc("Business Support Plans"), 'Business IT support <em class="grad grad--green">plans</em>',
        "Monthly plans from &pound;24.38 per person, per computer, no lock-in. Remote fixes included and usually done in minutes, on-site across Dorset with no call-out fee, and Microsoft 365, backups and security looked after for you. Pay monthly by Direct Debit and cancel any time.",
        trust=['<a href="/reviews/">&#9733; Rated 4.9 on Google</a>', "Family-run since 1995", "No call-out fee on-site in Dorset"]),
   f'''    <section class="support-options" id="plans" aria-label="Business support plans">
<h2 class="sr-only">Business support plans</h2>
      <div class="plan-grid plan-grid--3">
{biz_plan_cards()}
      </div>
      <p class="plans-note mono" data-reveal>// FROM &pound;24.38/MO PER PERSON, PER COMPUTER &middot; NO LOCK-IN &middot; TELL US YOUR SETUP FOR A QUOTE</p>
      <p class="plans-note mono" data-reveal style="margin-top:.5rem"><a href="/our-guarantees/" style="color:var(--cyan)">&#10003; No lock-in, cancel anytime &middot; No-fix-no-fee repairs &middot; Family-run since 1995 &mdash; see our guarantees</a></p>
      <p data-reveal style="text-align:center;max-width:62ch;margin:1.4rem auto 0;color:var(--muted)">From a home office to a supercar workshop: since 2016 we&rsquo;ve looked after <a href="https://www.emblemsportscars.com/" target="_blank" rel="noopener">Emblem Sports Cars</a>, Poole&rsquo;s Ferrari, Maserati &amp; Lamborghini specialists &mdash; diagnostic systems and all. We tailor support to your trade too &mdash; see <a href="/it-support-by-industry/">IT support by industry</a>.</p>
    </section>''',
   _SWO.bundles_section(),   # Business Care GBP 35 / Care Plus GBP 45 (owner, 3 Oct 2026) - prices live in software_offers.py
   _BPL_STEPS,
   f'''    <section class="section" aria-label="Popular add-ons">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// POPULAR ADD-ONS</p>
          <h2 class="section-title section-title--center" data-title>Add extra protection any time<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("cloud","Microsoft 365","Email, Office apps &amp; OneDrive on the right business plan &mdash; <a href=\"/which-microsoft-365-plan/\">priced per plan</a>, set up &amp; supported. <a href=\"/microsoft-365-support/\">See Microsoft 365 &#8594;</a>"),("shield","Managed cybersecurity","Layered, monitored protection &mdash; MFA, patching &amp; verified backups. <a href=\"/cybersecurity-support/\">See cybersecurity &#8594;</a>"),("globe","Malwarebytes Premium &amp; VPN","Endpoint protection with a VPN for staff on the move. <a href=\"/malwarebytes-premium/\">See Malwarebytes &amp; VPN &#8594;</a>")])}
        </div>
      </div>
    </section>''',
   f'''    <section class="section section--alt" id="compare" aria-label="Compare business plans">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// COMPARE</p>
          <h2 class="section-title section-title--center" data-title>Compare business plans<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="price-table-wrap" tabindex="0" role="group" aria-label="Price table (scrolls sideways on a small screen)" data-reveal>
          <table class="price-table">
            <thead><tr><th scope="col">Feature</th><th scope="col">Starter</th><th scope="col">Standard</th><th scope="col" class="pop">Premium</th></tr></thead>
            <tbody>
              <tr><th scope="row">Computers</th><td>1&ndash;3</td><td>Multiple</td><td>Multiple</td></tr>
              <tr><th scope="row">Remote support</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Remote fixes included</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Loyalty discount on on-site &amp; hardware work</th><td class="yes">&#10003;</td><td class="yes">&#10003;</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Microsoft 365</th><td>Help</td><td>Administration</td><td>Full management</td></tr>
              <tr><th scope="row">Cybersecurity</th><td>Basic checks</td><td>Guidance</td><td>Planning</td></tr>
              <tr><th scope="row">Backup checks</th><td class="no">&ndash;</td><td class="yes">&#10003;</td><td>+ recovery planning</td></tr>
              <tr><th scope="row">Onboarding / offboarding</th><td class="no">&ndash;</td><td>New user setup</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">On-site support</th><td class="no">&ndash;</td><td>On request</td><td class="yes">&#10003;</td></tr>
              <tr><th scope="row">Priority response</th><td class="no">&ndash;</td><td class="no">&ndash;</td><td class="yes">&#10003;</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>''',
   _BPL_REVIEWS,
   GC_NOTE,
   f'''    <section class="section" id="trades" aria-label="IT support by industry">
      <style>#trades .related__links{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.45rem}} #trades .related__links a{{margin:0}} @media(max-width:1000px){{#trades .related__links{{grid-template-columns:repeat(3,minmax(0,1fr))}}}} @media(max-width:700px){{#trades .related__links{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}</style>
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow mono" data-reveal>// BY INDUSTRY</p>
          <h2 class="section-title" data-title>The same plans, written for your trade<span class="title-underline"></span></h2>
        </div>
        <div class="related" data-reveal>
          <div class="related__links"><a href="/it-support-by-industry/">Every industry we cover</a><a href="/it-support-for-accountants-dorset/">Accountants</a><a href="/it-support-for-architects/">Architects and surveyors</a><a href="/it-support-for-care-homes/">Care homes</a><a href="/it-support-for-charities-dorset/">Charities</a><a href="/it-support-for-churches-faith/">Churches and faith groups</a><a href="/it-support-for-construction/">Construction firms</a><a href="/it-support-for-creative-agencies/">Creative agencies</a><a href="/it-support-for-dental-medical/">Dental and medical practices</a><a href="/it-support-for-digital-nomads/">Digital nomads</a><a href="/it-support-for-disabled-people/">Disabled people</a><a href="/it-support-for-ecommerce/">E-commerce and online retailers</a><a href="/it-support-for-education/">Schools and education</a><a href="/it-support-for-estate-agents/">Estate agents</a><a href="/it-support-for-financial-advisers/">Financial advisers and IFAs</a><a href="/it-support-for-garages-automotive/">Garages and automotive</a><a href="/it-support-for-gyms-fitness/">Gyms and fitness</a><a href="/it-support-for-home-workers/">Home workers</a><a href="/it-support-for-hotels-holiday-lets/">Hotels and holiday lets</a><a href="/it-support-for-manufacturing/">Manufacturing and engineering</a><a href="/it-support-for-nurseries-dorset/">Nurseries</a><a href="/it-support-for-opticians/">Opticians</a><a href="/it-support-for-property-management/">Property management</a><a href="/it-support-for-recruitment-agencies/">Recruitment agencies</a><a href="/it-support-for-retail-hospitality/">Retail and hospitality</a><a href="/it-support-for-retired-users/">Retired people</a><a href="/it-support-for-salons-beauty/">Salons and beauty</a><a href="/it-support-for-sole-traders/">Sole traders</a><a href="/it-support-for-solicitors/">Solicitors</a><a href="/it-support-for-tradespeople/">Tradespeople</a><a href="/it-support-for-vets/">Veterinary practices</a></div>
        </div>
      </div>
    </section>''',
   '''    <p class="taskmore">Also on every plan: your own 365 estate dashboard (<a href="/join/">try it free</a>, or see <a href="/custom-wifi-dashboards/">the business demo</a>), the free <a href="/free-pc-health-check/">365 PC Manager app</a> on every computer, and <a href="/splashtop-business-guide/">secure access to your own PC from anywhere</a>. Moving from another provider? <a href="/switching-it-provider/">We handle the switch</a>. See <a href="/your-first-6-weekly-service/">what your first 6-weekly service looks like</a> and your <a href="/portal/">customer portal</a>. Not sure which plan fits? <a href="/contact/?topic=business-it-support">Get a quote</a> or call <a href="tel:+441202775566">01202 775566</a>.</p>''',
 ]),
)

# ============================================================ helper for simple service pages
def service_page(slug, crumb_name, eyebrow, h1_html, lede, title, desc, og_title, stype, intro_head, intro_paras, feats_head, feats, faqs, chips=None, cta_title=None, cta_text=None):
    sections = [
      hero(bc(crumb_name), eyebrow, h1_html, lede, chips=chips),
      f'''    <section class="section" aria-label="Overview">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">/01 — OVERVIEW</p>
          <h2 class="section-title" data-title>{intro_head}<span class="title-underline"></span></h2>
{intro_paras}
        </div>
        <ul class="checklist" data-stagger>
{checklist(feats)}
        </ul>
      </div>
    </section>''',
      f'''    <section class="section section--alt" aria-label="What we do">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/02 — WHAT WE DO</p>
          <h2 class="section-title section-title--center" data-title>{feats_head}<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="security-grid" data-stagger>
{grid_cards(feats_tiles)}
        </ul>
      </div>
    </section>''' if False else "",
    ]
    return sections

# ============================================================ REMOTE IT SUPPORT
add(
 slug="remote-it-support",
 title="Remote IT Support UK | Fast Online Help | 365 Techies",
 desc="Fast, secure remote IT support for homes and businesses anywhere in the UK. Most computer problems fixed online in minutes via Splashtop SOS — no waiting for an engineer. Based in Dorset, helping the whole of the UK.",
 og_title="Remote IT Support | Fast Online Computer Help",
 schema=lambda s: graph([
   crumb(s, "Remote IT Support"), webpage(s, "Remote IT Support", "Fast, secure remote IT support for homes and businesses."),
   service(s, "Remote IT Support", "Secure remote computer support via Splashtop SOS, usually within minutes.", "Remote IT support"),
   faqpage(s, [
     ("Do you provide remote IT support across the whole of the UK?", "Yes. We're based in Dorset, but remote support isn't limited by distance — we help homes and businesses anywhere in the UK over a secure, encrypted connection. Wherever you are, we can usually fix the problem in minutes. Closer to home, see our <a href=\"/it-support-dorset/\">IT support across Dorset</a> for on-site visits too."),
     ("Is remote support safe?", "Yes. Sessions run over Splashtop SOS — an encrypted, industry-standard remote support tool. You watch everything on screen and access ends the moment the session is over."),
     ("What can be fixed remotely?", "Most things: email problems, software issues, Microsoft 365, slow computers, printer setup and Windows updates. Even a scare like <a href=\"/onedrive-files-disappeared/\">OneDrive files that have vanished</a>, and general troubleshooting for home and business users."),
     ("How fast is remote support?", "Most remote sessions start within minutes during opening hours (Mon–Fri, 9am–5pm), and subscribers always jump the queue."),
     ("How much does a remote fix cost?", "Remote fix jobs are priced on difficulty and the time they take, usually £60 — and the price is agreed with you before any chargeable work. Every pay-as-you-go job also includes 30 days of follow-up remote support plus a health check at 30 days. A full Windows reinstall, or an upgrade to Windows 11, with all your data backed up is a fixed £60 however long it takes. On a monthly plan your computer is kept maintained and running, with priority support included and any fault work discounted (our customer loyalty promise); on a business plan, remote fixes are included."),
     ("Will you connect to my computer without warning?", "No. We always phone you first to say we're ready and to check you're ready before we connect. We never connect out of the blue, and a remote session can only start when you open our support tool and read us its one-time code, which begins an encrypted Splashtop SOS session."),
   ]),
 ]),
 content="\n".join([
   hero(bc("Remote IT Support"), "// UK-WIDE REMOTE SUPPORT",
        'UK-wide remote IT support, <em class="grad grad--cyan">in minutes</em>',
        hero_trust("Wherever you are in the UK, many computer problems can be fixed remotely &mdash; no waiting in for an engineer. We connect securely over Splashtop SOS, you watch everything happen on screen, and access ends the moment we&rsquo;re done."),
        cta1=("Get Remote Support", "/contact/"), cta2=("SOS Emergency Session", "/sos/"),
        chips=["Anywhere in the UK", "Encrypted &amp; secure", "Usually within minutes"], scene=HERO_SCENES.get("remote")),
   f'''    <section class="section" aria-label="Overview">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">/01 — HOW IT WORKS</p>
          <h2 class="section-title" data-title>Secure help, on your screen<span class="title-underline"></span></h2>
          <p>When you need help, you download our small support tool, open it and read us the 9-digit code it shows. That connects us to your screen so we can see exactly what you see and fix it there and then.</p>
          <p><strong>You watch the whole session and stay in control</strong> — and the moment we finish, access ends automatically. It&rsquo;s a fast, safe way to solve many IT problems.</p>
          <p>New to us? A senior techie connects first to confirm what&rsquo;s needed, then <strong>agrees the cost with you before any chargeable work</strong> &mdash; remote fixes are usually &pound;60. Already on a <a href="/monthly-it-support/">monthly plan</a>? Remote support is included, with priority &mdash; just call, and if we don&rsquo;t answer, leave a message and we&rsquo;ll call you back.</p>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Secure remote access","Email troubleshooting","Software problems","Microsoft 365 help","Slow computer fixes","Printer setup","Windows support","Business user support"])}
        </ul>
      </div>
    </section>''',
   f'''    <section class="how section--alt" aria-label="Steps">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>/02 — THREE STEPS</p>
        <h2 class="section-title section-title--center" data-title>From stuck to sorted<span class="title-underline title-underline--center"></span></h2>
        <ol class="how__steps">
{steps([("Tell us what&rsquo;s wrong","Call or message and describe the problem in plain English."),("We phone first","We call to say we&rsquo;re ready and check it&rsquo;s a good time &mdash; a session only ever starts when you&rsquo;re expecting it."),("Connect securely","Open our support tool and read us its 9-digit code to start an encrypted Splashtop SOS session."),("Watch it get fixed","We solve it on your screen, explain what happened, and access ends.")])}
        </ol>
      </div>
    </section>''',
   net_map_section("// HOW WE CONNECT", "Every device, looked after from here",
       "          <p>Whether your computers are at home, in the office or out on the road, anywhere in the UK, we connect securely and look after them all from one place. Updates, security and quick fixes, with no one needing to visit.</p>\n          <p>You stay in control: every session is one <em>you</em> start, over an encrypted connection, and we always phone first.</p>",
       variant="home", label="LIVE VIEW &mdash; CONNECTED DEVICES"),
   faq_html([
     ("Do you provide remote IT support across the whole of the UK?", "Yes &mdash; we&rsquo;re based in Dorset, but remote support isn&rsquo;t limited by distance. We help homes and businesses <strong>anywhere in the UK</strong> over a secure, encrypted Splashtop SOS connection, and we can often fix the problem without a visit. For hands-on hardware work we also visit on-site &mdash; see our <a href=\"/it-support-dorset/\">IT support across Dorset</a> for every town we cover."),
     ("Is remote support safe?", "Yes. Sessions run over Splashtop SOS — an encrypted, industry-standard remote support tool. You watch everything on screen and access ends the moment the session is over."),
     ("What can be fixed remotely?", "Most things: email problems, software issues, Microsoft 365, slow computers, printer setup and Windows updates. Even a scare like <a href=\"/onedrive-files-disappeared/\">OneDrive files that have vanished</a>, and general troubleshooting for home and business users."),
     ("How fast is it?", "Most remote sessions start within minutes during opening hours (Mon&ndash;Fri, 9am&ndash;5pm). Subscribers always jump the queue."),
     ("How much does a remote fix cost?", "Remote fix jobs are priced on difficulty and the time they take, <strong>usually &pound;60</strong>. A senior techie connects first to confirm what&rsquo;s needed and agrees the price with you before any chargeable work. Every pay-as-you-go job also includes <strong>30 days&rsquo; follow-up remote support</strong> and a <strong>health check at 30 days</strong>. A full <a href=\"/windows-reinstall/\">Windows reinstall</a>, or an upgrade to Windows 11, with all your data backed up is a fixed <strong>&pound;60</strong> however long it takes. On a <a href=\"/monthly-it-support/\">monthly plan</a> your computer is kept maintained and running, with priority support included and any fault work <strong>discounted</strong> &mdash; our customer loyalty promise. On a business plan, remote fixes are included."),
     ("Will you connect to my computer without warning?", "No &mdash; we always phone you first to say we&rsquo;re ready and to check you&rsquo;re ready before we connect. We never connect out of the blue, and a session can only start when you open our support tool and read us its code."),
     ("Should I let someone remote into my computer?", "Only when you trust them and <em>you</em> started it. A genuine session (like ours over Splashtop SOS) only begins when you click a link you asked for, and we always phone first to check you&rsquo;re ready. If someone rings out of the blue claiming to be Microsoft, BT or your bank and asks for remote access, hang up &mdash; that&rsquo;s a scam. See our <a href=\"/spot-the-scam/\">Spot the Scam</a> guide."),
     ("What if it can&rsquo;t be fixed remotely?", "Some jobs need hands-on work &mdash; a failing drive, a cracked screen or a machine that won&rsquo;t power on. If so, we&rsquo;ll either <a href=\"/book-a-collection/\">collect your computer or laptop</a> or come to you on-site, and <strong>either way you&rsquo;re quoted for the work before we start</strong>. For an on-site call-out we arrange the day and time with you first and phone ahead with an ETA &mdash; we never just turn up. We cover Bournemouth, Christchurch, Poole and across Dorset."),
   ]),
   promise_strip(items=[PROMISE_CALL, PROMISE_PEOPLE, PROMISE_ETA]),
   # 28 Sep 2026 (site-wide check, item 6): the "Your PC, from anywhere" band (Splashtop Business for plan customers,
   # a different thing from the help this page offers) is a line now, not a full-screen band
   '''    <p style="text-align:center;margin:0 auto;padding:2.2rem var(--pad-x) 2.4rem;color:var(--muted);font-size:.95rem;line-height:1.7;max-width:62rem">On a plan and want to reach your own PC while you&rsquo;re away? See <a href="/splashtop-business-guide/" style="color:var(--cyan-soft)">your PC, from anywhere</a>.</p>''',
   tools_strip(["isitdown", "speed", "healthcheck", "faultcheck"], title="While you wait &mdash; try our free tools"),
   cta("Need help right now?", "Start a secure remote session, or join a monthly plan so help is always one message away.",
       primary=("Get Remote Support", "/contact/"), secondary=("See Plans &amp; Prices", "/monthly-it-support/")),
 ]),
)

# ============================================================ MICROSOFT 365 SUPPORT
M365_FAQS = [
  ("Can you set up Microsoft 365 from scratch?", "Yes, we handle everything: choosing the right licences, creating mailboxes and user accounts, and setting up your domain. Then we configure Outlook, Teams, OneDrive and SharePoint so it all works together from day one."),
  ("Can you migrate our old email to Microsoft 365?", "Yes &mdash; we migrate email, contacts and calendars from old systems (including Gmail, IMAP and older Exchange) to Microsoft 365 with minimal disruption and nothing lost."),
  ("Which Microsoft 365 licence do we actually need?", "We&rsquo;ll advise honestly, from Microsoft 365 Personal and Family at home to Business Basic, Standard or Premium for teams. You get the features you need without paying for ones you don&rsquo;t."),
  ("Do you help secure Microsoft 365?", "Yes &mdash; multi-factor authentication, secure sign-in, mailbox protection, email filtering and sensible security policies. We can also back up Microsoft 365, which Microsoft doesn&rsquo;t do for you. See our <a href=\"/cybersecurity-support/\">cybersecurity</a> and <a href=\"/backup-support/\">backup</a> pages."),
  ("We&rsquo;re locked out of the Microsoft 365 admin centre &mdash; what does it cost?", "A &pound;20 minimum charge for the investigation, paid before we start: we work out which recovery route applies, gather what Microsoft will ask for and keep the case moving. Anything beyond that is quoted first. The fix itself often sits with Microsoft, which is why we say the charge up front &mdash; see our guide to being <a href=\"/locked-out-microsoft-365-admin-account/\">locked out of Microsoft 365 admin</a>."),
  ("Can you train us to use it?", "Absolutely &mdash; friendly, plain-English help with Outlook, Teams, OneDrive and SharePoint, so you and your team actually get the most out of it."),
  ("Do you support home users too?", "Definitely &mdash; from a single personal mailbox to family setups, we make Microsoft 365 simple at home as well as at work."),
  ("Do you support Microsoft 365 for Dorset businesses?", "Yes. We set up, migrate, secure and support Microsoft 365 for businesses right across Dorset, Bournemouth and Poole, from a single mailbox to a whole team. The help is friendly and in plain English."),
  ("Are you a local Office 365 installer in Bournemouth and Poole?", "Yes, we&rsquo;re a hands-on Office 365 and Microsoft 365 installer for Bournemouth, Poole and across Dorset. We install and set up Office 365 on your PCs and laptops, migrate your email, and get Outlook, Teams and OneDrive working, remotely or on-site."),
  ("Do you provide Microsoft 365 support in Bournemouth and Poole?", "Yes &mdash; Microsoft 365 support for Bournemouth and Poole homes and businesses: setup, migration, licensing, security and everyday help, with fast remote support and on-site visits when you need them."),
  ("We&rsquo;re locked out of our Microsoft 365 admin account &mdash; can you help?", "Yes &mdash; orphaned tenants are more common than you&rsquo;d think: the one admin leaves, or the password dies with an old phone. Our guide to <a href=\"/locked-out-microsoft-365-admin-account/\">recovering a locked-out Microsoft 365 admin account</a> covers the real routes back in &mdash; and we&rsquo;ll drive the whole recovery for you."),
  ("How much does Microsoft 365 support cost?", "For home users, Microsoft 365 is &pound;4.85 per user per month with us, set up and supported &mdash; the same figure that appears on our home plan pages. For businesses we price the right business plan (Basic, Standard or Premium) with you. If you already have licences elsewhere, we can support those on a plan instead. Every price on this site is the real one, and we are not VAT registered, so there is nothing to add."),
]
add(
 slug="microsoft-365-support",
 # Position 3.5 for "microsoft 365 support bournemouth" with ZERO clicks (GSC 28 Jul 2026).
 # Ranking that high and getting nothing is a snippet problem, not a ranking one. The old
 # description said what we sell ("setup, migration and installation") rather than what the
 # searcher is afraid of, which is losing their email in a migration. Old desc was 172 chars
 # and got cut at "rated 4.9 on Google&hellip;"; title was 58 and close to truncating.
 title="Microsoft 365 Support | Bournemouth, Poole & Dorset",
 desc="Email, Teams and OneDrive set up and looked after properly. Microsoft Partner covering Bournemouth, Poole and Dorset — migrations without losing an email.",
 og_title="Microsoft 365 Support | Teams, Email & OneDrive",
 schema=lambda s: graph([
   crumb(s, "Microsoft 365"), webpage(s, "Microsoft 365 Support", "Complete Microsoft 365 support — Outlook, Teams, OneDrive, SharePoint, licensing, migration and security."),
   service(s, "Microsoft 365 Support", "Setup, migration, licensing, troubleshooting, security and training for Microsoft 365 for homes and businesses across Dorset.", "Microsoft 365 support"),
   faqpage(s, M365_FAQS),
 ]),
 content="\n".join([
   hero(bc("Microsoft 365"), "// MICROSOFT PARTNER",
        'Microsoft 365, <em class="grad grad--cyan">done properly</em>',
        # Jobs pass, 13 Sep 2026: position 1.7 for "microsoft 365 support dorset" with zero clicks.
        # The first screen now says the jobs, the real prices and the number; the heritage paragraph
        # that used to be the lede sits in the overview below, word for word.
        hero_trust("Setup, email migration, licensing, admin lockouts and the everyday Outlook, Teams and OneDrive problems, for Bournemouth, Poole and Dorset homes and businesses. Home Microsoft 365 with us is &pound;4.85 per user a month, business plans are <a href=\"/which-microsoft-365-plan/\">priced per plan</a>, remote fixes are usually &pound;60, and there is no call-out fee on site."),
        cta1=("Call 01202 775566", "tel:+441202775566"), cta2=("Get Microsoft 365 Support", "/contact/"),
        chips=["Microsoft Partner", "Office Specialists", "Setup, migration &amp; security"], scene=HERO_SCENES.get("m365")),
   f'''    <section class="section" aria-label="Overview">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">/01 — OVERVIEW</p>
          <h2 class="section-title" data-title>Make Microsoft 365 work for you<span class="title-underline"></span></h2>
          <p>Microsoft 365 is powerful &mdash; but only when it&rsquo;s set up properly. Too often it&rsquo;s half-configured, over-licensed and wide open. We get email, files and apps working together, lock it down, and keep it running smoothly.</p>
          <p><strong>From a single home mailbox to a full business migration</strong>, we handle the setup, the licensing, the security and the day-to-day support &mdash; so you can just use it.</p>
          <p>We&rsquo;ve supported Microsoft Office since 1995, the dial-up days, and taught it for over ten years. That was at our own Dorset Microsoft Education Resource Centre in Bournemouth, and in local schools and colleges including Bournemouth &amp; Poole College and Bournemouth School for Girls. Our centre was an authorised Microsoft Office Specialist and Certiport testing centre &mdash; the plaques are on our <a href="/about/">about page</a>. As Microsoft partners and certified Office Specialists, we set up, migrate, secure and support Microsoft 365. From a single mailbox at home to a whole team in the cloud, it all works together and is managed for you.</p>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Setup &amp; licensing","Email &amp; Outlook","Email migration","Teams &amp; collaboration","OneDrive &amp; SharePoint","Exchange Online","MFA &amp; security","User onboarding &amp; leavers","Microsoft 365 backup","Friendly training"])}
        </ul>
      </div>
    </section>''',
   f'''    <section class="section section--alt" aria-label="What we do">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/02 — WHAT WE DO</p>
          <h2 class="section-title section-title--center" data-title>Everything Microsoft 365<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("windows","Setup &amp; licensing","The right plan and licences, set up properly &mdash; no overpaying, no missing features."),("mail","Email &amp; Outlook","Outlook configured on every device, send/receive issues fixed, shared mailboxes sorted."),("server","Migration","Move email, contacts and calendars from old systems to Microsoft 365 &mdash; nothing lost."),("users","Teams &amp; collaboration","Teams, meetings and channels set up so your team can work together anywhere."),("cloud","OneDrive &amp; SharePoint","Files in the cloud, synced and shared securely, with sensible permissions."),("lock","Security &amp; MFA","Multi-factor authentication, mailbox protection and email filtering as standard.")])}
        </div>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Common Outlook problems">
      <div class="wrap prose" data-reveal>
        <p class="eyebrow mono">/03 &mdash; OUTLOOK PROBLEMS</p>
        <h2 class="section-title" data-title>Common Outlook problems we fix<span class="title-underline"></span></h2>
        <p>Outlook playing up? We sort these every day &mdash; usually remotely, in minutes. See the full <a href="/outlook-problems/">Outlook problems guide</a>, or jump straight to yours:</p>
        <ul>
          <li>Send/receive errors <a href="/outlook-error-0x800ccc0e/">0x800ccc0e &amp; 0x800ccc0f</a>, <a href="/outlook-error-0x80042109/">0x80042109</a> and <a href="/outlook-error-0x800ccc90/">0x800ccc90</a></li>
          <li><a href="/outlook-not-sending-emails/">Receiving but not sending</a>, or <a href="/outlook-stuck-in-outbox/">stuck in the Outbox</a></li>
          <li><a href="/outlook-keeps-asking-for-password/">Outlook keeps asking for your password</a></li>
          <li><a href="/outlook-data-file-cannot-be-accessed/">Data file cannot be accessed (0x8004010f)</a> and <a href="/outlook-pst-cannot-be-accessed/">PST cannot be accessed (0x80040116)</a></li>
          <li><a href="/outlook-cannot-open-the-outlook-window/">Cannot open the Outlook window</a>, or <a href="/outlook-search-not-finding-old-emails/">search not finding old emails</a></li>
          <li>New Outlook: <a href="/new-outlook-wont-open/">won&rsquo;t open</a>, <a href="/new-outlook-blank-screen/">blank white screen</a>, <a href="/outlook-rules-not-working-new-outlook/">rules not running</a></li>
          <li>Outlook on Android: <a href="/outlook-app-crashing-android/">app keeps crashing</a> or <a href="/outlook-not-syncing-android/">not syncing</a></li>
        </ul>
      </div>
    </section>''',
   f'''    <section class="m365" aria-label="Apps we support">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/03 — APPS WE SUPPORT</p>
          <h2 class="section-title section-title--center" data-title>Every app, covered<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="m365__apps mono" data-stagger>
          <li>Outlook</li><li>Teams</li><li>OneDrive</li><li>SharePoint</li>
          <li>Word</li><li>Excel</li><li>Exchange</li><li>Defender</li>
        </ul>
      </div>
    </section>''',
   f'''    <section class="section section--alt" aria-label="Home and business">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/04 — HOME &amp; BUSINESS</p>
          <h2 class="section-title section-title--center" data-title>Microsoft 365, your way<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="split-2">
          <div class="tile" data-reveal>
            <h3>Microsoft 365 at home</h3>
            <p style="color:var(--muted);margin:0 0 1.1rem">Personal and Family subscriptions set up across all your devices &mdash; email, Office apps, OneDrive storage and the security to keep it safe.</p>
            <ul class="checklist">
{checklist(["Personal &amp; Family plans","Outlook &amp; Office on every device","OneDrive photo &amp; file storage","MFA &amp; account security"])}
            </ul>
          </div>
          <div class="tile" data-reveal>
            <h3>Microsoft 365 for business</h3>
            <p style="color:var(--muted);margin:0 0 1.1rem">A fully managed business tenant &mdash; mailboxes, Teams, SharePoint, security policies, onboarding and leaver checks, all looked after on your plan.</p>
            <ul class="checklist">
{checklist(["Business Basic, Standard &amp; Premium","Teams, SharePoint &amp; shared files","Onboarding &amp; leaver checks","Security policies &amp; backup"])}
            </ul>
          </div>
        </div>
      </div>
    </section>''',
   f'''    <section class="how" aria-label="Migration steps">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>/05 — MOVING TO MICROSOFT 365</p>
        <h2 class="section-title section-title--center" data-title>A smooth move, nothing lost<span class="title-underline title-underline--center"></span></h2>
        <ol class="how__steps">
{steps([("We plan","We check your current setup, recommend the right licences and plan the migration around you."),("We migrate","We move email, contacts, calendars and files to Microsoft 365 &mdash; usually overnight, with no downtime."),("We support","We configure every device, secure it with MFA, and keep it running on your support plan.")])}
        </ol>
      </div>
    </section>''',
   f'''    <section class="section section--alt" aria-label="Microsoft 365 support across Dorset">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/06 &mdash; LOCAL MICROSOFT 365 HELP</p>
          <h2 class="section-title section-title--center" data-title>Microsoft 365 &amp; Office 365 support across Dorset<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Need someone local to install, set up or fix Microsoft 365? We provide Microsoft 365 and Office 365 support, installation and migration for homes and businesses across <a href="/it-support-bournemouth/">Bournemouth</a>, <a href="/it-support-christchurch/">Christchurch</a>, <a href="/it-support-poole/">Poole</a>, <a href="/it-support-dorchester/">Dorchester</a>, <a href="/it-support-weymouth/">Weymouth</a>, <a href="/it-support-ferndown/">Ferndown</a>, <a href="/it-support-gillingham/">Gillingham</a> and the rest of <a href="/it-support-dorset/">Dorset</a>. That is remotely anywhere, and on-site when you need a hands-on Office 365 installer.</p>
        </div>
      </div>
    </section>''',
   _office_cluster_section(exclude=("microsoft-365-support",)),
   faq_html(M365_FAQS),
   tools_strip(["isitdown", "emailsec", "m365picker", "breach"], title="Free tools while you&rsquo;re here", alt=False),
   cta("Get Microsoft 365 working for you", "Stuck with Outlook, Teams or a migration? Get it sorted by Microsoft partners &mdash; or fold Microsoft 365 into a monthly plan.",
       primary=("Get Microsoft 365 Support", "/contact/"), secondary=("See Plans &amp; Prices", "/monthly-it-support/")),
 ]),
)

# ============================================================ CYBERSECURITY SUPPORT
CYBER_FAQS = [
  ("What makes this &lsquo;the ultimate&rsquo; security?", "It&rsquo;s layered. Instead of relying on one tool, we stack multiple defences &mdash; endpoint protection, email filtering, patching, multi-factor authentication, backups and monitoring &mdash; all set up, managed and watched by us. If one layer is bypassed, the next one catches it."),
  ("Do you use Malwarebytes?", "Yes &mdash; as a Malwarebytes Partner we deploy Malwarebytes as the endpoint layer of your security stack, set up and managed by us: <strong>&pound;2.50 a month</strong> for a home computer, and ThreatDown, the business edition, at <strong>&pound;4.50 per computer a month</strong>. See our <a href=\"/malwarebytes-premium/\">Malwarebytes Premium &amp; VPN</a> page."),
  ("What does the VPN add to my security?", "The VPN (Malwarebytes Privacy VPN) encrypts your internet connection so your browsing stays private &mdash; vital on public Wi-Fi, where others on the network could otherwise snoop. It also hides your location and even lets you choose which country you appear to browse from. Antivirus protects your <em>device</em>; the VPN protects your <em>data</em> as it travels &mdash; the two work hand in hand. See our <a href=\"/malwarebytes-premium/\">Privacy VPN guide</a>."),
  ("How do you protect against scams and viruses?", "We set up endpoint protection and web filtering, keep everything patched, filter phishing email, and give you a real human to ask whether a message is safe before you click."),
  ("Do you offer multi-factor authentication?", "Yes &mdash; we set up multi-factor authentication (MFA) and password managers the painless way, for home and business accounts, so a stolen password isn&rsquo;t enough to get in."),
  ("Can you review our business security?", "Yes &mdash; we provide plain-English business security reviews covering devices, email, backups, passwords, access and staff awareness, with clear recommendations. If your firewall&rsquo;s licence is up for renewal, see <a href=\"/firewall-licence-expired-what-happens/\">what happens when a firewall licence expires</a>."),
  ("I think I&rsquo;ve been hacked &mdash; can you help?", "Yes. Contact us straight away &mdash; see our <a href=\"/business-hacked-emergency-help/\">emergency help for a hacked business</a>. We&rsquo;ll help lock down your accounts, clean up affected devices, restore from backup if needed and stop it happening again."),
  ("How much does cyber security cost for a small business?", "Our prices are on this page, per person a month with no VAT to add: staff security training &pound;1.75, email filtering &pound;2.75, the Keeper password manager &pound;3.50 and ThreatDown business antivirus &pound;4.50 per computer. Most small offices start with two or three of these alongside a <a href=\"/business-it-support-plans/\">business support plan</a>, from &pound;24.38 per computer with remote fixes included."),
  ("Do you provide cyber security for small businesses in Dorset?", "Yes: layered, managed protection sized for small businesses right across Dorset, Bournemouth and Poole. Endpoint security, email filtering, MFA, patching, verified backups and monitoring, with a real local person to call. Pair it with <a href=\"/cyber-essentials/\">Cyber Essentials certification</a>."),
]
add(
 slug="cybersecurity-support",
 title="Cyber Security Bournemouth, Poole & Dorset | Small Business",
 desc="Cyber security for small businesses in Bournemouth, Poole and Dorset, with prices on the page: antivirus, email filtering, staff training and passwords.",
 og_title="Cyber Security for Small Businesses | Bournemouth, Poole & Dorset",
 schema=lambda s: graph([
   crumb(s, "Cybersecurity"), webpage(s, "Cyber Security for Small Businesses in Bournemouth, Poole & Dorset", "Layered, managed cyber security for small businesses (and homes) in Bournemouth, Poole and across Dorset, with published prices."),
   service(s, "Cybersecurity Support", "Layered, always-on protection from ransomware, phishing, scams and malware for homes and businesses across Dorset.", "Cybersecurity"),
   faqpage(s, CYBER_FAQS),
 ]),
 content="\n".join([
   hero(bc("Cybersecurity"), "// CYBER SECURITY &middot; BOURNEMOUTH, POOLE &amp; DORSET",
        'Cyber security for small businesses in <em class="grad grad--green">Bournemouth, Poole &amp; Dorset</em>',
        hero_trust("Ransomware, scams and phishing emails look for the easy way in, and small businesses are often the easiest. We close the doors with layered protection &mdash; business antivirus, email filtering, multi-factor sign-in, backups and staff training &mdash; set up and looked after by a local team, with <a href=\"#software\">our prices on this page</a>. Homes too. The protection runs round the clock, and the people answer Monday to Friday, 9 to 5."),
        cta1=("Get Protected", "/contact/"), cta2=("Free IT Health Check", "/contact/"),
        chips=["Malwarebytes Partner", "Layered defence", "Monitored 24/7"], scene=HERO_SCENES.get("cyber")),
   f'''    <section class="section" aria-label="Why it matters">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">/01 — WHY IT MATTERS</p>
          <h2 class="section-title" data-title>One wrong click shouldn&rsquo;t cost you everything<span class="title-underline"></span></h2>
          <p>Cybercrime targets homes and small businesses just as hard as big companies &mdash; because they&rsquo;re often the softest targets. One dodgy email or weak password can mean locked files, a drained bank account or stolen customer data.</p>
          <p><strong>So we don&rsquo;t rely on a single tool.</strong> We build layers of protection that work together, and we manage and monitor them for you. Security actually stays switched on instead of lapsing the moment life gets busy. For businesses that need certified assurance, we also help you achieve <a href="/cyber-essentials/">Cyber Essentials</a>.</p>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Endpoint protection &amp; antivirus","Ransomware prevention","Phishing &amp; scam filtering","Multi-factor authentication","Password management","Web &amp; DNS filtering","Verified backups &amp; recovery","24/7 threat monitoring","Staff &amp; family awareness","Plain-English security reviews"])}
        </ul>
      </div>
    </section>''',
   f'''    <section class="section section--alt" aria-label="The security stack">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/02 — THE 365 SECURITY STACK</p>
          <h2 class="section-title section-title--center" data-title>Layered defence, end to end<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Real security isn&rsquo;t one product &mdash; it&rsquo;s layers. If one is bypassed, the next one holds. Here&rsquo;s the stack we set up and manage for you.</p>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("shield","Endpoint protection","Malwarebytes Premium &amp; VPN on every device &mdash; blocking malware, ransomware and dodgy sites in real time."),("mail","Email &amp; phishing security","Scam and phishing filtering on your inbox, plus a human to ask &lsquo;is this safe?&rsquo; before you click."),("bolt","Patch management","Windows, browsers and apps kept up to date &mdash; closing the holes attackers rely on."),("lock","MFA &amp; passwords","Multi-factor authentication and password managers set up the painless way, so a stolen password isn&rsquo;t enough."),("globe","Web &amp; DNS filtering","Malicious, scam and phishing websites blocked before they ever load."),("cloud","Backup &amp; recovery","Automatic, verified backups so even ransomware can&rsquo;t hold your data hostage."),("eye","24/7 monitoring","Devices watched for threats and suspicious behaviour, day and night."),("users","Awareness &amp; advice","Simple guidance for your family or team &mdash; because people are the front line.")])}
        </div>
        <p style="text-align:center;margin-top:1.8rem" data-reveal><a class="button secondary" href="/malwarebytes-premium/">Explore Malwarebytes Premium &amp; VPN &#8594;</a></p>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Privacy and VPN">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/03 — PRIVACY &amp; VPN</p>
          <h2 class="section-title section-title--center" data-title>Private browsing, wherever you are<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Antivirus protects your <strong>device</strong>; a VPN protects your <strong>data</strong> as it travels. The two work hand in hand &mdash; so we include <strong>Malwarebytes Privacy VPN</strong> as the privacy layer of your security stack, set up and managed by us.</p>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("wifi","Safe on public Wi-Fi","Caf&eacute;, hotel and airport Wi-Fi is shared with strangers. The VPN scrambles your connection so nobody on the network can snoop on what you&rsquo;re doing."),("eye","Browsing kept private","Even your own broadband provider can normally see the sites you visit &mdash; with the VPN on, where you go and what you do stays private."),("lock","Bank-grade encryption","Modern WireGuard&reg; encryption (256-bit ChaCha20) keeps everything you send scrambled and unreadable while it&rsquo;s in transit."),("pin","Choose your location","Pick from 150+ servers across 60+ locations worldwide (the UK included) to mask your IP and reach your own accounts when you&rsquo;re travelling."),("shield","Built-in kill switch","On Windows and Mac, if the VPN ever drops it can cut your connection rather than quietly leave you exposed."),("check","No-logs, independently audited","A strict no-logs policy &mdash; independently audited in 2026, with no evidence of user-activity logging found.")])}
        </div>
        <p class="mono" style="text-align:center;max-width:64ch;margin:1.8rem auto 0;color:var(--muted)" data-reveal>Honest note: a VPN protects your data, not your device &mdash; it works alongside antivirus, and we&rsquo;d never promise it unblocks streaming services like Netflix or BBC iPlayer.</p>
        <p style="text-align:center;margin-top:1.4rem" data-reveal><a class="button secondary" href="/malwarebytes-premium/">See the full Privacy VPN guide &#8594;</a></p>
      </div>
    </section>''',
   f'''    <section class="section section--alt" aria-label="Threats we stop">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/04 — THREATS WE STOP</p>
          <h2 class="section-title section-title--center" data-title>What we&rsquo;re protecting you from<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="security-grid" data-stagger>
{grid_cards([("Ransomware","Malware that locks up your files and demands payment &mdash; blocked, with backups ready if needed."),("Phishing emails","Fake emails designed to steal logins or money &mdash; filtered out before they reach you."),("Online scams","Fake invoices, delivery texts and &lsquo;your account is locked&rsquo; tricks &mdash; spotted and stopped."),("Malware &amp; viruses","Viruses, spyware and trojans &mdash; caught in real time across all your devices."),("Account takeover","Stolen passwords made useless by multi-factor authentication."),("Data loss","Hardware failure, theft or mistakes &mdash; covered by automatic, verified backups.")])}
        </ul>
        <p style="text-align:center;margin-top:1.8rem" data-reveal><a class="button secondary" href="/cyber-threats/">Cyber Threats Explained &#8594;</a></p>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Home and business security">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/05 — HOME &amp; BUSINESS</p>
          <h2 class="section-title section-title--center" data-title>The right protection for your world<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="split-2">
          <div class="tile" data-reveal>
            <h3>Security for your home</h3>
            <p style="color:var(--muted);margin:0 0 1.1rem">Keep the whole family safe &mdash; the banking, the photos, the kids&rsquo; devices. We set up protection across every laptop, tablet and phone and keep an eye on it for you.</p>
            <ul class="checklist">
{checklist(["Malwarebytes Premium &amp; VPN on every device","Scam &amp; phishing protection","MFA on email, banking &amp; shopping","Automatic backups of photos &amp; files"])}
            </ul>
          </div>
          <div class="tile" data-reveal>
            <h3>Security for your business</h3>
            <p style="color:var(--muted);margin:0 0 1.1rem">Protect your team, your data and your reputation &mdash; without an in-house IT department. We roll out and centrally manage your whole security stack and report on it.</p>
            <ul class="checklist">
{checklist(["Centrally managed endpoint protection","Microsoft 365 security &amp; email filtering","MFA, access control &amp; leaver checks","Verified backups &amp; security reviews",'<a href="/security-awareness-training/">Staff security awareness training &amp; phishing simulation</a>'])}
            </ul>
          </div>
        </div>
      </div>
    </section>''',
   f'''    <section class="how" aria-label="If the worst happens">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>/06 — IF THE WORST HAPPENS</p>
        <h2 class="section-title section-title--center" data-title>Hacked or hit? We&rsquo;re on it<span class="title-underline title-underline--center"></span></h2>
        <ol class="how__steps">
{steps([("Call us straight away","Ring 01202 775566 or jump on remote support &mdash; subscribers always jump the queue."),("We contain it","We lock down accounts, isolate affected devices and stop the threat spreading."),("We recover &amp; rebuild","We clean up, restore from verified backups, and harden everything so it can&rsquo;t happen again.")])}
        </ol>
      </div>
    </section>''',
   # 3 Oct 2026: local section for "cyber security Bournemouth / Poole / Dorset" - page 1 for those searches is
   # mostly jobs and university courses, so a real local business answer has room (rejuvenate-compare-2026-10-03.md)
   f'''    <section class="section" id="local" aria-label="Cyber security in Bournemouth, Poole and Dorset">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// LOCAL TO YOU</p>
          <h2 class="section-title section-title--center" data-title>Cyber security help in Bournemouth, Poole and across Dorset<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="security-grid" data-stagger>
{grid_cards([("A local team","We&rsquo;re a family-run firm based in Bournemouth, looking after businesses in Christchurch, Poole, Wimborne, Ferndown and across Dorset since 1995. You speak to the people who do the work."),
             ("Help the same day","Most security work is done remotely and usually the same day: locking down a hacked email account, cleaning a computer, switching on multi-factor sign-in. On a <a href=\"/business-it-support-plans/\">business plan</a>, remote fixes are included."),
             ("On-site when it&rsquo;s needed","Routers, Wi-Fi and new computers sometimes need a visit. We come to you anywhere in Dorset, with the work quoted before we start."),
             ("Prices you can see","Business antivirus, email filtering, staff training and password managers are priced <a href=\"#software\">on this page</a>, per person a month. We&rsquo;re not VAT registered, so there&rsquo;s nothing to add."),
             ("Cyber Essentials","Need it for a contract or your insurer? We get your computers and accounts ready and help you through the <a href=\"/cyber-essentials/\">Cyber Essentials</a> application."),
             ("Been hacked?","Call 01202 775566 now. See <a href=\"/business-hacked-emergency-help/\">emergency help for a hacked business</a> for what to do in the first hour.")])}
        </ul>
        <p style="text-align:center;margin-top:1.6rem" data-reveal>IT support near you: <a href="/it-support-bournemouth/">Bournemouth</a> &middot; <a href="/it-support-christchurch/">Christchurch</a> &middot; <a href="/it-support-poole/">Poole</a> &middot; <a href="/it-support-wimborne/">Wimborne</a> &middot; <a href="/it-support-dorset/">all of Dorset</a></p>
      </div>
    </section>''',
   net_map_section("// ALWAYS WATCHING", "Your whole network, watched over",
       "          <p>Behind every plan sits proactive, always-on protection &mdash; antivirus, patching, backups and monitoring working together across every device, watched over by us day and night.</p>\n          <p>If something looks wrong, we usually catch it early &mdash; often before you&rsquo;d ever notice.</p>",
       variant="business", label="LIVE VIEW &mdash; YOUR NETWORK"),
   faq_html(CYBER_FAQS),
   tools_strip(["emailsec", "breach", "scamlink", "pwgen"], title="Check yourself &mdash; free security tools", lede_text="Run our free security checks right now and see where you stand.", alt=False),
   cta("Get the ultimate protection",
       "Layered, always-on security &mdash; set up, managed and monitored by your local team in Bournemouth, Poole and across Dorset.",
       primary=("Get Protected", "/contact/"), secondary=("See Plans &amp; Prices", "/monthly-it-support/")),
 ]),
)

# ============================================================ COMPUTER REPAIRS
# Town computer/laptop-repair pages — single source of truth, shared with build_extra.repair_pages()
# and the hub-page link grid below. Town list driven by real Google Search Console rankings on the
# old /computer-repair-near-me-service-support-*/ URLs (see MIGRATION-redirects.csv).
# (Town, slug, nearby areas, matching IT-support town page)
REPAIR_TOWNS = [
  ("Bournemouth", "computer-repair-bournemouth", "Boscombe, Winton, Charminster, Southbourne and across the BH postcodes", "it-support-bournemouth"),
  ("Christchurch", "computer-repair-christchurch", "Highcliffe, Mudeford, Burton and the surrounding area", "it-support-christchurch"),
  ("Poole", "computer-repair-poole", "Parkstone, Canford Heath, Broadstone and across Poole", "it-support-poole"),
  ("Blandford Forum", "computer-repair-blandford-forum", "Blandford St Mary, Pimperne, Bryanston, Charlton Marshall and the surrounding villages", "it-support-blandford-forum"),
  ("Weymouth", "computer-repair-weymouth", "Wyke Regis, Chickerell, Preston, Littlemoor and the surrounding area", "it-support-weymouth"),
  ("Gillingham", "computer-repair-gillingham", "Bourton, Milton on Stour, Wyke and the surrounding villages", "it-support-gillingham"),
  ("Dorchester", "computer-repair-dorchester", "Poundbury, Charminster, Broadmayne and the surrounding villages", "it-support-dorchester"),
  ("Ferndown", "computer-repair-ferndown", "West Parley, West Moors, Wimborne and the surrounding area", "it-support-ferndown"),
  ("Verwood", "computer-repair-verwood", "Three Legged Cross, West Moors, Cranborne and the surrounding villages", "it-support-verwood"),
  ("Wareham", "computer-repair-wareham", "Sandford, Wool, Stoborough, Bere Regis and the surrounding area", "it-support-wareham"),
  ("Sherborne", "computer-repair-sherborne", "Yetminster, Milborne Port, Bradford Abbas and the surrounding villages", "it-support-sherborne"),
  ("Bridport", "computer-repair-bridport", "West Bay, Beaminster, Charmouth and the surrounding area", "it-support-bridport"),
  ("Swanage", "computer-repair-swanage", "Studland, Corfe Castle, Langton Matravers and the Isle of Purbeck", "it-support-swanage"),
  ("Lyme Regis", "computer-repair-lyme-regis", "Charmouth, Uplyme, Axminster and the surrounding area", "it-support-lyme-regis"),
  ("Shaftesbury", "computer-repair-shaftesbury", "Motcombe, Fontmell Magna, Gillingham and the surrounding villages", "it-support-shaftesbury"),
  ("Portland", "computer-repair-portland", "Fortuneswell, Easton, Weymouth and the surrounding area", "it-support-portland"),
  ("Wimborne", "computer-repair-wimborne", "Colehill, Corfe Mullen, Wimborne Minster and the surrounding villages", "it-support-wimborne"),
  ("Sturminster Newton", "computer-repair-sturminster-newton", "Stalbridge, Marnhull, Hazelbury Bryan and the surrounding villages", "it-support-sturminster-newton"),
  ("West Moors", "computer-repair-west-moors", "Ferndown, Verwood, St Leonards and the surrounding area", "it-support-west-moors"),
  ("Corfe Mullen", "computer-repair-corfe-mullen", "Broadstone, Wimborne, Lytchett Matravers and the surrounding area", "it-support-corfe-mullen"),
  ("Upton", "computer-repair-upton", "Lytchett Minster, Hamworthy, Poole and the surrounding area", "it-support-upton"),
  # Recognisable places with real GSC demand but no dedicated IT-support page — twin points to the nearest IT-support town.
  ("St Ives", "computer-repair-st-ives", "Ashley Heath, St Leonards, Ringwood and the surrounding area", "it-support-ringwood"),
  ("Beaminster", "computer-repair-beaminster", "Broadwindsor, Netherbury, Bridport and the surrounding villages", "it-support-bridport"),
  ("Boscombe", "computer-repair-boscombe", "Springbourne, Pokesdown, Southbourne and east Bournemouth", "it-support-bournemouth"),
  ("Canford Heath", "computer-repair-canford-heath", "Creekmoor, Broadstone, Bearwood and across Poole", "it-support-poole"),
  ("Wyke Regis", "computer-repair-wyke-regis", "Rodwell, Chickerell, Weymouth and the surrounding area", "it-support-weymouth"),
  ("Wool", "computer-repair-wool", "Bovington, East Lulworth, Wareham and the surrounding villages", "it-support-wareham"),
  ("West Parley", "computer-repair-west-parley", "Longham, Hampreston, Ferndown and the surrounding area", "it-support-ferndown"),
]
def repair_town_links():
    items = "\n".join(f'          <li><a href="/{slug}/">Computer Repair {town}</a></li>'
                      for town, slug, _n, _it in REPAIR_TOWNS)
    items += '\n          <li><a href="/computer-repair-westbourne/">Computer Repair Westbourne</a></li>'
    items += '\n          <li><a href="/computer-repair-kinson/">Computer Repair Kinson</a></li>' 
    # 27 Sep 2026: two columns on a phone (one column made these 30 links ~2,500 px tall)
    return f'''    <section class="section section--alt" id="repair-towns" aria-label="Computer repair by town">
      <style>@media(max-width:700px){{#repair-towns .areas-grid{{grid-template-columns:repeat(2,minmax(0,1fr));gap:.45rem}} #repair-towns .areas-grid a{{font-size:.9rem}}}}</style>
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/03 &mdash; COMPUTER REPAIR NEAR YOU</p>
          <h2 class="section-title section-title--center" data-title>Local computer &amp; laptop repair across Dorset<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="areas-grid" data-stagger>
{items}
        </ul>
      </div>
    </section>'''

# ============================================ COMPUTER REPAIRS v2 (26 Sep 2026)
# The homepage "Fix my computer" tile lands here, and the page ranks ~14 for repair searches (1,076
# impressions in 28 days). Same intent-first layout as the homepage and the Dell pages: H1 unchanged,
# "What's wrong?" tiles beside it, call first, a proof strip, how a repair works, then the page's own
# sections, repair customers' reviews and the same FAQ. Claims are this page's own (no fix no fee on the
# diagnosis, quote before chargeable work, 12-month warranty, free collection and return, many repairs
# done remotely the same day) plus the remote-fix price on /remote-support/ (usually £60).
def _repairs_v2():
    tiles = [
        ("hp-c-fix", "gauge", "Slow or playing up", "Slow, freezing, pop-ups or Windows errors", "REMOTE FIXES USUALLY &pound;60", "/slow-computer-repair/"),
        ("hp-c-teal", "power", "Won&rsquo;t turn on", "Dead, stuck on the logo or blinking lights", "FREE COLLECTION", "/book-a-collection/"),
        ("hp-c-buy", "laptop", "Screen, battery or keys", "Cracked screen, worn battery, broken keyboard", "12-MONTH WARRANTY", "/laptop-repair/"),
        ("hp-c-biz", "bug", "Virus or scam worry", "Pop-ups, a scammer got in, or it just feels wrong", "CLEANED &amp; PROTECTED", "/virus-removal/"),
    ]
    tiles_html = "\n".join(
        f'            <a class="hp-intent {c}" href="{href}"><span class="hp-ico">{_dh_ico(i)}</span><span class="hp-intent__t">{t}</span>'
        f'<span class="hp-intent__d">{d}</span><span class="hp-intent__p">{p}</span></a>'
        for c, i, t, d, p, href in tiles)
    hero_html = f'''    <style>{" ".join(l.strip() for l in DELL_HUB_CSS.strip().splitlines())}</style>
    <section class="page-hero dh dh-hero" aria-label="Introduction">
      <div class="dh-hero__grid">
        <div>
          <nav class="breadcrumb" aria-label="Breadcrumb">{bc("Computer Repairs")}</nav>
          <p class="eyebrow mono">// ONE-OFF FIXES</p>
          <h1>Computer &amp; laptop <em class="grad grad--cyan">repairs</em></h1>
          <p class="lede">Slow, broken, a virus, or it won&rsquo;t start? We find the fault, tell you the price first and fix it &mdash; remotely the same day where we can, with free collection across Bournemouth, Poole and Dorset when it needs hands-on work. No subscription needed.</p>
          <div class="page-hero__cta">
            <a href="tel:+441202775566" class="button primary button--lg">Call 01202 775566</a>
            <a href="/book-a-collection/" class="button secondary button--lg">Book a free collection</a>
          </div>
          <a class="dh-rating" href="/reviews/"><span><span aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> <strong>Rated 4.9 on Google</strong></span><span>No fix, no fee &middot; 12-month warranty</span></a>
          <p class="page-hero__byline mono"><span class="page-hero__byline-by">By the </span><a href="/meet-the-team/">365 Techies team</a> &middot; Reviewed __LASTMOD_HUMAN__</p>
        </div>
        <nav class="hp-intents" aria-label="What&rsquo;s wrong?">
          <p class="hp-intents__q">What&rsquo;s wrong?</p>
          <div class="hp-intents__grid">
{tiles_html}
          </div>
        </nav>
      </div>
      <div class="dh-quick">
        <span>Also:</span>
        <a href="/data-recovery/">{_dh_ico("cloud")}Lost files?</a>
        <a href="/computer-fault-checker/">{_dh_ico("gauge")}Not sure what&rsquo;s wrong?</a>
        <a href="/monthly-it-support/">{_dh_ico("shield")}Stop it happening again</a>
      </div>
    </section>'''
    top_html = '''    <section class="dh dh-sec dh-proof" aria-label="Our repair promise in numbers">
      <div class="dh-in">
        <ul class="dh-facts">
          <li class="hp-c-care"><b>&pound;0</b><span>for the diagnosis if we can&rsquo;t fix it</span></li>
          <li class="hp-c-fix"><b>12&nbsp;months</b><span>warranty on every repair</span></li>
          <li class="hp-c-buy"><b>Free</b><span>collection and return across Dorset</span></li>
          <li class="hp-c-biz"><b>4.9<i aria-hidden="true">&#9733;</i></b><span>average rating on Google</span></li>
        </ul>
        <p class="dh-indep"><strong>Quote first, always.</strong> We tell you what&rsquo;s wrong, what it costs and how long it&rsquo;ll take before any chargeable work &mdash; and if a repair isn&rsquo;t worth doing, we say so.</p>
      </div>
    </section>
    <section class="dh dh-sec" aria-labelledby="cr-how-title" style="padding-top:0">
      <div class="dh-in">
        <p class="dh-kicker">How a repair works</p>
        <h2 class="dh-h2" id="cr-how-title">Three steps, no surprises</h2>
        <ol class="dh-steps" style="margin-top:1.2rem">
          <li><b>Call or book</b><span>Tell us what&rsquo;s wrong, by phone or online</span></li>
          <li><b>We check it</b><span>Remotely where we can, or we collect it free</span></li>
          <li><b>Quote, then fix</b><span>A clear price first, and a 12-month warranty on the repair</span></li>
        </ol>
      </div>
    </section>'''
    reviews_html = f'''    <section class="dh dh-sec" aria-labelledby="cr-reviews-title">
      <div class="dh-in">
        <p class="dh-kicker">What repair customers say</p>
        <h2 class="dh-h2" id="cr-reviews-title">Rated 4.9 on Google</h2>
        <div class="dh-quotes">
{_dell_hub_quotes("Eve Day", "Roger Eede", "John Plumbe")}
        </div>
        <p style="margin:1.1rem 0 0;display:flex;flex-wrap:wrap;gap:.5rem 1.6rem"><a class="dh-link" href="/reviews/">Read all our reviews &#8594;</a><a class="dh-link" href="https://www.google.com/maps?cid=5924622613303465737" target="_blank" rel="noopener">See them on Google &#8594;</a></p>
      </div>
    </section>'''
    return hero_html, top_html, reviews_html
_CR_HERO, _CR_TOP, _CR_REVIEWS = _repairs_v2()

add(
 slug="computer-repairs",
 # Ranks position 8.3 for "computer repair" and 7.7 for "laptop repair" - 1,112 impressions,
 # ZERO clicks (GSC 28 Jul 2026). At that position we sit under the map pack, so the snippet
 # has to earn the click on its own. Free collection is the thing a shop cannot match, so it
 # leads; "no fix, no fee" moves into the description because every competitor claims it.
 # Old desc was 187 chars and got amputated at "you pay nothing&hellip;" - now under 158.
 title="Computer & Laptop Repair Dorset | Free Collection",
 desc="Broken or slow computer? We collect, repair and return it free across Bournemouth, Poole and Dorset. No fix, no fee, and a 12-month warranty on repairs.",
 og_title="Computer Repairs Bournemouth | Laptop & PC Repairs",
 schema=lambda s: graph([
   crumb(s, "Computer Repairs"), webpage(s, "Computer Repairs", "Computer and laptop repairs in Bournemouth, Poole and Dorset."),
   service(s, "Computer Repairs", "Laptop and PC repairs — slow computers, virus removal, upgrades and setup.", "Computer repair"),
   faqpage(s, [
     ("Do you offer no-fix-no-fee?", "Yes — if we can't fix your device, you don't pay for the diagnosis. We always quote clearly before any chargeable work."),
     ("Is there a warranty on repairs?", "Yes — every repair is backed by a full 12-month warranty."),
     ("Do you repair both laptops and desktops?", "Yes — Windows laptops and desktop PCs, plus common upgrades like SSDs and more memory."),
     ("Can you remove a virus?", "Yes — we remove viruses and malware, clean up your system and set up protection so it doesn't come back."),
     ("Do I have to take out a subscription?", "No — we offer one-off repairs with no subscription. Many customers then move to a monthly plan to avoid future problems."),
     ("Which areas do you cover?", "All of Dorset — we're based in Bournemouth and collect free locally, with remote help available anywhere. See <a href=\"/it-support-dorset/\">IT support across Dorset</a> for every town we cover."),
   ]),
 ]),
 content="\n".join([
   _CR_HERO,
   _CR_TOP,
   f'''    <section class="section" aria-label="Overview">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">/01 — WHAT WE FIX</p>
          <h2 class="section-title" data-title>Fixed properly, explained clearly<span class="title-underline"></span></h2>
          <p>From a sluggish machine to one that won&rsquo;t boot, we diagnose the real problem and fix it. Then we tell you in plain English what went wrong and how to avoid it.</p>
          <p><strong>Many repairs are done remotely the same day.</strong> For hardware, we&rsquo;ll arrange a hands-on fix across Bournemouth, Poole and Dorset.</p>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Laptop repairs","Desktop PC repairs","Slow computer fixes","Windows problems","Virus removal","SSD upgrades","Data backup","Software troubleshooting","New computer setup"])}
        </ul>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Our repair promise">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/02 — OUR REPAIR PROMISE</p>
          <h2 class="section-title section-title--center" data-title>Repairs done right, risk-free<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="security-grid" data-stagger>
{grid_cards([("No-fix-no-fee","If we can&rsquo;t fix it, you don&rsquo;t pay for the diagnosis. No risk to you."),("12-month warranty","Every repair is backed by a full 12-month warranty for total peace of mind."),("Clear quotes first","We always quote clearly and get your go-ahead before any chargeable work."),("Free local collection","We&rsquo;ll collect and return your device across Bournemouth, Poole and Dorset."),("Your data, respected","Handled carefully and confidentially &mdash; with recovery options if needed."),("Plain-English advice","We explain what went wrong and how to stop it happening again.")])}
        </ul>
        <p style="text-align:center;margin-top:1.8rem" data-reveal><a class="button primary" href="/book-a-collection/">Book a free collection</a></p>
      </div>
    </section>''',
   f'''    <section class="repairs section--alt" aria-label="Avoid future problems">
      <div class="wrap">
        <div class="repairs__card" data-reveal>
          <div>
            <p class="eyebrow mono">// PREVENTION BEATS REPAIR</p>
            <h2 class="repairs__title">Avoid future problems with monthly support</h2>
            <p class="lede">One-off repairs fix today&rsquo;s problem. A monthly plan stops tomorrow&rsquo;s — with regular maintenance, security and a techie on hand, from &pound;18.25/month per computer.</p>
          </div>
          <a href="/monthly-it-support/" class="button primary">See Plans &amp; Prices</a>
        </div>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Laptop repairs">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">// LAPTOP REPAIR</p>
          <h2 class="section-title" data-title>Laptop repair, done locally<span class="title-underline"></span></h2>
          <p>Most of what we fix is laptops &mdash; and most laptop problems are well worth repairing rather than replacing. From a slow laptop or a <a href="/laptop-screen-repair/">cracked screen</a> to a worn-out battery or a dead charging port, we&rsquo;ll diagnose it, quote clearly, and get it sorted. See our dedicated <a href="/laptop-repair/">laptop repair</a> service for everything we handle.</p>
          <p><strong>No-fix-no-fee and a 12-month warranty</strong> on every laptop repair, with free local collection across Bournemouth, Poole and Dorset. If we uncover something nasty, we do <a href="/virus-removal/">virus removal</a> and <a href="/data-recovery/">data recovery</a> too.</p>
        </div>
        <ul class="checklist" data-stagger>
{checklist(["Slow laptop speed-ups &amp; SSD upgrades","Cracked or dim screen replacement","Battery &amp; charging-port repair","Keyboard &amp; trackpad fixes","Liquid-damage &amp; no-power diagnosis","Virus removal &amp; data recovery"])}
        </ul>
      </div>
    </section>''',
   repair_town_links(),
   _CR_REVIEWS,
   faq_html([
     ("Do you offer no-fix-no-fee?", "Yes &mdash; if we can&rsquo;t fix your device, you don&rsquo;t pay for the diagnosis. We always quote clearly before any chargeable work."),
     ("Is there a warranty on repairs?", "Yes &mdash; every repair is backed by a full 12-month warranty."),
     ("Do you repair both laptops and desktops?", "Yes — Windows laptops and desktop PCs, plus common upgrades like SSDs and more memory."),
     ("Can you replace a laptop screen or battery?", "Yes. Cracked or dim screens, worn-out batteries, charging ports, keyboards and trackpads are all common laptop repairs we carry out. You get a clear quote first and a 12-month warranty."),
     ("Can you remove a virus?", "Yes — we remove viruses and malware, clean up your system and set up protection so it doesn&rsquo;t come back."),
     ("Do I have to take out a subscription?", "No — we offer one-off repairs with no subscription. Many customers then move to a monthly plan to avoid future problems."),
     ("Which areas do you cover?", "All of Dorset — we're based in Bournemouth and collect free locally, with remote help available anywhere. See <a href=\"/it-support-dorset/\">IT support across Dorset</a> for every town we cover."),
     ("Can you recover my files?", "In most cases, yes. Book a free collection before doing anything else and we&rsquo;ll give you the best chance of recovering your data."),
   ]),
   # Laptop-fault guides were four clicks from the homepage, reached only from each
   # other (5 Sep 2026 nav audit, finding 7). The repairs hub is where a reader with a
   # dead laptop lands, so it names them - same component the service hubs use.
   f'''    <section class="section section--alt" aria-label="Fix guides">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow mono" data-reveal>// FIX IT YOURSELF FIRST</p>
          <h2 class="section-title" data-title>Laptop faults, each with its own guide<span class="title-underline"></span></h2>
        </div>
        <div class="related" data-reveal>
          <div class="related__links"><a href="/laptop-stuck-on-logo-wont-boot/">Laptop stuck on the manufacturer logo</a><a href="/laptop-screen-flickers-then-goes-black/">Laptop screen flickers, then goes black</a><a href="/laptop-shuts-off-when-moved/">Laptop shuts off when you move it</a><a href="/laptop-wont-turn-on-no-lights/">Laptop won&rsquo;t turn on and shows no lights</a><a href="/laptop-clicking-noise-wont-turn-on/">Laptop clicks and won&rsquo;t turn on</a></div>
        </div>
      </div>
    </section>''',
   tools_strip(["pcbench", "faultcheck", "repairreplace"], title="Check your computer &mdash; free tools", lede_text="Benchmark it, diagnose it, or get an honest repair-or-replace verdict.", alt=False),
   cta("Book a computer repair", "Tell us what&rsquo;s wrong and we&rsquo;ll get you booked in — remote or on-site, across Bournemouth, Poole and Dorset.",
       primary=("Book a Collection", "/book-a-collection/"), secondary=("Call 01202 775566", "tel:+441202775566")),
 ]),
)

# ============================================================ AREAS COVERED
DORSET_AREAS = ["Bournemouth","Christchurch","Poole","Ferndown","Wimborne","Verwood","West Moors","Corfe Mullen","Broadstone","Upton","Wareham","Swanage","Dorchester","Weymouth","Portland","Blandford Forum","Shaftesbury","Sherborne","Gillingham","Sturminster Newton","Bridport","Lyme Regis","Beaminster","Wool","Lytchett Matravers","Colehill","West Parley","Ringwood","Highcliffe"]
LOCAL_SLUGS = {"Bournemouth", "Poole", "Christchurch", "Wimborne", "Ferndown", "Ringwood", "Verwood", "Broadstone", "Wareham",
               "Weymouth", "Dorchester", "Swanage", "Blandford Forum", "Shaftesbury", "Gillingham", "Sherborne",
               "Bridport", "Lyme Regis", "Corfe Mullen", "West Moors", "Sturminster Newton", "Portland", "Upton", "Highcliffe"}
def area_links():
    out = []
    for a in DORSET_AREAS:
        if a in LOCAL_SLUGS:
            href = "/it-support-" + a.lower().replace(" ", "-") + "/"
        else:
            href = "/contact/"
        out.append(f'        <li><a href="{href}">IT Support {a}</a></li>')
    return "\n".join(out)

add(
 slug="areas-covered",
 title="Areas Covered | IT Support Across Bournemouth, Poole & Dorset",
 desc="365 Techies provides remote and on-site IT support across Bournemouth, Christchurch, Poole, Wimborne, Ferndown and the rest of Dorset — for homes, sole traders and small businesses.",
 og_title="Areas Covered | IT Support Across Dorset",
 schema=lambda s: graph([
   crumb(s, "Areas Covered"), webpage(s, "Areas Covered", "IT support across Bournemouth, Poole and Dorset."),
 ]),
 content="\n".join([
   hero(bc("Areas Covered"), "// WHERE WE WORK",
        'IT support across <em class="grad grad--cyan">Dorset</em>',
        "We provide fast, secure remote support across the whole UK and Europe, and on-site help right across Bournemouth, Poole and the rest of Dorset (the New Forest and further out by arrangement) — for homes, businesses and digital nomads alike.",
        cta1=("See Plans &amp; Prices", "/monthly-it-support/"), cta2=("UK &amp; Europe", "/it-support-uk-europe/"),
        chips=["Remote across UK &amp; Europe", "On-site across Dorset", "Local, friendly techies"]),
   f'''    <section class="section" aria-label="Areas we cover">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// COVERAGE</p>
          <h2 class="section-title section-title--center" data-title>Towns we support<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Remote help reaches you wherever you are. For hands-on visits, here are the areas we cover most.</p>
        </div>
        <ul class="areas-grid" data-stagger>
{area_links()}
        </ul>
        <p class="lede lede--center" style="margin-top:2rem" data-reveal>We provide <a href="/it-support-dorset/">IT support across the whole of Dorset</a> and into Hampshire and the <a href="/it-support-new-forest/">New Forest</a> &mdash; including <a href="/it-support-lymington/">Lymington</a>, <a href="/it-support-new-milton/">New Milton</a> and <a href="/it-support-southampton/">Southampton</a> &mdash; on-site across Dorset (further out by arrangement), and fast, secure remote support <a href="/it-support-uk-europe/">across the entire UK &amp; Europe</a>, including <a href="/it-support-for-digital-nomads/">digital nomads</a> working anywhere in the world.</p>
        <div class="section-head" style="margin-top:3rem">
          <p class="eyebrow eyebrow--center mono" data-reveal>// NEW FOREST &amp; HAMPSHIRE</p>
          <h2 class="section-title section-title--center" data-title>Across the New Forest &amp; into Hampshire<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="areas-grid" data-stagger>
          <li><a href="/it-support-new-forest/">IT Support New Forest</a></li>
          <li><a href="/it-support-lymington/">IT Support Lymington</a></li>
          <li><a href="/it-support-new-milton/">IT Support New Milton</a></li>
          <li><a href="/it-support-brockenhurst/">IT Support Brockenhurst</a></li>
          <li><a href="/it-support-lyndhurst/">IT Support Lyndhurst</a></li>
          <li><a href="/it-support-fordingbridge/">IT Support Fordingbridge</a></li>
          <li><a href="/it-support-totton/">IT Support Totton</a></li>
          <li><a href="/it-support-hythe/">IT Support Hythe</a></li>
          <li><a href="/it-support-ringwood/">IT Support Ringwood</a></li>
          <li><a href="/it-support-southampton/">IT Support Southampton</a></li>
        </ul>
      </div>
    </section>''',
   cta("Not sure if we cover you?", "If you&rsquo;re in or around Dorset, we can almost certainly help — and remote support works wherever you are. Just ask.",
       primary=("Contact Us", "/contact/"), secondary=("See Plans &amp; Prices", "/monthly-it-support/")),
 ]),
)

# ============================================================ ABOUT
add(
 slug="about",
 title="About 365 Techies | Bournemouth IT Support Experts",
 desc="365 Techies is a family-run, Bournemouth-based IT support company established in 1995 — Dell specialists, Microsoft partners and certified Microsoft Office Specialists helping homes and small businesses across Dorset with friendly, no-jargon technology support.",
 og_title="About 365 Techies | Bournemouth IT Support",
 schema=lambda s: graph([
   crumb(s, "About"), webpage(s, "About 365 Techies", "About 365 Techies — Bournemouth-based IT support for homes and businesses.", "AboutPage"),
 ]),
 content="\n".join([
   # 26 Sep 2026: the shared first screen (H1 and lede unchanged)
   intent_hero(bc("About"), "// ABOUT US",
        'The IT support <em class="grad grad--cyan">experts</em>',
        "365 Techies is a family-run, Bournemouth-based IT support company established in 1995: Dell specialists, Microsoft partners and certified Microsoft Office Specialists. We help homes and small businesses across Dorset with friendly, jargon-free support they can rely on every month.",
        ("Call 01202 775566", "tel:+441202775566"), ("See plans &amp; prices", "/monthly-it-support/"),
        [("hp-c-fix", "user", "Meet the team", "The family behind 365 Techies", "WHO WE ARE", "/meet-the-team/"),
         ("hp-c-care", "book", "Our story since 1995", "From our Winton training centre to today", "31 YEARS", "#who"),
         ("hp-c-biz", "star", "What customers say", "Many have been with us for over a decade", "4.9 ON GOOGLE", "/reviews/"),
         ("hp-c-buy", "home", "Classes and in-person help", "At Kinson Community Centre, by appointment", "IN PERSON", "#community")]),
   proof_strip([("hp-c-fix", "1995", "a family business since"), ("hp-c-care", "2001", "a Dell reseller since"),
                ("hp-c-buy", "6&nbsp;weeks", "between full services on every plan"),
                ("hp-c-biz", "4.9<i aria-hidden=\"true\">&#9733;</i>", "average rating on Google")]),
   f'''    <section class="section" aria-label="Who we are" id="who">
      <div class="wrap wrap--narrow prose" data-reveal>
        <p class="eyebrow mono">/01 — WHO WE ARE</p>
        <h2 class="section-title" data-title>Real people. Real fixes. No runaround.<span class="title-underline"></span></h2>
        <p>We built 365 Techies for everyone who&rsquo;s ever been put on hold, talked down to, or handed a surprise bill. Technology should make life easier — and when it doesn&rsquo;t, you should have someone friendly to call.</p>
        <p><strong>We&rsquo;re a family business, established in 1995, and today a leading local Managed Service Provider (MSP).</strong> Three decades on, the same friendly, no-nonsense approach still drives everything we do. Many of our customers have been with us for fifteen or twenty years. We proactively manage and protect our customers&rsquo; technology end to end, and we&rsquo;ve been a <strong>Dell reseller since 2001</strong> &mdash; as well as Microsoft partners and certified Microsoft Office Specialists.</p>
        <p>That experience runs deep. From <strong>1998 to 2008 we built and ran the Dorset Microsoft Education Resource Centre</strong>, our own training centre in Winton, Bournemouth, on a computer network we designed, built and ran ourselves. It helped local people and businesses get the most from their technology. Our certified teachers and staff also taught IT and Microsoft Office out in Dorset&rsquo;s classrooms: at <strong>Bournemouth &amp; Poole College</strong> (Dorset&rsquo;s largest further-education college), at <strong>Bournemouth School for Girls</strong>, and at <strong>Moyles Court School</strong> near Ringwood (closed 2026). They qualified as <strong>Microsoft Office Specialists</strong> back when the programme was still called Microsoft Office User Specialist, and as <strong>ECDL</strong>-certified with the British Computer Society. Our Winton centre wasn&rsquo;t just where we taught, either. It was an <strong>authorised Microsoft Office Specialist testing centre</strong> (2004), an <strong>IC3 authorised testing centre</strong> (2003) and a <strong>Certiport approved testing centre</strong> (2006). The plaques are in the photos below. We weren&rsquo;t only a local name, either: from <strong>1998 to 2008 we were the IT support partner for Mercedes-Benz Pentagon right across the south coast</strong>, and we upgraded the computers in their garages in 2001. Supporting so many sites is exactly why we began offering <a href="/remote-support/">remote support</a>, which we still do every day. Then from <strong>2008 to 2017 we ran a busy computer sales, service and support centre in Moordown, Winton</strong>. In <strong>2017 we moved to the Kinson Community Centre</strong>, where we still provide community IT support and run group training classes in person when it can&rsquo;t be done remotely. Local people have trusted us with their computers on the high street, at the community centre and now remotely, for decades. Some of the customers we first looked after back then are <strong>still with us today</strong>, relationships that now span more than twenty years.</p>
        <p>From our base in Bournemouth, we support home users, families, retired and disabled people, home workers, sole traders and small businesses right across Dorset. <strong>Supporting retired and disabled people is a real specialism of ours</strong> &mdash; patient, accessible help tailored to how you use your technology. Much of what we do happens quietly in the background: regular maintenance, security checks and updates that stop problems before they start.</p>
        <p><strong>Our customers stay with us for years</strong> — many for over a decade — because we&rsquo;re reliable, we explain things clearly, and we genuinely care about getting it right.</p>
      </div>
    </section>''',
   heritage_gallery(),
   f'''    <section class="section" aria-label="Community IT support and group training" id="community">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// IN PERSON, WHEN IT&rsquo;S NEEDED</p>
          <h2 class="section-title section-title--center" data-title>Community IT support &amp; group training<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Not everything is best sorted down the phone. From our base at the <strong>Kinson Community Centre</strong>, we offer community IT support and friendly group training classes in person. They are for anyone who&rsquo;d rather learn face to face, at their own pace, when it can&rsquo;t be done remotely.</p>
        </div>
        <div class="tile-grid" data-stagger>
{tiles([("users","Group training classes","Learn the essentials in a small, friendly group &mdash; in plain English, with no question too daft to ask."),("handshake","In-person help","When a problem &mdash; or a person &mdash; is better helped face to face than over a remote connection, we&rsquo;re here for that too."),("heart","Patient &amp; accessible","Ideal if you&rsquo;re retired, less confident with technology, or you simply prefer someone sitting alongside you."),("pin","A real local base","The Kinson Community Centre in Bournemouth &mdash; part of the community, and our home since 2017.")])}
        </div>
      </div>
    </section>''',
   f'''    <section class="section section--alt" aria-label="In the local press">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// IN THE LOCAL PRESS</p>
          <h2 class="section-title section-title--center" data-title>The time our software helped recover a stolen laptop<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="prose" data-reveal style="max-width:74ch;margin:0 auto">
          <p>Back when we traded as <strong>365 Computers</strong> on the Moordown high street, a customer&rsquo;s laptop was stolen from his car in Poole, back in 2011. We&rsquo;d set his machine up with the same kind of <strong>remote-support software we still use to look after customers today</strong>. So our team could see it was being used, and the internet (IP) address it was connecting from. We passed the details to <strong>Dorset Police</strong>, who located the address and recovered the laptop.</p>
          <p>Our own <strong>David Bridgewater</strong> was quoted in the <strong>Bournemouth Echo</strong>, which ran the story under the headline <a href="https://www.bournemouthecho.co.uk/news/9427325.laptop-retrieved-thanks-to-software/" target="_blank" rel="noopener">&ldquo;Laptop retrieved thanks to software&rdquo;</a>. All these years on, the same care &mdash; and much of the same technology &mdash; still looks after our customers every day.</p>
        </div>
      </div>
    </section>''',
   # 31 Oct 2026 (owner: "shouldn't we also have ... programs and games ... in the Microsoft Store?"): our own software,
   # the same five as the Store card on /accreditations/, linked to our publisher page in the Store. It follows the press
   # story on purpose: our software then, our software now.
   f'''    <section class="section" aria-label="Our apps on the Microsoft Store">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// OUR OWN SOFTWARE</p>
          <h2 class="section-title section-title--center" data-title>Our own apps, on the Microsoft Store<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>The same know-how goes into software we write ourselves. Our four free Windows programs and our free card and arcade games are published on the Microsoft Store under our own name: five in all, each one checked by Microsoft before it was listed (October 2026).</p>
        </div>
        <ul class="checklist" data-stagger style="max-width:820px;margin:0 auto">
{checklist(['<strong><a href="/free-pc-health-check/">365 PC Manager</a></strong> &mdash; a free health check for Windows 10 and 11: updates, drives, backup, Wi-Fi, start-up and scams, in plain English.', '<strong><a href="/techies-pdf/">Techies PDF</a></strong> &mdash; a free offline PDF editor: fill in and sign forms, merge, split and compress, with nothing uploaded.', '<strong><a href="/techies-move/">Techies Move</a></strong> &mdash; moves your files, photos, favourites and Outlook email files from your old PC to a new one by USB stick.', '<strong><a href="/techies-one-mail/">Techies One</a></strong> &mdash; free email that replaces Windows Live Mail, Outlook Express and Windows Mail, plus photo albums and letters.', '<strong><a href="/games/">365 Games</a></strong> &mdash; free Solitaire, FreeCell, Spider, Hearts, Cribbage and arcade games, with no adverts.'])}
        </ul>
        <p class="lede lede--center" data-reveal style="margin-top:1.6rem"><a href="https://apps.microsoft.com/search/publisher?name=365%20Techies" aria-label="365 Techies in the Microsoft Store: all our apps"><img src="/images/ms-store-badge-en-gb-dark.svg" alt="Download from the Microsoft Store" width="161" height="44" loading="lazy" style="display:inline-block;height:2.75rem;width:auto;vertical-align:middle"></a></p>
        <p class="lede lede--center" data-reveal><a href="https://apps.microsoft.com/search/publisher?name=365%20Techies" style="color:var(--cyan-soft);text-decoration:underline;text-underline-offset:2px">See all five in the Microsoft Store</a> &middot; <a href="/accreditations/" style="color:var(--cyan-soft);text-decoration:underline;text-underline-offset:2px">Our accreditations</a></p>
      </div>
    </section>''',
   # Listed on #HelpAndKindness (live 2026-07-27, confirmed by their CEO) - a third
   # party describing how we work, which is worth more than us saying it ourselves.
   f'''    <section class="section section--alt" aria-label="Listed on Help and Kindness">
      <div class="wrap" style="max-width:860px;margin:0 auto">
        <div class="repairs__card" data-reveal style="border-color:rgba(0,206,27,.4)">
          <div>
            <p class="eyebrow mono">// PART OF DORSET&rsquo;S HELP NETWORK</p>
            <h2 class="repairs__title">Listed on #HelpAndKindness</h2>
            <p class="lede">We&rsquo;re proud to be on <a href="https://www.helpandkindness.co.uk/service/7188/patient-computer-%26-tech-help-for-older-people-in-dorset" target="_blank" rel="noopener">#HelpAndKindness</a>, the directory of support available across Dorset, listed for <strong>patient computer &amp; tech help for older people</strong>. Their directory covers far more than computers &mdash; and pointing people to the right help, even when it isn&rsquo;t us, is genuinely how we work. We&rsquo;ve put the services we trust most on one page: <a href="/help-in-dorset/">where to get help in Dorset, beyond computers</a>.</p>
          </div>
          <a href="/help-in-dorset/" class="button primary">Help in Dorset</a>
        </div>
      </div>
    </section>''',
   f'''    <section class="section" aria-label="Trusted by local businesses">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// NOT JUST HOMES &amp; OFFICES</p>
          <h2 class="section-title section-title--center" data-title>Serious businesses rely on us too<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>From a single home laptop to demanding, specialist business setups, we&rsquo;ve been a trusted local name for decades. A few we&rsquo;re proud to have looked after:</p>
        </div>
        <ul class="checklist" data-stagger style="max-width:820px;margin:0 auto">
{checklist(['<strong><a href="https://www.emblemsportscars.com/" target="_blank" rel="noopener">Emblem Sports Cars</a></strong>, Poole &mdash; the South Coast&rsquo;s independent Ferrari, Maserati &amp; Lamborghini specialists. We look after their systems, right down to the car diagnostic kit. <em>Since 2016.</em>', '<strong>The Environment Agency</strong> &mdash; we designed, installed and still support a point-to-point wireless link spanning the <strong>River Avon at Knapp Mill, Christchurch</strong>, carrying data for the river&rsquo;s <a href="http://www.knappmill.co.uk/" target="_blank" rel="noopener">fish-monitoring station</a>. <em>Since 2015.</em>', '<strong><a href="https://vividwebsites.co.uk/" target="_blank" rel="noopener">Vivid Websites</a></strong>, Bournemouth &mdash; the web agency behind sites for Bournemouth &amp; Poole College, Upton Country Park and many more local organisations and events. We provide their IT sales, servicing and support. <em>Since 2010.</em>', '<strong><a href="https://www.colinclarkbuilders.co.uk/" target="_blank" rel="noopener">Colin Clark Builders</a></strong>, East Dorset &mdash; traditional builders and heritage-property restoration specialists. We provide their IT support and design and host their website. <em>Since 2014.</em>', '<strong><a href="https://www.beckox.co.uk/" target="_blank" rel="noopener">Beckox Plastic Fabrications</a></strong>, Poole &mdash; specialist plastic fabricators whose own blue-chip clients include Rolls-Royce, Merck and Wessex Water. We keep their IT running &mdash; sales, servicing and support. <em>Since 2001 &mdash; one of our longest-running relationships.</em>', '<strong>Mercedes-Benz Pentagon</strong> &mdash; we were the IT support partner for their garages right across the south coast. <em>1998&ndash;2008.</em>', '<strong>David F Green &amp; Associates</strong>, later the Poole financial advisers <strong><a href="https://www.pfmassociates.co.uk/" target="_blank" rel="noopener">PFM Associates</a></strong> &mdash; we stayed with the firm through its 2003 acquisition, handling the IT migration and office relocation, with IT sales and support throughout. <em>1997&ndash;2016.</em>'])}
        </ul>
        <p class="lede lede--center" data-reveal style="margin-top:1.6rem">From a single laptop to a workshop full of diagnostic kit, it&rsquo;s the same careful, reliable support &mdash; and most of these relationships have lasted a decade or more.</p>
      </div>
    </section>''',
   quotes_block("What customers say", "Customers stay with us for years", "David Hagner", "Heather", "Penny Hanford"),
   f'''    <section class="section" aria-label="Why choose us">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/02 — WHY 365 TECHIES</p>
          <h2 class="section-title section-title--center" data-title>What makes us different<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="security-grid" data-stagger>
{grid_cards([("Monthly support options","Predictable cover for homes and businesses — not just emergency call-outs."),("Friendly, plain English","We explain what&rsquo;s wrong and how to avoid it — never condescending."),("Family-run since 1995","A family business established in 1995, looking after Dorset homes and businesses for three decades."),("Remote &amp; on-site","Most issues solved remotely in minutes; on-site when you need hands-on help."),("Microsoft 365 experience","Deep experience with Outlook, Teams, OneDrive and business email."),("Security-focused","Practical protection and sensible advice built into everything we do.")])}
        </ul>
      </div>
    </section>''',
   cta("Let&rsquo;s sort your IT", "Join the Dorset homes and businesses who never worry about technology. Friendly help is one message away.",
       primary=("See Plans &amp; Prices", "/monthly-it-support/"), secondary=("Contact Us", "/contact/")),
 ]),
)

# ============================================================ CONTACT
add(
 slug="contact",
 title="Contact 365 Techies | Monthly IT Support Bournemouth",
 desc="Contact 365 Techies for monthly IT support, computer repairs and Microsoft 365 help in Bournemouth, Poole and Dorset. Call 01202 775566 or email help@365techies.co.uk, Mon–Fri 9am–5pm.",
 og_title="Contact 365 Techies | Monthly IT Support",
 schema=lambda s: graph([
   crumb(s, "Contact"), webpage(s, "Contact 365 Techies", "Contact 365 Techies for IT support in Bournemouth, Poole and Dorset.", "ContactPage"),
   {"@type": "Organization", "@id": SITE + "/#business-ref", "name": "365 Techies Limited",
    "telephone": "+441202775566", "email": "help@365techies.co.uk",
    "contactPoint": [
      {"@type": "ContactPoint", "telephone": "+441202775566", "email": "help@365techies.co.uk",
       "contactType": "customer support", "areaServed": "GB", "availableLanguage": "en-GB"},
      {"@type": "ContactPoint", "telephone": "+447520615332", "name": "Text only (SMS)",
       "contactType": "customer support", "areaServed": "GB", "availableLanguage": "en-GB"}]},
 ]),
 content="\n".join([
   # 27 Sep 2026 revamp: the form on the first screens, the other ways beside it, then the reviews. The four tiles, the
   # proof strip, the empty map (a pin for a business with no walk-in shop), the PC Manager band and the plan CTA went.
   f'''    <section class="pghead" aria-label="Contact">
      <div class="wrap"><div class="pghead__in">
        <nav class="breadcrumb" aria-label="Breadcrumb">{bc("Contact")}</nav>
        <h1 class="pghead__h">How can we <em class="grad grad--cyan">help?</em></h1>
        <p class="pghead__lede">A repair, a question, monthly support or just some honest advice &mdash; call, text or send a message and a real person in Bournemouth will sort it. Friendly, no pressure, no jargon.</p>
        <p class="pghead__trust mono"><span>&#9733; Rated 4.9 on Google</span><span>Family-run since 1995</span><span>Real people, no call centre</span></p>
        <p class="page-hero__byline mono"><span class="page-hero__byline-by">By the </span><a href="/meet-the-team/">365 Techies team</a> &middot; Reviewed __LASTMOD_HUMAN__</p>
      </div></div>
    </section>''',
   f'''    <section class="section cmain" aria-label="Contact details and form">
      <div class="wrap" id="message-sent" style="max-width:760px;margin:0 auto">
        <div class="message-sent__panel" role="status">
          <h2 style="margin:0 0 .5rem">&#10003; Thank you &mdash; your message is in.</h2>
          <p style="margin:0">We reply within one working day (Mon&ndash;Fri, 9am&ndash;5pm). Need help sooner? Call <a href="tel:+441202775566">01202 775566</a> or text <a href="sms:+447520615332">07520 615332</a>.</p>
        </div>
      </div>
      <div class="wrap contact-grid">
        <div>
          <h2 class="cmain__h">Send us a message</h2>
          <p class="cmain__sub">We reply within one working day (Mon&ndash;Fri, 9am&ndash;5pm).</p>
        <form class="contact-form" id="contact-form" data-reveal action="/api/form-relay.php" method="post">
          <input type="text" name="company_website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0" />
          <label class="field"><span>Your name</span><input type="text" name="name" autocomplete="name" required /></label>
          <label class="field"><span>Email</span><input type="email" name="email" autocomplete="email" required /></label>
          <label class="field"><span>Phone (optional)</span><input type="tel" name="phone" autocomplete="tel" /></label>
          <label class="field"><span>I need help with</span>
            <select name="topic">
              <optgroup label="For your home">
                <option>Home IT support</option>
                <option>Computer or laptop repair</option>
                <option>Buying a computer (refurbished Dell)</option>
                <option>Wi-Fi, email or printer problems</option>
                <option>Scam, virus or security worry</option>
                <option>Computer lessons</option>
              </optgroup>
              <optgroup label="For your business">
                <option>Business IT support</option>
                <option>Free business IT review</option>
                <option>Email security &amp; spoofing test</option>
                <option>Microsoft 365</option>
                <option>Software we supply: Microsoft 365, backup, security, passwords</option>
                <option>Website design or hosting</option>
                <option>Website rebuild / Web Care</option>
                <option>AI &amp; custom software</option>
              </optgroup>
              <optgroup label="Anything else">
                <option>Victron, off-grid &amp; custom dashboards</option>
                <option>A bill or payment</option>
                <option>Something else</option>
              </optgroup>
            </select>
          </label>
          <label class="field"><span>How can we help?</span><textarea name="message" required></textarea></label>
          <button type="submit" class="button primary button--lg" style="width:100%">Send Your Message</button>
          <p class="form-status mono" role="status" style="margin-top:1rem;color:var(--faint);font-size:.75rem">// GOES STRAIGHT TO OUR FAMILY TEAM &middot; WE REPLY WITHIN ONE WORKING DAY (MON&ndash;FRI)</p>
          <p style="margin-top:.6rem;color:var(--muted);font-size:.85rem">Prefer email? Write to <a href="mailto:help@365techies.co.uk" style="color:var(--cyan)">help@365techies.co.uk</a> directly.</p>
        </form>
        </div>
        <aside class="cways" aria-label="Other ways to reach us">
          <h2 class="cmain__h">Or reach us directly</h2>
          <a class="cway" href="tel:+441202775566"><span class="cway__i" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg></span><span class="cway__t"><b>Call 01202 775566</b><span>Mon&ndash;Fri, 9am&ndash;5pm &middot; the fastest way</span></span></a>
          <a class="cway" href="sms:+447520615332"><span class="cway__i" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.4A8 8 0 1 1 21 12z"/></svg></span><span class="cway__t"><b>Text 07520 615332</b><span>Text only &middot; message us any time</span></span></a>{WA_CWAY}
          <a class="cway" href="mailto:help@365techies.co.uk"><span class="cway__i" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg></span><span class="cway__t"><b>help@365techies.co.uk</b><span>We reply within one working day</span></span></a>
          <a class="cway" href="/book-service/"><span class="cway__i" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg></span><span class="cway__t"><b>Book a visit online</b><span>Pick a time for a service or repair</span></span></a>
          <a class="cway cway--sos" href="/sos/" target="_blank" rel="noopener"><span class="cway__i" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/></svg></span><span class="cway__t"><b>Urgent? SOS remote help</b><span>Let us connect to a Windows PC now</span></span></a>{GH_CWAY}
          <p class="cways__note">Based in Bournemouth, Dorset. There&rsquo;s no walk-in shop: we help remotely, collect computers for repair, and meet by appointment at Kinson Community Centre.</p>
          <p class="cways__note">Looking for prices? <a href="/monthly-it-support/">See plans &amp; prices &#8594;</a></p>
        </aside>
      </div>
      <style>
        .pghead{{padding:calc(var(--header-h) + var(--ticker-h) + 1.5rem) var(--pad-x) 0}}
        .pghead__in{{max-width:1180px;margin:0 auto}}
        .pghead .breadcrumb{{margin:0 0 .9rem}}
        .pghead__h{{font-family:var(--font-display);font-weight:600;font-size:clamp(2rem,4.4vw,3rem);line-height:1.06;margin:0 0 .6rem}}
        .pghead__lede{{color:var(--muted);font-size:1.06rem;line-height:1.55;margin:0 0 .75rem;max-width:46rem}}
        .pghead__trust{{display:flex;flex-wrap:wrap;gap:.35rem 1.2rem;margin:0;font-size:.8rem;letter-spacing:.03em;color:#9fb5d3}}
        .pghead .page-hero__byline{{margin-top:.55rem}}
        .section.cmain{{padding-top:1.6rem}}
        .cmain__h{{font-family:var(--font-display);font-size:1.35rem;margin:0 0 .3rem}}
        .cmain__sub{{color:var(--muted);margin:0 0 1rem;font-size:.98rem}}
        .cways{{display:flex;flex-direction:column;gap:.55rem}}
        .cways .cmain__h{{margin-bottom:.45rem}}
        .cway{{display:flex;align-items:center;gap:.85rem;min-height:64px;padding:.75rem .95rem;border-radius:14px;border:1px solid var(--line);background:var(--glass);color:var(--ink);text-decoration:none;transition:border-color .2s,background .2s,transform .2s}}
        .cway:hover,.cway:focus-visible{{border-color:var(--cyan);background:rgba(29,151,227,.08);transform:translateY(-1px)}}
        .cway:focus-visible{{outline:2px solid var(--cyan-soft);outline-offset:2px}}
        .cway__i{{flex:0 0 40px;width:40px;height:40px;border-radius:11px;display:grid;place-items:center;background:rgba(29,151,227,.14);color:#6cc4f5}}
        .cway__t{{display:flex;flex-direction:column;gap:.1rem;min-width:0}}
        .cway__t b{{font-size:1.02rem;overflow-wrap:anywhere}}
        .cway__t span{{color:var(--muted);font-size:.9rem}}
        .cway--sos .cway__i{{background:rgba(232,34,46,.14);color:#ff8a8f}}
        .cways__note{{margin:.35rem 0 0;color:var(--muted);font-size:.92rem;line-height:1.55}}
        .cways__note a{{color:var(--cyan-soft)}}
        @media(max-width:900px){{.cways{{margin-top:.4rem}}}}
        @media(prefers-reduced-motion:reduce){{.cway:hover{{transform:none}}}}
      </style>
    </section>''',
   quotes_block("What customers say", "Quick to answer, easy to reach", "Roger Eede", "Maureen Drake", "Julie Collins"),
 ]),
)

# ---- write ----
def _signal_scene():
    # Scattered measurement points on a faint map grid, the three best ringed.
    #
    # Deliberately NO line joining them and NO pulse at a "current position":
    # this page ranks places, it does not trace a route, and it promises further
    # down that it never shows where the van is right now. The old version drew
    # both, which contradicted the page twice over and read as a trend chart.
    #
    # The callout carries the real top measured download from van_map_data.py,
    # so the number moves with the data instead of being drawn in by hand.
    # Same ai-* animation classes as the /ai/ scenes, so it animates for free.
    try:
        from van_map_data import VAN_MAP_SUMMARY as _S
        _spots = _S.get("spots") or []
        best_dl = max((s.get("dl") or 0) for s in _spots) if _spots else 0
    except Exception:                                        # noqa: BLE001
        best_dl = 0

    # SELF-CONTAINED STYLING. This scene originally borrowed the .ai-* classes
    # from ai_visual.py, but that CSS only ships on the /ai/ pages — here it was
    # never loaded, so every <text> fell back to black fill on a navy panel
    # (invisible) and the fades never ran. Own class names, own rules, no
    # dependency on any other page's stylesheet.
    css = (
        '<style>'
        '.vsig{position:relative;aspect-ratio:5/3;border-radius:var(--r-lg,16px);overflow:hidden;'
        'background:radial-gradient(120% 100% at 70% 10%,rgba(29,151,227,.13),transparent 62%),'
        'linear-gradient(165deg,rgba(13,27,52,.8),rgba(7,15,32,.9));'
        'border:1px solid var(--line,rgba(125,170,220,.18))}'
        '.vsig svg{position:absolute;inset:0;width:100%;height:100%}'
        '.vsig text{fill:#9fb5d3;font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:9px}'
        '.vsig text.hi{fill:#eaf4ff}'
        '.vsig .fade{opacity:0;animation:vsigFade .7s ease forwards;animation-delay:var(--d,1s)}'
        '@keyframes vsigFade{to{opacity:1}}'
        '@media (prefers-reduced-motion:reduce){.vsig .fade{animation:none;opacity:1}}'
        '</style>')

    GREEN, AMBER, RED = "#3fb950", "#d29922", "#f85149"
    # Ordinary readings. Scattered on purpose - no arrangement that implies an
    # order, a direction of travel, or a trend.
    pins = [(72, 110, AMBER, .35), (118, 74, GREEN, .5), (150, 108, AMBER, .65),
            (200, 96, AMBER, .8), (226, 148, GREEN, .95), (246, 60, GREEN, 1.1),
            (186, 196, RED, 1.25), (272, 208, RED, 1.4), (330, 148, AMBER, 1.55),
            (356, 206, GREEN, 1.7)]
    dots = "".join(
        '<circle class="fade" style="--d:%ss" cx="%s" cy="%s" r="4.5" fill="%s" '
        'stroke="#0b1020" stroke-width="1.4"/>' % (d, x, y, c) for x, y, c, d in pins)

    # The three best spots: larger, ringed, arriving last so the eye lands there.
    best = [(292, 96, 1.9), (150, 152, 2.05), (96, 206, 2.2)]
    rings = "".join(
        '<g class="fade" style="--d:%ss">'
        '<circle cx="%s" cy="%s" r="13" fill="none" stroke="%s" stroke-width="1.4" opacity=".55"/>'
        '<circle cx="%s" cy="%s" r="7" fill="%s" stroke="#0b1020" stroke-width="1.6"/></g>'
        % (d, x, y, GREEN, x, y, GREEN) for x, y, d in best)

    callout = ('<text class="hi fade" style="--d:2.45s" x="312" y="99">'
               '%g Mbps</text>' % best_dl) if best_dl else ""

    grid = "".join(
        '<circle cx="%s" cy="%s" r="1.1" fill="#24456f" opacity=".5"/>' % (gx, gy)
        for gx in range(28, 392, 34) for gy in range(28, 224, 34))
    return (
        css + '<div class="vsig" data-reveal aria-hidden="true">'
        '<svg viewBox="0 0 400 240" aria-hidden="true" focusable="false">'
        + grid + dots + rings + callout
        + '<text class="hi" x="30" y="30">MEASURED SIGNAL</text>'
          '<text x="30" y="46">best spots, ranked</text>'
        '</svg></div>')


VAN_SIGNAL_MAP_MAP = r"""
    <link rel="stylesheet" href="/vendor/leaflet/leaflet.css" />
    <style>
      .sigmap-wrap{position:relative;border-radius:18px;overflow:hidden;border:1px solid rgba(125,170,220,.18);box-shadow:0 24px 60px -30px rgba(0,0,0,.7)}
      #sigmap{height:min(66vh,600px);width:100%;background:#0b1020}
      .leaflet-container{background:#0b1020;font:inherit}
      /* (the old .osm-tiles invert filter is gone — Protomaps renders dark natively) */
      .sigmap-status{position:absolute;top:12px;left:12px;z-index:500;background:rgba(10,16,32,.85);border:1px solid rgba(125,170,220,.22);border-radius:10px;padding:7px 12px;font-size:.8rem;color:#cfe0f5;display:flex;align-items:center;gap:8px;backdrop-filter:blur(6px)}
      .sigmap-dot{width:9px;height:9px;border-radius:50%;background:#3fb950;box-shadow:0 0 0 0 rgba(63,185,80,.7);animation:sigpulse 2.2s infinite}
      @keyframes sigpulse{70%{box-shadow:0 0 0 8px rgba(63,185,80,0)}100%{box-shadow:0 0 0 0 rgba(63,185,80,0)}}
      .sigmap-legend{background:rgba(10,16,32,.9);color:#cfe0f5;padding:9px 11px;border-radius:9px;border:1px solid rgba(125,170,220,.22);font-size:.74rem;line-height:1.5;max-width:220px}
      @media (max-width:640px){.sigmap-legend{padding:5px 8px;font-size:.66rem;line-height:1.3;max-width:170px}.sigmap-legend .bar{width:70px;height:7px}}
      .sigmap-legend .bar{display:inline-block;width:96px;height:9px;border-radius:5px;vertical-align:middle;background:linear-gradient(90deg,#f85149,#d29922,#3fb950)}
      .leaflet-popup-content-wrapper,.leaflet-popup-tip{background:#141b2e;color:#e6edf3}
      .sigmap-empty{color:var(--muted,#8b949e);font-size:.85rem;margin:.85rem 0 0;text-align:center}
      .sigmap-mode{position:absolute;top:12px;right:12px;z-index:500;display:flex;background:rgba(10,16,32,.85);border:1px solid rgba(125,170,220,.22);border-radius:10px;overflow:hidden;backdrop-filter:blur(6px)}
      .sigmap-mode button{appearance:none;border:0;background:transparent;color:#9db3cf;font:600 .74rem/1 inherit;font-family:inherit;padding:9px 13px;cursor:pointer;letter-spacing:.03em}
      .sigmap-mode button[aria-pressed=true]{background:rgba(29,151,227,.28);color:#fff}
      .sigmap-mode button:focus-visible{outline:2px solid #6cc4f5;outline-offset:-2px}
      .sigmap-rank{background:#1d97e3;color:#fff;border:2px solid #fff;border-radius:50%;width:26px;height:26px;display:flex;align-items:center;justify-content:center;font:700 .8rem/1 inherit;box-shadow:0 2px 8px rgba(0,0,0,.5)}
      .sigmap-legend-cards{list-style:none;margin:0 0 1.15rem;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}
      .sigmap-legend-cards li{background:rgba(20,27,46,.5);border:1px solid rgba(125,170,220,.16);border-radius:13px;padding:14px 16px}
      .sigmap-legend-cards b{display:block;color:#e6edf3;font-size:.95rem;margin-bottom:.28rem}
      .sigmap-legend-cards span{display:block;color:#9db3cf;font-size:.84rem;line-height:1.5}
      .sigmap-best{max-width:680px;margin:1rem auto 0;padding:0;list-style:none;display:grid;gap:.5rem}
      .sigmap-best li{display:flex;align-items:center;gap:.8rem;background:rgba(20,27,46,.55);border:1px solid rgba(125,170,220,.18);border-radius:12px;padding:.65rem .9rem;cursor:pointer;transition:border-color .2s}
      .sigmap-best li:hover{border-color:rgba(108,196,245,.45)}
      .sigmap-best .rk{flex:0 0 auto;background:#1d97e3;color:#fff;border-radius:50%;width:26px;height:26px;display:flex;align-items:center;justify-content:center;font:700 .8rem/1 inherit}
      .sigmap-best .mb{font-weight:750;color:#e6edf3;font-variant-numeric:tabular-nums;min-width:74px}
      .sigmap-best .meta{color:#9db3cf;font-size:.82rem}
      .sigmap-best .wr{margin-left:auto;font-size:.72rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase}
      .sigmap-best .wr--good{color:#3fb950}.sigmap-best .wr--ok{color:#d29922}.sigmap-best .wr--bad{color:#f85149}
    </style>
    <section class="section" aria-label="Live measured signal map">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/ THE MAP</p>
          <h2 class="section-title section-title--center" data-title>Three ways to read it<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="sigmap-legend-cards" data-stagger>
          <li><b>Best spots</b><span>Everywhere we ran a speed test, ranked by the download we actually measured. Start here.</span></li>
          <li><b>Speed</b><span>Every reading, coloured by measured download &mdash; grey where we passed through without testing.</span></li>
          <li><b>Signal</b><span>Raw signal strength. Useful, but weaker than it looks &mdash; see below for why.</span></li>
        </ul>
        <div class="sigmap-wrap">
          <div class="sigmap-status"><span class="sigmap-dot"></span><span id="sigmap-status">loading&hellip;</span></div>
          <div class="sigmap-mode" role="group" aria-label="Map view">
            <button type="button" id="sigmode-rsrp" aria-pressed="true">Signal</button>
            <button type="button" id="sigmode-speed" aria-pressed="false">Speed</button>
            <button type="button" id="sigmode-best" aria-pressed="false">Best spots</button>
          </div>
          <div id="sigmap"></div>
        </div>
        <ol class="sigmap-best" id="sigmap-best" hidden aria-label="Best measured places for fast internet"></ol>
        <p class="sigmap-empty" id="sigmap-empty" hidden>No location-tagged readings yet &mdash; the map fills in as the van drives.</p>
        <p style="text-align:center;font-size:.8rem;color:var(--muted,#8b949e);margin:.7rem 0 0">Readings appear after a short delay &mdash; the map shows where the van <em>has been</em>, never where it is right now. <strong>Best spots</strong> ranks the places our own speed tests measured fastest &mdash; how we choose where to park and work.</p>
        <div class="prose" style="max-width:64ch;margin:1.6rem auto 0" data-reveal>
          <h3 style="font-size:1.05rem;margin:0 0 .5rem">Why &ldquo;full bars&rdquo; can still be slow</h3>
          <p style="font-size:.92rem;color:var(--muted,#8b949e);margin:0">Every reading here carries <strong>SINR</strong> &mdash; signal-to-interference-plus-noise ratio. Signal strength only tells you how <em>loud</em> the mast is; SINR tells you how much of that is actually <em>usable</em> rather than drowned in interference from other traffic. It&rsquo;s why a spot showing four bars can crawl while a weaker-looking one flies: our own van has measured <strong>4 bars at 2&ndash;12&nbsp;Mbps</strong> parked in one place and <strong>75&nbsp;Mbps</strong> in another. Click any point to see its SINR &mdash; roughly <em>20+ excellent, 13+ good, 5+ fair, below that poor</em>.</p>
          <p style="font-size:.86rem;color:var(--muted,#8b949e);margin:.7rem 0 0;opacity:.85"><strong>Being straight about the numbers:</strong> SINR is an instant snapshot and it moves constantly while driving &mdash; ours swung between &minus;6 and 26&nbsp;dB on a single trip &mdash; whereas a speed test averages over the seconds it runs. So an individual point can pair a poor SINR with a good speed, or the reverse. The relationship is real, but it shows up properly when the van is <em>parked</em>, which is exactly the case that matters if you&rsquo;re choosing somewhere to work.</p>
        </div>
      </div>
    </section>
    <script src="/vendor/leaflet/leaflet.js" defer></script>
    <script src="/vendor/leaflet/touch-friendly.js?v=20260819c" defer></script>
    <script src="/vendor/protomaps/protomaps-leaflet.js" defer></script>
    <script>
    (function(){var ENDPOINT='/api/signal-log.php',REFRESH=15000,GOOD=-80,BAD=-110;
      /* Speed view: a point only counts as "speed tested here" when the test ran
         within FRESH_S of the point (dl_age, stamped by the van). Older speed
         values are NOT shown against locations they weren't measured at — the
         hourly background test would otherwise smear one number along an hour
         of road. The van tests every 5 min while driving. */
      var FRESH_S=420,SPD_MAX=50;
      function start(){if(typeof L==='undefined'){return setTimeout(start,200);}
        var map=L.map('sigmap',{zoomControl:true});
        /* Open on the whole BCP conurbation - Sandbanks to Hengistbury Head, coast
           to the A31 - so every local result is on screen at once. A fixed frame,
           not fit-to-data: one far-away point must not zoom the whole map out. */
        var BCP_FRAME=[[50.68,-2.02],[50.80,-1.72]];
        map.fitBounds(BCP_FRAME,{padding:[10,10]});
        if(window.makeTouchFriendly)makeTouchFriendly(map);   /* one finger scrolls the page, two move the map */
        /* Basemap: a self-hosted Protomaps PMTiles archive (Dorset extract, z0-14,
           25MB) served as ONE static file over HTTP range requests from our own
           hosting. Replaces tile.openstreetmap.org, whose usage policy warns
           commercial services that access "may be withdrawn at any point" — a
           silently broken map on a marketing page is the risk that justified the
           move. No account, no per-tile cost, no third party who can switch us off.
           Vector tiles render natively dark, so the old CSS invert hack is gone. */
        /* NB: the option is `flavor`, NOT `theme` — protomaps-leaflet ignores an
           unknown key silently, which paints nothing and logs no error. */
        /* Two self-hosted tile sets, no external map service: a UK-wide base at
           road/town detail (z0-10, ~the whole country) underneath, and the
           south-coast street-level extract taking over from z11. Same source
           data where they meet, so nothing is lost locally - and the map no
           longer ends at Chichester for anyone who zooms out or lives elsewhere. */
        protomapsL.leafletLayer({url:'/vendor/protomaps/uk.pmtiles',flavor:'dark',maxDataZoom:10,attribution:''}).addTo(map);
        protomapsL.leafletLayer({url:'/vendor/protomaps/southcoast.pmtiles',flavor:'dark',maxDataZoom:14,minZoom:11,bounds:[[50.45,-2.98],[51.15,-0.90]],
          attribution:'<a href="https://protomaps.com" target="_blank" rel="noopener">Protomaps</a> &copy; <a href="https://openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'}).addTo(map);
        var mode='rsrp';
        var lg=L.control({position:'bottomright'});var lgDiv=null;
        lg.onAdd=function(){lgDiv=L.DomUtil.create('div','sigmap-legend');legend();return lgDiv;};lg.addTo(map);
        function legend(){if(!lgDiv)return;lgDiv.innerHTML=(mode==='rsrp')
          ?'<b>Signal (RSRP)</b><br>weak <span class=\'bar\'></span> strong<br>&minus;110 &rarr; &minus;80 dBm'
          :(mode==='speed')
          ?'<b>Download speed</b><br>slow <span class=\'bar\'></span> fast<br>0 &rarr; '+SPD_MAX+'+ Mbps &middot; grey = not tested at that spot'
          :'<b>Best measured spots</b><br>median download where we tested<br>bigger circle = more tests &middot; top 5 numbered';}
        function col(r){if(r==null)return '#6e7681';var t=Math.max(0,Math.min(1,(r-BAD)/(GOOD-BAD)));var R=t<.5?248:Math.round(248-(t-.5)*2*185),G=t<.5?Math.round(81+t*2*104):185;return 'rgb('+R+','+G+',80)';}
        function spdcol(m){if(m==null)return '#6e7681';var t=Math.max(0,Math.min(1,m/SPD_MAX));var R=t<.5?248:Math.round(248-(t-.5)*2*185),G=t<.5?Math.round(81+t*2*104):185;return 'rgb('+R+','+G+',80)';}
        function freshDl(p){return (p.dl!=null&&p.dl_age!=null&&p.dl_age<FRESH_S)?p.dl:null;}
        function pcol(p){if(mode==='rsrp')return col(p.rsrp);return spdcol(freshDl(p));}
        var layer=L.layerGroup().addTo(map),live=null,fitted=false,cache=[];
        /* SINR (signal-to-interference-plus-noise) is the number that actually
           predicts usable speed — a strong signal full of interference is slow.
           It was being collected on every reading and never shown. Bands are the
           conventional LTE reading of it. */
        function sinrWord(s){if(s==null)return null;return s>=20?['excellent','#3fb950']:(s>=13?['good','#3fb950']:(s>=5?['fair','#d29922']:['poor','#f85149']));}
        /* On-foot readings (src==='phone'): the owner's handset where the van
           can't go, same Three SIM, same 10 MB test. Shown honestly as what
           they are - "on foot" - and NEVER pooled into the ranked places. */
        function onFoot(p){return p.src==='phone';}
        function popup(p){if(onFoot(p)){var s2='<b>On foot</b> &middot; phone, same network';
            var f2=freshDl(p);if(f2!=null)s2+='<br><b>'+f2+' Mbps</b> download';
            if(p.latency!=null)s2+='<br>'+Math.round(p.latency)+' ms ping';
            return s2+'<br>'+new Date(p.t*1000).toLocaleString();}
          var s='<b>'+(p.rsrp==null?'&mdash;':p.rsrp+' dBm')+'</b> '+(p.net||'')+' '+(p.band||'');
          var q=sinrWord(p.sinr);
          if(q)s+='<br>SINR <b>'+p.sinr+' dB</b> <span style="color:'+q[1]+'">'+q[0]+'</span> <span style="opacity:.7">(signal quality)</span>';
          var f=freshDl(p);if(f!=null)s+='<br><b>'+f+' Mbps</b> download &middot; tested near this spot';
          if(p.latency!=null)s+='<br>'+Math.round(p.latency)+' ms ping';
          return s+'<br>'+new Date(p.t*1000).toLocaleString();}
        function median(a){if(!a.length)return null;a=a.slice().sort(function(x,y){return x-y;});var m=a.length>>1;return a.length%2?a[m]:(a[m-1]+a[m])/2;}
        /* Best spots: aggregate speed-TESTED points into ~220m grid cells and
           rank by median measured download. Only fresh tests count — a cell is
           a real "we measured fast internet here", never an inference. */
        function bestCells(){var cells={};
          cache.forEach(function(p){if(onFoot(p))return;   /* van-only ranking */
            var f=freshDl(p);if(f==null)return;
            var k=(Math.round(p.lat*500)/500)+','+(Math.round(p.lon*333)/333);
            (cells[k]=cells[k]||{lat:[],lon:[],dl:[],lat_ms:[],sinr:[],net:{}}).dl.push(f);
            cells[k].lat.push(p.lat);cells[k].lon.push(p.lon);
            if(p.latency!=null)cells[k].lat_ms.push(p.latency);
            if(p.sinr!=null)cells[k].sinr.push(p.sinr);
            if(p.net)cells[k].net[p.net]=(cells[k].net[p.net]||0)+1;});
          return Object.keys(cells).map(function(k){var c=cells[k];
            var net=Object.keys(c.net).sort(function(a,b){return c.net[b]-c.net[a];})[0]||'';
            return {lat:median(c.lat),lon:median(c.lon),dl:median(c.dl),ms:median(c.lat_ms),sinr:median(c.sinr),n:c.dl.length,net:net};
          }).sort(function(a,b){return b.dl-a.dl;});}
        function wr(dl){return dl>=25?['Great for work','wr--good']:(dl>=10?['Calls OK','wr--ok']:['Struggles','wr--bad']);}
        function render(){var pts=cache;layer.clearLayers();
          var list=document.getElementById('sigmap-best');
          if(mode==='best'){list.hidden=false;list.innerHTML='';
            var cells=bestCells();
            if(!cells.length){list.innerHTML='<li style="cursor:default"><span class="meta">No speed-tested spots yet &mdash; they appear after drives (tests run every 5 minutes on the road).</span></li>';}
            cells.forEach(function(c,i){
              var mk=L.circleMarker([c.lat,c.lon],{radius:Math.min(9+c.n,16),color:spdcol(c.dl),fillColor:spdcol(c.dl),fillOpacity:.8,weight:2})
                .bindPopup('<b>'+Math.round(c.dl)+' Mbps</b> median download &middot; '+c.n+' test'+(c.n>1?'s':'')+(c.ms!=null?('<br>'+Math.round(c.ms)+' ms ping'):'')+(c.sinr!=null?('<br>SINR '+Math.round(c.sinr)+' dB'):'')+(c.net?('<br>'+c.net):'')).addTo(layer);
              if(i<5){L.marker([c.lat,c.lon],{icon:L.divIcon({className:'',html:'<div class="sigmap-rank">'+(i+1)+'</div>',iconSize:[26,26],iconAnchor:[13,13]}),interactive:false}).addTo(layer);}
              if(i<8){var li=document.createElement('li');var w=wr(c.dl);
                li.innerHTML='<span class="rk">'+(i+1)+'</span><span class="mb">'+Math.round(c.dl)+' Mbps</span><span class="meta">'+(c.ms!=null?(Math.round(c.ms)+' ms &middot; '):'')+(c.sinr!=null?('SINR '+Math.round(c.sinr)+' dB &middot; '):'')+(c.net?(c.net+' &middot; '):'')+c.n+' test'+(c.n>1?'s':'')+'</span><span class="wr '+w[1]+'">'+w[0]+'</span>';
                li.addEventListener('click',function(){map.setView([c.lat,c.lon],15);});
                list.appendChild(li);}});
            if(live){map.removeLayer(live);live=null;}
            map.invalidateSize();return;}
          list.hidden=true;
          var ll=[];
          pts.forEach(function(p){ll.push([p.lat,p.lon]);
            var tested=(mode==='speed'&&freshDl(p)!=null);
            if(onFoot(p)){ /* a small square, not a dot: visibly a different instrument */
              var fc=spdcol(freshDl(p));
              L.marker([p.lat,p.lon],{icon:L.divIcon({className:'',html:'<div style="width:11px;height:11px;background:'+fc+';border:2px solid #0b1020;border-radius:2px;transform:rotate(45deg)"></div>',iconSize:[11,11],iconAnchor:[6,6]})}).bindPopup(popup(p)).addTo(layer);
              return;}
            L.circleMarker([p.lat,p.lon],{radius:tested?7:5,color:pcol(p),fillColor:pcol(p),fillOpacity:(mode==='speed'&&!tested)?.35:.85,weight:1}).bindPopup(popup(p)).addTo(layer);});
          /* No connecting polyline. This map answers "where is the signal good",
             not "where did the van drive" — and joining the dots would draw the
             actual route, which is more revealing than the readings themselves.
             `ll` is still collected, but only to fit the view. */
          if(live){map.removeLayer(live);live=null;}
          if(!fitted){fitted=true;/* keep the BCP frame set at init; do not re-fit to data */}map.invalidateSize();}
        var userChose=false;
        function setMode(m){mode=m;
          ['rsrp','speed','best'].forEach(function(x){document.getElementById('sigmode-'+x).setAttribute('aria-pressed',m===x);});
          legend();render();}
        ['rsrp','speed','best'].forEach(function(x){document.getElementById('sigmode-'+x).addEventListener('click',function(){userChose=true;setMode(x);});});
        var firstLoad=true;
        function refresh(){fetch(ENDPOINT+'?_='+Date.now(),{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){
          cache=(j.points||[]).filter(function(p){return p.lat!=null&&p.lon!=null;});
          document.getElementById('sigmap-empty').hidden=cache.length>0;
          var nSpd=cache.filter(function(p){return p.dl!=null&&p.dl_age!=null&&p.dl_age<FRESH_S;}).length;
          document.getElementById('sigmap-status').textContent=cache.length?(cache.length+' readings'+(nSpd?(' · '+nSpd+' speed tests'):'')):'logging (no fix yet)';
          /* Once enough places have real speed tests, the GUIDE is the point of
             the page — open on Best spots (unless the visitor picked a view). */
          if(firstLoad&&!userChose&&bestCells().length>=3){setMode('best');firstLoad=false;return;}
          firstLoad=false;render();
        }).catch(function(){document.getElementById('sigmap-status').textContent='offline';});}
        refresh();setInterval(refresh,REFRESH);}
      if(document.readyState!=='loading')start();else document.addEventListener('DOMContentLoaded',start);
    })();
    </script>
"""


def _van_map_findings():
    """Server-rendered summary of the measured spots, plus methodology.

    The ranked spots are drawn by JavaScript, and AI crawlers (GPTBot,
    ClaudeBot, PerplexityBot) do not run JavaScript — so without this block the
    page's one uniquely-owned, quotable asset is invisible to exactly the
    channel that is already working for this firm. Numbers come from a dated
    snapshot in van_map_data.py (refresh with refresh_van_summary.py).

    Everything here states its own limits. A dataset this small is defensible
    when it is transparent and indefensible when it implies coverage it lacks.
    """
    import html as _html

    def esc(v):
        return _html.escape(str(v), quote=False)

    try:
        from van_map_data import VAN_MAP_SUMMARY as S
    except Exception:
        return ""   # no snapshot yet: emit nothing rather than an empty promise

    spots = S.get("spots") or []
    tested, days = S.get("tested", 0), S.get("days", 0)
    total, named = S.get("spots_total", 0), S.get("spots_named", len(spots))
    area = S.get("area_km") or None
    first, last = S.get("first_day"), S.get("last_day")

    def _d(iso):
        try:
            return datetime.datetime.strptime(iso, "%Y-%m-%d").strftime("%-d %B %Y")
        except Exception:
            try:
                return datetime.datetime.strptime(iso, "%Y-%m-%d").strftime("%d %B %Y").lstrip("0")
            except Exception:
                return iso or ""

    when = _d(first) if first == last else "%s to %s" % (_d(first), _d(last))
    area_txt = ("about %s&thinsp;&times;&thinsp;%s&nbsp;km" % (area[0], area[1])) if area else "a small area"

    rows = ""
    for i, s in enumerate(spots, 1):
        bits = []
        if s.get("ms") is not None:   bits.append("%d&nbsp;ms ping" % s["ms"])
        if s.get("sinr") is not None: bits.append("SINR %d&nbsp;dB" % s["sinr"])
        if s.get("net"):              bits.append(esc(str(s["net"])))
        bits.append("%d test%s" % (s.get("tests", 0), "" if s.get("tests") == 1 else "s"))
        verdict = ("Great for work" if s.get("dl", 0) >= 25
                   else ("Calls OK" if s.get("dl", 0) >= 10 else "Struggles"))
        rows += ('          <li><span class="vmf-rk">%d</span>'
                 '<span class="vmf-mb">%s&nbsp;Mbps</span>'
                 '<span class="vmf-nm">%s</span>'
                 '<span class="vmf-me">%s</span>'
                 '<span class="vmf-vd">%s</span></li>\n'
                 % (i, s.get("dl"), esc(str(s.get("name"))), " &middot; ".join(bits), verdict))

    withheld = max(0, total - named)
    withheld_txt = ("" if withheld <= 0 else
        " A further %d measured spot%s %s not named here, because %s too close to "
        "where the van is routinely kept &mdash; they still count in the totals."
        % (withheld, "" if withheld == 1 else "s",
           "is" if withheld == 1 else "are", "it sits" if withheld == 1 else "they sit"))

    listing = ('        <ol class="vmf-list">\n%s        </ol>\n' % rows) if rows else (
        '        <p class="vmf-none">No spots can be named yet &mdash; everything measured so far '
        'sits too close to where the van is kept. The list fills in as the van covers more ground.</p>\n')

    return ("""
    <section class="section section--alt" aria-label="What we have measured so far">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/ WHAT WE'VE MEASURED</p>
          <h2 class="section-title section-title--center" data-title>Where our van got the fastest internet<span class="title-underline title-underline--center"></span></h2>
        </div>
        <p class="vmf-lede" data-reveal>Across <strong>%d speed tests</strong> at <strong>%d place%s</strong>
        over %s, covering %s, these are the localities where our campervan measured the fastest
        download. Every figure is a median of real tests taken at that place &mdash; not a prediction,
        not an average of a grid square.%s</p>
%s        <p class="vmf-note">Snapshot taken %s. The live map above is always current.</p>
      </div>
    </section>
""" % (tested, total, "" if total == 1 else "s", when, area_txt, withheld_txt, listing,
       esc(str(S.get("_refreshed", "")))))


VAN_MAP_METHOD = r"""
    <section class="section" aria-label="How this was measured">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/ METHOD &amp; LIMITS</p>
          <h2 class="section-title section-title--center" data-title>How we measured it &mdash; and what it can&rsquo;t tell you<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="vmf-cols">
          <div>
            <h3>The method</h3>
            <ul class="vmf-ul">
              <li>A <strong>Netgear Nighthawk M5</strong> router in the van, on a <strong>Three UK</strong> SIM, reporting signal strength, quality (SINR), band and network type.</li>
              <li><strong>Home Assistant</strong> records a reading every <strong>30 seconds</strong> while the van is out, and runs a <strong>full download speed test every 5 minutes</strong>.</li>
              <li>Each reading is pinned to where it was taken. A speed test only counts towards a place if it ran within about seven minutes of that reading.</li>
              <li>Places are grouped into roughly <strong>220-metre</strong> cells and reported as a <strong>median</strong>, so one lucky or unlucky test can&rsquo;t set the figure.</li>
            </ul>
          </div>
          <div>
            <h3>The limits, plainly</h3>
            <ul class="vmf-ul">
              <li><strong>One van, one network.</strong> Three UK only. Another network at the same spot may be better or worse, and we have not tested it.</li>
              <li><strong>A few readings were taken on foot</strong> &mdash; a phone on the same network, running the same 10&nbsp;MB test, in places the van can&rsquo;t reach, such as the beach. They&rsquo;re drawn as small diamonds, marked &ldquo;on foot&rdquo;, and are <em>never</em> pooled into the ranked places or the published figures.</li>
              <li><strong>One vehicle&rsquo;s routes.</strong> This is where our support van actually goes &mdash; not a survey grid. Coverage is uneven by construction.</li>
              <li><strong>A moment in time.</strong> Mobile speed varies with congestion, weather and the mast&rsquo;s own load. A spot measured once at 09:00 may differ at 18:00.</li>
              <li><strong>Signal strength is not speed.</strong> We publish SINR because a strong-looking signal full of interference is slow &mdash; see the explanation above the map.</li>
              <li><strong>Not a coverage map.</strong> Ofcom and the networks publish modelled coverage for the whole country. We publish a small number of real measurements. Those are different things, and theirs is broader.</li>
            </ul>
          </div>
        </div>
        <p class="vmf-credit" data-reveal><strong>Credit where it&rsquo;s due:</strong> Dorset Council and
        <a href="https://streetwave.co/" target="_blank" rel="noopener">Streetwave</a> have measured mobile coverage
        across the Dorset Council area using their refuse fleet &mdash; a far larger survey than ours. Their work
        does not cover the Bournemouth, Christchurch and Poole council area, which is where our van mostly drives.</p>
      </div>
    </section>
"""

VAN_MAP_REUSE = r"""
    <section class="section section--alt" aria-label="Use this data">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/ WANT THE DATA?</p>
          <h2 class="section-title section-title--center" data-title>Ask us for a copy &mdash; it&rsquo;s free<span class="title-underline title-underline--center"></span></h2>
        </div>
        <p class="vmf-lede" data-reveal>Every reading is available under <strong>Creative Commons BY&nbsp;4.0</strong>.
        Use it in an article, a study, an app or a dissertation &mdash; commercially or not &mdash; for free.
        We send it on request rather than as a download, so we know where it&rsquo;s going and can flag what it
        does and doesn&rsquo;t show. The only condition is that you credit us and link back, so readers can check
        the source for themselves.</p>
        <div class="vmf-reuse">
          <a class="button primary" href="/contact/">Contact us for a copy</a>
          <a class="button secondary" href="/api/signal-log.php?summary=1" target="_blank" rel="noopener">Summary as JSON</a>
        </div>
        <p class="vmf-lede" style="margin-top:1.4rem"><strong>Journalists and researchers:</strong> the methodology and
        its limits are set out above, and we&rsquo;ll happily answer questions about how it was built or
        provide the raw figures for a specific place &mdash; <a href="/contact/">get in touch</a>.</p>
        <div class="vmf-credit-box">
          <p class="vmf-credit-lbl">Credit line to copy:</p>
          <code class="vmf-code">Data: &lt;a href="https://365techies.co.uk/van-signal-map/"&gt;365 Techies campervan signal measurements&lt;/a&gt; (CC BY 4.0)</code>
        </div>
      </div>
    </section>
"""

# Share row + embed. WHY BOTH, AND WHY THE CREDIT LINE SITS OUTSIDE THE IFRAME:
# an <iframe> is a separate document, so a site that embeds us does NOT link to
# us — Google sees a resource load, not a link, and no equity passes. The link
# is earned by the visible credit anchor in the SAME copy-paste block, which
# lands in the host page's own HTML. That anchor is the entire SEO point of the
# embed; the map is just what makes someone want to paste it. Never ship the
# iframe on its own, and never let that anchor become nofollow.
VAN_MAP_SHARE = r"""
    <style>
      .vshare{max-width:720px;margin:0 auto;text-align:center}
      .vshare__row{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin:1.1rem 0 0;padding:0;list-style:none}
      .vshare__row a,.vshare__row button{display:inline-flex;align-items:center;gap:.5rem;padding:.62rem 1.05rem;border-radius:999px;border:1px solid rgba(125,170,220,.3);background:rgba(20,27,46,.55);color:#cfe0f5;font:600 .9rem/1 inherit;font-family:inherit;text-decoration:none;cursor:pointer;transition:border-color .2s,background .2s,transform .2s}
      .vshare__row a:hover,.vshare__row button:hover{border-color:rgba(108,196,245,.6);background:rgba(29,151,227,.16);transform:translateY(-1px)}
      .vshare__row a:focus-visible,.vshare__row button:focus-visible{outline:2px solid #6cc4f5;outline-offset:2px}
      .vshare__row svg{width:17px;height:17px;fill:currentColor;flex:0 0 auto}
      .vshare__said{min-height:1.35em;margin:.8rem 0 0;font-size:.86rem;color:#3fb950;font-weight:600}
    </style>
    <section class="section" aria-label="Share this map">
      <div class="wrap">
        <div class="vshare">
          <div class="section-head">
            <p class="eyebrow eyebrow--center mono" data-reveal>/ PASS IT ON</p>
            <h2 class="section-title section-title--center" data-title>Know someone who works from the road?<span class="title-underline title-underline--center"></span></h2>
          </div>
          <p class="lede lede--center" data-reveal>Every share puts a measured answer in front of someone who is still guessing which lay-by has signal.</p>
          <ul class="vshare__row" data-reveal>
            <li><button type="button" id="vshare-native" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11c.54.5 1.25.81 2.04.81a3 3 0 100-6 3 3 0 00-3 3c0 .24.04.47.09.7L8.04 9.81A3 3 0 003 12a3 3 0 003 3c.79 0 1.5-.31 2.04-.81l7.12 4.16c-.05.21-.08.43-.08.65a2.92 2.92 0 105.92 0 2.92 2.92 0 00-3-2.92z"/></svg>Share</button></li>
            <li><a href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2F365techies.co.uk%2Fvan-signal-map%2F" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.69.24 2.69.24v2.96h-1.52c-1.49 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg>Facebook</a></li>
            <li><a href="https://wa.me/?text=Where%20you%20can%20actually%20work%20from%20a%20campervan%20%E2%80%94%20real%204G%2F5G%20speed%20tests%3A%20https%3A%2F%2F365techies.co.uk%2Fvan-signal-map%2F" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.52 3.49A11.53 11.53 0 0012.05 0C5.6 0 .35 5.24.34 11.69c0 2.06.54 4.07 1.56 5.85L.24 24l6.6-1.73a11.71 11.71 0 005.2 1.32h.01c6.45 0 11.7-5.24 11.7-11.69a11.6 11.6 0 00-3.23-8.41zm-8.47 18.21h-.01a9.6 9.6 0 01-4.9-1.34l-.35-.21-3.64.96.97-3.55-.23-.36a9.62 9.62 0 01-1.47-5.13c0-5.31 4.33-9.63 9.65-9.63a9.58 9.58 0 016.81 2.83 9.53 9.53 0 012.82 6.81c0 5.31-4.33 9.62-9.65 9.62zm5.42-7.32c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.25-.46-2.38-1.47-.88-.79-1.47-1.76-1.64-2.05-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.07-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.06 2.87 1.21 3.07.15.2 2.09 3.2 5.07 4.49.71.3 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.42-.07-.12-.27-.2-.57-.35z"/></svg>WhatsApp</a></li>
            <li><a href="https://twitter.com/intent/tweet?url=https%3A%2F%2F365techies.co.uk%2Fvan-signal-map%2F&amp;text=Where%20you%20can%20actually%20work%20from%20a%20campervan%20%E2%80%94%20real%204G%2F5G%20speed%20tests%2C%20measured%20not%20modelled" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.41l-5.8-7.58-6.64 7.58H.47l8.6-9.83L0 1.15h7.6l5.24 6.93 6.06-6.93zm-1.29 19.5h2.04L6.49 3.24H4.3l13.31 17.41z"/></svg>X</a></li>
            <li><a href="https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2F365techies.co.uk%2Fvan-signal-map%2F" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.63-1.85 3.36-1.85 3.6 0 4.27 2.37 4.27 5.45v6.29zM5.34 7.43a2.06 2.06 0 110-4.13 2.06 2.06 0 010 4.13zM7.12 20.45H3.55V9h3.57v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0z"/></svg>LinkedIn</a></li>
            <li><button type="button" id="vshare-copy"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.9 12a5 5 0 015-5h3v1.9h-3a3.1 3.1 0 000 6.2h3V17h-3a5 5 0 01-5-5zm5.1-1h6v2H9v-2zm4-4h3a5 5 0 010 10h-3v-1.9h3a3.1 3.1 0 000-6.2h-3V7z"/></svg>Copy link</button></li>
          </ul>
          <p class="vshare__said" id="vshare-said" role="status" aria-live="polite"></p>
        </div>
      </div>
    </section>
    <script>
    document.addEventListener('DOMContentLoaded',function(){
      var URL_='https://365techies.co.uk/van-signal-map/';
      var TXT='Where you can actually work from a campervan — real 4G/5G speed tests, measured not modelled.';
      var said=document.getElementById('vshare-said');
      function say(m){if(!said)return;said.textContent=m;setTimeout(function(){if(said.textContent===m)said.textContent='';},2800);}
      function fallback(t,m){var a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');
        a.style.position='fixed';a.style.left='-9999px';document.body.appendChild(a);a.select();
        try{document.execCommand('copy');say(m);}catch(e){say('Press Ctrl+C to copy');}document.body.removeChild(a);}
      function copy(t,m){if(navigator.clipboard&&navigator.clipboard.writeText){
          navigator.clipboard.writeText(t).then(function(){say(m);},function(){fallback(t,m);});}else{fallback(t,m);}}
      var nat=document.getElementById('vshare-native');
      if(nat&&navigator.share){nat.hidden=false;
        nat.addEventListener('click',function(){navigator.share({title:'Campervan signal map',text:TXT,url:URL_})['catch'](function(){});});}
      var cl=document.getElementById('vshare-copy');
      if(cl)cl.addEventListener('click',function(){copy(URL_,'Link copied.');});
      var ce=document.getElementById('vembed-copy'),ct=document.getElementById('vembed-code');
      if(ce&&ct)ce.addEventListener('click',function(){copy(ct.value,'Embed code copied — paste it into your page.');});
    });
    </script>
"""

VAN_MAP_EMBED = r"""
    <style>
      .vembed{max-width:760px;margin:0 auto}
      .vembed__code{display:block;width:100%;min-height:132px;resize:vertical;background:#0b1020;color:#cfe0f5;border:1px solid rgba(125,170,220,.28);border-radius:12px;padding:.9rem 1rem;font:.8rem/1.65 'IBM Plex Mono',ui-monospace,monospace;white-space:pre;overflow:auto}
      .vembed__code:focus{outline:2px solid #6cc4f5;outline-offset:2px}
      .vembed__btns{display:flex;gap:.7rem;justify-content:center;flex-wrap:wrap;margin:1rem 0 0}
      .vembed__why{max-width:62ch;margin:1.5rem auto 0;font-size:.87rem;color:var(--muted,#8b949e);line-height:1.65;text-align:center}
    </style>
    <section class="section" aria-label="Embed this map on your own site">
      <div class="wrap">
        <div class="vembed">
          <div class="section-head">
            <p class="eyebrow eyebrow--center mono" data-reveal>/ PUT IT ON YOUR SITE</p>
            <h2 class="section-title section-title--center" data-title>Embed the live map, free<span class="title-underline title-underline--center"></span></h2>
          </div>
          <p class="lede lede--center" data-reveal>Campsite, forum, blog or news site &mdash; paste this and you get the live map, updating as our van keeps measuring. No sign-up, no key, no tracking of your readers.</p>
          <textarea class="vembed__code" id="vembed-code" readonly rows="6" spellcheck="false" aria-label="Embed code to copy">&lt;iframe src="https://365techies.co.uk/van-signal-map/embed/"
        width="100%" height="520" loading="lazy" style="border:0;border-radius:12px"
        title="Measured 4G/5G signal map - 365 Techies campervan"&gt;&lt;/iframe&gt;
&lt;p style="font:14px/1.5 system-ui,sans-serif"&gt;Map: &lt;a href="https://365techies.co.uk/van-signal-map/"&gt;365 Techies campervan signal measurements&lt;/a&gt; (CC BY 4.0)&lt;/p&gt;</textarea>
          <div class="vembed__btns">
            <button type="button" class="button primary" id="vembed-copy">Copy the embed code</button>
            <a class="button secondary" href="/van-signal-map/embed/" target="_blank" rel="noopener">Preview it</a>
          </div>
          <p class="vembed__why" data-reveal>Please keep the credit line underneath the map &mdash; that&rsquo;s the whole licence. It tells your readers where the numbers came from and lets them check our method for themselves.</p>
        </div>
      </div>
    </section>
"""

VAN_MAP_CARDS_CSS = r"""
    <style>
      .vmf-reuse{display:flex;gap:.7rem;justify-content:center;flex-wrap:wrap;margin:.2rem 0 0}
      .vmf-credit-box{max-width:760px;margin:1.5rem auto 0;background:rgba(20,27,46,.5);border:1px solid rgba(125,170,220,.16);border-radius:12px;padding:1rem 1.1rem}
      .vmf-credit-lbl{margin:0 0 .45rem;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:#8b949e}
      .vmf-code{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.78rem;line-height:1.6;color:#cfe0f5;white-space:pre-wrap;word-break:break-word}
      .vmf-lede{max-width:70ch;margin:0 auto 1.4rem;text-align:center;color:var(--muted,#8b949e);font-size:.95rem;line-height:1.65}
      .vmf-list{max-width:720px;margin:0 auto;padding:0;list-style:none;display:grid;gap:.5rem;counter-reset:none}
      /* ⚠️ FIVE columns for FIVE spans (rank, Mbps, name, meta, verdict). It was
         four, so the verdict wrapped onto an implicit second row and landed in
         column 1 - the 26px rank column - where white-space:nowrap pushed
         118px of "GREAT FOR WORK" straight out of the card. Broken at every
         width above the 560px mobile rule, i.e. tablet AND desktop. If a span
         is ever added here, add its column too. */
      .vmf-list li{display:grid;grid-template-columns:26px 104px 1fr auto auto;align-items:center;gap:.75rem;background:rgba(20,27,46,.5);border:1px solid rgba(125,170,220,.16);border-radius:12px;padding:.7rem .95rem}
      .vmf-rk{background:#1d97e3;color:#fff;border-radius:50%;width:26px;height:26px;display:flex;align-items:center;justify-content:center;font:700 .78rem/1 inherit}
      .vmf-mb{font-weight:750;color:#e6edf3;font-variant-numeric:tabular-nums}
      .vmf-nm{color:#e6edf3;font-weight:600}
      .vmf-me{color:#9db3cf;font-size:.82rem}
      .vmf-vd{font-size:.7rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#3fb950;white-space:nowrap}
      .vmf-none{max-width:60ch;margin:0 auto;text-align:center;color:var(--muted,#8b949e);font-size:.9rem}
      .vmf-note{text-align:center;color:var(--muted,#8b949e);font-size:.78rem;margin:1.1rem 0 0;opacity:.8}
      .vmf-cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1.6rem;max-width:960px;margin:0 auto}
      .vmf-cols h3{font-size:1.05rem;margin:0 0 .6rem}
      .vmf-ul{margin:0;padding-left:1.1rem;color:var(--muted,#8b949e);font-size:.9rem;line-height:1.7}
      .vmf-ul li{margin-bottom:.5rem}
      .vmf-ul strong{color:#cfe0f5}
      .vmf-credit{max-width:70ch;margin:1.6rem auto 0;text-align:center;color:var(--muted,#8b949e);font-size:.86rem;line-height:1.6}
      /* ⚠️ .vmf-nm MUST be listed here too. This rule drops the row to two
         columns but only re-homed .vmf-me and .vmf-vd, so the PLACE NAME fell
         into column 1 - the 24px rank column - and spilled up to 84px out of
         the card on a phone. Same failure as the desktop four-column bug, a
         different element. Every span after .vmf-mb belongs in column 2. */
      @media (max-width:560px){.vmf-list li{grid-template-columns:24px 1fr;row-gap:.25rem}.vmf-nm,.vmf-me,.vmf-vd{grid-column:2}}
    </style>
"""


VAN_SIGNAL_MAP_CARDS = r"""
    <style>
      /* .ai-cards lives INLINE on the /ai/ pages, not in the global stylesheet —
         any page reusing the markup must carry these rules or the icons render
         full-width (the 497px-giant-SVG bug). Vars are all global :root. */
      .ai-cards{list-style:none;margin:1.2rem 0 0;padding:0;display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(255px,1fr))}
      .ai-cards li{position:relative;padding:1.25rem 1.3rem;border-radius:var(--r-lg);background:var(--glass-deep);border:1px solid var(--line);overflow:hidden;transition:transform .28s ease,border-color .28s ease,box-shadow .28s ease}
      .ai-cards li::before{content:"";position:absolute;left:0;top:0;height:2px;width:100%;background:linear-gradient(90deg,transparent,var(--cyan),transparent);transform:translateX(-100%);transition:transform .5s ease}
      .ai-cards li:hover,.ai-cards li:focus-within{transform:translateY(-4px);border-color:rgba(108,196,245,.42);box-shadow:0 18px 40px rgba(3,10,26,.5)}
      .ai-cards li:hover::before,.ai-cards li:focus-within::before{transform:translateX(0)}
      .ai-cards .ai-cardico{width:30px;height:30px;color:var(--cyan-soft);margin-bottom:.7rem;display:block}
      .ai-cards li:hover .ai-cardico{animation:aiNudge .6s ease}
      @keyframes aiNudge{40%{transform:translateY(-3px) rotate(-4deg)}100%{transform:none}}
      .ai-cards h3{font-size:1.06rem;color:#fff;margin:0 0 .45rem;line-height:1.3}
      .ai-cards p{font-size:.95rem;color:var(--muted);margin:0;line-height:1.6}
      .ai-cards a{color:var(--cyan-soft)}
      @media (prefers-reduced-motion:reduce){.ai-cards li{transition:none}.ai-cards li:hover .ai-cardico{animation:none}}
    </style>
    <section class="section section--alt" aria-label="How the map is made">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/ HOW IT WORKS</p>
          <h2 class="section-title section-title--center" data-title>Measured, not modelled<span class="title-underline title-underline--center"></span></h2>
        </div>
        <ul class="ai-cards" data-stagger>
          <li>
            <svg class="ai-cardico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.55a11 11 0 0 1 14.08 0"/><path d="M1.42 9a16 16 0 0 1 21.16 0"/><path d="M8.53 16.11a6 6 0 0 1 6.95 0"/><line x1="12" y1="20" x2="12.01" y2="20"/></svg>
            <h3>The van measures</h3>
            <p>A router in the campervan reads the live 4G/5G signal &mdash; strength, quality, band, network &mdash; and Home Assistant logs it every 30 seconds while driving, running a full download speed test every five minutes.</p>
          </li>
          <li>
            <svg class="ai-cardico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2a10 10 0 1 0 10 10"/><path d="M12 2v10l6 3"/></svg>
            <h3>Tagged to the spot</h3>
            <p>Each reading is pinned to exactly where it was taken, so you see the real signal at a real place &mdash; not a coverage prediction averaged over a grid square.</p>
          </li>
          <li>
            <svg class="ai-cardico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 12-9 12s-9-5-9-12a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
            <h3>Ranked, not traced</h3>
            <p>Each reading lands on the map as its own point &mdash; green where it was fast, red where it wasn&rsquo;t &mdash; and the places that tested best are ranked for you. We plot the measurements, not the journey.</p>
          </li>
        </ul>
        <p class="prose" style="max-width:60ch;margin:1.5rem auto 0;text-align:center;color:var(--muted,#8b949e)" data-reveal>Built by <a href="/off-grid-victron-energy/">365 Techies</a> with Home Assistant and a 5G router &mdash; the same off-grid monitoring we build for campervans, boats and remote sites.</p>
      </div>
    </section>
"""


# Live "van right now" panel — a curated status snapshot pushed out of the van's
# Home Assistant to api/van-live.php every 30 s (SOC, solar, signal, internet,
# town). NOT an embed of HA (that's private/tailnet-only); we publish only the
# handful of values we choose, read-only, no control surface. Location is shown
# TOWN-LEVEL only. Greys itself out when the feed goes stale (van off / HA down).
VAN_LIVE_PANEL = r"""
    <style>
      .vlive{max-width:980px;margin:0 auto}
      .vlive-bar{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin:0 2px 16px;font-size:.82rem}
      .vlive-live{display:inline-flex;align-items:center;gap:8px;color:#cfe0f5;font-weight:600;letter-spacing:.03em;text-transform:uppercase}
      .vlive-dot{width:9px;height:9px;border-radius:50%;background:#3fb950;box-shadow:0 0 0 0 rgba(63,185,80,.7);animation:vlpulse 2.2s infinite}
      @keyframes vlpulse{70%{box-shadow:0 0 0 8px rgba(63,185,80,0)}100%{box-shadow:0 0 0 0 rgba(63,185,80,0)}}
      .vlive-updated{color:#8b949e;font-variant-numeric:tabular-nums}
      .vlive-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(148px,1fr));gap:14px}
      .vlive-tile{background:rgba(20,27,46,.55);border:1px solid rgba(125,170,220,.18);border-radius:16px;padding:18px 18px 16px;box-shadow:0 18px 40px -28px rgba(0,0,0,.7)}
      .vlive-k{margin:0;color:#8b949e;font-size:.72rem;letter-spacing:.09em;text-transform:uppercase}
      /* overflow-wrap: the tiles are minmax(148px,1fr) but hold live TEXT as
         well as numbers - a town name like "Christchurch" or "Bournemouth" at
         1.35rem is wider than the tile and was spilling out of the card on
         tablet. Numbers are unaffected (they never need breaking). */
      .vlive-v{margin:.3rem 0 0;font-size:2.1rem;font-weight:750;line-height:1;color:#e6edf3;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
      .vlive-v--sm{font-size:1.35rem;line-height:1.15}
      .vlive-u{font-size:.9rem;font-weight:600;color:#8b949e;margin-left:3px}
      .vlive-sub{margin:.55rem 0 0;color:#9db3cf;font-size:.82rem}
      .vlive-meter{margin:.65rem 0 .15rem;height:7px;border-radius:5px;background:rgba(125,170,220,.16);overflow:hidden}
      .vlive-meter i{display:block;height:100%;width:0;border-radius:5px;background:#3fb950;transition:width .6s ease,background .6s ease}
      .vlive[data-state=stale]{opacity:.5;filter:grayscale(.65)}
      .vlive[data-state=stale] .vlive-dot{background:#6e7681;animation:none}
      .vlive[data-state=loading] .vlive-updated{opacity:0}
    </style>
    <section class="section" aria-label="The van right now">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>/ LIVE TELEMETRY</p>
          <h2 class="section-title section-title--center" data-title>The van, right now<span class="title-underline title-underline--center"></span></h2>
        </div>
        <div class="vlive" id="vlive" data-state="loading">
          <div class="vlive-bar">
            <span class="vlive-live"><span class="vlive-dot"></span><span id="vlive-state">connecting&hellip;</span></span>
            <span class="vlive-updated" id="vlive-updated"></span>
          </div>
          <div class="vlive-grid">
            <div class="vlive-tile">
              <p class="vlive-k">Leisure battery</p>
              <p class="vlive-v"><span id="vl-soc">&mdash;</span><span class="vlive-u">%</span></p>
              <div class="vlive-meter"><i id="vl-soc-bar"></i></div>
              <p class="vlive-sub" id="vl-batt">&mdash;</p>
            </div>
            <div class="vlive-tile">
              <p class="vlive-k">Solar now</p>
              <p class="vlive-v"><span id="vl-solar">&mdash;</span><span class="vlive-u">W</span></p>
              <p class="vlive-sub"><span id="vl-solar-kwh">&mdash;</span> kWh today</p>
            </div>
            <div class="vlive-tile">
              <p class="vlive-k">Time to go</p>
              <p class="vlive-v vlive-v--sm" id="vl-ttg">&mdash;</p>
              <p class="vlive-sub">at this draw</p>
            </div>
            <div class="vlive-tile">
              <p class="vlive-k">Mobile signal</p>
              <p class="vlive-v"><span id="vl-rsrp">&mdash;</span><span class="vlive-u">dBm</span></p>
              <p class="vlive-sub"><span id="vl-net">&mdash;</span> &middot; <span id="vl-band">&mdash;</span></p>
            </div>
            <div class="vlive-tile">
              <p class="vlive-k">Internet</p>
              <p class="vlive-v"><span id="vl-dl">&mdash;</span><span class="vlive-u">Mbps</span></p>
              <p class="vlive-sub"><span id="vl-status">&mdash;</span> &middot; <span id="vl-latency">&mdash;</span> ms</p>
            </div>
            <div class="vlive-tile">
              <p class="vlive-k">Near</p>
              <p class="vlive-v vlive-v--sm" id="vl-town">&mdash;</p>
              <p class="vlive-sub">town level only</p>
            </div>
          </div>
        </div>
      </div>
    </section>
    <script>
    (function(){var EP='/api/van-live.php',REFRESH=30000;
      function el(id){return document.getElementById(id);}
      function set(id,v){var e=el(id);if(e)e.textContent=(v===null||v===undefined||v==='')?'—':v;}
      function ago(s){s=Math.max(0,s|0);if(s<60)return s+'s ago';var m=(s/60)|0;if(m<60)return m+'m ago';return ((m/60)|0)+'h ago';}
      function socCol(v){if(v==null)return '#6e7681';return v>=60?'#3fb950':(v>=30?'#d29922':'#f85149');}
      function refresh(){fetch(EP+'?_='+Date.now(),{cache:'no-store'}).then(function(r){return r.json();}).then(function(j){
        var box=el('vlive');
        if(!j||j.live===false||j.t==null){box.setAttribute('data-state','stale');set('vlive-state','van offline');el('vlive-updated').textContent='';return;}
        box.setAttribute('data-state','live');set('vlive-state','live');el('vlive-updated').textContent='updated '+ago(j.age_s);
        var soc=j.soc;set('vl-soc',soc==null?'—':Math.round(soc));
        var bar=el('vl-soc-bar');if(bar){bar.style.width=(soc==null?0:Math.max(0,Math.min(100,soc)))+'%';bar.style.background=socCol(soc);}
        var bw=j.batt_w;set('vl-batt',bw==null?'—':(bw>1?('charging '+Math.round(bw)+' W'):(bw<-1?('using '+Math.round(-bw)+' W'):'idle')));
        set('vl-solar',j.solar_w==null?'—':Math.round(j.solar_w));set('vl-solar-kwh',j.solar_kwh==null?'—':j.solar_kwh);
        set('vl-ttg',j.ttg);set('vl-rsrp',j.rsrp);set('vl-net',j.net);set('vl-band',j.band);
        set('vl-dl',j.dl);set('vl-status',j.net_status);set('vl-latency',j.latency==null?'—':Math.round(j.latency));
        set('vl-town',j.town||'hidden');
      }).catch(function(){var box=el('vlive');if(box){box.setAttribute('data-state','stale');set('vlive-state','offline');}});}
      function start(){refresh();setInterval(refresh,REFRESH);}
      if(document.readyState!=='loading')start();else document.addEventListener('DOMContentLoaded',start);
    })();
    </script>
"""


# ====================================================== VAN SIGNAL MAP (showcase)
# Our own campervan's measured 4G/5G signal, plotted where it was measured. Data
# comes from the van's Home Assistant via api/signal-log.php (van-only, no user
# submissions -> stays out of GDPR sharing territory). Self-hosted Leaflet, free
# OSM tiles. Honest framing: measured, not modelled; one van, one network.
add(
 slug="van-signal-map",
 # \u26a0\ufe0f Title/desc must match the H1 and must NOT over-claim the area. Every
 # published reading so far sits in an ~9x7km box over north Bournemouth,
 # gathered across a couple of days \u2014 "across Dorset and the South-West" was
 # not supportable and has been removed. Widen the wording only once the van
 # has actually driven the area being claimed.
 title="Where You Can Work From a Campervan | Measured 4G/5G",
 desc="Real 4G/5G speed tests from our own campervan around Bournemouth, pinned to where we took them and ranked by measured download. Measured, not modelled.",
 og_title="Where You Can Work From a Campervan \u2014 Measured 4G/5G",
 schema=lambda s: graph([
   crumb(s, "Campervan Signal Map"),
   webpage(s, "Where You Can Work From a Campervan", "Real 4G/5G speed tests our demonstration campervan measured around Bournemouth, pinned to where we took them and ranked by measured download \u2014 measured, not modelled."),
 ]),
 content="\n".join([
   hero(bc("Campervan Signal Map"), "// LIVE FROM THE 365 CRAFTER",
        'Where you can actually <em class="grad grad--cyan">work</em> from a campervan',
        "Our demonstration van runs a real 4G&thinsp;/&thinsp;5G speed test every five minutes as it drives, and pins the result to the spot. This map ranks the places that measured fastest &mdash; the honest version, from one van on one network, read live by Home Assistant.",
        cta1=("How it\u2019s built", "/off-grid-victron-energy/"), cta2=("Talk to us", "/contact/"),
        chips=["Measured, not modelled", "Speed test every 5 min", "Ranked best spots"],
        scene=_signal_scene()),
   VAN_LIVE_PANEL,
   VAN_SIGNAL_MAP_MAP,
   VAN_MAP_CARDS_CSS,
   _van_map_findings(),   # server-rendered so AI crawlers can read the numbers
   VAN_MAP_SHARE,         # straight after the ranked spots - peak "worth sharing"
   VAN_MAP_METHOD,
   VAN_MAP_REUSE,
   VAN_MAP_EMBED,         # the credit anchor in this snippet is the actual link
   VAN_SIGNAL_MAP_CARDS,
 ]),
)


def write_embed_page():
    """Write /van-signal-map/embed/ — the frameable map, and nothing else.

    Built by EXTRACTING from VAN_SIGNAL_MAP_MAP rather than restating it, so the
    embedded map can never drift from the real one. Anyone who embeds us is
    showing our work on their site; a stale copy would be worse than none.

    noindex,follow: it is the same map as the parent page, so it must not
    compete with it in search — but the links inside it should still be crawled.
    """
    src = VAN_SIGNAL_MAP_MAP
    style = re.search(r'<style>.*?</style>', src, re.S).group(0)
    body  = re.search(r'<div class="sigmap-wrap">.*?<p class="sigmap-empty".*?</p>', src, re.S).group(0)
    js    = src[src.index('<script src="/vendor/leaflet/leaflet.js"'):]

    html = """<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>Measured 4G/5G signal map &mdash; 365 Techies campervan</title>
<link rel="stylesheet" href="/vendor/leaflet/leaflet.css" />
%s
<style>
  html,body{margin:0;padding:0;background:#0b1020;color:#cfe0f5;
    font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
  .sigmap-wrap{border-radius:0;border:0;box-shadow:none}
  /* fill the frame, less the credit strip */
  #sigmap{height:calc(100vh - 40px);min-height:260px}
  /* the ranked list would need scrolling inside a frame - the numbered pins on
     the map carry the same ranking, so hide the list rather than trap it */
  .sigmap-best{display:none}
  .vembed-credit{height:40px;display:flex;align-items:center;justify-content:center;
    gap:.5rem;font-size:12.5px;background:#0b1020;border-top:1px solid rgba(125,170,220,.18)}
  .vembed-credit a{color:#6cc4f5;text-decoration:none;font-weight:600}
  .vembed-credit a:hover{text-decoration:underline}
</style>
</head>
<body>
%s
<div class="vembed-credit">Measured by
  <a href="https://365techies.co.uk/van-signal-map/" target="_blank" rel="noopener">365 Techies</a>
  <span style="opacity:.6">&middot; CC BY 4.0</span>
</div>
%s
</body>
</html>""" % (style, body, js)

    d = os.path.join(BASE, "van-signal-map", "embed")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    return "van-signal-map/embed/index.html"


def write_press_page():
    """Write /van-signal-map/data/ - the dataset, for journalists and researchers.

    WHY A SEPARATE PAGE. The main map page is wrapped in service navigation,
    pricing links and calls to action. For a newsroom that is a real obstacle,
    not a matter of taste: BBC Editorial Guidelines 15.4.1 (undue prominence)
    and 15.4.22 (linking to commercial platforms) make it hard to link to a page
    that doubles as a sales pitch, and at a Newsquest title it reads as
    advertorial and gets routed away from news. So this page carries the data
    and nothing that sells anything: no nav, no prices, no CTAs, one modest
    line at the bottom saying who we are.

    Everything is EXTRACTED from the constants the main page uses, so the two
    can never drift. A press page that quietly disagreed with the live map
    would be worse than no press page.

    noindex,follow: it deliberately duplicates the map, so it must not compete
    with the page that earns the search traffic - but a link a journalist gives
    us should still be followed.
    """
    from van_map_data import VAN_MAP_SUMMARY as S

    src = VAN_SIGNAL_MAP_MAP
    map_style = re.search(r'<style>.*?</style>', src, re.S).group(0)
    map_body = re.search(r'<div class="sigmap-wrap">.*?<p class="sigmap-empty".*?</p>',
                         src, re.S).group(0)
    map_js = src[src.index('<script src="/vendor/leaflet/leaflet.js"'):]

    # Method + limits come from the live page's own words, not a retelling.
    blocks = re.findall(r'<h3>(.*?)</h3>\s*<ul class="vmf-ul">(.*?)</ul>',
                        VAN_MAP_METHOD, re.S)
    method_html = "".join(
        '<h2>%s</h2><ul>%s</ul>' % (h, items) for h, items in blocks)

    spots = "".join(
        '<tr><td>%s</td><td class="num">%.1f</td><td class="num">%d</td>'
        '<td class="num">%s</td></tr>'
        % (s['name'], s['dl'], s['tests'], s.get('sinr', '&mdash;'))
        for s in S.get('spots', []))

    html = """<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>Measured 4G/5G data, Bournemouth &mdash; for journalists and researchers</title>
<meta name="description" content="Open data: real 4G/5G speed tests measured from a campervan around Bournemouth. Method, limits, CSV and JSON under CC BY 4.0.">
<link rel="stylesheet" href="/vendor/leaflet/leaflet.css" />
%s
<style>
  :root{--bg:#0b1020;--panel:#141b2e;--ink:#e6edf3;--muted:#9db3cf;--line:rgba(125,170,220,.18);--cyan:#6cc4f5}
  *{box-sizing:border-box}
  html,body{margin:0;background:var(--bg);color:var(--ink);
    font:16px/1.65 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
  .wrap{max-width:760px;margin:0 auto;padding:2.4rem 1.2rem 3.5rem}
  h1{font-size:1.7rem;line-height:1.25;margin:0 0 .6rem}
  h2{font-size:1.06rem;margin:2.2rem 0 .6rem}
  p{margin:0 0 1rem}
  .lede{color:var(--muted);font-size:1.02rem}
  a{color:var(--cyan)}
  ul{margin:0 0 1rem;padding-left:1.15rem}
  li{margin:0 0 .5rem}
  .facts{border:1px solid var(--line);border-radius:12px;padding:1rem 1.2rem;margin:1.4rem 0;
    background:rgba(20,27,46,.55)}
  .facts dl{display:grid;grid-template-columns:auto 1fr;gap:.35rem 1.1rem;margin:0;font-size:.94rem}
  .facts dt{color:var(--muted)}
  .facts dd{margin:0;font-variant-numeric:tabular-nums}
  .stamp{font-size:.82rem;color:var(--muted);margin:.8rem 0 0}
  table{width:100%%;border-collapse:collapse;font-size:.94rem;margin:0 0 1rem}
  th,td{text-align:left;padding:.5rem .6rem;border-bottom:1px solid var(--line)}
  th{color:var(--muted);font-weight:600;font-size:.84rem;text-transform:uppercase;letter-spacing:.04em}
  td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
  .dl{display:flex;gap:.7rem;flex-wrap:wrap;margin:0 0 1rem}
  .dl a{display:inline-block;padding:.6rem 1rem;border:1px solid var(--line);border-radius:999px;
    text-decoration:none;background:rgba(20,27,46,.55)}
  code{background:rgba(20,27,46,.8);border:1px solid var(--line);border-radius:6px;
    padding:.15rem .4rem;font-size:.86rem;word-break:break-all}
  .who{margin-top:2.6rem;padding-top:1.1rem;border-top:1px solid var(--line);
    font-size:.88rem;color:var(--muted)}
  .sigmap-wrap{margin:1.2rem 0}
  #sigmap{height:min(58vh,460px)}
  .sigmap-best{display:none}
</style>
</head>
<body>
<div class="wrap">
  <h1>Measured 4G/5G data, around Bournemouth</h1>
  <p class="lede">A working campervan runs a real download speed test every five minutes as it
  drives, and pins each result to the spot it was taken. This page is the dataset, the method
  and the limits &mdash; for anyone who wants to check it or use it.</p>

  <div class="facts">
    <dl>
      <dt>Readings</dt><dd>%s</dd>
      <dt>Speed tests</dt><dd>%s</dd>
      <dt>Places measured</dt><dd>%s (%s named publicly)</dd>
      <dt>Days driven</dt><dd>%s (%s to %s)</dd>
      <dt>Area covered</dt><dd>about %s &times; %s km</dd>
      <dt>Network</dt><dd>Three UK only</dd>
      <dt>Licence</dt><dd>CC BY 4.0</dd>
    </dl>
    <p class="stamp">Figures frozen at <strong>%s</strong>. The live map keeps moving, so
    quote these and cite the timestamp.</p>
  </div>

  <h2>The map</h2>
  %s

  <h2>Best measured places so far</h2>
  <table>
    <thead><tr><th>Place</th><th class="num">Median down (Mbps)</th>
    <th class="num">Tests</th><th class="num">SINR (dB)</th></tr></thead>
    <tbody>%s</tbody>
  </table>
  <p class="stamp">Ten further measured places are withheld because they sit close to where the
  van is kept. They are counted in the totals above but not named.</p>

  %s

  <h2>Take the data</h2>
  <div class="dl">
    <a href="/contact/">Contact us for a copy of every reading</a>
    <a href="/api/signal-log.php?summary=1">Ranked summary (JSON)</a>
  </div>
  <p>Available on request under <a href="https://creativecommons.org/licenses/by/4.0/" rel="license">Creative
  Commons BY 4.0</a> &mdash; we send the full set rather than publish a download, so we can say what it does
  and doesn&rsquo;t show. Use it commercially or not, in an article, a study or an app. The only
  condition is a credit and a link, so your readers can check the source:</p>
  <p><code>Data: &lt;a href="https://365techies.co.uk/van-signal-map/"&gt;365 Techies campervan
  signal measurements&lt;/a&gt; (CC BY 4.0)</code></p>

  <h2>Questions</h2>
  <p>We will happily talk through how it was built, share raw figures for a specific place, or
  explain anything above that is unclear: <a href="/contact/">get in touch</a>.
  We measure one network &mdash; the one in the van &mdash; and we do not publish operator
  comparisons or league tables.</p>

  <p class="who">Measured and published by 365 Techies, an IT firm in Bournemouth, using its own
  demonstration van. Independent &mdash; not affiliated with, endorsed by or funded by any mobile
  network. <a href="/van-signal-map/">The public version of this map</a>.</p>
</div>
%s
</body>
</html>""" % (map_style,
              S.get('points'), S.get('tested'),
              S.get('spots_total'), S.get('spots_named'),
              S.get('days'), S.get('first_day'), S.get('last_day'),
              S.get('area_km', [0, 0])[0], S.get('area_km', [0, 0])[1],
              S.get('_refreshed', 'unknown'),
              map_body, spots, method_html, map_js)

    d = os.path.join(BASE, "van-signal-map", "data")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    return "van-signal-map/data/index.html"


def write_crowd_press_page():
    """Write /mobile-signal-check/data/ - the crowd signal map's figures, for journalists, BCP Council and researchers.

    Built 17 Sep 2026 for the ISPreview pitch (the owner: base it on the crowd map, not the van). The same doctrine as
    write_press_page(): no nav, no prices, no calls to action, noindex,follow, one plain line saying who we are.

    THE FIGURES ARE FROZEN. They come from signal_press_data.py, written by refresh_signal_press.py from
    api/signal-check.php?press=1 (counts only, by council area - api/signal-press-lib.php). Refresh deliberately, not
    per build: a pitch quotes these numbers and they must still be here when the journalist clicks through.

    ⚠️ Rules that bind this page: never anything per network (no league table, not even "all networks were
    similar"); the readings are not offered as a download (owner decision 24 Aug 2026 - figures case by case, via us);
    the Dorset Council / Streetwave context is dated and sourced, and says "we know of", never "there is no".
    """
    from signal_press_data import SIGNAL_PRESS as P

    def n(x):
        return "{:,}".format(x)

    def pct(a, b):
        return "%d%%" % round(100.0 * a / b) if b else "&ndash;"

    def day(iso):
        import datetime as _d
        d = _d.date.fromisoformat(iso)
        return "%d %s %d" % (d.day, d.strftime("%B"), d.year)

    def span(a):
        if not a["first_day"]:
            return "&ndash;"
        f, l = a["first_day"], a["last_day"]
        import datetime as _d
        fd, ld = _d.date.fromisoformat(f), _d.date.fromisoformat(l)
        first = "%d %s" % (fd.day, fd.strftime("%B")) + ("" if fd.year == ld.year else " %d" % fd.year)
        return "%s to %s" % (first, day(l))

    import datetime as _d
    gen = _d.datetime.fromisoformat(P["generated"].replace("Z", "+00:00"))
    frozen = "%s UTC on %d %s %d" % (gen.strftime("%H:%M"), gen.day, gen.strftime("%B"), gen.year)
    M, A = P["method"], P["areas"]
    B, T = A["bcp"], {k: A[k] for k in ("bournemouth", "christchurch", "poole")}
    sq = B["squares"]
    lo, hi = M["bands_mbps"]

    town_rows = "".join(
        '<tr><td>%s</td><td class="num">%s</td><td class="num">%s</td><td class="num">%s</td><td class="num">%s</td></tr>'
        % (name, n(T[k]["readings"]), pct(T[k]["outdoor"], T[k]["readings"]), n(T[k]["squares"]["started"]),
           n(T[k]["squares"]["verified"]))
        for k, name in (("bournemouth", "Bournemouth"), ("christchurch", "Christchurch"), ("poole", "Poole")))
    town_rows += ('<tr class="tot"><td>Bournemouth, Christchurch and Poole</td><td class="num">%s</td><td class="num">%s</td>'
                  '<td class="num">%s</td><td class="num">%s</td></tr>'
                  % (n(B["readings"]), pct(B["outdoor"], B["readings"]), n(sq["started"]), n(sq["verified"])))

    vb, vo = sq["verified_by_band"], sq["verified_outdoor_by_band"]
    band_rows = "".join(
        '<tr><td>%s</td><td class="num">%s</td><td class="num">%s</td></tr>' % (label, n(vb[k]), n(vo[k]))
        for k, label in (("work", "Great for working (%d Mbps or more)" % hi),
                         ("calls", "Fine for calls and email (%d to %d Mbps)" % (lo, hi)),
                         ("struggles", "Struggles (under %d Mbps)" % lo)))
    band_rows += ('<tr class="tot"><td>Verified squares</td><td class="num">%s</td><td class="num">%s</td></tr>'
                  % (n(sq["verified"]), n(sq["verified_outdoor"])))

    tod = B["time_of_day"]
    thin = [name for k, name in (("bournemouth", "Bournemouth"), ("christchurch", "Christchurch"), ("poole", "Poole"))
            if T[k]["squares"]["verified"] < 10]
    thin_li = ("<li><strong>Thin in places.</strong> %s &mdash; treat %s figures as early, not as a picture of the %s.</li>"
               % ("; ".join("%s has only %s readings and %s verified squares" % (t, n(T[t.lower()]["readings"]),
                                                                                  n(T[t.lower()]["squares"]["verified"]))
                            for t in thin),
                  "its" if len(thin) == 1 else "their", "town" if len(thin) == 1 else "towns")) if thin else ""

    head = """<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>Mobile data speeds measured by the public, Bournemouth, Christchurch and Poole &mdash; the figures</title>
<meta name="description" content="Crowd-sourced mobile data speed tests across Bournemouth, Christchurch and Poole: frozen, dated totals, method and limits, for journalists, the council and researchers.">
<style>
  :root{--bg:#0b1020;--panel:#141b2e;--ink:#e6edf3;--muted:#9db3cf;--line:rgba(125,170,220,.18);--cyan:#6cc4f5}
  *{box-sizing:border-box}
  html,body{margin:0;background:var(--bg);color:var(--ink);
    font:16px/1.65 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
  .wrap{max-width:760px;margin:0 auto;padding:2.4rem 1.2rem 3.5rem}
  h1{font-size:1.7rem;line-height:1.25;margin:0 0 .6rem;text-wrap:balance}
  h2{font-size:1.06rem;margin:2.2rem 0 .6rem}
  p{margin:0 0 1rem}
  .lede{color:var(--muted);font-size:1.02rem}
  a{color:var(--cyan)}
  ul{margin:0 0 1rem;padding-left:1.15rem}
  li{margin:0 0 .5rem}
  .facts{border:1px solid var(--line);border-radius:12px;padding:1rem 1.2rem;margin:1.4rem 0;background:rgba(20,27,46,.55)}
  .facts dl{display:grid;grid-template-columns:auto 1fr;gap:.35rem 1.1rem;margin:0;font-size:.94rem}
  .facts dt{color:var(--muted)}
  .facts dd{margin:0;font-variant-numeric:tabular-nums}
  .stamp{font-size:.82rem;color:var(--muted);margin:.8rem 0 0}
  .tablewrap{overflow-x:auto;margin:0 0 1rem}
  table{width:100%;border-collapse:collapse;font-size:.94rem}
  th,td{text-align:left;padding:.5rem .6rem;border-bottom:1px solid var(--line)}
  th{color:var(--muted);font-weight:600;font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;vertical-align:bottom}
  td.num,th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
  tr.tot td{font-weight:600;border-bottom:0}
  .src{font-size:.86rem;color:var(--muted)}
  .who{margin-top:2.6rem;padding-top:1.1rem;border-top:1px solid var(--line);font-size:.88rem;color:var(--muted)}
  @media (max-width:520px){.facts dl{grid-template-columns:1fr;gap:0 0}.facts dd{margin:0 0 .5rem}table{font-size:.88rem}th,td{padding:.45rem .3rem}th{font-size:.68rem;letter-spacing:.02em}}
</style>
</head>
<body>
<div class="wrap">
"""
    body = f"""  <h1>Mobile data speeds measured by the public across Bournemouth, Christchurch and Poole</h1>
  <p class="lede">People test their own phone&rsquo;s mobile data speed where they are standing with a free web page, and
  every reading goes onto a public map as part of a square. This page is the method, the limits and the totals for
  Bournemouth, Christchurch and Poole, frozen at one moment so they can be quoted and checked.</p>

  <div class="facts">
    <dl>
      <dt>Readings</dt><dd>{n(B["readings"])} inside Bournemouth, Christchurch and Poole ({n(A["all"]["readings"])} on the whole map)</dd>
      <dt>Taken outdoors</dt><dd>{n(B["outdoor"])} ({pct(B["outdoor"], B["readings"])}); {n(B["indoor"])} indoors; {n(B["place_unrecorded"])} not recorded</dd>
      <dt>Squares with readings</dt><dd>{n(sq["started"])}</dd>
      <dt>Verified squares</dt><dd>{n(sq["verified"])} with enough readings to show a result; {n(sq["verified_outdoor"])} on outdoor readings alone</dd>
      <dt>Days with readings</dt><dd>{n(B["days_with_readings"])} ({span(B)})</dd>
      <dt>Networks</dt><dd>Every network, pooled. We publish no figures for any single operator.</dd>
    </dl>
    <p class="stamp">Figures frozen at <strong>{frozen}</strong>. The live map keeps moving, so quote these and cite the time.</p>
  </div>

  <h2>By town</h2>
  <div class="tablewrap"><table>
    <thead><tr><th>Area</th><th class="num">Readings</th><th class="num">Outdoor</th><th class="num">Squares</th><th class="num">Verified</th></tr></thead>
    <tbody>{town_rows}</tbody>
  </table></div>
  <p class="src">Towns are the former Bournemouth, Christchurch and Poole council areas, which merged in 2019.</p>

  <h2>What the verified squares show</h2>
  <p>Each square&rsquo;s result is the median of every reading taken in it, on whatever network each phone was on. The
  bands are the ones the public map uses. The second column counts only outdoor readings, and only squares with enough
  of them, which takes the building out of the result.</p>
  <div class="tablewrap"><table>
    <thead><tr><th>Typical download speed in the square</th><th class="num">All readings</th><th class="num">Outdoor only</th></tr></thead>
    <tbody>{band_rows}</tbody>
  </table></div>

  <h2>When the readings were taken</h2>
  <ul>
    <li>Morning (6am to noon): {n(tod["morning"])} &middot; afternoon (noon to 6pm): {n(tod["afternoon"])} &middot;
    evening (6pm to midnight): {n(tod["evening"])} &middot; night (midnight to 6am): {n(tod["night"])}. UK time.</li>
    <li>Weekdays: {n(B["weekday"])} &middot; weekends: {n(B["weekend"])}.</li>
  </ul>

  <h2>Why this exists</h2>
  <p>Measuring coverage can tell a different story from estimating it. In June 2025
  Dorset Council reported that equipment on its 32 food waste lorries had carried out more than a million tests over
  2,400 miles, and that where Ofcom estimated 90% of Dorset had good coverage from all four networks, the measurements
  suggested below 50% (<a href="https://www.dorsetcouncil.gov.uk/news/council-waste-trucks-help-signal-a-better-future-for-connectivity">Dorset Council, 24 June 2025</a>).
  That survey covered the Dorset Council area. The survey company&rsquo;s own list of council coverage checkers includes
  Dorset Council and does not include Bournemouth, Christchurch and Poole
  (<a href="https://streetwave.co/mobile-coverage-checker/">Streetwave</a>, checked 17 September 2026). We know of no
  published independent measured survey of mobile coverage for Bournemouth, Christchurch and Poole; if one exists, we
  would like to hear about it.</p>

  <h2>How a reading is taken</h2>
  <ul>
    <li><strong>Speed, not radio signal.</strong> The page downloads a 10&nbsp;MB file from a Cloudflare server near the
    phone and times the whole transfer. The delay figure is the middle of three round trips. Browsers do not give web
    pages the phone&rsquo;s radio measurements or the name of its network.</li>
    <li><strong>Mobile data only.</strong> The test will not run on WiFi. Where the browser reports the connection type,
    the page checks it; iPhones do not report it, so their users confirm it themselves. In Bournemouth, Christchurch and
    Poole, {n(B["mobile_detected"])} readings were checked by the browser and {n(B["mobile_confirmed"])} confirmed by the tester.</li>
    <li><strong>Indoors or outdoors</strong> is chosen by the tester before each test, with the button that starts it.
    &ldquo;Not recorded&rdquo; readings come from an earlier version of the page that did not ask.</li>
    <li><strong>A square, never a point.</strong> The phone&rsquo;s position is used once and the reading is stored against
    the centre of a square: about 500&nbsp;m across inland, and about 140&nbsp;m on the beaches, piers and promenade
    between Sandbanks and Hengistbury Head, where nobody lives. The small seafront squares are only used when the
    position fix is better than {n(M["seafront_max_acc_m"])}&nbsp;m; a fix worse than {n(M["max_acc_m"])}&nbsp;m is refused.
    {n(sq["seafront_grid"])} of the {n(sq["started"])} squares here are seafront squares.</li>
    <li><strong>Verified</strong> means {n(M["inland_need"])} or more readings in an inland square, or {n(M["seafront_need"])}
    in a seafront square. Below that the map shows the square as early days rather than a result.</li>
    <li><strong>Limits on repeats:</strong> one reading per connection per {"minute" if M["rate_s"] == 60 else "%d seconds" % M["rate_s"]}, and a daily cap per square.
    No name, account, IP address or device identifier is stored with a reading. Readings are kept for {n(M["keep_days"])} days.</li>
    <li><strong>Which area a square counts in</strong> is decided by its centre, using the Office for National Statistics
    council boundaries out to the low-water line (December 2024 for Bournemouth, Christchurch and Poole; December 2018 for
    the former towns). Seafront squares always count here. A square whose centre falls just outside every council, in the
    sea, counts here if this is the nearest council and within 400&nbsp;m.</li>
  </ul>

  <h2>What these figures cannot tell you</h2>
  <ul>
    <li><strong>Not a survey of every street.</strong> People test where they choose to, so some areas have many
    readings and others none. Squares with no readings say nothing either way.</li>
    <li><strong>Nothing about any one network.</strong> Every phone&rsquo;s reading goes into its square&rsquo;s median,
    whatever the network, and the mix of networks can differ from square to square. We do not compare or rank networks.</li>
    <li><strong>Speed depends on more than coverage:</strong> the phone, its data plan, how busy the mast is at that
    moment, and walls. That is why indoor and outdoor readings are kept apart above.</li>
    {thin_li}
    <li><strong>Squares straddle boundaries.</strong> A square near a council boundary counts wholly on the side where its
    centre falls.</li>
  </ul>

  <h2>Figures for a specific place or question</h2>
  <p>We do not publish the individual readings as a download. If you are a journalist, a council officer or a researcher
  and need figures for a particular area, time of day or question, <a href="/contact/">ask us</a> and we will share what
  the data can honestly support.</p>

  <p class="src">Boundaries: Office for National Statistics, Local Authority Districts (December 2024 and December 2018),
  Open Government Licence v3.0. Contains OS data &copy; Crown copyright and database right 2024.</p>

  <p class="who">Collected and published by 365 Techies, an IT firm in Bournemouth. Independent &mdash; not affiliated with,
  endorsed by or funded by any mobile network. <a href="/mobile-signal-check/">The public map and the test itself</a>.</p>
</div>
</body>
</html>
"""
    d = os.path.join(BASE, "mobile-signal-check", "data")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(head + body)
    return "mobile-signal-check/data/index.html"


_LASTMOD_RE = _cdre.compile(r'"dateModified":\s*"__LASTMOD__"')

def stamp_lastmod(slug, html):
    """Decide whether this page changed, then stamp the date it genuinely last changed.

    EVERY writer must call this - write_all() and the hand-rolled writers in build_extra
    (portal) alike. webpage() emits a placeholder so that nothing can stamp the BUILD date
    by accident; lastmod_for() had existed for weeks with no caller while every page said
    it changed on whatever day the site was last built.
    Fallback order: last (a change we observed) -> first (the day we first saw the page,
    stable across builds) -> TODAY only for a page never recorded at all. Falling back
    straight to TODAY would re-create the bug for every new page, every day, until it
    changed once.
    """
    note_content(slug, html)
    rec = CONTENT_DATES.get(slug) or {}
    when = rec.get("last") or rec.get("first") or TODAY
    html = _LASTMOD_RE.sub('"dateModified": "%s"' % when, html)
    # A page may also show the date it genuinely last changed ("Last reviewed 12 September 2026"):
    # the token is constant in the hashed content, so it cannot re-stamp a page that did not change.
    if "__LASTMOD_HUMAN__" in html:
        html = html.replace("__LASTMOD_HUMAN__", _human_date(when))
    return html

def _human_date(iso):
    try:
        import datetime as _dt
        d = _dt.date.fromisoformat(iso)
        return "%d %s %d" % (d.day, d.strftime("%B"), d.year)
    except Exception:
        return iso

# 10 Oct 2026: changes made to a finished page, (slug, html) -> html, before its date is decided. A module that needs to
# put something at a fixed place on pages built by other builders adds itself here (techies_one_boxes.py).
PAGE_FILTERS = []
# 12 Nov 2026: light by default, dark for visitors who choose it (light_theme.py). Last filter in spirit: it reads the
# finished page. Its marks are in _VOLATILE so switching the theme on re-dates nothing.
import light_theme as _light
# 13 Nov 2026: the Microsoft Store badge beside every app download button (store_badges.py)
import store_badges as _badges
_VOLATILE.extend(_light.VOLATILE)


def write_all():
    written = []
    for p in PAGES:
        slug = p["slug"]
        schema_json = p["schema"](slug)
        html = page(slug, p["title"], p["desc"], p["og_title"], schema_json, p["content"], og_image=p.get("og_image"), robots=p.get("robots"))
        for _flt in PAGE_FILTERS:
            html = _flt(slug, html)
        html = _badges.add_badges(slug, html)   # after every other filter: some of them add the download boxes
        html = _light.theme_page(slug, html)
        # Decide whether the page changed BEFORE stamping the date, then stamp the date
        # it genuinely last changed. The hash ignores the dateModified value, so this
        # ordering is safe; the old order wrote TODAY into every page on every build.
        html = stamp_lastmod(slug, html)
        html = _light.plain_labels(html)
        d = os.path.join(BASE, slug)
        os.makedirs(d, exist_ok=True)
        fp = os.path.join(d, "index.html")
        with open(fp, "w", encoding="utf-8") as f:
            f.write(html)
        written.append(slug + "/index.html")
    written.append(write_embed_page())
    written.append(write_press_page())
    written.append(write_crowd_press_page())
    save_content_dates()
    return written

if __name__ == "__main__":
    w = write_all()
    print("Wrote %d pages:" % len(w))
    for x in w:
        print("  " + x)
