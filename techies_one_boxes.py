"""Techies One Mail on the email fix pages (10 Oct 2026). Owner: "put this techies one mail on all the email pages ...
the ones you've said that it's a fix".

Which pages, and what each box says, come from the 10 Oct audit of all 102 email pages (D:\\claude\\seo-research\\
t1-email-fit-2026-10-10: six judges + a sceptic, against what the app can really do): the straight fixes (BT, Sky,
Plusnet email that won't go into the new Outlook; moving Plusnet email to Gmail) and the new-Outlook pages where it is an
honest alternative. Left out on purpose:
  - /new-outlook-blank-screen/: Techies One draws its window with the same Edge engine as the new Outlook, so a graphics
    fault that blanks one could blank the other;
  - every Virgin Media page: 365 PC Manager and the Email Mover add-on already do that move, signed and with no app
    password - a second app for the same job would confuse people (6 Dec 2026, owner: the Virgin pages' Outlook card
    now names Techies One as the program to READ email in afterwards - virgin_launch.VM_OUTLOOK - still not as a mover);
  - phone, Mac, account, server, business-admin and scam-emergency pages: it can't help there, or it would look
    opportunistic.

The box goes straight after "Fix it with me" (#fixflow): the visitor tries the fix first, then sees the other way. The
download link and version come from downloads/t1/version.json, so a release needs only a rebuild; the version span and
the installer's name are volatile in the content hash (build_pages._VOLATILE), so a new release re-dates nothing.
Download clicks are counted by the visitors beacon as /~dl/t1/ (build_pages), shown on the portal's installs card.
"""
import json
import os
import re

import build_pages as bp
import yt_watch   # 19 Oct 2026: the Techies One film on YouTube, under each 9-second clip

FIX, ALT = "fix", "alt"

# slug: (kind, heading, what it does for this visitor, what they must know)
PAGES = {
    "btinternet-email-wont-add-to-new-outlook": (FIX, "Rather skip the new Outlook?",
        "Our free Techies One Mail for Windows PCs has BT&rsquo;s settings built in and uses your normal BT email password.",
        "If you&rsquo;ve left BT broadband and your mailbox has dropped to BT Basic, it only works on bt.com: no email program "
        "can open it, Techies One included."),
    "cant-send-btinternet-email-new-outlook": (FIX, "Rather skip the new Outlook?",
        "Our free Techies One Mail for Windows PCs already has BT&rsquo;s sending settings built in and uses your normal BT "
        "email password.",
        "Use your BT email password, not your broadband PIN. BT Basic email (kept after leaving BT broadband) only works on "
        "bt.com, so no email program can send from it, Techies One included."),
    "sky-email-wont-add-to-new-outlook": (FIX, "Rather skip the new Outlook?",
        "Our free Techies One Mail for Windows PCs sets up Sky email for you with your normal Sky iD password.",
        "Changed your Sky iD password lately? Use &ldquo;Unlock your emails&rdquo; on sky.com first: until then every email "
        "program is refused, Techies One included."),
    "plusnet-email-wont-add-to-new-outlook": (FIX, "Rather skip the new Outlook?",
        "Our free Techies One Mail for Windows PCs has Plusnet&rsquo;s settings built in, and if you move to Gmail it can "
        "copy your Plusnet email across too.",
        "It reads your email from Plusnet&rsquo;s server (IMAP), not POP. Older force9 and free-online addresses may need "
        "their settings typed in. If a Plusnet mailbox closes or lapses, no program can reach it, so copy what you want "
        "to keep first."),
    "move-plusnet-email-to-gmail": (FIX, "Copy your Plusnet email to Gmail yourself, free",
        "On a Windows PC, our free Techies One Mail can copy all your Plusnet email into Gmail, folder by folder, and it "
        "never deletes anything.",
        "Gmail needs a Google app password, which needs 2-Step Verification switching on first. A big mailbox can take a "
        "few days, because Gmail only accepts about 500 MB a day; it carries on by itself. Do it while your Plusnet "
        "mailbox still works, and remember to tell people your new Gmail address."),
    # 11 Oct 2026, the international email pages (seo_wave14_data.py). Techies One Mail reads by IMAP only: eir publishes
    # POP only, so the eir box is honest that it depends on eir's unpublished IMAP connection.
    "eircom-email-price-increase": (FIX, "Copy every folder with our free app",
        "On a Windows PC, our free Techies One Mail can copy your whole eircom.net mailbox into Gmail, folder by folder and "
        "Sent items included, without moving anything into the Inbox first. It never deletes anything.",
        "It connects by IMAP, which eir does not publish: third-party settings sites list webmail.eircom.net on port 993. "
        "If it won&rsquo;t connect, use the POP route above. Gmail needs a Google app password, which needs 2-Step "
        "Verification switching on first, and it accepts about 500 MB a day, so a big mailbox carries on over a few days."),
    "comcast-email-moving-to-yahoo": (FIX, "Rather skip Outlook? Use our free app",
        "On a Windows PC, our free Techies One Mail can read your comcast.net email on Yahoo alongside your other addresses "
        "in one window. If you decide to leave, it can copy the whole mailbox into Gmail, folder by folder.",
        "Type in Yahoo&rsquo;s settings (imap.mail.yahoo.com, port 993; smtp.mail.yahoo.com, port 587) and use a Yahoo app "
        "password. Moving into Gmail needs a Google app password, which needs 2-Step Verification switching on first."),
    "new-outlook-not-syncing": (ALT, "Fed up with the new Outlook?",
        "Our free Techies One Mail is a simpler email program for Windows PCs. It won&rsquo;t fix Outlook, but it can take "
        "its place for your email.",
        "Keep Outlook if you need it for work. Gmail, Yahoo, AOL and Virgin Media need an app password. Hotmail and "
        "Outlook.com sign in on Microsoft&rsquo;s own page, which may call the app &ldquo;unverified&rdquo; while we finish "
        "Microsoft&rsquo;s checks. A work Microsoft 365 address may need your IT person to approve it."),
    "new-outlook-only-showing-recent-emails": (ALT, "Rather not fight the new Outlook?",
        "Our free Techies One Mail reads your email straight from your provider, and its search looks through old "
        "messages too.",
        "It shows email that&rsquo;s still on your provider&rsquo;s server: it can&rsquo;t open old .pst archive files. A "
        "work Microsoft 365 address may need your IT person to approve it."),
    "new-outlook-no-send-receive-button": (ALT, "Rather not wrestle with the new Outlook?",
        "Our free Techies One Mail is a simpler email program for Windows PCs that works with BT, Sky, Plusnet, Gmail, "
        "Hotmail and more.",
        "Gmail, Yahoo, AOL and Virgin Media need an app password. Hotmail and Outlook.com sign in on Microsoft&rsquo;s own "
        "page, which may call the app &ldquo;unverified&rdquo; while we finish Microsoft&rsquo;s checks. Not for anyone who "
        "needs Outlook&rsquo;s add-ins or shared mailboxes."),
    "new-outlook-emails-stuck-in-drafts": (ALT, "Rather not use the new Outlook?",
        "Our free Techies One Mail for Windows PCs sends straight from your PC to your email provider.",
        "It doesn&rsquo;t repair the new Outlook. An attachment that&rsquo;s too big, or a wrong address, fails in any "
        "email program. Gmail, Yahoo, AOL and Virgin Media need an app password."),
}

# 12 Oct 2026 (owner: "go ahead and do everything"): the Windows Live Mail symptom page (mail_pages_data.py)
PAGES["windows-live-mail-not-working"] = (FIX, "A simple replacement for Windows Live Mail",
    "Our free Techies One Mail for Windows PCs is a simple email program made for people moving from Windows Live Mail and "
    "Outlook Express, with the settings for BT, Sky, Plusnet, Gmail and Outlook.com built in.",
    "It can&rsquo;t open emails that Windows Live Mail kept only on this PC (the older POP setting): keep the backup folder, "
    "or ask us to move them.")

# 13 Oct 2026 (owner: "use Lily, and do the clips too"): a 9-second silent clip of the real app in each box, problem ->
# fix, captions burned in, made in reels/techies-one-web-2026-10-13 (engine/build_clips.py). Muted, it plays only while
# on screen and stops when scrolled away; with reduced motion it never starts by itself (the poster shows, with controls).
# A new cut gets a NEW file name (images are cached for a year).
CLIPS = {
    "bt": ("btinternet-email-wont-add-to-new-outlook", "cant-send-btinternet-email-new-outlook"),
    "sky": ("sky-email-wont-add-to-new-outlook",),
    "plusnet": ("plusnet-email-wont-add-to-new-outlook",),
    "mover": ("move-plusnet-email-to-gmail", "eircom-email-price-increase", "comcast-email-moving-to-yahoo"),
    "simple": ("new-outlook-not-syncing", "new-outlook-only-showing-recent-emails", "new-outlook-no-send-receive-button",
               "new-outlook-emails-stuck-in-drafts", "greenby-email-login"),
    "oldprog": ("windows-live-mail-not-working",),
}
CLIP_OF = {slug: name for name, slugs in CLIPS.items() for slug in slugs}
# what each clip shows, for screen readers (the burned-in captions, in order)
CLIP_SAYS = {
    "bt": "Techies One Mail: type in your BT email address, Techies One knows BT&rsquo;s settings, and your password stays on your computer.",
    "sky": "Techies One Mail: type in your Sky email address, Techies One knows Sky&rsquo;s settings, and your password stays on your computer.",
    "plusnet": "Techies One Mail: type in your Plusnet email address, Techies One knows Plusnet&rsquo;s settings, and your password stays on your computer.",
    "mover": "Techies One Mail&rsquo;s Mail Mover copies every folder to your new address, with dates and read or unread kept. Nothing is deleted from the old address.",
    "simple": "Techies One Mail: one tick turns on Simple view, with fewer, bigger buttons. Stuck? Press Get help and a real person rings you back.",
    "oldprog": "Old email program stopped? Most likely your email is still there, and Techies One Mail can show it: type your address and it knows the settings.",
}
CLIP_JS = ('<script>(function(){var f=document.querySelector("[data-t1clip]");if(!f)return;var v=f.querySelector("video");'
           'function still(){v.controls=true;}'
           'if((window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)||!("IntersectionObserver" in window)){still();return;}'
           'new IntersectionObserver(function(es){for(var i=0;i<es.length;i++){if(es[i].isIntersecting){v.preload="auto";var p=v.play();'
           'if(p&&p.catch)p.catch(still);}else{v.pause();}}},{threshold:.6}).observe(v);})();</script>')


def clip(slug):
    name = CLIP_OF.get(slug)
    if not name:
        return ""
    return (f'          <figure class="t1m__clip" data-t1clip><div class="t1m__vid"><video muted loop playsinline preload="none" '
            f'poster="/images/t1-clip-{name}.jpg" width="1280" height="720" aria-label="{CLIP_SAYS[name]}">'
            f'<source src="/images/t1-clip-{name}.mp4" type="video/mp4"></video></div>'
            f'<figcaption>The real program, with made-up demo emails &middot; 9 seconds, no sound</figcaption>'
            f'{yt_watch.button(yt_watch.T1_FILM, "Watch the Techies One film, with sound (under 2 minutes)")}</figure>\n'
            f'          {CLIP_JS}\n')


# 13 Oct 2026 (owner: "Are we linking this to our Techies One Mail?"): the Greenby login page. The app's Plusnet preset
# (imap.plus.net 993 SSL, relay.plus.net 465 SSL, full address as username) is what Greenby's own Outlook and iPhone
# guides use, and on 13 Oct 2026 imap/mail/relay.plus.net all answered as mail.enmail.co (Greenby's mail system) over
# TLS. Signing in with a moved mailbox is not yet tested on a real PC, hence "if it won't connect, ring us".
PAGES["greenby-email-login"] = (FIX, "Rather use an email program? Ours already has the settings",
    "Our free Techies One Mail for Windows PCs fills in the Plusnet settings as soon as you type your address. They are the "
    "same secure settings Greenby&rsquo;s own Outlook guide uses, and they reach Greenby&rsquo;s mail servers.",
    "Check your Greenby login works at greenby.com first: the program uses the same email address and password. Older "
    "Force9 and Free-Online addresses may need their settings typed in. If it won&rsquo;t connect, ring us.")

# 18 Oct 2026 (owner: "do all of them"): the Outlook pages Bing shows most (Bing Webmaster, 24 Aug - 17 Oct: not showing
# new emails 1,568 impressions, not responding 920, can't add account 556, back to classic 274, old emails 198 - Google
# shows them a fraction of that) that the 10 Oct review rated an honest "alternative" (cant-add-account "partial": its
# visitor wants their email working in a program). Each had at most a one-line mention; the full box replaces it.
PAGES["outlook-not-showing-new-emails"] = (ALT, "Webmail shows them, Outlook doesn&rsquo;t?",
    "Our free Techies One Mail for Windows PCs reads your email straight from your provider, the same emails webmail shows "
    "you.",
    "It doesn&rsquo;t repair Outlook. Keep Outlook if you need it for work. Gmail, Yahoo, AOL and Virgin Media need an app "
    "password, and a work Microsoft 365 address may need your IT person to approve it.")
PAGES["outlook-not-responding"] = (ALT, "Fed up with Outlook freezing?",
    "Our free Techies One Mail is a simpler email program for Windows PCs, with no add-ins to go wrong. It reads the email "
    "kept with your provider.",
    "It doesn&rsquo;t repair Outlook or open its .pst files, so keep Outlook if you need add-ins, shared mailboxes or old "
    "archives. Gmail, Yahoo, AOL and Virgin Media need an app password.")
PAGES["outlook-cant-add-account-new-outlook"] = (ALT, "The new Outlook won&rsquo;t take your address?",
    "Our free Techies One Mail for Windows PCs has the settings for BT, Sky, Plusnet, Gmail and Outlook.com built in: type "
    "your address and it fills them in.",
    "It uses the same password your provider gives email programs: Gmail, Yahoo, AOL and Virgin Media need an app password, "
    "and a closed or lapsed mailbox can&rsquo;t be opened by any program. A work Microsoft 365 address may need your IT "
    "person to approve it.")
PAGES["how-to-go-back-to-classic-outlook"] = (ALT, "No classic Outlook to go back to?",
    "If the new Outlook came with Windows and there&rsquo;s no classic Outlook on your PC, our free Techies One Mail is a "
    "simple email program in the old style, for Windows PCs.",
    "Pay for Microsoft 365? Classic Outlook is a free download from Microsoft: <a href=\"/download-classic-outlook/\">here&rsquo;s how</a>. Gmail, "
    "Yahoo, AOL and Virgin Media need "
    "an app password.")
PAGES["outlook-search-not-finding-old-emails"] = (ALT, "Want your search to reach the old emails?",
    "Our free Techies One Mail for Windows PCs searches your mailbox on your provider&rsquo;s server, a folder at a time, "
    "so older emails turn up too.",
    "It finds email that&rsquo;s still with your provider: it can&rsquo;t open old .pst archive files. A work Microsoft 365 "
    "address may need your IT person to approve it.")
# 23 Oct 2026: the classic Outlook download page, for people without Microsoft 365
PAGES["download-classic-outlook"] = (ALT, "No Microsoft 365 for classic Outlook?",
    "Classic Outlook needs Microsoft 365 or Office Home &amp; Business. Without either, our free Techies One Mail is a "
    "simple email program in the old style, for Windows PCs.",
    "It reads the email kept with your provider: it doesn&rsquo;t open Outlook&rsquo;s .pst files, so keep Outlook if you "
    "need add-ins, shared mailboxes or old archives. Gmail, Yahoo, AOL and Virgin Media need an app password.")
CLIPS["simple"] = CLIPS["simple"] + ("outlook-not-showing-new-emails", "outlook-not-responding", "download-classic-outlook",
    "outlook-cant-add-account-new-outlook", "how-to-go-back-to-classic-outlook", "outlook-search-not-finding-old-emails")
CLIP_OF.update({s: "simple" for s in CLIPS["simple"]})

POINTS = [
    "Free, from 365 Techies, the family IT firm that wrote this guide",
    "Signed by 365 Techies Ltd, and it tells you when there&rsquo;s an update",
    "Big, clear buttons, and warnings about scam emails",
    "Your email goes straight between your PC and your provider: we never see it or your passwords",
]

STYLE = """      <style>
        .t1m{border:1px solid rgba(125,170,220,.28);border-radius:16px;background:rgba(125,170,220,.06);padding:clamp(1.1rem,3vw,1.8rem);display:flex;flex-direction:column;gap:.75rem}
        .t1m h2{margin:0;font-size:clamp(1.3rem,2.6vw,1.7rem);line-height:1.2}
        .t1m p{margin:0}
        .t1m__lede{font-size:1.08rem}
        .t1m__pts{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr));gap:.45rem 1.2rem}
        .t1m__pts li{display:flex;gap:.5rem;align-items:flex-start;line-height:1.45}
        .t1m__pts li::before{content:"\\2713";color:var(--pgood,#00ce1b);font-weight:700;flex:0 0 auto}
        .t1m__note{color:var(--muted);font-size:.95rem;line-height:1.5}
        .t1m p a:not([class]){color:var(--cyan);text-decoration:underline;text-underline-offset:2px}
        .t1m__cta{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:.2rem}
        .t1m__cta .button{flex:1 1 15rem;text-align:center}
        .t1m__small{color:var(--faint,var(--muted));font-size:.72rem;letter-spacing:.04em}
        .t1m__clip{margin:.15rem 0 0;display:flex;flex-direction:column;gap:.4rem}
        .t1m__vid{border:1px solid rgba(125,170,220,.28);border-radius:12px;overflow:hidden;background:#060c1c;aspect-ratio:16/9}
        .t1m__vid video{display:block;width:100%;height:100%;object-fit:cover;background:#060c1c}
        .t1m__clip figcaption{color:var(--muted);font-size:.85rem;line-height:1.4}
        @media (max-width:600px){.t1m__vid{margin-inline:calc(-1*clamp(1.1rem,3vw,1.8rem) + 1px);border-radius:0;border-inline:0}}
      </style>
"""


def release():
    """The newest signed release, for the boxes AND the product page (techies_one_page.py), so they can never disagree:
    {url, path, ver, size, mb, sha256, notes}, or None if downloads/t1/version.json is unreadable, points elsewhere, or
    its installer is not in the site."""
    try:
        with open(os.path.join(bp.BASE, "downloads", "t1", "version.json"), encoding="utf-8") as f:
            v = json.load(f)
        url = v.get("url", "")
        if not re.fullmatch(r"https://365techies\.co\.uk/downloads/t1/TechiesOneMail-Setup-[0-9.]+\.exe", url):
            return None
        path = url.replace("https://365techies.co.uk", "")
        if not os.path.isfile(os.path.join(bp.BASE, path.lstrip("/").replace("/", os.sep))):
            return None
        size = int(v.get("size") or 0)
        return {"url": url, "path": path, "ver": v["ver"], "size": size, "mb": max(1, round(size / 1_048_576)),
                "sha256": v.get("sha256", ""), "notes": v.get("notes", "")}
    except (OSError, ValueError, KeyError):
        return None


def latest():
    """(url, version, size in MB) of the newest release, or None - what the boxes print."""
    r = release()
    return (r["url"], r["ver"], r["mb"]) if r else None


# Pages without a "Fix it with me" section put the box after one of their own sections instead (its id="sN").
PLACE_AFTER = {"eircom-email-price-increase": "s4", "comcast-email-moving-to-yahoo": "s4",
               "download-classic-outlook": "s7"}   # 23 Oct 2026: under "No Microsoft 365?", which points to it;
# a page listed here keeps its box there even when it has a "Fix it with me" section
# Pages written for readers abroad: no "Rather we set it up?" phone button (we don't do set-ups overseas).
NO_SETUP = {"eircom-email-price-increase", "comcast-email-moving-to-yahoo"}


def box(slug):
    kind, heading, lede, note = PAGES[slug]
    rel = latest()
    if not rel:
        return ""
    url, ver, mb = rel
    eyebrow = "// ANOTHER WAY &middot; OUR FREE EMAIL PROGRAM" if kind == FIX else "// OR SKIP THE NEW OUTLOOK"
    path = url.replace("https://365techies.co.uk", "")
    points = "".join(f"<li>{p}</li>" for p in POINTS)
    return f"""    <section class="section t1mail" aria-label="Techies One Mail" id="techies-one-mail">
      <div class="wrap" style="max-width:880px">
{STYLE}        <div class="t1m">
          <p class="eyebrow mono">{eyebrow}</p>
          <h2>{heading}</h2>
          <p class="t1m__lede">{lede}</p>
{clip(slug)}          <ul class="t1m__pts">{points}</ul>
          <p class="t1m__note">{note} <a href="/techies-one-mail/">See what it does, with pictures</a>.</p>
          <p class="t1m__why">{yt_watch.button(yt_watch.OUTAGE_SHORT, "Outlook down in November 2026? Why a plan B helps (28 seconds)", "tall")}</p>
          <p class="t1m__cta"><a class="button primary button--lg" href="{path}">Download Techies One, free</a>{'<a class="button secondary button--lg" href="/techies-one-mail/">What it looks like</a></p>' if slug in NO_SETUP else '<a class="button secondary button--lg" href="tel:+441202775566">Rather we set it up? 01202 775566</a></p>'}
          <p class="t1m__small mono">FOR WINDOWS 10 AND 11 PCs<span class="t1v"> &middot; VERSION {ver} &middot; {mb} MB</span> &middot; NOT FOR MAC, IPHONE OR ANDROID</p>
        </div>
      </div>
    </section>
"""


def _section_end(html, start):
    """Where the <section> opening at `start` closes (sections can nest)."""
    depth, i = 0, start
    for m in re.finditer(r"<(/?)section\b", html[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            end = html.index(">", start + m.end()) + 1
            return end
    return -1


def insert(slug, html):
    """The page filter: the box straight after "Fix it with me" on the chosen pages; every other page untouched."""
    if slug not in PAGES or 'id="techies-one-mail"' in html:
        return html
    i = -1 if slug in PLACE_AFTER else html.find('<section class="section" aria-label="Fix it with me" id="fixflow"')
    if i < 0 and slug in PLACE_AFTER:
        m = re.search(r'<section\b[^>]*\bid="%s"' % PLACE_AFTER[slug], html)
        i = m.start() if m else -1
    end = _section_end(html, i) if i >= 0 else -1
    if end < 0:
        raise SystemExit("techies_one_boxes: no 'Fix it with me' section on /%s/ - the box has nowhere to go" % slug)
    b = box(slug)
    return html[:end] + "\n" + b + html[end:] if b else html


bp.PAGE_FILTERS.append(insert)


# ---- One-line mentions (10 Oct 2026): pages where Techies One Mail is an honest alternative but a full box would be too
# much. The sentences come from the 10 Oct email-pages review (D:\claude\seo-research\email-pages-seo-2026-10-10,
# proposals + a sceptic's check); [square brackets] mark the link text to the product page. Same placement rule as the
# box: straight after "Fix it with me", or just before the FAQ on pages without one. Same exclusions too (Virgin,
# Microsoft 365 admin/business, scam emergencies, phones/Mac, /new-outlook-blank-screen/).
MENTIONS = {
    # 10 Oct 2026: one honest line linking to /techies-one-mail/, only on email pages where a sceptic agreed it
    # helps the reader (seo-research/email-pages-seo-2026-10-10/check.json). [brackets] become the link.
    "email-support":
        "Find Outlook hard work? Our free [Techies One Mail] is a simpler email program for Windows PCs, with the settings for BT, Sky, Plusnet, Gmail and Outlook.com built in.",
    "outlook-not-syncing":
        "Rather stop using Outlook altogether? Our free [Techies One Mail] is a simpler email program for Windows PCs that shows the email kept with your provider, the same as webmail. It does not repair Outlook.",
    "outlook-problems":
        "Had enough of Outlook altogether? Our free [Techies One Mail] is a simpler email program for Windows PCs, with a big-text view and the settings for BT, Sky, Plusnet and Gmail built in. It does not repair Outlook or open .pst files.",
    "outlook-search-greyed-out":
        "Fed up with Outlook&rsquo;s search? Our free [Techies One Mail] for Windows PCs searches the email your provider keeps for you, a folder at a time and older emails included, but not mail kept only in a .pst file.",
    "outlook-modern-authentication-not-working":
        "Got a Hotmail or Outlook.com address and an older Outlook that can&rsquo;t sign in the modern way? Our free [Techies One Mail] for Windows PCs signs in on Microsoft&rsquo;s own page; for now that page lists us as an unverified publisher.",
    "outlook-search-not-finding-old-emails":
        "Use Outlook.com or Hotmail at home and fancy a simpler program? Our free [Techies One Mail] for Windows PCs searches the email kept with your provider a folder at a time, old emails included, though not old Outlook .pst archive files.",
    "outlook-stuck-in-sign-in-loop":
        "Rather not fight the new Outlook at all? Our free [Techies One Mail] is a simpler email program for Windows PCs that works with BT, Sky, Gmail, Hotmail and more.",
    "how-to-stop-spam-emails":
        "On a Windows PC? Our free [Techies One Mail] can block senders, unsubscribe safely from genuine mailing lists and warn about likely scam emails while it&rsquo;s open on your screen, though it can&rsquo;t stop junk being sent to you.",
    "outlook-cannot-open-the-outlook-window":
        "Outlook still won&rsquo;t open? Our free [Techies One Mail] is a separate, simpler email program for Windows PCs that can show the email kept with your provider and bring in the emails from Outlook&rsquo;s .pst and .ost files, though it won&rsquo;t repair Outlook.",
    "outlook-opens-then-closes":
        "Outlook keeps closing on you? Our free [Techies One Mail] is a separate, simpler email program for Windows PCs that can show the email kept with your provider and bring in the emails from Outlook&rsquo;s .pst and .ost files, though it won&rsquo;t repair Outlook.",
    "outlook-search-not-returning-all-results":
        "Happy to leave Outlook on a home PC? Our free [Techies One Mail], a simpler email program for Windows, searches the email kept with your provider a folder at a time, old email included, and can bring in a .pst archive to search, though it won&rsquo;t fix Outlook&rsquo;s own search.",
    "outlook-stuck-on-loading-profile":
        "Outlook still stuck on Loading Profile? Our free [Techies One Mail] is a separate, simpler email program for Windows PCs that can show the email kept with your provider and bring in the emails from Outlook&rsquo;s .pst and .ost files, though it won&rsquo;t repair Outlook.",
    "outlook-not-responding":
        "If you are fed up with Outlook freezing and don&rsquo;t need its add-ins, our free [Techies One Mail] is a simpler email program for Windows PCs that reads the email kept with your provider, though it won&rsquo;t repair Outlook.",
    "outlook-rules-not-working-new-outlook":
        "If your address is Gmail or Yahoo, where Microsoft says the new Outlook doesn&rsquo;t support rules yet, our free [Techies One Mail] for Windows PCs can still sort email from a person into a folder while it is open.",
    "outlook-wont-open-after-update":
        "If Outlook still won&rsquo;t open and you only need your email, not add-ins or accounts software, our free [Techies One Mail] is a simpler email program for Windows PCs that reads your email straight from your provider, though it won&rsquo;t repair Outlook.",
    "how-to-go-back-to-classic-outlook":
        "No classic Outlook on your PC to go back to? Our free [Techies One Mail] is a simpler email program for Windows PCs.",
    "new-outlook-search-not-working":
        "Rather not fight the new Outlook&rsquo;s sync window? Our free [Techies One Mail] for Windows PCs searches the email kept with your provider a folder at a time, older messages included.",
    "outlook-not-sending-emails":
        "Using BT, Sky or Plusnet email on a Windows PC and tired of fiddling with sending settings? Our free [Techies One Mail] has them built in.",
    "outlook-wont-open-in-safe-mode":
        "Need your email while Outlook won&rsquo;t open? If it is kept online, our free [Techies One Mail] for Windows PCs can show it, though it does not repair Outlook.",
    "new-outlook-wont-open":
        "If the new Outlook still won&rsquo;t open, our free [Techies One Mail] is a simpler email program for Windows PCs that shows the email kept with your provider, though it does not repair Outlook.",
    "outlook-not-showing-new-emails":
        "If webmail shows your emails but Outlook still won&rsquo;t, our free [Techies One Mail] for Windows PCs shows the same emails kept with your provider, though it does not repair Outlook.",
    "outlook-working-offline-wont-turn-off":
        "If Outlook is still stuck offline after these steps, our free [Techies One Mail] is a simpler email program for Windows PCs that reads the emails kept with your provider, though it does not repair Outlook.",
}


def mention(slug):
    s = MENTIONS[slug]
    s = s.replace("[", '<a href="/techies-one-mail/" style="color:var(--cyan);text-decoration:underline;'
                      'text-underline-offset:2px">', 1).replace("]", "</a>", 1)
    return f"""    <section class="section t1mention" aria-label="Another way: Techies One Mail">
      <div class="wrap" style="max-width:880px">
        <p style="margin:0;padding:.9rem 1.1rem;border-left:3px solid var(--cyan-soft,#6cc4f5);background:rgba(125,170,220,.06);border-radius:0 10px 10px 0;line-height:1.6">{s}</p>
      </div>
    </section>
"""


def insert_mention(slug, html):
    if slug not in MENTIONS or slug in PAGES or 'class="section t1mention"' in html:
        return html
    i = html.find('<section class="section" aria-label="Fix it with me" id="fixflow"')
    if i >= 0:
        end = _section_end(html, i)
    else:
        j = html.find('<section class="faq-section')
        end = j if j >= 0 else -1
    if end < 0:
        raise SystemExit("techies_one_boxes: nowhere to put the Techies One mention on /%s/" % slug)
    return html[:end] + "\n" + mention(slug) + html[end:]


bp.PAGE_FILTERS.append(insert_mention)
