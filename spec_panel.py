# -*- coding: utf-8 -*-
"""spec_panel.py - the PC Hardware Checker's result (24 Dec 2026), on /computer-spec-checker/. The reading itself is
js/spec-panel.js.

Before: an empty heading, a 1-2-3 row that did nothing, a list of grades down one side, then ten half-empty boxes. The
page is our second busiest from Google and gave no way to ask a person about the result.
Now: one navy panel. A lifelike laptop with the visitor's OWN details on its screen (real text laid into the photograph,
see fit() in the script), the plain answer beside it, six things worth knowing, then the free app and "Ask a techie", then
every reading in full.

The shared parts (.tp panel, .tp__btn, .tp-under, .tp-card) are in css/stage.css. Colours inside the panel are fixed, so
it is navy in light and dark alike. LCD holds the corners of the laptop's screen, as percentages of the picture; they come
from the picture's own render (D:/claude/site-revamp-3d/out/hero/close.json)."""
import app_look
import tool_ask

LCD = '37.471,2.193,97.809,6.331,91.25,67.935,31.261,56.433'


def _ico(p):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'


# key, icon, label. The script fills in the value, the grade and the line under it.
TILES = [
    ('os', '<path d="M3.5 5.6 11 4.5v7H3.5zM12.6 4.3 20.5 3v8.5h-7.9zM3.5 12.9H11v7l-7.5-1.1zM12.6 12.9h7.9v8.4l-7.9-1.3z"/>', 'Windows'),
    ('ram', '<rect x="2.5" y="7" width="19" height="9" rx="1.6"/><path d="M6.5 10v3M10.2 10v3M13.8 10v3M17.5 10v3M5 16v2.4M9.7 16v2.4M14.3 16v2.4M19 16v2.4"/>', 'Memory'),
    ('cpu', '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v2M15 2v2M9 20v2M15 20v2M2 9h2M2 15h2M20 9h2M20 15h2"/>', 'Processor'),
    ('gpu', '<rect x="2.5" y="6" width="19" height="11" rx="2"/><circle cx="9" cy="11.5" r="2.7"/><path d="M15 9.4h3.4M15 13.6h3.4M5.5 17v3M9.5 17v3"/>', 'Graphics'),
    ('disp', '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8.5 21h7M12 17v4"/>', 'Screen'),
    ('hid', '<rect x="4.5" y="10.5" width="15" height="10" rx="2.4"/><path d="M8 10.5V7.4a4 4 0 0 1 8 0v3.1M12 14.4v2.4"/>', 'Hidden from websites'),
]


def _tiles():
    return ''.join(f'<li class="spx__t" data-t="{k}"><span class="spx__ico">{_ico(i)}</span><span class="spx__l">{l}</span><span class="spx__tag"></span>'
                   '<b class="spx__v">Reading&hellip;</b><p class="spx__p"></p></li>' for k, i, l in TILES)


CSS = '''<style data-no-theme>
.spx{display:grid;gap:1.4rem clamp(1.4rem,3.4vw,3rem);grid-template-columns:minmax(0,1fr)}
.spx__pic{position:relative;width:min(100%,520px);margin:0 auto;aspect-ratio:900/645}
.spx__pic img{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 26px 26px rgba(2,8,24,.6))}
.spx__lcd{position:absolute;left:0;top:0;width:640px;height:400px;transform-origin:0 0;overflow:hidden;border-radius:7px;background:#0d2c56 center/cover no-repeat;background-image:image-set(url(/images/stage/beach-560.avif) type("image/avif"),url(/images/stage/beach-560.webp) type("image/webp"));opacity:0;transition:opacity .7s;backface-visibility:hidden}
.spx__lcd.on{opacity:1}
.spx__lcd::after{content:"";position:absolute;inset:0;background:linear-gradient(118deg,rgba(255,255,255,.2) 0,rgba(255,255,255,.05) 27%,rgba(255,255,255,0) 28%)}
.spx__win{position:absolute;left:36px;top:24px;width:568px;height:352px;border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 18px 44px rgba(3,14,36,.5);color:#0b1b36;font-family:var(--font-body)}
.spx__wt{margin:0;height:54px;padding:0 24px;display:flex;align-items:center;gap:13px;background:#e6eef8;font-weight:700;font-size:28px;color:#0b2a55}
.spx__wt i{width:20px;height:20px;border-radius:6px;background:linear-gradient(135deg,#1d97e3,#0a8a2a)}
.spx__win ul{list-style:none;margin:0;padding:7px 24px 0;display:grid;gap:0}
.spx__win li{display:flex;align-items:center;gap:16px;height:56px;margin:0;font-size:35px;font-weight:600;line-height:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;opacity:.16;transition:opacity .35s}
.spx__win li::before{content:"";flex:none;width:30px;height:30px;border-radius:50%;background:#cfdcec;transition:background .35s}
.spx__win li.on{opacity:1}.spx__win li.on::before{background:#0a7a22 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 12.6 4 4 8-9'/%3E%3C/svg%3E") center/19px no-repeat}
.spx__win li.on:is([data-s=hid],[data-s=info])::before{background:#8ea2bd}
.spx__win li.on[data-s=warn]::before{background:#c77700 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3.4' stroke-linecap='round'%3E%3Cpath d='M12 6v8M12 18h.01'/%3E%3C/svg%3E") center/19px no-repeat}
.spx__win li.on[data-s=bad]::before{background:#c42b1c url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3.4' stroke-linecap='round'%3E%3Cpath d='M12 6v8M12 18h.01'/%3E%3C/svg%3E") center/19px no-repeat}
.spx__wf{position:absolute;left:0;right:0;bottom:0;margin:0;height:58px;padding:0 24px;display:flex;align-items:center;font-size:29px;font-weight:700;background:#eef4fb;color:#0a5fa3}
.spx__wf[data-s=good]{background:#e3f5e7;color:#0a6b1f}.spx__wf[data-s=warn]{background:#fdf1dc;color:#7a4a00}.spx__wf[data-s=bad]{background:#fde7e4;color:#9d2015}
.spx__sweep{position:absolute;left:0;right:0;top:0;height:40%;transform:translateY(-100%);background:linear-gradient(180deg,rgba(108,200,255,0),rgba(108,200,255,.5));border-bottom:3px solid #9fdcff;display:none}
.spx__say{min-width:0;align-self:center}
.spx .spx__eye{margin:0 0 .5rem;font:600 1rem/1.35 var(--font-body);letter-spacing:0;color:#a9d5ff}
.spx__big{margin:0 0 .55rem;font:600 clamp(1.95rem,5.6cqw,3.15rem)/1.06 var(--font-display);letter-spacing:-.02em;color:#fff;text-wrap:balance}
.spx__sum{margin:0;color:#dce8f9;font-size:1.16rem;line-height:1.5;max-width:32em}
.spx__sum b{color:#fff}.spx[data-worst=good] .spx__sum b{color:var(--g)}.spx[data-worst=warn] .spx__sum b{color:var(--a)}.spx[data-worst=bad] .spx__sum b{color:var(--p)}
.spx__tiles{list-style:none;margin:0;padding:0;display:grid;gap:.7rem;min-width:0}
.spx__t{--c:var(--i);position:relative;display:grid;grid-template-columns:2.6rem minmax(0,1fr) auto;gap:.1rem .85rem;align-items:center;align-content:start;margin:0;padding:.95rem 1.1rem 1.05rem;border-radius:20px;border:1px solid var(--hl);background:rgba(10,27,60,.55);min-height:8.4rem;transition:opacity .4s,transform .4s}
.spx__t[data-s=good],.spx__t[data-s=ok]{--c:var(--g)}.spx__t[data-s=warn]{--c:var(--a)}.spx__t[data-s=bad]{--c:var(--p);border-color:rgba(255,131,114,.6);background:rgba(96,24,30,.42)}
.spx__t[data-t=hid]{border-style:dashed;border-color:rgba(150,205,255,.5)}
.spx__ico{width:2.6rem;height:2.6rem;display:grid;place-items:center;border-radius:13px;background:rgba(130,185,255,.14);color:#a9d5ff}.spx__ico svg{width:1.45rem;height:1.45rem}
.spx__l{color:var(--s);font-size:1rem;line-height:1.3}
.spx__tag{font-size:.95rem;font-weight:700;color:var(--c);white-space:nowrap;display:inline-flex;align-items:center;gap:.4rem}
.spx__tag:not(:empty)::before{content:"";width:.6rem;height:.6rem;border-radius:50%;background:var(--c)}
.spx__v{grid-column:1/-1;margin:.55rem 0 0;color:#fff;font-weight:600;font-size:1.24rem;line-height:1.28;overflow-wrap:anywhere}
.spx__p{grid-column:1/-1;margin:.3rem 0 0;color:#d3e1f5;font-size:1rem;line-height:1.48}
.spx__p a{color:#a9d9ff;font-weight:600;text-underline-offset:3px}.spx__p a:hover{color:#fff}
.spx__foot{margin:0;color:var(--s);font-size:1rem;line-height:1.55;max-width:70em}
.spx[data-state=scan] .spx__t{opacity:.55}
.spx-app h3{margin-bottom:.4rem}.spx-app{display:flex;flex-direction:column}
.spx-shot{display:grid;place-items:end center;flex:1 1 auto;margin:1.2rem 0 0}.spx-shot picture{display:contents}.spx-shot img{display:block;width:min(100%,360px);height:auto}
.spx-cta{display:flex;flex-wrap:wrap;gap:.7rem;align-items:center}.spx-cta .button{min-height:52px;padding-inline:1.35rem}
.spx-fine{font-size:.94rem!important;line-height:1.5}
.spx-plan{display:flex;flex-wrap:wrap;gap:.8rem 1.6rem;align-items:center;justify-content:space-between;padding-block:1.2rem!important}.spx-plan p{margin:0;flex:1 1 30rem}
.spx-all__g{columns:3 270px;column-gap:2.2rem;margin:.2rem 0 1.3rem}
.spx-all__g section{break-inside:avoid;margin:0 0 1.35rem;padding:0}
.spx-all__g h4{margin:0 0 .15rem;font:600 1.06rem/1.3 var(--font-body);color:var(--ink)}
.spc-row{display:flex;justify-content:space-between;gap:1rem;padding:.42rem 0;border-bottom:1px solid var(--line);font-size:1rem;line-height:1.4}
.spc-row b{font-weight:400!important;color:var(--muted)!important;flex:none;max-width:48%}.spc-row>span{text-align:right;font-weight:600;color:var(--ink);overflow-wrap:anywhere}
.spc-approx{display:block;font-weight:400;font-size:.92rem;color:var(--muted);line-height:1.35}
.spc-batt{height:8px;border-radius:9px;background:color-mix(in srgb,var(--ink) 12%,transparent);overflow:hidden;margin:.55rem 0}.spc-battfill{height:100%;width:0;border-radius:9px;transition:width 1.2s cubic-bezier(.2,.7,.3,1)}
.spc-caveat{margin:1.2rem 0 0!important;font-size:.95rem;line-height:1.55}
@media (prefers-reduced-motion:no-preference){.spx[data-state=scan] .spx__sweep{display:block;animation:spxs 1.15s ease-in-out infinite alternate}@keyframes spxs{to{transform:translateY(250%)}}
.spx[data-state=done] .spx__t{animation:spxt .55s cubic-bezier(.2,.8,.3,1) backwards}.spx__t:nth-child(2){animation-delay:.07s!important}.spx__t:nth-child(3){animation-delay:.14s!important}.spx__t:nth-child(4){animation-delay:.21s!important}.spx__t:nth-child(5){animation-delay:.28s!important}.spx__t:nth-child(6){animation-delay:.35s!important}
@keyframes spxt{from{opacity:0;transform:translateY(14px)}}}
@media (min-width:1000px) and (max-height:820px){.spx{padding-block:1.6rem}.spx__pic{width:min(100%,430px)}}
@container (min-width:600px){.spx__tiles{grid-template-columns:1fr 1fr}}
@container (min-width:900px){.spx{grid-template-columns:minmax(0,1fr) minmax(0,1.12fr);grid-template-areas:"p s" "t t" "f f"}.spx__pic{grid-area:p}.spx__say{grid-area:s}.spx__tiles{grid-area:t;grid-template-columns:repeat(3,minmax(0,1fr))}.spx__foot{grid-area:f}}
@container (max-width:560px){.spx-cta .button{width:100%;justify-content:center;text-align:center}.spx__t{min-height:0}.spx__pic{width:92%}.tp__acts.spx-one{grid-template-columns:1fr}}
.tp-under[data-first=ask]>.ask{order:-1}
@container (min-width:900px){#spc-report{grid-template-columns:repeat(2,minmax(0,1fr))}#spc-report>.ask{grid-row:auto}#spc-report>.ask.tp-wide,#spc-report>.spx-app.tp-wide{grid-column:1/-1}}
</style>'''

HTML = '''    <section class="section" aria-label="PC hardware checker" id="spectool">
      <div class="wrap">
        <div id="spc" class="tp-wrap">
          <div class="tp spx" id="spc-panel" data-state="scan">
            <div class="spx__pic" id="spc-pic" data-lcd="__LCD__">
              <picture><source srcset="/images/stage/laptop-live-900.avif" type="image/avif"><img src="/images/stage/laptop-live-900.webp" width="900" height="645" alt="" decoding="async"></picture>
              <div class="spx__lcd" id="spc-lcd" aria-hidden="true"><div class="spx__win"><p class="spx__wt"><i></i>This computer</p><ul id="spc-lcdlist"><li>Windows</li><li>Memory</li><li>Processor</li><li>Graphics</li></ul><p class="spx__wf" id="spc-lcdfoot">Reading&hellip;</p></div><i class="spx__sweep"></i></div>
            </div>
            <div class="spx__say">
              <h2 class="spx__eye" id="spc-eye">Your computer, read live in this browser</h2>
              <p class="spx__big" id="spc-verdict">Reading it now&hellip;</p>
              <p class="spx__sum" id="spc-scanline">It takes a couple of seconds. Nothing is sent to us, and it all disappears when you leave.</p>
              <p class="sr-only" id="spc-live" aria-live="polite"></p>
              <div class="tp__acts" id="spc-actions" hidden>
                <button type="button" class="tp__btn tp__btn--w" id="spc-send" data-cta="send" data-ttshare data-share-title="Free PC Hardware Checker" data-share-text="Open this on the computer you want to check:" hidden>Send it to my computer</button>
                <a class="tp__btn" href="#spc-ask" id="spc-asklink" data-cta="ask" hidden>Ask a techie</a>
                <button type="button" class="tp__btn" id="spc-bench" data-cta="bench">How fast is it?</button>
                <button type="button" class="tp__btn" id="spc-dl" data-cta="sheet">Save my specs</button>
              </div>
            </div>
            <ul class="spx__tiles" id="spc-tiles" aria-label="What this page found">__TILES__</ul>
            <p class="spx__foot">Read on your own device, shown only to you, and gone when you close the page.</p>
          </div>
          <div class="tp-under" id="spc-report" hidden>
            <div class="tp-card spx-app" id="spc-app" hidden>
              <h3>See all of this PC, free</h3>
              <p>A website is only allowed to see part of a computer. Our free Windows app, <b>365 PC Manager</b>, reads the rest straight from Windows:</p>
              <ul><li>The exact processor and memory, and how many slots are free</li><li>Every drive, and whether it&rsquo;s healthy</li><li>Whether it can run Windows 11: the security chip, Secure Boot and the processor</li><li>Antivirus, missed updates, backup and battery wear</li></ul>
              <p class="spx-fine">Free for Windows 10 and 11, no sign-up. Made by us, a family IT firm in Bournemouth since 1995, and digitally signed by 365 Techies Ltd. No fake errors, no scare tactics.</p>
              <div class="spx-cta"><a class="button primary" href="__PCMSETUP__" download data-cta="app" data-dl="spec_result">Download it free &#8595;</a><a class="button tp-ghost" href="#beyond-browser" data-cta="app-more">What it shows</a></div>
              <a class="spx-shot" href="#beyond-browser" data-cta="app-more" tabindex="-1" aria-hidden="true">__LAPTOP__</a>
            </div>
            __ASK__
            <div class="tp-card tp-wide spx-plan" id="spc-plan" hidden><p><b>Keep it that way.</b> On a support plan we update every program every six weeks and check the backup. Home &pound;18.25 a month per computer, <a href="/business-it-support-plans/" data-cta="plan-biz">business from &pound;24.38</a>.</p><a class="button tp-ghost" href="/home-it-support-plans/" data-cta="plan">See home plans</a></div>
            <div class="tp-card tp-wide spx-all" id="spc-all">
              <h3>Every reading</h3>
              <div class="spx-all__g" id="spc-grid"></div>
              <div class="spx-cta"><button type="button" class="button tp-ghost" id="spc-dl2" data-cta="sheet">Save my spec sheet &#8595;</button><button type="button" class="button tp-ghost" id="spc-copy">Copy as text</button><button type="button" class="button tp-ghost" id="spc-again">Read it again</button><button type="button" class="button tp-ghost" data-ttshare data-share-title="Free PC Hardware Checker" data-share-text="See your computer's full spec in one click - free, in your browser:">Share this free tool</button></div>
              <p class="spc-caveat">Browsers hide some detail on purpose: exact memory sticks, serial numbers, temperatures and fan speeds are invisible to websites, <b>and that&rsquo;s good privacy design</b>. Where a reading is rounded we say so. For an engineer&rsquo;s inspection, that&rsquo;s what happens on a <a href="/computer-tune-up/">service</a> or <a href="/it-health-check-tool/">health check</a>.</p>
            </div>
          </div>
          <noscript><p>The checker runs in your browser and needs JavaScript switched on. Everything below works without it.</p></noscript>
        </div>
      </div>
      __CSS__
      <script src="/js/spec-panel.min.js?v=__SPECV__" defer></script>
    </section>'''


def tool():
    ask = tool_ask.box('spc-ask', 'PC Hardware Checker result', 'Not sure what that means? Ask a techie',
                       'Send us what this page found. We&rsquo;ll tell you, in plain English, whether it&rsquo;s worth keeping, upgrading or replacing. We help people anywhere in the UK.',
                       ask='What would you like to know?', hidden=True)
    return HTML.replace('__LCD__', LCD).replace('__TILES__', _tiles()).replace('__ASK__', ask).replace('__LAPTOP__', app_look.laptop()).replace('__CSS__', CSS)
