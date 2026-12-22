# -*- coding: utf-8 -*-
"""Website prices: the one place they live. Every page that quotes them reads them from here.

Owner, 22 Dec 2026: "Put them live". A new website is GBP 495. Revamping an old one is GBP 395 if it's booked by
31 March 2027 and GBP 495 after that. Hosting, changes and Google work are GBP 80 a month. They replace the July prices
(GBP 2,450, GBP 125 a month and GBP 250 a month), which had been typed into about a dozen places.

To change a price: edit it here, rebuild, and commit every page that quotes it: /web-care/, /web-design-hosting/,
/website-rebuild/, /pricing/ and the guides in webdesign_data.py that use this module.

The revamp offer ends twice over. The build drops it after the date, and a script beside the price cards swaps the big
number (data-rv) and hides the offer line (data-rv-only) for anyone looking at an older copy. Sentences use REVAMP_LINE,
"GBP 395 if you book by 31 March 2027 (GBP 495 after that)", which is true on either side of the date.

What goes with the prices: the monthly price is ONLY for websites we built or revamped (owner, 22 Dec 2026: "We're only
doing it on websites that we build", because the changes are made with AI), so never offer to look after somebody else's
site; the work is guaranteed and rankings never are; nothing is "unlimited"; the domain and the Google accounts are the
customer's, the hosting is ours, and they get a full copy of the site if they leave.
"""
import datetime as _dt

NEW = 495
REVAMP = 395
REVAMP_AFTER = 495
MONTHLY = 80
REVAMP_ENDS = _dt.date(2027, 3, 31)
_ENDS_JS = "Date.UTC(2027,2,31,23)"   # midnight at the end of 31 March, UK time: the clocks have gone forward by then
REVAMP_OPEN = _dt.date.today() <= REVAMP_ENDS


def gbp(n):
    return f"&pound;{n:,}"


P_NEW, P_MONTHLY = gbp(NEW), gbp(MONTHLY)
_ENDS = f"{REVAMP_ENDS.day} {REVAMP_ENDS:%B %Y}"

# In a sentence: "revamping an old one is {REVAMP_LINE}".
REVAMP_LINE = (f"{gbp(REVAMP)} if you book by {_ENDS} ({gbp(REVAMP_AFTER)} after that)" if REVAMP_OPEN
               else gbp(REVAMP_AFTER))
# On a button or as the big number, where there's no room for the date.
REVAMP_NOW = (f'<span data-rv="{gbp(REVAMP_AFTER)}">{gbp(REVAMP)}</span>' if REVAMP_OPEN else gbp(REVAMP_AFTER))

CARDS = {
    "revamp": {
        "name": "Revamp your old website",
        "for": "It&rsquo;s out of date, slow, or awkward on a phone",
        "price": REVAMP_NOW, "per": "one-off", "offer": True, "then": True,
        "feats": ["<strong>Up to 10 pages</strong>, redesigned and rebuilt",
                  "Your best words and photos kept, the rest rewritten with you",
                  "Old page addresses forwarded, so Google and saved links still find you",
                  "Quick to load and easy to use on a phone",
                  "Nothing goes live until you&rsquo;re happy with it",
                  "Half to start, half when it goes live"],
        "button": ("Revamp my website", "/contact/?topic=website-rebuild")},
    "new": {
        "name": "A new website",
        "for": "You haven&rsquo;t got one yet, or you&rsquo;re starting again",
        "price": gbp(NEW), "per": "one-off", "then": True,
        "feats": ["<strong>Up to 10 pages</strong>, designed around your business",
                  "The words written with you, using your own photos",
                  "Set up so Google can read it and show it",
                  "Quick to load and easy to use on a phone",
                  "Nothing goes live until you&rsquo;re happy with it",
                  "Half to start, half when it goes live"],
        "button": ("Ask about a new website", "/contact/?topic=website-design")},
    "monthly": {
        "name": "365 Web Care",
        "for": "Comes with every website we build or revamp",
        "price": gbp(MONTHLY), "per": "a month",
        "feats": ["Fast hosting, the padlock (SSL) and a backup every day",
                  "<strong>Up to an hour</strong> of changes a month: just ring or email",
                  "<strong>One improvement</strong> a month: a new page, a better page or a technical fix",
                  "A check on which searches you show up for on Google and Bing",
                  "A report every month in plain English",
                  "30-day rolling: stop whenever you like"],
        "button": ("Ask about Web Care", "/contact/?topic=web-care")},
}

_CSS = """        <style>
          .wpr{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,285px),1fr));gap:1.2rem;margin:0 auto;text-align:left}
          .wpr--2{max-width:820px}
          .wpr__card{display:flex;flex-direction:column;padding:1.6rem 1.5rem;border-radius:18px;background:var(--card,#111b3b);border:1px solid var(--line,#2a3b63)}
          .wpr__card--offer{border:2px solid rgba(0,206,27,.6)}
          .wpr__tag{align-self:flex-start;margin:0 0 .8rem;padding:.25rem .8rem;border-radius:999px;background:var(--green);color:var(--ink-inverse);font-size:.9rem;font-weight:700}
          .wpr__card h3{margin:0;font-size:1.35rem;line-height:1.25}
          .wpr__for{margin:.35rem 0 1rem;color:var(--muted);line-height:1.5}
          .wpr__price{margin:0;font-size:2.7rem;font-weight:800;line-height:1.1;font-variant-numeric:tabular-nums}
          .wpr__price small{font-size:1.05rem;font-weight:500;color:var(--muted)}
          .wpr__when{margin:.35rem 0 0;line-height:1.45}
          .wpr__then{margin:.35rem 0 0;font-weight:700}
          .wpr__card ul{list-style:none;margin:1.2rem 0 1.5rem;padding:1.2rem 0 0;border-top:1px solid var(--line,#2a3b63);display:grid;gap:.65rem;line-height:1.5}
          .wpr__card li{position:relative;padding-left:1.7rem}
          .wpr__card li::before{content:"";position:absolute;left:.15rem;top:.42em;width:.72rem;height:.38rem;border:solid var(--green);border-width:0 0 2.5px 2.5px;transform:rotate(-45deg)}
          .wpr__card .button{margin-top:auto;text-align:center;justify-content:center}
        </style>
"""

_END = (f"""        <script>document.addEventListener('DOMContentLoaded',function(){{if(Date.now()<{_ENDS_JS})return;document.querySelectorAll('[data-rv]').forEach(function(e){{e.innerHTML=e.getAttribute('data-rv')}});document.querySelectorAll('[data-rv-only]').forEach(function(e){{e.style.display='none'}})}});</script>
""" if REVAMP_OPEN else "")


def cards(*keys):
    """The price cards, for inside a section's .wrap. Whoever sees a one-off price sees the monthly one with it."""
    out = []
    for k in keys:
        c = CARDS[k]
        offer = REVAMP_OPEN and c.get("offer")
        tag = f'            <p class="wpr__tag" data-rv-only>Offer until {_ENDS}</p>\n' if offer else ""
        when = (f'            <p class="wpr__when" data-rv-only>if you book by {_ENDS}. It&rsquo;s {gbp(REVAMP_AFTER)} after that.</p>\n'
                if offer else "")
        then = (f'            <p class="wpr__then">Then {gbp(MONTHLY)} a month once it&rsquo;s live</p>\n'
                if c.get("then") else "")
        feats = "\n".join(f"              <li>{f}</li>" for f in c["feats"])
        style = "primary" if c.get("offer") or len(keys) == 1 else "secondary"
        out.append(f"""          <div class="wpr__card{' wpr__card--offer' if offer else ''}" data-reveal>
{tag}            <h3>{c["name"]}</h3>
            <p class="wpr__for">{c["for"]}</p>
            <p class="wpr__price">{c["price"]} <small>{c["per"]}</small></p>
{when}{then}            <ul>
{feats}
            </ul>
            <a class="button {style}" href="{c["button"][1]}">{c["button"][0]}</a>
          </div>""")
    return (_CSS + f'        <div class="wpr{" wpr--2" if len(keys) == 2 else ""}">\n' + "\n".join(out)
            + "\n        </div>\n" + (_END if "revamp" in keys else ""))


def offers(*keys):
    """The same prices as schema.org Offers."""
    revamp = {"@type": "Offer", "name": "Website revamp", "priceCurrency": "GBP",
              "price": str(REVAMP if REVAMP_OPEN else REVAMP_AFTER),
              "description": "One-off price to redesign and rebuild an existing website of up to 10 pages, with the old "
                             "page addresses forwarded to the new ones."}
    if REVAMP_OPEN:
        revamp["priceValidUntil"] = REVAMP_ENDS.isoformat()
    every = {
        "revamp": revamp,
        "new": {"@type": "Offer", "name": "New website", "price": str(NEW), "priceCurrency": "GBP",
                "description": "One-off price for a new website of up to 10 pages."},
        "monthly": {"@type": "Offer", "name": "365 Web Care", "price": str(MONTHLY), "priceCurrency": "GBP",
                    "description": "For a website we built or revamped: monthly hosting, daily backups, up to an hour of "
                                   "changes, one improvement and a plain-English report. 30-day rolling.",
                    "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(MONTHLY),
                                           "priceCurrency": "GBP", "unitCode": "MON", "billingIncrement": 1}},
    }
    return [every[k] for k in keys]
