# -*- coding: utf-8 -*-
"""Lays out the joined-up town pages, and looks after the addresses that went (24 Dec 2026).

The words are in town_words.py, written by hand. This file turns one entry into a page, in the layout the owner approved for
Wimborne. build_local.py and build_extra.repair_pages() call build() for each town and fall back to their old layout when it
says False, so the go number in town_words.py decides everything.

    python town_pages.py           says what is live, and what is left to tidy
    python town_pages.py --tidy    once per go: writes the redirects into .htaccess, deletes the folders of the pages that went
                                   and takes their rows out of content_dates.json. Then rebuild as usual.

A normal build never writes .htaccess. It stops (ready(), below) if a page went without its redirect.
Prices on these pages are the ones on /remote-support/, the plan pages and /how-we-price/. If one changes, change it here too.
"""
import json
import os
import re
import sys

import town_words as TW

BASE = os.path.dirname(os.path.abspath(__file__))
TEL = "tel:+441202775566"

# ------------------------------------------------------------------------------------------------ short names in the words
# the official pages the local facts come from
SCHEMES = {
    "lib": "https://www.dorsetcouncil.gov.uk/libraries-history-culture/libraries/library-clubs/-/ddl_display/ddl/%s/432975/maximized",
    "tip": "https://www.dorsetcouncil.gov.uk/bins-recycling-and-litter/recycling-centres-and-banks/find-a-recycling-centre-or-recycling-bank/-/ddl_display/ddl/%s/274698/maximized",
    "flood": "https://check-for-flooding.service.gov.uk/target-area/%s",
}
NAMED = {
    "@openreach": "https://www.ispreview.co.uk/index.php/2026/12/openreach-detail-plan-for-post-jan-2027-uk-broadband-and-analogue-phone-migrations.html",
    "@techbuddies": "https://www.bcpcouncil.gov.uk/libraries/library-services/additional-services-help-using-computers",
    "@fakepolice": "https://www.hellorayo.co.uk/greatest-hits/south-coast/news/courier-fraud-warning-dorset-elderly-targeted",
    "@gigabit": "https://www.dorsetcouncil.gov.uk/w/project-gigabit",
    "@bcptips": "https://www.dorsetcouncil.gov.uk/bins-recycling-and-litter/recycling-centres-and-banks/bournemouth-poole-christchurch-and-somerley-recycling-centres",
}
ICONS = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "signal": '<path d="M4 20v-3M9 20v-7M14 20V9M19 20V4"/>',
    "health": '<path d="M3 12h4l2.5-6 4 12 2.5-6h5"/>',
    "water": '<path d="M2 7c2 0 2 1.5 4 1.5S8 7 10 7s2 1.5 4 1.5S16 7 18 7s2 1.5 4 1.5"/><path d="M2 12.5c2 0 2 1.5 4 1.5s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5"/><path d="M2 18c2 0 2 1.5 4 1.5S8 18 10 18s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
    "recycle": '<path d="M21 3v6h-6"/><path d="M3 12a9 9 0 0 1 15-6.7L21 9"/><path d="M3 21v-6h6"/><path d="M21 12a9 9 0 0 1-15 6.7L3 15"/>',
    "bank": '<path d="M3 10 12 4l9 6"/><path d="M5 10v8M10 10v8M14 10v8M19 10v8"/><path d="M3 21h18"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.7 9a1 1 0 0 1-.6 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1z"/><path d="M12 8.5v4M12 15.5h.01"/>',
    "tools": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
    "fast": '<path d="M12 14l4-4"/><path d="M3.5 18a9 9 0 1 1 17 0"/>',
}

# ----------------------------------------------------------------------------------------------- the parts every town shares
# colour, icon, title, line, tag, where it goes
TILES = [
    ("hp-c-fix", "wrench", "Fix it today, remotely", "We connect to your Windows PC and sort it", "USUALLY &pound;60, AGREED FIRST", "/remote-support/"),
    ("hp-c-care", "laptop", "Collect it and mend it", "Picked up from your door, quoted before any work", "FREE COLLECTION", "/book-a-collection/"),
    ("hp-c-biz", "calendar", "Looked after every month", "Unlimited remote help and a full service every six weeks", "&pound;18.25 A MONTH", "/home-it-support-plans/"),
    ("hp-c-buy", "briefcase", "IT for your business", "One number for your staff to ring", "FROM &pound;24.38 A MONTH", "/business-it-support-plans/"),
]
QUICK = [("alert", "Been scammed?", "/ive-been-scammed-what-to-do/"), ("gauge", "Not sure what&rsquo;s wrong?", "/computer-fault-checker/"),
         ("cloud", "Lost files?", "/data-recovery/")]
WAYS = [
    ("Over the internet", "For [slow computers](/slow-computer-repair/), [pop-ups](/virus-removal/), email and Windows errors. You watch us work on your own screen, and it's often done the same day."),
    ("Collected from your door", "For [dead laptops](/laptop-repair/), cracked screens and [failing drives](/hard-drive-upgrade/). Collection and return are free, and if we can't fix it you pay nothing."),
    ("At your home or business", "For Wi-Fi, printers and new computers. You know the price before we come, and we ring when we're on our way."),
]
COST = "You hear what's wrong and what it will cost before we do anything you'd pay for. If a repair isn't worth doing, we say so."
FAQ_NAMED = {
    "safe": ("Is it safe to let you connect to my computer?",
             "Yes. We ring you first, you watch everything on your own screen, and our access ends when the session does. "
             "If anyone rings out of the blue and asks to connect, hang up. You can always check it's really us on 01202 775566."),
    "apple": ("Do you repair Macs, iPhones or iPads?",
              "No. We work on Windows computers, and Android phones and tablets. If you ring about an Apple device "
              "we'll say so straight away, so you can find the right person."),
}
CSS = ('<style>main .section-title{text-wrap:balance}.town-now .tile-grid{grid-template-columns:repeat(2,minmax(0,1fr))}'
       '.town-now .tile:last-child:nth-child(odd){grid-column:1/-1}.town-now .tile p{max-width:46rem;line-height:1.6}'
       '.town-now .tile p+p{margin-top:.7rem}.town-now .tile a,.town-fix li a{color:var(--cyan);text-decoration:underline;text-underline-offset:2px}'
       '.town-now .w-src{font-size:.86rem;opacity:.85}@media(max-width:760px){.town-now .tile-grid{grid-template-columns:1fr}}</style>')
_LINE = '<span class="title-underline title-underline--center"></span>'


# ------------------------------------------------------------------------------------------------ from the words to the page
def plain(s):
    """Straight quotes, pounds and ampersands in, safe page text out."""
    s = re.sub(r"&(?![a-z]+;|#\d+;)", "&amp;", s)
    s = s.replace("'", "&rsquo;").replace("\u2019", "&rsquo;").replace("\u00a3", "&pound;")
    s = re.sub(r"(\d) (Mbps|GB)\b", r"\1&nbsp;\2", s)
    return s.replace("01202 775566", "01202&nbsp;775566").replace("01305 221048", "01305&nbsp;221048")


def _link(m):
    words, url = m.group(1), m.group(2)
    if url in NAMED:
        url = NAMED[url]
    elif url.split(":", 1)[0] in SCHEMES:
        kind, key = url.split(":", 1)
        url = SCHEMES[kind] % key
    outside = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return '<a href="%s"%s>%s</a>' % (url.replace("&", "&amp;"), outside, plain(words))


def md(s):
    """[words](/address/) and **bold**."""
    out, last = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\(([^)\s]+)\)", s):
        out += [plain(s[last:m.start()]), _link(m)]
        last = m.end()
    out.append(plain(s[last:]))
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", "".join(out))


def _icon(name):
    return ('<svg class="tile__ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % ICONS[name])


def live_cards(t, today):
    """A card ending "until:YYYY-MM-DD" drops off after that day, so no old figure is ever left up."""
    out = []
    for card in t["cards"]:
        end = [p[6:] for p in card if p.startswith("until:")]
        if not end or today <= end[0]:
            out.append([p for p in card if not p.startswith("until:")])
    return out


def _head(eyebrow, h, lede="", style=""):
    return (f'        <div class="section-head">\n          <p class="eyebrow eyebrow--center mono" data-reveal>{eyebrow}</p>\n'
            f'          <h2 class="section-title section-title--center"{style} data-title>{plain(h)}{_LINE}</h2>\n'
            + (f'          <p class="lede lede--center" data-reveal>{md(lede)}</p>\n' if lede else "") + '        </div>')


def _hero(t, bp):
    name = plain(t["name"])
    parent = ("Computer Repairs", "/computer-repairs/") if t["slug"].startswith("computer-repair") else ("IT Support Dorset", "/it-support-dorset/")
    tiles = "\n".join(
        f'            <a class="hp-intent {c}" href="{href}"><span class="hp-ico">{bp._dh_ico(i)}</span><span class="hp-intent__t">{h}</span>'
        f'<span class="hp-intent__d">{d}</span><span class="hp-intent__p">{p}</span></a>' for c, i, h, d, p, href in TILES)
    quick = "\n".join(f'        <a href="{href}">{bp._dh_ico(i)}{h}</a>' for i, h, href in QUICK)
    return f'''    <section class="page-hero dh dh-hero" aria-label="Introduction">
      <div class="dh-hero__grid">
        <div>
          <nav class="breadcrumb" aria-label="Breadcrumb">{bp.bc_sub(*parent, name)}</nav>
          <p class="eyebrow mono">{plain(t["eyebrow"])}</p>
          <h1>{plain(t["h1"][0])} <em class="grad grad--cyan">{plain(t["h1"][1])}</em></h1>
          <p class="lede">{md(t["lede"])}</p>
          <div class="page-hero__cta">
            <a href="{TEL}" class="button primary button--lg">Call 01202&nbsp;775566</a>
            <a href="/book-a-collection/" class="button secondary button--lg">Book a free collection</a>
          </div>
          <a class="dh-rating" href="https://www.google.com/maps/place/?q=place_id:ChIJlTb8YRuic0gRCRczduB8OFI" target="_blank" rel="noopener"><span><span aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> <strong>Rated 4.9 on Google</strong></span><span>Family-run since 1995 &middot; no fix, no fee</span></a>
          <p class="page-hero__byline mono"><span class="page-hero__byline-by">By the </span><a href="/meet-the-team/">365 Techies team</a> &middot; Reviewed __LASTMOD_HUMAN__</p>
        </div>
        <nav class="hp-intents" aria-label="What would you like to do?">
          <p class="hp-intents__q">What would you like to do?</p>
          <div class="hp-intents__grid">
{tiles}
          </div>
        </nav>
      </div>
      <div class="dh-quick">
        <span>Also:</span>
{quick}
      </div>
    </section>'''


def _cards(items):
    return "\n".join(f"          <li><h3>{plain(h)}</h3><p>{md(p)}</p></li>" for h, p in items)


def _ways(t):
    return f'''    <section class="section town-fix" aria-label="How we help in {plain(t["name"])}">
      {CSS}
      <div class="wrap">
{_head("HOW IT WORKS HERE", t.get("ways_h", "We come to you"), t["where"])}
        <ul class="security-grid" data-stagger>
{_cards(t.get("ways", WAYS))}
        </ul>
      </div>
    </section>'''


def _fixes(t):
    f = t.get("fixes")
    return "" if not f else f'''    <section class="section town-fix" aria-label="{plain(f["h"])}">
      <div class="wrap">
{_head(plain(f["eyebrow"]), f["h"], f["lede"])}
        <ul class="security-grid" data-stagger>
{_cards(f["items"])}
        </ul>
      </div>
    </section>'''


def _prices(t, ident):
    return f'''    <section class="dh dh-sec section--alt" aria-labelledby="{ident}-prices">
      <div class="dh-in dh-buy">
        <div>
          <p class="dh-kicker">Prices</p>
          <h2 class="dh-h2" id="{ident}-prices">What it costs</h2>
          <p class="dh-lede">{md(t.get("cost", COST))}</p>
          <ul class="dh-ticks">
            <li>No fix, no fee</li>
            <li>12-month warranty on repairs</li>
            <li>No call-out fee</li>
            <li>No VAT to add</li>
          </ul>
          <p class="dh-lede"><strong>Not sure what&rsquo;s wrong?</strong> Text a photo of it to <a class="dh-link" href="sms:+447520615332">07520&nbsp;615332</a>.</p>
          <div class="dh-buy__cta"><a class="button secondary" href="/how-we-price/">How we work out a price</a></div>
        </div>
        <ul class="dh-machines" style="margin-top:0">
          <li><a href="/computer-repairs/"><b>Finding the fault</b><small>And telling you what it will cost to put right</small><em>Free</em></a></li>
          <li><a href="/book-a-collection/"><b>Collection and return</b><small>{plain(t["door"])}</small><em>Free</em></a></li>
          <li><a href="/remote-support/"><b>Fixed over the internet</b><small>Priced on the job and agreed before we start</small><em>&pound;60<span>USUALLY</span></em></a></li>
          <li><a href="/laptop-screen-repair/"><b>Screens, drives and other parts</b><small>Priced for your exact model</small><em>Quoted<span>FIRST</span></em></a></li>
          <li><a href="/home-it-support-plans/"><b>Home plan, per person and computer</b><small>Unlimited remote help and a full service every six weeks</small><em>&pound;18.25<span>A MONTH</span></em></a></li>
        </ul>
      </div>
    </section>'''


def _now(t, ident, today):
    cards = []
    for ic, h, *ps in live_cards(t, today):
        body = "\n".join(f'            <p class="w-src">{md(p[1:])}</p>' if p.startswith("~") else f"            <p>{md(p)}</p>" for p in ps)
        cards.append(f'          <div class="tile">\n            {_icon(ic)}\n            <h3>{plain(h)}</h3>\n{body}\n          </div>')
    return f'''    <section class="section town-now" id="{ident}-now" aria-label="Worth knowing in {plain(t["name"])}">
      <div class="wrap">
{_head("LOCAL KNOW-HOW", t.get("now_h", "Useful if you live in " + t["name"]))}
        <div class="tile-grid" data-stagger>
{chr(10).join(cards)}
        </div>
      </div>
    </section>'''


def _business(t):
    b = t["biz"]
    paras = "\n".join(f"          <p>{md(p)}</p>" for p in b["p"])
    items = "\n".join(f"          <li>{plain(x)}</li>" for x in b["list"])
    return f'''    <section class="section section--alt" aria-label="{plain(b["h"])}">
      <div class="wrap split-2">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">FOR BUSINESSES</p>
          <h2 class="section-title" data-title>{plain(b["h"])}<span class="title-underline"></span></h2>
{paras}
          <p>Plans start at &pound;24.38 a month per person, per computer, month to month. The bigger plans add backup checks, visits and setting up new starters. <a href="/business-it-support-plans/">Compare the business plans</a>, or hand over the lot with <a href="/managed-it-support/">managed IT support</a>.</p>
        </div>
        <ul class="checklist" data-stagger>
{items}
        </ul>
      </div>
    </section>'''


def _proof(t):
    if not t.get("proof"):
        return ""
    eyebrow, h, body = t["proof"]
    return f'''    <section class="section" aria-label="{plain(h)}">
      <div class="wrap">
        <div class="prose" data-reveal>
          <p class="eyebrow mono">{plain(eyebrow)}</p>
          <h2 class="section-title" data-title>{plain(h)}<span class="title-underline"></span></h2>
          {body}
        </div>
      </div>
    </section>'''


def _questions(t):
    rows = "\n".join(f'''        <details class="faq" data-reveal>
          <summary>{plain(q)}<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__ans"><p>{md(a)}</p></div>
        </details>''' for q, a in (FAQ_NAMED[x] if isinstance(x, str) else x for x in t["faqs"]))
    return f'''    <section class="faq-section section--alt" id="faq" aria-label="Frequently asked questions">
      <div class="wrap">
        <p class="eyebrow eyebrow--center mono" data-reveal>GOOD QUESTIONS</p>
        <h2 class="section-title section-title--center" data-title>Before you ring{_LINE}</h2>
        <div class="faq-wrap">
{rows}
        </div>
      </div>
    </section>'''


def _nearby(t):
    rows = "\n".join(f'          <li><a href="{url}">{plain(label)}</a></li>' for url, label in t["near"])
    return f'''    <section class="section" aria-label="Nearby areas">
      <div class="wrap">
{_head("NEARBY", t.get("near_h", "Not quite in " + t.get("short", t["name"]) + "?"))}
        <ul class="areas-grid" data-stagger>
{rows}
          <li><a href="/areas-covered/">All the areas we cover</a></li>
        </ul>
      </div>
    </section>'''


def content(t, bp):
    from reviews_data import pick
    ident = re.sub(r"[^a-z]+", "-", t["name"].lower()).strip("-")
    reviews = bp.reviews_block(pick(*t["reviews"]))
    reviews = re.sub(r'\s*<p class="reviews__badge mono".*?</p>', "", reviews, count=1)   # the heading above it already says 4.9 on Google
    return "\n\n".join(x for x in (
        _hero(t, bp), _ways(t), _fixes(t), _prices(t, ident), _now(t, ident, bp.TODAY), _business(t), _proof(t), reviews,
        _questions(t), _nearby(t),
        bp.cta(plain(t["cta"][0]), md(t["cta"][1]), primary=("Call 01202&nbsp;775566", TEL), secondary=("Book a free collection", "/book-a-collection/")),
    ) if x)


def _places(t):
    """The town, then the places whose own pages were folded into this one."""
    town = {"@type": "City", "name": t["name"], "containedInPlace": {"@type": "AdministrativeArea", "name": "Dorset"}}
    others = []
    for old, (new, _go) in TW.FOLDED.items():
        place = re.sub(r"^(it-support|computer-repair)-", "", old).replace("-", " ").title()
        if new == t["slug"] and TW.gone(old) and place != t["name"] and place not in others:
            others.append(place)
    return [town] + [{"@type": "Place", "name": p} for p in others] if others else town


def _schema(t, bp, coords):
    repair = t["slug"].startswith("computer-repair")
    h1 = " ".join(t["h1"]).strip()

    def schema(s):
        svc = bp.service(s, h1, t["service"], ["Computer repair", "IT support"], area=_places(t))
        if repair:
            svc["offers"] = {"@type": "Offer", "priceCurrency": "GBP", "availability": "https://schema.org/InStock",
                             "description": "Free diagnosis, then a clear fixed quote. No call-out fee, no-fix-no-fee, and a 12-month warranty on every repair. Free local collection across Dorset."}
        parent = ("Computer Repairs", "computer-repairs") if repair else ("IT Support Dorset", "it-support-dorset")
        nodes = [bp.crumb_sub(s, *parent, t["name"]), bp.webpage(s, h1, t["desc"]), svc]
        if coords:
            nodes.append({"@type": "Place", "@id": f"{bp.SITE}/{s}/#place", "name": t["name"],
                          "geo": {"@type": "GeoCoordinates", "latitude": coords[0], "longitude": coords[1]}})
        return bp.graph(nodes)     # no FAQPage: Google shows those for health and government sites only (build_local.make_local)
    return schema


def build(slug, coords):
    """Adds the joined-up page for this address. False: it isn't joined up yet, so the caller builds it the old way."""
    import build_pages as bp
    t = TW.words(slug)
    if not t:
        if TW.also(slug, "desc"):       # it took in a neighbour, so its description names it
            bp.SNIPPETS[slug] = {**bp.SNIPPETS.get(slug, {}), "desc": TW.also(slug, "desc")}
        return False
    for old in (bp.SNIPPETS, bp.LOCAL_HERO_TILES, bp.OTHER_HERO_TILES):    # settings for the old layout would overwrite these words
        old.pop(slug, None)
    bp.add(slug=slug, title=t["title"], desc=t["desc"], og_title=t["title"].split(" | ")[0] + " | 365 Techies",
           schema=_schema(t, bp, coords), content=content(t, bp))
    return True


# ------------------------------------------------------------------------------------------------ lists of places, for the hubs
def chips(places, words):
    """The links in a list of places, one link a page: [(place, its own page)]. Places whose pages were joined up share a link.
    The height keeps a row of cards even when one of them names three places."""
    pages = {}
    for place, slug in places:
        pages.setdefault(TW.now(slug), []).append(place)
    names = lambda p: p[0] if len(p) == 1 else ", ".join(p[:-1]) + " &amp; " + p[-1]
    return "\n".join(f'          <li><a href="/{slug}/" style="height:100%">{words} {names(p)}</a></li>' for slug, p in pages.items())


# --------------------------------------------------------------------------------------------- the addresses that went
START = "# --- Town pages joined up, 24 Dec 2026. Written by town_pages.py --tidy from town_words.py: change it there, not here ---"
END = "# --- end of town pages joined up ---"
_HREF = re.compile(r'(href="(?:https://365techies\.co\.uk)?/)([a-z0-9-]+)(?=/?["#?])')


def direct(slug, html):
    """Page filter. A link to a page that went is sent straight to the page that covers it now, and named so its source gets fixed."""
    def fix(m):
        if not TW.gone(m.group(2)):
            return m.group(0)
        print(f"  LINK TO FIX: /{slug}/ links to /{m.group(2)}/, which was joined up. Sent to /{TW.now(m.group(2))}/ instead.")
        return m.group(1) + TW.now(m.group(2))
    return _HREF.sub(fix, html)


def rules():
    """The .htaccess lines: one per page that takes visitors in. Old WordPress addresses go straight to the final page too."""
    def group(pairs):
        out = {}
        for old, new in pairs:
            assert re.fullmatch(r"[a-z0-9-]+", old) and re.fullmatch(r"[a-z0-9-]+", new), (old, new)
            out.setdefault(new, []).append(old)
        return out
    lines = [START,
             "# Pages that shared most of their wording became one page a town. Keep these for good: the old addresses still have",
             "# links and Google history."]
    for new, olds in group((o, n) for o, (n, _go) in TW.FOLDED.items() if TW.gone(o)).items():
        lines.append(f"RewriteRule ^({'|'.join(olds)})/?$ /{new}/ [R=301,L]")
    lines.append('# The old WordPress addresses, "computer-repair-near-me-service-support-TOWN", straight to the page for that town.')
    same, moved = [], []
    for name in TW.OLD_NAMES:
        repair = "computer-repair-" + name.replace("-minster", "")
        (same if TW.now(repair) == "computer-repair-" + name else moved).append((name, TW.now(repair)))
    if same:
        lines.append(f"RewriteRule ^computer-repair-near-me-service-support-({'|'.join(n for n, _t in same)})/?$ /computer-repair-$1/ [R=301,L]")
    for new, olds in group(moved).items():
        lines.append(f"RewriteRule ^computer-repair-near-me-service-support-({'|'.join(olds)})/?$ /{new}/ [R=301,L]")
    return lines + [END]


def _read(name):
    with open(os.path.join(BASE, name), "rb") as f:
        raw = f.read().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" in raw


def _write(name, text, crlf):
    data = (text.replace("\n", "\r\n") if crlf else text).encode("utf-8")     # encoded first: a bad character must not empty the file
    with open(os.path.join(BASE, name), "wb") as f:
        f.write(data)


def problems():
    """What is out of step with town_words.GO: redirects, old folders, old dates."""
    gone, bad = [s for s in TW.FOLDED if TW.gone(s)], []
    access, _ = _read(".htaccess")
    if "\n".join(rules()) not in access:
        bad.append("the redirects in .htaccess are not the ones for this go")
    for m in re.finditer(r"^RewriteRule\s+\S+\s+/([a-z0-9-]+)/\s", access, re.M):
        if TW.gone(m.group(1)):
            bad.append(f"a redirect in .htaccess still points at /{m.group(1)}/, which went: send it to /{TW.now(m.group(1))}/")
    bad += [f"/{s}/ went, but its folder is still here" for s in gone if os.path.exists(os.path.join(BASE, s))]
    dates = json.loads(_read("content_dates.json")[0])
    bad += [f"/{s}/ went, but content_dates.json still has a row for it" for s in gone if s in dates]
    return bad


def ready():
    """Called at the start of a build: no page may go without its redirect."""
    bad = problems()
    if bad:
        raise SystemExit("\nTOWN PAGES (go %d) are not tidy, so nothing was built:\n  - %s\nRun:  python town_pages.py --tidy\n" % (TW.GO, "\n  - ".join(bad)))


def tidy():
    text, crlf = _read(".htaccess")
    block = "\n".join(rules())
    if START in text:
        text = text[:text.index(START)] + block + text[text.index(END) + len(END):]
    else:       # the first time: it takes the place of the two lines that sent the old WordPress town addresses to the repair pages
        old = re.compile(r'^# --- Town pages: old "computer-repair-near-me-service-support-TOWN".*\n'
                         r'RewriteRule \^computer-repair-near-me-service-support-\(.*\n'
                         r'RewriteRule \^computer-repair-near-me-service-support-wimborne-minster.*$', re.M)
        assert len(old.findall(text)) == 1, "the old town redirects are not where they were: look at .htaccess before going on"
        text = old.sub(lambda _m: block, text)
    _write(".htaccess", text, crlf)
    print("  .htaccess: redirects written for go", TW.GO)

    went = []
    for s in (s for s in TW.FOLDED if TW.gone(s)):
        d = os.path.join(BASE, s)
        if os.path.isdir(d):
            assert os.listdir(d) == ["index.html"], f"/{s}/ holds more than its page: {os.listdir(d)}. Look before deleting it."
            os.remove(os.path.join(d, "index.html"))
            os.rmdir(d)
            went.append(s)
    print("  folders deleted:", len(went))

    dates_text, crlf = _read("content_dates.json")
    dates = json.loads(dates_text)
    drop = [s for s in dates if TW.gone(s)]
    if drop:
        for s in drop:
            del dates[s]
        _write("content_dates.json", json.dumps(dates, indent=1, sort_keys=True, ensure_ascii="\\u" in dates_text) + ("\n" if dates_text.endswith("\n") else ""), crlf)
    print("  rows taken out of content_dates.json:", len(drop))


def unused():
    """Settings for the old layout that nothing reads any more at this go."""
    import guide_pics
    import local_tiles_data
    import other_tiles_data
    import snippets_data
    done = {s for s in TW.FOLDED if TW.gone(s)} | {t["slug"] for t in TW.joined()}
    for where, table in (("snippets_data.py", snippets_data.SNIPPETS), ("local_tiles_data.py", local_tiles_data.LOCAL_HERO_TILES),
                         ("other_tiles_data.py", other_tiles_data.OTHER_HERO_TILES), ("guide_pics.py", guide_pics.GUIDES)):
        left = sorted(done & set(table))
        if left:
            print(f"  not used any more, can be deleted from {where}: {', '.join(left)}")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    gone = [s for s in TW.FOLDED if TW.gone(s)]
    print(f"Go {TW.GO}: {len(TW.joined())} towns joined up, {len(gone)} pages folded into others.")
    if "--tidy" in sys.argv:
        tidy()
    left = problems()
    print("Still to do:\n  - " + "\n  - ".join(left) if left else "Redirects, folders and dates all match. Now:  python build_blog.py")
    if not left:
        unused()
