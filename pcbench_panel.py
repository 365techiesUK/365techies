# -*- coding: utf-8 -*-
"""pcbench_panel.py - the PC Benchmark's instrument panel (24 Dec 2026). Used on three pages through
build_pages.PCBENCH_TOOL: /pc-benchmark/, /computer-spec-checker/ and /free-pc-health-check/. The test itself is
js/pcbench-panel.js.

Before: a small button, a 132px ring, then a plan advert and an app advert ABOVE the actual results; the scores were white
on a white page. 1,362 visitors a month, no enquiries.
Now: one navy panel in both colour schemes. A dial you press to start, six readings in plain English that fill in as each
test runs, then a straight answer: how it did, its slowest part and what that means. "Ask a techie" comes straight after,
already knowing the score.

The navy panel, its buttons and the cards under it are the shared tool parts in css/stage.css (.tp, .tp__btn, .tp-under,
.tp-card). The panel lays itself out by its own width (container queries), because it sits in three different column widths.
Colours in the panel are fixed (data-no-theme): it is navy in light and dark alike. Everything under it uses the tokens."""
import math

import tool_ask

NAVY = '#081631'


def _pt(r, deg):
    a = math.radians(deg)
    return 200 + r * math.cos(a), 200 + r * math.sin(a)


def _arc(r, v0, v1):
    """An arc of the dial from value v0 to v1 (0-100). The dial runs 270 degrees, starting bottom left."""
    d0, d1 = 135 + 2.7 * v0, 135 + 2.7 * v1
    (x0, y0), (x1, y1) = _pt(r, d0), _pt(r, d1)
    return 'M%.2f %.2fA%g %g 0 %d 1 %.2f %.2f' % (x0, y0, r, r, 1 if d1 - d0 > 180 else 0, x1, y1)


def dial_svg():
    minor, major, labels = [], [], []
    for v in range(0, 101, 2):
        big = v % 10 == 0
        (x0, y0), (x1, y1) = _pt(150, 135 + 2.7 * v), _pt(137 if big else 143, 135 + 2.7 * v)
        (major if big else minor).append('M%.1f %.1fL%.1f %.1f' % (x0, y0, x1, y1))
        if v % 20 == 0:
            x, y = _pt(121, 135 + 2.7 * v)
            labels.append('<text x="%.1f" y="%.1f">%d</text>' % (x, y + 5, v))
    return ('<svg class="bmx__svg" viewBox="0 0 400 400" aria-hidden="true">'
            '<defs><linearGradient id="bmxg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2f8dff"/><stop offset="1" stop-color="#6be3ff"/></linearGradient></defs>'
            f'<path d="{_arc(186, 0, 39.4)}" class="bmx__z bmx__z--p"/><path d="{_arc(186, 40.6, 59.4)}" class="bmx__z bmx__z--a"/><path d="{_arc(186, 60.6, 100)}" class="bmx__z bmx__z--g"/>'
            f'<path d="{_arc(168, 0, 100)}" class="bmx__track"/><path d="{_arc(168, 0, 100)}" class="bmx__val" id="bm-ring" pathLength="100"/>'
            f'<path d="{"".join(minor)}" class="bmx__tk"/><path d="{"".join(major)}" class="bmx__tk bmx__tk--b"/><g class="bmx__lb">{"".join(labels)}</g></svg>')


def _ico(p):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'


# key, icon, plain name, what it is. The order is the order the tests run in.
PARTS = [
    ('single', '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v2M15 2v2M9 20v2M15 20v2M2 9h2M2 15h2M20 9h2M20 15h2"/>', 'One job at a time', 'Processor, one core'),
    ('multi', '<rect x="3" y="3" width="7.5" height="7.5" rx="1.6"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.6"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.6"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.6"/>', 'Lots at once', 'Processor, every core'),
    ('crypto', '<path d="M12 2.8 4.5 5.6v5.6c0 4.8 3.2 8 7.5 9.9 4.3-1.9 7.5-5.1 7.5-9.9V5.6z"/><path d="m9 11.8 2.2 2.2 4-4.2"/>', 'Secure websites', 'Encryption (SHA-256)'),
    ('mem', '<rect x="2.5" y="7" width="19" height="9" rx="1.6"/><path d="M6.5 10v3M10.2 10v3M13.8 10v3M17.5 10v3M5 16v2.4M9.7 16v2.4M14.3 16v2.4M19 16v2.4"/>', 'Memory', 'How fast it moves things'),
    ('gpu', '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8.5 21h7M12 17v4"/><path d="m10 7.8 5 2.7-5 2.7z"/>', 'Pictures and games', 'Graphics'),
    ('store', '<path d="M4 7.5 7 3.6h10l3 3.9v11a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><path d="M4 13.5h16M8 17h.01M11.5 17h.01"/>', 'Opening and saving', 'Storage, as the browser sees it'),
]


def _parts():
    return ''.join(
        f'<li class="bmx__part" data-k="{k}"><span class="bmx__ico">{_ico(i)}</span><span class="bmx__n"><b>{n}</b><small>{t}</small></span>'
        '<span class="bmx__v"></span><span class="bmx__bar"><i></i></span><p class="bmx__why"></p></li>' for k, i, n, t in PARTS)


CSS = '''<style data-no-theme>
.bmx__panel{display:grid;gap:1.6rem clamp(1.4rem,3.4vw,3.2rem);grid-template-columns:minmax(0,1fr)}
.bmx__dialcol{display:grid;justify-items:center;align-content:center;gap:.9rem;min-width:0}
.bmx__dial{position:relative;width:min(100%,400px);aspect-ratio:1;margin-bottom:-7%}
.bmx__svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.bmx__z{fill:none;stroke-width:4;stroke-linecap:round;opacity:.75}.bmx__z--p{stroke:var(--p)}.bmx__z--a{stroke:var(--a)}.bmx__z--g{stroke:var(--g)}
.bmx__track,.bmx__val{fill:none;stroke-width:15;stroke-linecap:round}.bmx__track{stroke:rgba(150,195,255,.13)}
.bmx__val{stroke:url(#bmxg);stroke-dasharray:0 200;opacity:0;transition:stroke-dasharray .28s linear}
.bmx__tk{fill:none;stroke:rgba(190,215,250,.34);stroke-width:1.4}.bmx__tk--b{stroke:rgba(222,236,255,.8);stroke-width:2.2}
.bmx__lb text{fill:#cfe0f7;font:600 14px var(--font-body);text-anchor:middle}
.bmx__needle{position:absolute;inset:0;transform:rotate(-135deg);transition:transform .28s linear;opacity:0;pointer-events:none;will-change:transform}
.bmx__needle i{position:absolute;left:50%;top:8%;width:15px;height:15px;margin:-7.5px 0 0 -7.5px;border-radius:50%;background:#fff;box-shadow:0 0 0 5px rgba(120,205,255,.35),0 0 26px 8px rgba(90,180,255,.75)}
.bmx__panel:not([data-state=ready]) :is(.bmx__val,.bmx__needle){opacity:1}
#bm-canvas{position:absolute;left:22%;top:22%;width:56%;height:56%;border-radius:50%;object-fit:cover;opacity:0}
.bmx__panel[data-phase=gpu] #bm-canvas{opacity:.62}
.bmx__start{position:absolute;left:23.5%;top:23.5%;width:53%;height:53%;border:0;border-radius:50%;cursor:pointer;color:#fff;font:600 1.5rem/1.1 var(--font-display);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.3rem;background:radial-gradient(circle at 34% 26%,#2c9df0 0,#0b6cb4 46%,#0a6b34 118%);box-shadow:0 0 0 7px rgba(130,195,255,.17),0 0 60px 6px rgba(50,150,255,.5),inset 0 2px 1px rgba(255,255,255,.45),inset 0 -14px 26px rgba(0,16,50,.42);transition:transform .2s,box-shadow .3s}
.bmx__start svg{width:30px;height:30px;fill:#fff;margin-left:5px}.bmx__start small{font:500 .95rem/1.25 var(--font-body);opacity:.96}
.bmx__start:hover{transform:scale(1.035);box-shadow:0 0 0 9px rgba(130,195,255,.25),0 0 78px 12px rgba(50,150,255,.65),inset 0 2px 1px rgba(255,255,255,.5),inset 0 -14px 26px rgba(0,16,50,.35)}
.bmx__start:active{transform:scale(.985)}.bmx__start:focus-visible{outline:4px solid #ffd36b;outline-offset:6px}
.bmx__read{position:absolute;inset:25% 20%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;text-shadow:0 2px 18px rgba(3,12,34,.9)}
.bmx__read b{font:600 clamp(3.4rem,23cqw,5.6rem)/.95 var(--font-display);letter-spacing:-.03em;font-variant-numeric:tabular-nums;color:var(--c,#fff)}
.bmx__read span{font-size:1.02rem;line-height:1.3;color:#dce9fb;margin-top:.45rem}
.bmx__read[hidden],.bmx__verdict[hidden],.bmx__start[hidden]{display:none}.bmx__verdict:focus{outline:none}
.bmx__phase{margin:0;min-height:1.5em;text-align:center;color:#fff;font-weight:600;font-size:1.1rem;line-height:1.35}
.bmx__parts{list-style:none;margin:0;padding:0;display:grid;gap:.6rem;align-content:center;min-width:0}
.bmx__part{position:relative;display:grid;grid-template-columns:2.6rem minmax(0,1fr) auto;gap:.1rem .85rem;align-items:center;align-content:start;margin:0;padding:.75rem 1rem .85rem;border-radius:18px;border:1px solid var(--hl);background:rgba(10,27,60,.55);transition:border-color .3s,background .3s}
.bmx__ico{width:2.6rem;height:2.6rem;display:grid;place-items:center;border-radius:13px;background:rgba(130,185,255,.14);color:#a9d5ff}.bmx__ico svg{width:1.45rem;height:1.45rem}
.bmx__n{min-width:0}.bmx__n b{display:block;color:#fff;font-weight:600;font-size:1.06rem;line-height:1.25}.bmx__n small{display:block;color:var(--s);font-size:.92rem;line-height:1.3}
.bmx__v{color:#fff;font-weight:700;font-size:1.35rem;font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.bmx__v small{display:block;color:var(--s);font-weight:500;font-size:.85rem;line-height:1.25}
.bmx__bar{grid-column:1/-1;height:6px;margin-top:.55rem;border-radius:9px;background:rgba(150,195,255,.15);overflow:hidden}
.bmx__bar i{display:block;height:100%;width:100%;border-radius:9px;transform:scaleX(0);transform-origin:0 50%;background:linear-gradient(90deg,#2f8dff,#6be3ff);transition:transform .3s linear}
.bmx__why{grid-column:1/-1;margin:.55rem 0 0;color:#d3e1f5;font-size:.98rem;line-height:1.45}.bmx__why:empty{display:none}
.bmx__part.is-on{border-color:#6cc6ff;background:rgba(28,84,160,.6);box-shadow:0 0 34px -6px rgba(80,175,255,.7)}
.bmx__part[data-b=g]{--c:var(--g)}.bmx__part[data-b=a]{--c:var(--a)}.bmx__part[data-b=p]{--c:var(--p)}
.bmx__part[data-b] .bmx__bar i{background:var(--c)}.bmx__part[data-b] .bmx__v{color:var(--c)}
.bmx__panel[data-b=g]{--c:var(--g)}.bmx__panel[data-b=a]{--c:var(--a)}.bmx__panel[data-b=p]{--c:var(--p)}
.bmx__panel[data-b] .bmx__val{stroke:var(--c);transition-duration:1.1s;transition-timing-function:cubic-bezier(.25,.8,.3,1)}
.bmx__panel[data-b] .bmx__needle{transition:transform 1.1s cubic-bezier(.25,.8,.3,1)}
.bmx__verdict{align-self:center;min-width:0}
.bmx__verdict .bmx__band{margin:0 0 .5rem;font:600 clamp(2rem,6.4cqw,3.5rem)/1.04 var(--font-display);letter-spacing:-.02em;color:var(--c,#fff)}
.bmx__verdict p{margin:0 0 .9rem;color:#dce8f9;font-size:1.12rem;line-height:1.55;max-width:34em}
.bmx__verdict p b{color:#fff}.bmx__than{font-weight:600}
.bmx__foot{margin:0;color:var(--s);font-size:1rem;line-height:1.55;max-width:70em}.bmx__foot b{color:#fff;font-weight:600}
.bmx__foot p{margin:0}.bmx__foot p+p{margin-top:.35rem}
.bmx__panel[data-state=done] .bmx__hint,.bmx__panel[data-state=done] .bmx__phase{display:none}
@media (prefers-reduced-motion:no-preference){.bmx__start{animation:bmxb 3.4s ease-in-out infinite}.bmx__start:hover{animation:none}
@keyframes bmxb{50%{box-shadow:0 0 0 13px rgba(130,195,255,.1),0 0 84px 16px rgba(50,150,255,.62),inset 0 2px 1px rgba(255,255,255,.45),inset 0 -14px 26px rgba(0,16,50,.42)}}}
.bmx__panel:is([data-phase=multi],[data-phase=gpu]) *{transition:none!important;animation:none!important}
@media (prefers-reduced-motion:reduce){.bmx *{transition:none!important}}
@media (min-width:1000px) and (max-height:820px){.bmx__dial{max-width:340px}.bmx__panel{padding-block:1.7rem}}
@container (min-width:600px){.bmx__parts{grid-template-columns:1fr 1fr}.bmx__read b{font-size:5.2rem}}
@container (min-width:900px){.bmx__panel{grid-template-columns:minmax(0,392px) minmax(0,1fr);grid-template-areas:"d s" "f f"}.bmx__dialcol{grid-area:d}.bmx__parts{grid-area:s}.bmx__foot{grid-area:f}
.bmx__panel[data-state=done]{grid-template-areas:"d v" "s s" "f f"}.bmx__verdict{grid-area:v}.bmx__panel[data-state=done] .bmx__parts{grid-template-columns:repeat(3,minmax(0,1fr))}}
.bm-fix-cta{display:flex;gap:.7rem;flex-wrap:wrap;align-items:center;margin-top:auto}.bm-fix-cta .button{min-height:52px;padding-inline:1.35rem}
.bm-fix,.bm-app{display:flex;flex-direction:column}.bm-app[hidden],.bm-fix[hidden],.ask[hidden]{display:none}
.bm-app__fine,.bm-submit-note{font-size:.94rem!important;line-height:1.5}
.bm-scale{position:relative;height:14px;margin:2.6rem 0 0;border-radius:9px;background:linear-gradient(90deg,#d8412f,#e6a51c 46%,#17904a 76%)}
.bm-scale-me{position:absolute;top:-8px;width:6px;height:30px;margin-left:-3px;border-radius:4px;background:var(--ink);box-shadow:0 0 0 3px var(--bg-2);transition:left 1.1s cubic-bezier(.25,.8,.3,1);font-style:normal}
.bm-scale-me b{position:absolute;bottom:34px;left:50%;transform:translateX(-50%);font-size:1rem;color:var(--ink);white-space:nowrap}
.bm-scale-ticks{display:grid;grid-template-columns:repeat(4,1fr);gap:.5rem;margin:.7rem 0 0;font-size:.95rem;line-height:1.3}.bm-scale-ticks span:nth-child(n+2){text-align:center}.bm-scale-ticks span:last-child{text-align:right}
.bm-chart{margin-top:2.2rem}.bm-chart[hidden],.bm-hist[hidden],.bm-hist-axis[hidden]{display:none}
.bm-hist{display:flex;align-items:flex-end;gap:3px;height:120px;margin-top:1.4rem;border-bottom:1px solid var(--line)}
.bm-hist i{flex:1;min-height:3px;border-radius:5px 5px 0 0;background:color-mix(in srgb,var(--cyan) 38%,transparent);position:relative}
.bm-hist i.me{background:var(--green)}.bm-hist i.me::after{content:"You";position:absolute;bottom:100%;left:50%;transform:translateX(-50%);font:700 .95rem var(--font-body);font-style:normal;color:var(--green-soft)}
.bm-hist-axis{display:flex;justify-content:space-between;font-size:.92rem;margin-top:.3rem}
.bm-chart-line{margin:.8rem 0 0!important;font-size:1.12rem;font-weight:600;color:var(--ink)}.bm-chart-line small{display:block;font-weight:400;font-size:.98rem;color:var(--muted);margin-top:.15rem}
.bm-refs{margin-top:.9rem;font-size:.95rem}.bm-refs:empty{display:none}
.bm-submit{display:flex;gap:.7rem 1.1rem;align-items:center;flex-wrap:wrap;margin-top:1.2rem;padding-top:1.2rem;border-top:1px solid var(--line)}.bm-submit-note{flex:1 1 20rem}
.bm-ghost{background:transparent;border:1.5px solid var(--line);border:1.5px solid color-mix(in srgb,var(--ink) 34%,transparent);color:var(--ink)}.bm-ghost.done,.bm-share.done{border-color:var(--green);color:var(--green-soft)}
.bm-actions{display:flex;gap:.7rem;flex-wrap:wrap}
.bm-note{margin:0!important;padding:.8rem 1.1rem;border-radius:16px;border:1px solid var(--line);background:color-mix(in srgb,var(--gold) 9%,transparent);color:var(--ink)}
#bm-notes{display:grid;gap:.6rem}#bm-notes:empty{display:none}
.bm-powered{text-align:center;font-size:.95rem;color:var(--muted);margin:1.3rem auto 0;max-width:64ch;line-height:1.5}
@container (min-width:900px){.tp-under>#bm-notes{grid-column:1/-1}}
@container (max-width:560px){.bm-fix-cta .button,.bm-actions .button,.bm-submit .button{width:100%;justify-content:center;text-align:center}.bm-scale-ticks{font-size:.86rem}.bmx__part .bmx__v small{display:none}}
</style>'''

HTML = '''    <section class="section" aria-label="PC benchmark" id="benchtool">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow eyebrow--center mono" data-reveal>// FREE PC BENCHMARK</p>
          <h2 class="section-title section-title--center" data-title>How fast is your computer, really?<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Six real tests &mdash; <strong>processor (single &amp; all cores), encryption, memory, graphics and storage</strong> &mdash; run live in your browser with a clear score, honest advice and a share card. No downloads, no sign-up.</p>
        </div>
        <div id="bm" class="bmx tp-wrap">
          <div class="tp bmx__panel" id="bm-panel" data-state="ready">
            <div class="bmx__dialcol">
              <div class="bmx__dial">
                __DIAL__
                <div class="bmx__needle" id="bm-needle" aria-hidden="true"><i></i></div>
                <canvas id="bm-canvas" width="640" height="360" aria-hidden="true"></canvas>
                <button type="button" class="bmx__start" id="bm-start"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.6v16.8a1 1 0 0 0 1.5.86l14-8.4a1 1 0 0 0 0-1.72l-14-8.4A1 1 0 0 0 6 3.6z"/></svg>Start<small>about 20 seconds</small></button>
                <div class="bmx__read" id="bm-read" hidden><b id="bm-score">0</b><span id="bm-read-l">out of 100</span></div>
              </div>
              <p class="bmx__phase" id="bm-phase" role="status">Press Start to test this computer</p>
            </div>
            <div class="bmx__verdict" id="bm-verdict" tabindex="-1" hidden></div>
            <ol class="bmx__parts" id="bm-parts" aria-label="The six tests">__PARTS__</ol>
            <div class="bmx__foot">
              <p id="bm-device"></p>
              <p class="bmx__hint">It works your computer hard for a few seconds, so the fan may spin up. That&rsquo;s normal and does no harm. For the fairest score, close other programs and plug a laptop in. Nothing is installed.</p>
            </div>
          </div>
          <div class="bm-results" id="bm-results" hidden>
            <div class="tp-under">
              __ASK__
              <div class="tp-card bm-fix" id="bm-fix"></div>
              <div class="tp-card bm-app" id="bm-app" hidden>
                <h3 class="bm-app__h">See inside it, free</h3>
                <p class="bm-app__p">A browser can only time your computer. Our free Windows app, <b>365 PC Manager</b>, checks the rest.</p>
                <p class="bm-app__fine">Free for Windows 10 and 11, no sign-up. Made by us, a family IT firm in Bournemouth since 1995, and digitally signed by 365 Techies Ltd. No fake errors, no scare tactics.</p>
                <div class="bm-fix-cta"><a class="button primary" href="__PCMSETUP__" download>Download 365 PC Manager free &#8595;</a><a class="button bm-ghost" href="/free-pc-health-check/">What else it checks</a></div>
              </div>
              <div id="bm-notes"></div>
              <div class="tp-card tp-wide">
                <h3>Where yours lands</h3>
                <div class="bm-scale"><i class="bm-scale-me" id="bm-scale-me" style="left:0"><b>You</b></i></div>
                <div class="bm-scale-ticks"><span>Older laptop, hard drive</span><span>Office PC, about 2017</span><span>Newer, mid-range</span><span>High-end desktop</span></div>
                <div class="bm-chart" id="bm-chart" hidden>
                  <div class="bm-hist" id="bm-hist" hidden></div>
                  <div class="bm-hist-axis" id="bm-hist-axis" hidden><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
                  <p class="bm-chart-line" id="bm-chart-line"></p>
                </div>
                <div class="bm-refs">__BENCH_REF_LIST__</div>
                <div class="bm-submit" id="bm-submit">
                  <button type="button" class="button bm-ghost" id="bm-add">Add my score to the chart</button>
                  <p class="bm-submit-note" id="bm-add-note">Anonymous: your score, the six sub-scores, thread count, browser, operating system and the graphics card name where your browser shares it. Nothing personal is sent or kept, and each computer counts once.</p>
                </div>
              </div>
              <div class="bm-actions tp-wide">
                <button type="button" class="button bm-ghost" id="bm-dl">Download my score card &#8595;</button>
                <button type="button" class="button bm-ghost" id="bm-copy">Copy my results</button>
                <button type="button" class="button bm-ghost" data-ttshare data-share-title="Free PC Benchmark" data-share-text="Test how fast your computer really is - free, in your browser, no download:">Share this free tool</button>
              </div>
            </div>
          </div>
        </div>
        <p class="bm-powered">This is a quick test inside your browser. Real speed also depends on what starts up with Windows, the health of the drive, updates and malware. Scores are our own 0&ndash;100 scale and aren&rsquo;t comparable with native benchmark suites.</p>
      </div>
      __CSS__
      <script src="/js/pcbench-panel.min.js?v=__BENCHV__" defer></script>
    </section>'''


def tool():
    ask = tool_ask.box('bm-ask', 'PC Benchmark score', 'Not sure what that means? Ask a techie',
                       'Send us your score. We&rsquo;ll tell you, in plain English, what would make a difference and what isn&rsquo;t worth paying for. We help people anywhere in the UK.')
    return (HTML.replace('__DIAL__', dial_svg()).replace('__PARTS__', _parts()).replace('__ASK__', ask).replace('__CSS__', CSS))
