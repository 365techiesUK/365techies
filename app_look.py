"""app_look.py - which look of 365 PC Manager the website shows (24 Dec 2026).

Owner: "Can we get it so the artwork and the web page matches that version, which is currently being built?"

NOW   today's app (36.12). Every picture is a real screenshot.
NEXT  the new look the owner approved on 24 Dec 2026, built by the "365 PC Manager improvements" project as the release after
      build 55. Until that release is out the pictures in images/pcm-next/ are DRAWINGS from the approved design, so the
      website must never show them: visitors would see "the real app" and then download a different one. They are not in
      this repository either (it is public and the look is not released): the copies are in
      D:/claude/seo-research/revamp-2026-12-24/pcm-next-pictures, to go into images/pcm-next/ before step 1.

THE SWITCH: SHOW_NEXT below. A normal build refuses to finish with it on unless downloads/pcm/version.json has reached
NEXT_BUILD and SHOTS says "real". To look at the new page before then, set the environment variable APP_PREVIEW=1
(the preview server in D:/claude/site-revamp-3d/next does), which never writes into the site.

WHEN THE NEW VERSION IS RELEASED
  1. Take real pictures of the finished app (PCM_SNAPSHOT, see the memory note 365-pc-manager.md), light and dark, and
     put them over the drawings: images/pcm-next/home-good, home-bad, home-dark, service-when, service-done.
  2. python D:/claude/site-revamp-3d/app/screens.py then comp.py puts the first three on the laptop (laptop-good, -bad, -dark).
  3. Re-take the other families the page still shows from the old look: pcm-window-*, pcm-feat-*, pcm-report-*, the reel.
  4. Check every sentence below against the finished app, set SHOTS = "real", NEXT_BUILD and SHOW_NEXT = True, and build.
"""
import json
import os

SHOW_NEXT = False
SHOTS = "drawn"          # "drawn" until step 1 above has been done, then "real"
NEXT_BUILD = 56          # the first build with the new look (check it when it is released)
PREVIEW = os.environ.get("APP_PREVIEW") == "1"
NEXT = SHOW_NEXT or PREVIEW

if SHOW_NEXT and not PREVIEW:
    _here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(_here, "downloads", "pcm", "version.json"), encoding="utf-8") as _f:
        _ver = int(json.load(_f)["ver"])
    assert SHOTS == "real" and _ver >= NEXT_BUILD, (
        "app_look.SHOW_NEXT is on, but the pictures are still drawings or the version people download (%d) is older than the new look" % _ver)


def _pic(base, sizes, alt, w, h, eager=False, cls="", small=760, big=1240):
    load = ' fetchpriority="high"' if eager else ' loading="lazy"'
    return ('<picture{c}><source type="image/avif" srcset="{b}-{s}.avif?v=1 {s}w, {b}-{g}.avif?v=1 {g}w" sizes="{z}">'
            '<img src="{b}-{s}.webp?v=1" srcset="{b}-{s}.webp?v=1 {s}w, {b}-{g}.webp?v=1 {g}w" sizes="{z}" width="{w}" height="{h}"{l} decoding="async" alt="{a}"></picture>'
            ).format(c=' class="%s"' % cls if cls else "", b=base, s=small, g=big, z=sizes, w=w, h=h, l=load, a=alt)


_SIZES = "(max-width:900px) 94vw, 680px"
CSS = ('<style data-no-theme>'
       '.appl{position:relative}.appl__pics{position:relative;display:block;width:112%;margin:0 -8% 0 -4%;aspect-ratio:1240/881}'
       '.appl__pics picture{position:absolute;inset:0;opacity:0;transition:opacity .45s ease}.appl__pics picture.is-on{opacity:1}'
       '.appl__pics img{display:block;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 30px 26px rgba(6,20,52,.32))}'
       '.appl__cap{margin:.4rem 0 0;text-align:center;color:var(--muted);font-size:.95rem;line-height:1.45}'
       '.appl__cap a{display:inline-block;padding:.3rem 0;color:var(--ink);text-underline-offset:3px}'
       '.appl__pick{display:flex;flex-wrap:wrap;justify-content:center;gap:.5rem;margin:.9rem 0 0}'
       '.appl__pick button{min-height:44px;padding:.5rem 1.05rem;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);font:600 .95rem/1.2 var(--font-body);cursor:pointer;display:inline-flex;align-items:center;gap:.5rem}'
       '.appl__pick button i{width:.72rem;height:.72rem;border-radius:50%;flex:none}'
       '.appl__pick button[aria-pressed="true"]{background:#0a508b;border-color:#0a508b;color:#fff}'
       '.appl__pick button:focus-visible{outline:3px solid #0a508b;outline-offset:3px}'
       '@media(max-width:900px){.appl__pics{width:106%;margin:0 -3%}}'
       '@media(max-width:600px){.appl__pick{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.45rem}'
       '.appl__pick button{flex-direction:column;justify-content:center;gap:.35rem;padding:.6rem .3rem;border-radius:16px;font-size:.92rem}}'
       '@media(prefers-reduced-motion:reduce){.appl__pics picture{transition:none}}'
       '</style>')


def laptop(alt=""):
    """The app on the lifelike laptop, small, for a card anywhere on the site. swap() turns it into the new look."""
    return ('<picture><source srcset="/images/stage/app-now-760.avif" type="image/avif"><img src="/images/stage/app-now-760.webp" '
            f'width="760" height="540" alt="{alt}" loading="lazy" decoding="async"></picture>')


def hero():
    """The picture at the top of /free-pc-health-check/: our laptop with the app open on it."""
    more = '<a href="#pcmtour">See more pictures</a>'
    if not NEXT:
        pic = _pic("/images/stage/app-now", _SIZES, "365 PC Manager open on a laptop: a 100% health score on the Home screen, your PC&rsquo;s service, and the menu down the left", 1240, 881, True, "is-on")
        return CSS + '<div class="appl"><div class="appl__pics">' + pic + '</div><p class="appl__cap">The real app, on our office PC. ' + more + '</p></div>'
    pics = (_pic("/images/pcm-next/laptop-good", _SIZES, "365 PC Manager open on a laptop. A green panel says: your PC is in good shape, nothing needs doing", 1240, 881, True, "is-on")
            + _pic("/images/pcm-next/laptop-bad", _SIZES, "The same screen when something needs doing. A red panel says: your antivirus is off, with a button to turn it on", 1240, 881)
            + _pic("/images/pcm-next/laptop-dark", _SIZES, "The same screen in dark colours", 1240, 881))
    btn = ''.join('<button type="button" aria-pressed="%s"><i style="background:%s"></i>%s</button>' % (p, c, t) for p, c, t in (
        ("true", "#1fa052", "All is well"), ("false", "#d23b30", "Something to do"), ("false", "#24365f", "Dark colours")))
    js = ('<script>(function(){var r=document.currentScript.parentNode,b=[].slice.call(r.querySelectorAll(".appl__pick button")),p=[].slice.call(r.querySelectorAll("picture"));'
          'b.forEach(function(x,i){x.addEventListener("click",function(){b.forEach(function(y,j){y.setAttribute("aria-pressed",j===i?"true":"false");p[j].classList.toggle("is-on",j===i)})})})})();</script>')
    return (CSS + '<div class="appl"><div class="appl__pics">' + pics + '</div>'
            '<div class="appl__pick" role="group" aria-label="See the app when">' + btn + '</div><p class="appl__cap">Sample names and dates. ' + more + '</p>' + js + '</div>')


_SEC_CSS = ('<style data-no-theme>'
            '.appnew{padding-inline:var(--pad-x)}'
            '.appnew__in{--ink:#fff;max-width:1240px;margin:0 auto;border-radius:clamp(26px,3vw,42px);padding:clamp(1.6rem,4.4vw,4rem);display:grid;grid-template-columns:minmax(0,.92fr) minmax(0,1.08fr);gap:clamp(1.6rem,4vw,4rem);align-items:center;color:#d5e3f6;'
            'background:radial-gradient(52% 74% at 78% 40%,#1d5aae 0,rgba(29,90,174,0) 74%),radial-gradient(46% 60% at 0 104%,rgba(16,120,90,.42),rgba(16,120,90,0) 72%),#081631}'
            '.appnew__k{margin:0 0 .7rem;color:#8fd0ff;font-weight:600;font-size:1.02rem}'
            '.appnew h2{margin:0 0 1rem;color:#fff;font:600 clamp(1.8rem,3.3vw,2.75rem)/1.1 var(--font-display);letter-spacing:-.015em;text-wrap:balance}'
            '.appnew h3{margin:1.6rem 0 .4rem;color:#fff;font:600 1.2rem/1.3 var(--font-display)}'
            '.appnew p{margin:0 0 .8rem;font-size:1.06rem;line-height:1.6;max-width:36em}'
            '.appnew__cta{display:flex;flex-wrap:wrap;gap:.8rem;margin-top:1.6rem}'
            '.appnew__cta a{display:inline-flex;align-items:center;min-height:54px;padding:.7rem 1.6rem;border-radius:999px;font-weight:700;text-decoration:none;border:1.5px solid rgba(190,220,255,.6);color:#fff}'
            '.appnew__cta a:first-child{background:#fff;border-color:#fff;color:#0b2a55}'
            '.appnew__cta a:focus-visible{outline:3px solid #ffd36b;outline-offset:3px}'
            '.appnew__pics{display:grid;grid-template-columns:repeat(20,1fr);align-items:start}'
            '.appnew__pics img{display:block;width:100%;height:auto;border-radius:20px;filter:drop-shadow(0 26px 30px rgba(1,7,22,.55))}'
            '.appnew__pics>:first-child{grid-column:1/13;grid-row:1}.appnew__pics>:last-child{grid-column:9/21;grid-row:1;margin-top:24%}'
            '@media(max-width:900px){.appnew{padding-inline:clamp(.6rem,2.4vw,1.4rem)}.appnew__in{grid-template-columns:minmax(0,1fr);padding:2rem 1.25rem 2.2rem}'
            '.appnew__pics{order:2}.appnew__pics>:first-child{grid-column:1/18}.appnew__pics>:last-child{grid-column:4/21;grid-row:2;margin-top:-9%}}'
            '</style>')


def section():
    """What the new version adds, right under the facts strip. Empty until the new version is the one people download."""
    if not NEXT:
        return ''
    def one(n, w, h, alt):
        return ('<picture><source type="image/avif" srcset="/images/pcm-next/%s.avif?v=1"><img src="/images/pcm-next/%s.webp?v=1" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"></picture>' % (n, n, w, h, alt))
    return ('    <section class="section appnew" id="do-it-tonight" aria-label="The new look">' + _SEC_CSS + '\n      <div class="appnew__in">\n        <div>\n'
            '          <p class="appnew__k">New: do it tonight</p>\n'
            '          <h2>Set your PC&rsquo;s service for tonight, and walk away</h2>\n'
            '          <p>Pick tonight, now, or another day. Windows asks your permission once, then the app gets on with it: Windows and program updates, a clear-out of junk files and a virus scan. It can turn the PC off when it&rsquo;s finished. Your files are never touched.</p>\n'
            '          <h3>Then see what it did</h3>\n'
            '          <p>You get a short list in plain English: what was done, what was found, and anything that needs you. Print it, or have it emailed.</p>\n'
            '          <p>Two scores tell you where you stand. <strong style="color:#fff">Looked after</strong> is about jobs that need doing. <strong style="color:#fff">Age and power</strong> is about the PC itself.</p>\n'
            '          <div class="appnew__cta"><a href="#download">Download free</a><a href="#six-weekly-service">Have us do it for you</a></div>\n'
            '        </div>\n        <div class="appnew__pics">'
            + one("service-when", 1120, 978, "The app asks: when shall we do your full service? The choices are tonight at 8 pm, now, or another time, with a tick box to turn the PC off when it&rsquo;s finished")
            + one("service-done", 1120, 1120, "Your service is finished: looked after 92%, age and power 81%, a list of what was done, and one thing that needs you, a backup")
            + '</div>\n      </div>\n    </section>\n')


# every other page that shows the app: the same picture, one name
SWAP = (
    ('/images/pcm-window-home-v48.webp" width="1012" height="736"', '/images/pcm-next/home-good.webp?v=1" width="1320" height="949"'),
    ('/images/pcm-window-home-v48.webp', '/images/pcm-next/home-good.webp?v=1'),
    ('/images/stage/app-now-760.', '/images/pcm-next/laptop-good-760.'),
    ('/images/stage/app-now-1240.', '/images/pcm-next/laptop-good-1240.'),
)


def swap(html):
    if NEXT:
        for a, b in SWAP:
            html = html.replace(a, b)
    return html


def _tour(html):
    """The picture tour's first screen, and what the page says about its pictures."""
    import re
    first = ('<img data-i="0" src="/images/pcm-next/home-good.webp?v=1" width="1320" height="949" alt="365 PC Manager Home in light colours: a green panel says your PC is in good shape,'
             ' then I&rsquo;m stuck, Book a time, Find a fix and Is it a scam, and your PC&rsquo;s service with Full service and Do it tonight" loading="lazy" decoding="async"'
             ' style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:1;transition:opacity .28s ease" />')
    html, n = re.subn(r'<img data-i="0" src="/images/pcm-window-home-v48\.webp"[^>]*/>', lambda m: first, html, count=1)
    assert n == 1, "app_look: the tour's first picture moved"
    if SHOTS == "drawn":     # preview only: say plainly which pictures are still to come
        note = ('<p style="max-width:46rem;margin:1.4rem auto 0;padding:.9rem 1.2rem;border-radius:14px;border:1px dashed #b98a1d;text-align:center;font-size:1rem">'
                '<strong>Preview note:</strong> Home shows the approved design. The other screens here, and the film below, are today&rsquo;s app. They will be taken again from the finished version before this page goes live.</p>')
        html, n = re.subn(r'(<div id="pcmtour" class="pcmt">)', lambda m: note + m.group(1), html, count=1)
        assert n == 1, "app_look: the tour moved"
    return html


def page_filter(slug, html):
    if NEXT and slug == "free-pc-health-check":
        html = _tour(html)
    return swap(html)
