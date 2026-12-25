# -*- coding: utf-8 -*-
"""The six-week service, taken apart as you scroll (24 Dec 2026, site revamp).

A navy stage in both themes. The laptop is our own 3D model (D:/claude/site-revamp-3d), so there is no
maker's badge on it and nothing borrowed. Everything it claims is what the service really does
(/preventative-maintenance/); the report on the screen is the site's own example report.

  section(level, plans)  -> the whole section: styles, words, still pictures and the check that turns it live

Without script, with "reduce motion", with data saver or on a slow line it is a normal section: seven
pictures with their words. js/svc-stage.js does the rest. The homepage carries a copy between the
<!--svc--> markers; build_blog.py keeps that copy in step with this file.
"""

VER = "1"          # the still pictures (images/svc/*-N.avif/.webp); js/svc-stage.js has its own for the frames
JSV = "1"          # js/svc-stage.min.js

STEPS = [
    # (heading, words, what the picture shows, name on the tick)
    ("Every six weeks, we go through your whole computer",
     "Keep scrolling and we&rsquo;ll take one apart, to show you what we check.",
     "A laptop with a photo of the sunset at Bournemouth beach on its screen", None),
    ("Everything brought up to date",
     "Windows, your drivers and your programs are all updated, and your antivirus is checked.",
     "The laptop lifted apart into its screen and keyboard, its working parts and its base", "Updates"),
    ("Your photos and files, kept safe",
     "This is where they live. We make sure your backup really works, and look for early signs of a drive that&rsquo;s failing.",
     "A close-up of the drive that holds the files, lifted off the board", "Files and backup"),
    ("Your internet, tested",
     "We measure your broadband speed at every service, and check your home network is safe.",
     "A close-up of the small Wi-Fi card inside the laptop", "Internet"),
    ("Quick to start, quick to use",
     "We clear out the clutter, and stop programs you don&rsquo;t need from starting by themselves.",
     "The cooling fan and the copper pipes that keep the processor cool", "Speed"),
    ("Fewer nasty surprises",
     "On a laptop we keep an eye on the battery too, so you know when it&rsquo;s starting to wear out.",
     "The laptop&rsquo;s battery, lifted out of its base", "Battery"),
    ("Then we tell you what we found",
     "After every service you get a written report in plain English. It&rsquo;s all part of a home plan: <b>&pound;18.25 a month</b> per person, per computer.",
     "The laptop back together, showing an example Service Report with a health score of 81 per cent, very good", "Your report"),
]

CSS = """
.svc{position:relative;color:#d5e3f6;background:#081631;isolation:isolate;--svc-top:calc(var(--header-h) + var(--ticker-h));--svc-in:max(var(--pad-x),calc((100vw - 1200px)/2))}
.svc *{box-sizing:border-box}
.svc__glow,.svc__cv,.svc__tags,.svc__rail{display:none}
.svc__stage{padding:clamp(3rem,7vw,5.5rem) var(--svc-in);background:radial-gradient(90% 60% at 70% 12%,#17407c 0,rgba(23,64,124,0) 70%),#081631}
.svc__steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(1rem,2vw,1.5rem)}
.svc-step{grid-column:span 2;border-radius:22px;border:1px solid rgba(140,185,240,.2);background:rgba(255,255,255,.045);overflow:hidden;display:flex;flex-direction:column}
.svc-step:nth-child(5),.svc-step:nth-child(6){grid-column:span 3}
.svc-step:first-child,.svc-step:last-child{grid-column:1/-1;border:0;background:none;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);align-items:center;gap:2rem;border-radius:0}
.svc-step:first-child picture,.svc-step:last-child picture{order:2}
.svc-step img{display:block;width:100%;height:auto}
.svc-step__w{padding:1.2rem 1.4rem 1.5rem}
.svc-step:first-child .svc-step__w,.svc-step:last-child .svc-step__w{padding:0}
.svc h2,.svc h3{font-family:var(--font-display);font-weight:600;color:#fff;letter-spacing:-.015em;line-height:1.08;margin:0;text-wrap:balance}
.svc h2{font-size:clamp(1.95rem,3.5vw,3.05rem)}
.svc h3{font-size:clamp(1.35rem,2vw,1.6rem)}
.svc-step:last-child h3{font-size:clamp(1.8rem,3.1vw,2.7rem)}
.svc-step p{margin:.8rem 0 0;font-size:1.08rem;line-height:1.55;color:#d5e3f6}
.svc-step p b{color:#fff}
.svc .svc-k{margin:0 0 .8rem;font-size:.92rem;font-weight:600;color:#8fd0ff}
.svc__cta{display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.5rem}
.svc__cta a{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:.7rem 1.5rem;border-radius:999px;font-weight:700;font-size:1.05rem;text-decoration:none;transition:transform .2s,background .2s,border-color .2s}
.svc__cta a:first-child{background:#fff;color:#0b2a55}.svc__cta a:first-child:hover{background:#dff0ff;transform:translateY(-2px)}
.svc__cta a+a{border:1.5px solid rgba(190,220,255,.55);color:#fff}.svc__cta a+a:hover{border-color:#fff;transform:translateY(-2px)}
.svc a:focus-visible,.svc button:focus-visible{outline:3px solid #ffd36b;outline-offset:3px}
@media (max-width:899px){.svc__steps{grid-template-columns:repeat(2,minmax(0,1fr))}.svc-step,.svc-step:nth-child(5),.svc-step:nth-child(6){grid-column:span 1}.svc-step:first-child,.svc-step:last-child{grid-template-columns:1fr;gap:1rem}}
@media (max-width:599px){.svc__steps{grid-template-columns:1fr}.svc-step{grid-column:1/-1 !important}.svc-step img{aspect-ratio:5/4;object-fit:cover}}

/* live: a tall track, one window that stays put, the pictures and words changing inside it */
@property --svc-g{syntax:'<color>';inherits:true;initial-value:#1c56a8}
html.svc-on body{overflow-x:clip}
html.svc-under .site-header{background:#050d1f}html[data-theme="light"].svc-under .site-header{background:#f6f9fd}
main[data-cv]>section.svc{content-visibility:visible !important;contain-intrinsic-size:none !important}
.svc--live{background:none}
.svc--live .svc__track{height:560vh;height:560svh}
.svc--live .svc__stage{position:sticky;top:0;height:100vh;height:100svh;padding:0;overflow:hidden;background:#081631;--svc-g:#1c56a8;transition:--svc-g .9s ease;contain:layout paint}
.svc--live .svc__stage[data-step="3"]{--svc-g:#1273b8}.svc--live .svc__stage[data-step="4"]{--svc-g:#6f4a3a}.svc--live .svc__stage[data-step="5"]{--svc-g:#245a78}.svc--live .svc__stage[data-step="6"]{--svc-g:#17688f}
.svc--live .svc__glow{display:block;position:absolute;inset:0;background:radial-gradient(46% 62% at 70% 52%,var(--svc-g),transparent 72%),radial-gradient(60% 50% at 12% 100%,rgba(16,120,90,.28),transparent 70%)}
.svc--live .svc__box{position:absolute;right:0;top:calc(var(--svc-top) + (100% - var(--svc-top))/2);transform:translateY(-50%);width:min(calc((100svh - var(--svc-top))*1.7778),87vw,1900px);aspect-ratio:16/9}
.svc--live .svc__cv{display:block;width:100%;height:100%;opacity:0;-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,calc(1 - var(--fade,0))) 24%,#000 52%);mask-image:linear-gradient(90deg,rgba(0,0,0,calc(1 - var(--fade,0))) 24%,#000 52%)}
.svc--live.svc--cv .svc__cv{opacity:1}
.svc--live .svc__steps{display:block;position:absolute;inset:0;pointer-events:none}
.svc--live .svc-step{position:absolute;inset:0;display:block;border:0;border-radius:0;background:none;overflow:visible}
.svc--live .svc-step picture{display:none}
.svc--live:not(.svc--cv) .svc-step.is-on picture{display:block;position:absolute;right:0;top:calc(var(--svc-top) + (100% - var(--svc-top))/2);transform:translateY(-50%);width:min(calc((100svh - var(--svc-top))*1.7778),87vw,1900px);aspect-ratio:16/9;animation:svcIn .5s ease both;-webkit-mask-image:linear-gradient(90deg,transparent 24%,#000 52%);mask-image:linear-gradient(90deg,transparent 24%,#000 52%)}
.svc--live:not(.svc--cv) .svc-step:first-child picture,.svc--live:not(.svc--cv) .svc-step:nth-child(2) picture,.svc--live:not(.svc--cv) .svc-step:nth-last-child(-n+2) picture{-webkit-mask-image:none !important;mask-image:none !important}
.svc--live .svc-step img{width:100%;height:100%;object-fit:contain}
@keyframes svcIn{from{opacity:0}}
.svc--live .svc-step__w{position:absolute;left:var(--svc-in);top:calc(var(--svc-top) + (100% - var(--svc-top))/2 - 2.2rem);width:min(33vw,29rem);padding:0;transform:translateY(calc(-50% + 26px));opacity:0;transition:opacity .28s ease,transform .5s cubic-bezier(.2,.8,.2,1)}
.svc--live .svc-step.is-on .svc-step__w{opacity:1;transform:translateY(-50%);pointer-events:auto;transition:opacity .5s ease .12s,transform .7s cubic-bezier(.2,.8,.2,1) .08s}
.svc--live .svc-step:not(.is-on) .svc__cta a{pointer-events:none}
.svc--live .svc-step:nth-child(6) .svc-step__w{width:min(27vw,25rem)}
.svc--live .svc-step:nth-child(7) .svc-step__w{width:min(35vw,30rem)}
.svc--live .svc-step h3{font-size:clamp(1.8rem,3vw,2.7rem)}
.svc--live .svc-step p{font-size:clamp(1.05rem,1.35vw,1.22rem)}
.svc--live .svc-step p.svc-k{font-size:.95rem}
.svc--live .svc__rail{display:flex;align-items:center;gap:1.4rem;position:absolute;z-index:3;left:var(--svc-in);bottom:clamp(3.9rem,9vh,5.6rem)}
.svc__ticks{display:flex;align-items:center;gap:0;list-style:none;margin:0;padding:0}
.svc__ticks li{display:flex;align-items:center}
.svc__ticks li+li::before{content:"";width:clamp(8px,1vw,16px);height:2px;background:rgba(160,200,245,.35)}
.svc-tick{position:relative;width:44px;height:44px;margin:0 -7px;padding:7px;border:0;background:none;cursor:pointer;color:#fff}
.svc-tick span{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;border:2px solid rgba(160,200,245,.5);background:#0c2147;transition:background .3s,border-color .3s,transform .3s}
.svc-tick svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:22;stroke-dashoffset:22;transition:stroke-dashoffset .35s ease .1s}
.svc-tick.is-done span{background:#0f8a43;border-color:#36c274}.svc-tick.is-done svg{stroke-dashoffset:0}
.svc-tick.is-now span{border-color:#fff;transform:scale(1.12);background:#1173c0}
.svc-tick:hover span{border-color:#fff}
.svc-tick b{position:absolute;left:50%;bottom:100%;transform:translateX(-50%);white-space:nowrap;font-size:.86rem;font-weight:600;line-height:1;padding:.4rem .6rem;border-radius:8px;background:#fff;color:#0b2a55;opacity:0;transition:opacity .2s;pointer-events:none}
.svc-tick:hover b,.svc-tick:focus-visible b{opacity:1}
.svc__skip{font-size:.95rem;font-weight:600;color:#bcdcfb;text-decoration:underline;text-underline-offset:.25em;text-decoration-color:rgba(188,220,251,.45);padding:.6rem 0;white-space:nowrap}
.svc__skip:hover{color:#fff;text-decoration-color:currentColor}
.svc--live .svc__tags{display:block;position:absolute;inset:0}
.svc-tag{position:absolute;left:0;top:0;opacity:0;transition:opacity .3s}
.svc-tag.is-on{opacity:1;transition:opacity .45s .15s}
.svc-tag i{position:absolute;left:-6px;top:-6px;width:12px;height:12px;border-radius:50%;background:#fff;box-shadow:0 0 0 5px rgba(120,200,255,.35),0 0 18px 4px rgba(110,190,255,.6)}
.svc-tag b{position:absolute;left:0;top:-1px;width:var(--len);height:2px;transform-origin:0 50%;transform:rotate(var(--ang));background:linear-gradient(90deg,#fff,rgba(255,255,255,.65))}
.svc-tag em{position:absolute;left:var(--dx);top:var(--dy);transform:translate(calc(var(--sx,0px) - 14px),-50%);white-space:nowrap;font-style:normal;font-weight:700;font-size:clamp(.9rem,1.15vw,1.08rem);line-height:1.1;padding:.5rem .8rem;border-radius:10px;background:#fff;color:#0b2a55;box-shadow:0 10px 26px -8px rgba(0,8,30,.7)}
.svc-tag--l em{transform:translate(calc(-100% + 14px + var(--sx,0px)),-50%)}
.svc__more{display:none}
.svc--live .svc__more{display:block;position:absolute;z-index:2;left:50%;bottom:1.1rem;width:26px;height:42px;margin-left:-13px;border:2px solid rgba(190,220,255,.6);border-radius:14px;opacity:0;transition:opacity .4s}
.svc__more::after{content:"";position:absolute;left:50%;top:7px;width:4px;height:8px;margin-left:-2px;border-radius:2px;background:#fff;animation:svcMore 1.8s ease-in-out infinite}
.svc--live .svc__stage[data-step="0"] .svc__more{opacity:1}
@keyframes svcMore{0%{transform:translateY(0);opacity:1}70%,100%{transform:translateY(14px);opacity:0}}
@media (min-width:900px) and (max-height:640px){.svc--live .svc-step h3,.svc h2{font-size:clamp(1.6rem,2.5vw,2.2rem)}.svc--live .svc-step__w{top:calc(var(--svc-top) + (100% - var(--svc-top))/2 - 2.6rem)}.svc--live .svc__rail{bottom:3.4rem}.svc__cta{margin-top:1rem;gap:.55rem}.svc__cta a{min-height:46px;padding:.5rem 1.05rem;font-size:1rem}.svc--live .svc__more{display:none}}
@media (max-width:899px){
  .svc--live .svc__track{height:470vh;height:470svh}
  .svc--live{--svc-words:16.4rem;--svc-bh:min(124vw,calc((100svh - var(--svc-top) - var(--svc-words))*1.45),780px)}
  .svc--live .svc__box,.svc--live:not(.svc--cv) .svc-step.is-on picture{top:calc(var(--svc-top) - var(--svc-bh)*.085);right:auto;left:50%;transform:translateX(-50%);height:var(--svc-bh);width:calc(var(--svc-bh)*.8);aspect-ratio:auto}
  .svc--live .svc__stage{--svc-edge:rgba(0,0,0,calc(1 - var(--fade,0)));--svc-mask:linear-gradient(#000 86%,transparent 100%),linear-gradient(90deg,var(--svc-edge),#000 15%,#000 85%,var(--svc-edge))}
  .svc--live .svc__cv,.svc--live:not(.svc--cv) .svc-step.is-on picture{-webkit-mask-image:var(--svc-mask) !important;mask-image:var(--svc-mask) !important;-webkit-mask-composite:source-in;mask-composite:intersect}
  .svc--live .svc__glow{background:radial-gradient(90% 42% at 50% 36%,var(--svc-g),transparent 74%)}
  .svc--live .svc__stage::after{content:"";position:absolute;left:0;right:0;bottom:0;height:calc(var(--svc-words) + 3.4rem);background:linear-gradient(rgba(8,22,49,0),rgba(8,22,49,.9) 3.4rem,#081631 5rem);z-index:1}
  .svc--live .svc__steps{z-index:2}
  .svc--live .svc-step:nth-child(n) .svc-step__w{left:var(--pad-x);right:var(--pad-x);width:auto;max-width:34rem;margin-inline:auto;top:calc(100% - var(--svc-words) + 2.9rem);transform:translateY(18px)}
  .svc--live .svc-step.is-on .svc-step__w{transform:none}
  .svc--live .svc-step h3,.svc--live h2{font-size:clamp(1.12rem,5.5vw,2rem);line-height:1.14}
  .svc--live .svc-step p{font-size:1.02rem;line-height:1.45;margin-top:.5rem}
  .svc--live .svc-step p.svc-k{display:none}
  .svc--live .svc__rail{left:var(--pad-x);right:var(--pad-x);max-width:34rem;margin-inline:auto;justify-content:space-between;gap:.6rem;bottom:auto;top:calc(100% - var(--svc-words))}
  .svc__ticks li+li::before{width:5px}
  .svc__skip{font-size:.92rem}
  .svc--live .svc__cta{margin-top:.8rem}.svc--live .svc__cta a{min-height:46px;padding:.5rem 1.15rem;font-size:1rem}
  .svc-tick b{display:none}
  .svc-tag em{font-size:.86rem;padding:.4rem .6rem}
  .svc--live .svc__more{display:none}
}
@media (max-width:767px){.svc{--svc-top:var(--header-h)}.svc--live{--svc-words:17.5rem}.svc--live .svc__cta a+a{display:none}}
@media (max-width:399px){.svc__skip span{display:none}}
@media (max-width:767px) and (max-height:610px){.svc--live{--svc-words:17.8rem}.svc--live .svc-step p{font-size:.95rem;line-height:1.38;margin-top:.35rem}.svc--live .svc-step:nth-child(n) .svc-step__w{top:calc(100% - var(--svc-words) + 2.7rem)}.svc--live .svc__cta{margin-top:.55rem}.svc--live .svc__cta a{min-height:44px;padding:.35rem 1.05rem}}
@media print{.svc{display:none !important}}
"""

# "overflow: clip" came to Safari with iOS 16, the same release that can open AVIF. An iPad or iPhone stuck on iOS 15 gets
# the still version from the start: no frames it can't open, no reliance on sticky (24 Dec 2026).
GATE = ('<script>(function(s){try{var m=window.matchMedia,c=navigator.connection||{},a={};try{a=JSON.parse(localStorage.getItem("tt_a11y")||"{}")}catch(e){}'
        'if(!m("(prefers-reduced-motion: reduce)").matches&&!a.reduce&&!c.saveData&&!/2g/.test(c.effectiveType||"")&&!(a.text>1&&m("(max-width:899px)").matches)&&"IntersectionObserver"in window&&'
        'window.createImageBitmap&&CSS.supports("height","100svh")&&CSS.supports("overflow","clip"))(s.classList.add("svc--live"),document.documentElement.classList.add("svc-on"))}catch(e){}})(document.currentScript.parentNode)</script>')

_TICK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'


def _min(css):
    import re
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s*\n\s*', '', css)
    return css.strip()


def _pic(n, alt):
    p = f'/images/svc/%s-{n}.%s?v={VER}'
    return (f'<picture><source media="(max-width:899px)" type="image/avif" srcset="{p % ("m", "avif")}" width="760" height="950">'
            f'<source media="(max-width:899px)" type="image/webp" srcset="{p % ("m", "webp")}" width="760" height="950">'
            f'<source type="image/avif" srcset="{p % ("d", "avif")}">'
            f'<img src="{p % ("d", "webp")}" width="1280" height="720" alt="{alt}" loading="lazy" decoding="async"></picture>')


def section(kicker="What a service really means", skip=("Skip", "#plans", "to the prices"), indent="    ",
            cta=(("See the home plan", "/home-it-support-plans/"), ("Call 01202 775566", "tel:+441202775566"))):
    """The whole section, on one page once (it has fixed ids)."""
    out = [f'<section class="svc" id="inside-a-service" aria-labelledby="svc-title" data-svc>', '  ' + GATE,
           f'  <style data-no-theme>{_min(CSS)}</style>',
           '  <div class="svc__track"><div class="svc__stage" data-step="0">',
           '    <div class="svc__glow" aria-hidden="true"></div>',
           '    <div class="svc__box" aria-hidden="true"><canvas class="svc__cv" width="16" height="9"></canvas><div class="svc__tags"></div></div>',
           '    <ol class="svc__steps">']
    for i, (h, p, alt, _) in enumerate(STEPS):
        tag = 'h2 id="svc-title"' if i == 0 else 'h3'
        k = f'<p class="svc-k">{kicker}</p>' if i == 0 else ''
        c = ''
        if i == len(STEPS) - 1:
            c = '<div class="svc__cta">' + ''.join(f'<a href="{u}">{t}</a>' for t, u in cta) + '</div>'
        out.append(f'      <li class="svc-step{" is-on" if i == 0 else ""}">{_pic(i + 1, alt)}<div class="svc-step__w">{k}<{tag}>{h}</{tag.split()[0]}><p>{p}</p>{c}</div></li>')
    out.append('    </ol>')
    ticks = ''.join(f'<li><button type="button" class="svc-tick"><span>{_TICK}</span><b>{t}</b></button></li>' for *_, t in STEPS if t)
    out.append(f'    <div class="svc__rail"><ol class="svc__ticks" aria-label="Parts of a service">{ticks}</ol><a class="svc__skip" href="{skip[1]}">{skip[0]}<span> {skip[2]}</span></a></div>')
    out.append('    <span class="svc__more" aria-hidden="true"></span>')
    out += ['  </div></div>', f'  <script type="module" src="/js/svc-stage.min.js?v={JSV}"></script>', '</section>']
    return '\n'.join(indent + x for x in out)


M1, M2 = "<!--svc-->", "<!--/svc-->"


def sync_home(html):
    """The homepage is edited by hand: its copy of the section sits between two markers and is rewritten from here."""
    i, j = html.find(M1), html.find(M2)
    if i < 0 or j < i:
        raise SystemExit("*** HOMEPAGE: the <!--svc--> markers are missing from index.html ***")
    return html[:i + len(M1)] + "\n" + section() + "\n    " + html[j:]


if __name__ == "__main__":            # python svc_stage.py -> refresh the homepage's copy without a full build
    import os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
    t = open(p, encoding="utf-8").read(); n = sync_home(t)
    if n != t: open(p, "w", encoding="utf-8").write(n)
    print("homepage: section", "rewritten" if n != t else "already in step")
