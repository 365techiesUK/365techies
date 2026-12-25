# -*- coding: utf-8 -*-
"""wifi_panel.py - the WiFi Signal Test (24 Dec 2026), on /wifi-signal-test/. The measuring itself is js/wifi-test.js; the
page is put in order by wifi_test() in build_extra.py; this file is everything you see.

Before: our busiest free tool opened on an empty dial, five look-alike buttons and three lines of tiny print, with Start
below the first screen. Now: one navy panel. The live score on one side; on the other a lifelike house, cut away, with a
place for each of the survey's eight rooms. Press the room you're in: it is tested, then it lights up green, amber or red.
Underneath: the speed test, what the readings mean, and a person to ask.

THE HOUSE is ours, modelled by script: D:/claude/site-revamp-3d/house.py renders it, house_pack.py packs it here into
images/house/ and prints POS (where each room's opening and its light fall, in per cent of the picture). Two pictures:
w = wide (computers), t = tall (phones, garden office in front). Each room has one small see-through picture of the light
in that room (w-kitchen.webp ...); the page lays a green, amber or red sheet through it, so the colour falls on the
furniture. If a picture is replaced at the same address, raise V.

The ids are the scripts' own: keep them all. The scripts tell this file what is going on with events: wf:run (started or
stopped), wf:reading (a new reading), wf:rooms (the saved rooms changed). It answers with wf:testroom, wf:saveroom,
wf:mode and wf:reset. Shared parts (.tp, .tp__btn, .tp-under, .tp-card) are in css/stage.css."""
import json
import tool_ask

V = '1'
POS = json.loads('''{"w":{"size":[1551,1055],"router":[52.09,69.78],"rooms":{"router":[[48.88,59.28],[57.84,59.94],[57.78,80.0],[48.94,79.14]],"living":[[32.42,58.08],[48.34,59.24],[48.4,79.09],[32.65,77.57]],"kitchen":[[58.39,59.98],[77.07,61.34],[76.79,81.84],[58.33,80.05]],"bedroom":[[32.18,36.85],[54.68,37.92],[54.66,57.6],[32.4,56.03]],"office":[[55.23,37.95],[77.38,38.99],[77.1,59.18],[55.2,57.64]],"garden":[[5.2,63.21],[20.65,64.47],[21.01,83.93],[5.72,82.32]],"conservatory":[[78.68,58.93],[94.55,64.25],[94.11,82.79],[78.35,81.28]],"loft":[[54.19,12.17],[76.35,37.07],[33.1,35.12]]},
 "light":{"router":[21.41,59.15,45.45,31.94],"living":[18.7,38.1,43.2,52.42],"kitchen":[21.34,59.91,73.89,33.74],"bedroom":[4.26,36.78,73.5,56.02],"office":[21.34,37.82,76.4,57.16],"garden":[0.9,62.94,28.56,25.5],"conservatory":[58.03,38.58,40.23,55.73],"loft":[8.38,9.67,69.18,83.7]}},
"t":{"size":[1023,1056],"router":[45.08,55.94],"rooms":{"router":[[41.6,48.18],[52.43,48.61],[52.4,64.06],[41.74,63.55]],"living":[[21.41,47.36],[40.95,48.14],[41.09,63.52],[21.84,62.59]],"kitchen":[[53.09,48.63],[75.31,49.53],[74.95,65.14],[53.06,64.1]],"bedroom":[[20.94,30.66],[48.54,31.53],[48.57,46.83],[21.36,45.75]],"office":[[49.21,31.55],[75.71,32.39],[75.34,47.88],[49.24,46.85]],"garden":[[49.78,71.3],[74.0,72.55],[73.6,90.47],[49.8,89.03]],"conservatory":[[77.12,47.56],[95.63,51.48],[95.03,65.5],[76.69,64.62]],"loft":[[47.88,11.36],[74.5,30.92],[22.08,29.29]]},
 "light":{"router":[11.73,48.11,69.4,32.01],"living":[10.56,47.25,39.78,32.67],"kitchen":[11.73,33.62,83.97,47.92],"bedroom":[0.0,30.59,81.23,58.52],"office":[10.36,31.44,87.0,62.97],"garden":[36.56,71.5,52.1,23.58],"conservatory":[46.63,32.29,51.81,51.52],"loft":[9.68,9.47,72.83,80.11]}}}''')

ROOMS = [('router', 'By the router', 'Router'), ('living', 'Living room', 'Living room'), ('kitchen', 'Kitchen', 'Kitchen'),
         ('bedroom', 'Main bedroom', 'Bedroom'), ('office', 'Home office', 'Home office'), ('garden', 'Garden office', 'Garden office'),
         ('conservatory', 'Conservatory', 'Conservatory'), ('loft', 'Loft', 'Loft')]


def _ico(p, w=1.8):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'


I_BACK = _ico('<path d="M15 5l-7 7 7 7"/>', 2.2)
I_X = _ico('<path d="M6 6l12 12M18 6 6 18"/>', 2.2)
I_HOME = _ico('<path d="M3.5 11.5 12 4l8.5 7.5"/><path d="M6 10v9.5h12V10M10 19.5v-5h4v5"/>')
I_BIZ = _ico('<rect x="3.5" y="7.5" width="17" height="12" rx="2"/><path d="M9 7.5V5.2A1.2 1.2 0 0 1 10.200 4h3.6A1.2 1.2 0 0 1 15 5.200v2.300M3.500 12.500h17M12 11.500v2"/>')
I_ANY = _ico('<path d="M12 21s7-6.200 7-11.500a7 7 0 0 0-14 0C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.600"/>')
I_SAT = _ico('<path d="M5 19a9 9 0 0 1 0-14M19 5a9 9 0 0 1 0 14M8 16a5 5 0 0 1 0-8M16 8a5 5 0 0 1 0 8"/><circle cx="12" cy="12" r="1.600" fill="currentColor"/>')


def _room(k, name, short):
    """One room of the house: a button the size of the room, in both pictures (--a.. wide, --ta.. tall)."""
    st = ''
    for lay, q in (('w', ''), ('t', 't')):
        p = POS[lay]['rooms'][k]
        x0, y0, x1, y1 = min(a for a, _ in p), min(b for _, b in p), max(a for a, _ in p), max(b for _, b in p)
        w, h = x1 - x0, y1 - y0
        poly = ','.join(f'{(a - x0) / w * 100:.1f}% {(b - y0) / h * 100:.1f}%' for a, b in p)
        st += f'--{q}a:{x0:.2f}%;--{q}b:{y0:.2f}%;--{q}w:{w:.2f}%;--{q}h:{h:.2f}%;--{q}p:polygon({poly});'
    return (f'<button type="button" class="wh__r" data-k="{k}" aria-label="{name}, not tested yet" style="{st}"><i></i>'
            f'<span class="wh__t"><span class="wh__n">{short}</span><b class="wh__s"></b></span></button>')


def house(lazy=False):
    s = lambda lay, ext, a, b: f'/images/house/home-{lay}-{a}.{ext}?v={V} {a}w, /images/house/home-{lay}-{b}.{ext}?v={V} {b}w'
    ph, pc = '(max-width:699px)', '(min-width:1180px) 720px, 94vw'
    load = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    rw, rt = POS['w']['router'], POS['t']['router']
    return ('<div class="wh"><picture>'
            f'<source media="{ph}" type="image/avif" srcset="{s("t", "avif", 720, 1040)}" sizes="100vw">'
            f'<source media="{ph}" type="image/webp" srcset="{s("t", "webp", 720, 1040)}" sizes="100vw">'
            f'<source type="image/avif" srcset="{s("w", "avif", 900, 1560)}" sizes="{pc}">'
            f'<img src="/images/house/home-w-900.webp?v={V}" srcset="{s("w", "webp", 900, 1560)}" sizes="{pc}" width="1551" height="1055" '
            f'alt="A house with its front taken off, showing the living room, hall and router, kitchen, bedroom, home office, loft, conservatory and garden office" decoding="async" {load}></picture>'
            '<span class="wh__ls" aria-hidden="true"></span>'
            f'<span class="wf__radar" aria-hidden="true" style="--rx:{rw[0]}%;--ry:{rw[1]}%;--trx:{rt[0]}%;--try:{rt[1]}%"><i></i><i></i><i></i></span>'
            + ''.join(_room(*r) for r in ROOMS) + '</div>')


CSS = '''<style data-no-theme>
@media (min-width:1000px){:root body .taskhead__h{font-size:clamp(1.65rem,2.68vw,2.28rem)}}@media (max-width:699px){:root body .taskhead__h{font-size:1.72rem}}
.wf{margin:0 auto}.wfx{overflow:hidden;overflow:clip;display:grid;gap:1.5rem;grid-template-columns:minmax(0,1fr);max-width:none}
.wfx__say{min-width:0;align-self:center}
.wfx__h{margin:0 0 .7rem;font:600 clamp(1.8rem,5.4cqw,2.75rem)/1.08 var(--font-display);letter-spacing:-.02em;color:#fff;text-wrap:balance}
.wfx__p{margin:0;color:#dce8f9;font-size:1.13rem;line-height:1.5;max-width:30em}
.wfx .tp__acts{margin-top:1.2rem}
.wfx__go{min-height:58px;font-size:1.15rem;padding-inline:2.1rem}
.wf__hint{margin:.85rem 0 0;color:var(--s);font-size:1rem;line-height:1.5;max-width:32em;min-height:1.5em}
.wfx__two{appearance:none;background:none;border:0;padding:.7rem 0;margin:0;cursor:pointer;color:#a9d9ff;font:600 1.03rem/1.35 var(--font-body);text-decoration:underline;text-underline-offset:4px;text-align:left}.wfx__two:hover{color:#fff}.wfx__two:focus-visible{outline:3px solid #ffd36b;outline-offset:3px;border-radius:6px}
.wfx__live{display:none}.wfx.has-run .wfx__live{display:block}.wfx.has-run :is(.wfx__h,.wfx__p){display:none}
.wfx:not(.has-run) #wf-mark,.wfx:not(.is-live) #wf-sound,.wfx.is-live #wq-open{display:none}
.wfx__links{margin:.25rem 0 0;display:flex;flex-wrap:wrap;gap:0 1.6rem}.wfx.has-run .wfx__links{justify-content:center}
.wf__gauge{position:relative;width:min(100%,13.9rem);margin:0 auto;container-type:inline-size}
.wf__svg{display:block;width:100%;overflow:visible}
.wf__track{fill:none;stroke:rgba(170,205,255,.16);stroke-width:11;stroke-linecap:round}
.wf__arc{fill:none;stroke:url(#wf-grad);stroke-width:11;stroke-linecap:round;stroke-dasharray:282.743 400;stroke-dashoffset:282.743;transition:stroke-dashoffset .6s cubic-bezier(.22,1,.36,1);filter:drop-shadow(0 0 7px rgba(120,220,170,.35))}
.wf__readout{position:absolute;inset:26% 0 auto;text-align:center}
.wf__score{display:block;font:700 4.3rem/1 var(--font-display);font-size:30cqw;letter-spacing:-.03em;color:#fff;font-variant-numeric:tabular-nums}
.wf__of{display:block;margin-top:.2rem;color:var(--s);font-size:min(1rem,8cqw)}
.wf__trend{margin:.1rem 0 .15rem;text-align:center;font:600 1.4rem/1.25 var(--font-display);color:#fff;min-height:1.25em}
.wf__trend.up{color:var(--g)}.wf__trend.down{color:var(--p)}
.wfx__mean{margin:0 auto;text-align:center;color:#dce8f9;font-size:1.05rem;line-height:1.45;max-width:26em;min-height:2.9em}
.wf__spark{display:none;width:100%;height:40px;margin:.6rem 0 .9rem;border-bottom:1px solid rgba(170,205,255,.22)}
.wf__stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.5rem}
.wf__stat{padding:.6rem .4rem;border-radius:16px;border:1px solid var(--hl,var(--line));background:rgba(10,27,60,.55);text-align:center}
.wf__sv{display:block;font:600 1.4rem/1.1 var(--font-display);color:#fff;font-variant-numeric:tabular-nums}
#wf-lat::after,#wf-jit::after{content:" ms";font:500 .62em/1 var(--font-body);color:var(--s)}
.wf__sl{display:block;margin-top:.2rem;color:var(--s);font-size:.94rem;line-height:1.25}
.wfx.has-run .tp__acts{justify-content:center;margin-top:1rem}.wfx.has-run .wf__hint{text-align:center;margin-inline:auto}
.wfx.is-live .wfx__go{background:transparent;border-color:rgba(190,220,255,.6);color:#fff}.wfx.is-pick #wf-mark{background:#fff;border-color:#fff;color:#0b2a55}
.wf .tp__btn:disabled{opacity:.45;cursor:default}

.wfx__house{min-width:0;margin:0 calc(-1*clamp(1.3rem,3.2vw,2.8rem)) calc(-1*clamp(1.3rem,3.2vw,2.8rem))}
.wfx__cap{margin:.2rem clamp(1.3rem,3.2vw,2.8rem) 0;color:#dce8f9;font-size:1.05rem;line-height:1.45;text-align:center}.wfx__cap b{color:#fff}
.wfx__key{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:.3rem 1.3rem;margin:.45rem 0 0;padding:0 1rem;color:var(--s);font-size:1rem}.wfx__key li{margin:0;display:flex;align-items:center;gap:.45rem}.wfx__key i{width:.8rem;height:.8rem;border-radius:50%;background:var(--c)}
.wfx__mode{display:inline-flex;gap:.25rem;padding:.25rem;border-radius:99px;background:rgba(5,16,42,.6);border:1px solid var(--hl)}
.wfx__mode button{appearance:none;border:0;cursor:pointer;min-height:44px;padding:.3rem 1.15rem;border-radius:99px;background:none;color:#dce8f9;font:600 1rem/1 var(--font-body)}.wfx__mode button[aria-pressed=true]{background:#fff;color:#0b2a55}.wfx__mode button:focus-visible{outline:3px solid #ffd36b;outline-offset:2px}
.wfx__top{display:flex;justify-content:center;margin-bottom:.4rem}
.wfx__more{display:flex;flex-wrap:wrap;gap:.5rem;justify-content:center;margin:.7rem clamp(1.3rem,3.2vw,2.8rem) 0}.wfx__more:empty{display:none}
.wfx__foot{padding-bottom:clamp(1.3rem,3.2vw,2.2rem)}

.wh{position:relative;isolation:isolate;container-type:inline-size;aspect-ratio:1551/1055;width:100%}
.wh picture,.wh img{position:absolute;inset:0;width:100%;height:100%;display:block}
.wh__ls,.wf__radar{position:absolute;pointer-events:none}.wh__ls{inset:0}
.wh__l{position:absolute}.wh__l::before,.wh__l::after{content:"";position:absolute;inset:0;opacity:0;transition:opacity .9s;-webkit-mask:var(--m) 0 0/100% 100% no-repeat;mask:var(--m) 0 0/100% 100% no-repeat}
.wh__l::before{background:#04102a}.wh__l::after{background:var(--c);mix-blend-mode:screen}
.wh__l.on::before{opacity:.74}.wh__l.on::after{opacity:.82}
.wf__radar{left:var(--rx);top:var(--ry);width:96%;aspect-ratio:1;transform:translate(-50%,-50%)}
.wf__radar i{position:absolute;inset:0;border-radius:50%;opacity:0;mix-blend-mode:screen;background:radial-gradient(circle,rgba(130,210,255,0) 56%,var(--rc,rgba(120,205,255,.5)) 67%,rgba(130,210,255,0) 71%)}
.wh__r{position:absolute;left:var(--a);top:var(--b);width:var(--w);height:var(--h);margin:0;padding:0;border:0;background:none;cursor:pointer;font-family:var(--font-body);touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.wh__r i{position:absolute;inset:0;clip-path:var(--p);background:#8fd0ff;opacity:0;transition:opacity .18s}
.wh__r:hover i{opacity:.3}.wh__r:active i{opacity:.45}.wh__r:focus-visible{outline:3px solid #ffd36b;outline-offset:2px;border-radius:8px}
.wh__t{position:absolute;left:50%;bottom:5%;transform:translateX(-50%);display:flex;align-items:center;gap:.4em;white-space:nowrap;padding:.28em .7em .32em;border-radius:99px;background:rgba(5,16,42,.8);color:#fff;font-size:clamp(.76rem,2.05cqw,.95rem);font-weight:600;line-height:1.25;box-shadow:0 2px 8px rgba(2,8,24,.45);transition:background .3s,color .3s}
.wh__r[data-k=router] .wh__t{bottom:auto;top:5%}.wh__r[data-k=loft] .wh__t{left:51%;bottom:7%}
.wh__r:hover .wh__t{background:#fff;color:#0b2a55}
.wh__s:empty{display:none}.wh__s{font-size:1.18em;font-weight:800;font-variant-numeric:tabular-nums}
.wh__r[data-s] .wh__t{background:#fff;color:#0b2a55}
.wh__ex{position:absolute;z-index:3;left:4%;top:4%;padding:.4rem .95rem;border-radius:99px;background:#fff;color:#0b2a55;font:700 1rem/1.2 var(--font-body);opacity:0;transition:opacity .4s;pointer-events:none}.is-demo .wh__ex{opacity:1}
@container (max-width:520px){.wh__r[data-s] .wh__n{display:none}.wh__r[data-s] .wh__t{font-size:1rem;padding:.2em .6em .24em}}
@media (max-width:699px){.wh{aspect-ratio:1023/1056}.wh__r{left:var(--ta);top:var(--tb);width:var(--tw);height:var(--th)}.wh__r i{clip-path:var(--tp)}.wf__radar{left:var(--trx);top:var(--try);width:130%}.wh__r[data-k=loft] .wh__t{left:48%}.wh__r[data-k=conservatory]:not([data-s]) .wh__t{left:42%;bottom:auto;top:13%}}
[data-mode=business] :is(.wh,.wfx__key,.wfx__cap){display:none}.wfx__biz{display:none}[data-mode=business] .wfx__biz{display:block;padding:.6rem clamp(1.3rem,3.2vw,2.8rem) 0}
.wfx__biz p{margin:0 0 .9rem;color:#dce8f9;font-size:1.08rem;text-align:center}
@media (prefers-reduced-motion:no-preference){
.is-live .wf__radar i,.is-demo .wf__radar i{animation:whr 3.3s linear infinite}.wf__radar i:nth-child(2){animation-delay:1.1s!important}.wf__radar i:nth-child(3){animation-delay:2.2s!important}
@keyframes whr{0%{transform:scale(.04);opacity:0}12%{opacity:.85}100%{transform:scale(1);opacity:0}}
.is-pick .wh__r:not(:hover) i{animation:whp 1.1s ease-in-out infinite alternate}@keyframes whp{from{opacity:.04}to{opacity:.3}}
.wh__r[data-s] .wh__t{animation:wht .5s cubic-bezier(.2,1.5,.4,1)}@keyframes wht{from{transform:translateX(-50%) scale(.5)}}}
@media (max-height:660px) and (min-width:900px){.wf__gauge{width:min(100%,9.4rem)}.wf__trend{margin:0;font-size:1.25rem}.wfx__mean{font-size:1rem;min-height:1.4em}.wfx .wf__spark{display:none}.wf__stats{margin-top:.4rem}.wf__stat{padding:.4rem .3rem}.wfx.has-run .tp__acts{margin-top:.7rem}.wfx.has-run .wfx__say{padding-top:0}.wfx{padding-block:1.5rem}.wf__hint{margin-top:.5rem}}
@media (prefers-reduced-motion:reduce){.wh__l::before,.wh__l::after,.wf__arc{transition:none}}
@container (min-width:960px){.wf__spark{display:block}.wfx__say{align-self:start;padding-top:.9rem}.wfx.has-run .wfx__say{padding-top:0}.wfx{grid-template-columns:minmax(0,21.5rem) minmax(0,1fr);gap:1.4rem;align-items:center}.wfx__house{margin:0 -1.6rem -1.6rem 0}.wfx__cap,.wfx__more,.wfx__biz{margin-inline:0}.wfx__h{font-size:2.35rem}.wfx__foot{padding-bottom:1.2rem}.wfx__house{position:relative}.wfx__top{position:absolute;z-index:4;right:1rem;top:0;margin:0}[data-mode=business] .wfx__top{position:static;justify-content:center;margin-bottom:1rem}}
@container (min-width:1080px){.wfx{grid-template-columns:minmax(0,23.5rem) minmax(0,1fr);gap:1.8rem}.wfx__h{font-size:2.6rem}}
@container (max-width:17.6rem){.wfx .wf__stats{grid-template-columns:minmax(0,1fr)}.wfx .wf__stats .wf__stat{display:flex;flex-direction:row-reverse;justify-content:space-between;align-items:center;padding:.5rem 1rem}.wfx .wf__stats .wf__sl{margin:0}}
@container (max-width:560px){.wfx.has-run .tp__acts{grid-template-columns:1fr 1fr}.wfx.has-run .wfx__go,.wfx.is-pick #wf-mark{grid-column:auto}.wfx .tp__acts .tp__btn{min-height:54px;padding-inline:.8rem}.wfx__ws{display:none}.wf__gauge{width:min(100%,10.7rem)}.wf__of{margin-top:.1rem}.wf__trend{font-size:1.25rem;margin:0}.wfx__mean{font-size:1rem;min-height:2.8em}.wf__stat{padding:.45rem .3rem}.wf__sv{font-size:1.2rem}.wf__stats{margin-top:.3rem}.wfx.has-run .tp__acts{margin-top:.8rem}.wfx.is-live .wfx__top{display:none}.wfx.has-run{gap:.7rem}.wf__hint{margin-top:.6rem}}

/* the room picker by name, on the panel and in the survey */
.wf__chips,.wq__chips{display:flex;flex-wrap:wrap;gap:.55rem;justify-content:center}
:is(.wf__chips,.wq__chips,.wfx__more) button{appearance:none;cursor:pointer;min-height:48px;padding:.4rem 1.05rem;border-radius:99px;border:1.5px solid rgba(170,205,255,.45);background:rgba(10,27,60,.6);color:#fff;font:600 1.02rem/1.2 var(--font-body);display:inline-flex;align-items:center;gap:.5rem}
:is(.wf__chips,.wq__chips,.wfx__more) button:hover{background:rgba(143,208,255,.22)}:is(.wf__chips,.wq__chips,.wfx__more) button:focus-visible{outline:3px solid #ffd36b;outline-offset:2px}
.sc{display:inline-grid;place-items:center;min-width:2.2em;padding:.12em .4em;border-radius:99px;background:var(--b,#0a7a22);color:#fff;font-weight:800;font-variant-numeric:tabular-nums}
.wf__namer{grid-column:1/-1;border-radius:22px;padding:1.2rem 1.3rem;background:rgba(5,16,42,.72);border:1px solid var(--hl)}.wf__namer[hidden]{display:none}
.wf__namer .wfx__q{margin:0 0 .8rem;color:#fff;font:600 1.3rem/1.2 var(--font-display)}.wf__namer .wf__chips{justify-content:flex-start;margin:0 0 .9rem}
.wf__namerow{display:flex;gap:.6rem;flex-wrap:wrap}.wf__namerow[hidden]{display:none}
.wf__namerow input,.wq__in{flex:1 1 13rem;min-width:0;min-height:52px;padding:.6rem 1rem;border-radius:14px;border:1.5px solid rgba(170,205,255,.5);background:#fff;color:#0b1b36;font:400 1.05rem/1.3 var(--font-body)}
.wf__namerow input:focus-visible,.wq__in:focus-visible{outline:3px solid #ffd36b;outline-offset:2px}

/* the cards underneath: these follow the page's light or dark colours */
.wfx-res{margin:0 0 1.2rem;border-color:var(--green)!important}.wfx-res .wfx-cta{margin-top:.9rem}
.wf__advice:has(.wf__ac)+.wfx-fine{display:none}
.wfx-cta{display:flex;flex-wrap:wrap;gap:.7rem;align-items:center}.wfx-cta .button{min-height:52px;padding-inline:1.35rem}
.tp-card h2{margin:0 0 .6rem;font:600 clamp(1.3rem,2.3vw,1.65rem)/1.18 var(--font-display);color:var(--ink);letter-spacing:-.01em}
.wf__link{appearance:none;background:none;border:0;padding:.55rem .1rem;cursor:pointer;color:var(--cyan-soft);font:600 1rem/1.3 var(--font-body);text-decoration:underline;text-underline-offset:3px}
.wfx-fine{font-size:.95rem!important;line-height:1.5}
.wfx-yours__g{display:grid;gap:1.4rem 2.4rem}
.wf__spotlist{list-style:none;margin:0;padding:0;display:grid;gap:.6rem}
.wf__spotlist li{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.1rem .9rem;align-items:center;margin:0;padding:.7rem .9rem;border-radius:18px;border:1px solid var(--line);background:color-mix(in srgb,var(--ink) 4%,transparent)}
.wf__badge{grid-row:span 2;display:grid;place-items:center;width:3.1rem;height:3.1rem;border-radius:50%;background:var(--b,#0a7a22);color:#fff;font:700 1.25rem/1 var(--font-display);font-variant-numeric:tabular-nums}
.wf__rn{color:var(--ink);font-weight:600;font-size:1.1rem;line-height:1.25}.wf__rm{grid-column:2;color:var(--muted);font-size:.98rem;line-height:1.35}
.wf__ra{grid-row:1/span 2;grid-column:3;display:flex;flex-wrap:wrap;gap:0 .9rem;justify-content:flex-end;align-items:center}.wf__ra img{width:52px;height:40px;object-fit:cover;border-radius:8px;cursor:pointer;border:1px solid var(--line)}
@container (max-width:560px){.wf__spotlist li{grid-template-columns:auto minmax(0,1fr)}.wf__ra{grid-column:2;grid-row:auto;justify-content:flex-start}.wf__badge{grid-row:span 3}}
.wf__jhead{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:.2rem 1rem;margin:0 0 .6rem}.wf__jhead b{color:var(--ink);font-size:1.08rem}
.wf__save{font-size:.95rem;color:var(--muted)}.wf__save.nosave{color:var(--bad)}
/* its own line on a phone, always the same height: when "Saved on this device" became "Saving" the page moved up under the finger and the tap missed its button */
@media(max-width:560px){.wf__save{flex:0 0 100%;min-height:1.7em;line-height:1.7}}
.wf__jbar{height:10px;border-radius:99px;background:color-mix(in srgb,var(--ink) 12%,transparent);overflow:hidden}.wf__jbar span{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(90deg,#1d97e3,#0a9a3c);transition:width .6s}
.wf__jsteps{list-style:none;margin:.9rem 0 0;padding:0;display:grid;gap:.55rem}.wf__jsteps li{margin:0;display:flex;gap:.7rem;align-items:flex-start;color:var(--muted);line-height:1.4}.wf__jsteps li.done{color:var(--ink)}
.wf__jsteps .tick{flex:none;width:1.45rem;height:1.45rem;border-radius:50%;border:2px solid color-mix(in srgb,var(--ink) 34%,transparent);display:grid;place-items:center;font-size:.9rem;font-weight:800;line-height:1;color:transparent}.wf__jsteps .done .tick{background:#0a7a22;border-color:#0a7a22;color:#fff}
.wfx-sp .wf__stats{grid-template-columns:repeat(2,minmax(0,1fr));margin:1.1rem 0 0}.wfx-sp .wf__stats[hidden]{display:none}.wfx-sp .wf__stat{background:color-mix(in srgb,var(--ink) 4%,transparent);border-color:var(--line)}.wfx-sp .wf__sv{color:var(--ink);font-size:1.7rem}.wfx-sp .wf__sl{color:var(--muted)}
.wfx-sp .wf__stat:first-child{grid-column:1/-1;background:color-mix(in srgb,var(--cyan) 12%,transparent)}.wfx-sp .wf__stat:first-child .wf__sv{font-size:2.9rem}
.wf__verdict{margin:1rem 0 0!important;font-size:1.1rem;font-weight:600;color:var(--ink);line-height:1.45}
.wf__advice{display:grid;gap:.7rem}
.wf__ac{--k:var(--cyan);position:relative;padding:.85rem 1.1rem .9rem 1.25rem;border-radius:16px;background:color-mix(in srgb,var(--k) 11%,transparent);overflow:hidden}.wf__ac::before{content:"";position:absolute;left:0;top:0;bottom:0;width:5px;background:var(--k)}
.wf__ac.good{--k:#0a9a3c}.wf__ac.warn{--k:#d98a00}.wf__ac.bad{--k:#d9402c}
.wf__ac b{display:block;margin:0 0 .15rem;color:var(--ink);font-size:1.06rem;line-height:1.3}.wf__ac p{margin:0!important;color:var(--muted);font-size:1.02rem;line-height:1.5}.wf__ac a{color:var(--cyan-soft)}
.wfx-g{list-style:none!important;margin:0!important;padding:0;display:grid;gap:.75rem!important}.wfx-g li{padding:0!important;display:grid;grid-template-columns:auto minmax(0,1fr);gap:.9rem;align-items:center;margin:0}.wfx-g li::before,.wfx-g li::after{content:none!important}
.wfx-g span{min-width:5.3rem;text-align:center;padding:.4rem .7rem;border-radius:99px;background:var(--b);color:#fff;font-weight:700;white-space:nowrap}
.ask h2{margin:0 0 .45rem;font:600 clamp(1.35rem,2.4vw,1.75rem)/1.18 var(--font-display);color:var(--ink);letter-spacing:-.01em}.ask__f textarea.wfs-t{width:100%}.ask .wf__consent{display:grid;grid-template-columns:auto minmax(0,1fr);gap:.8rem;align-items:start;color:var(--muted);font-size:1rem;line-height:1.5;cursor:pointer}.ask .wf__consent input{width:1.5rem;height:1.5rem;min-height:0;margin:.1rem 0 0;accent-color:#0a5fa3}
@container (min-width:900px){.wfx-under{grid-auto-flow:dense;grid-template-rows:auto;grid-template-columns:1fr 1fr}.wfx-under .ask__next{display:none}.wfx-under>:is(.wfx-sp,.wfx-ad){grid-column:1}.wfx-under>.ask{grid-column:2}.wfx-yours__g{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)}}

/* the parts that fold away */
.wfd{border:1px solid var(--line);border-radius:26px;background:var(--glass);box-shadow:var(--shadow-1);margin:0 0 1rem;scroll-margin-top:calc(var(--header-h) + var(--ticker-h) + 1rem);text-align:left}
.wfd>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.2rem 1.2rem;align-items:center;padding:clamp(1.1rem,2.6vw,1.6rem) clamp(1.3rem,3.2vw,2.2rem);border-radius:26px}.wfd>summary::-webkit-details-marker{display:none}
.wfd>summary:focus-visible{outline:3px solid var(--cyan);outline-offset:3px}
.wfd h2{margin:0;font:600 clamp(1.25rem,2.2vw,1.55rem)/1.2 var(--font-display);color:var(--ink);letter-spacing:-.01em}.wfd>summary p{margin:0;grid-column:1;color:var(--muted);font-size:1.03rem;line-height:1.45}
.wfd>summary::after{content:"";grid-column:2;grid-row:1/span 2;width:2.9rem;height:2.9rem;border-radius:50%;background:color-mix(in srgb,var(--cyan) 14%,transparent) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231d6fd1' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9.500 6 6 6-6'/%3E%3C/svg%3E") center/1.5rem no-repeat;transition:transform .25s}.wfd[open]>summary::after{transform:rotate(180deg)}
.wfd__in :is(p,.wfx-fine) a:not(.button){color:var(--cyan-soft);text-decoration:underline;text-underline-offset:3px}
.wfd__in{padding:0 clamp(1.3rem,3.2vw,2.2rem) clamp(1.3rem,3.2vw,2rem);color:var(--muted);font-size:1.03rem;line-height:1.55}
.wf__bbgrid{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr))}
.wf__bbgrid label{display:block;color:var(--ink);font-weight:600;font-size:1rem;line-height:1.35}.wf__opt{color:var(--muted);font-weight:400}
.wfd :is(input:not([type=checkbox],[type=file]),select){width:100%;min-height:52px;margin-top:.35rem;padding:.6rem .95rem;border-radius:14px;border:1.5px solid color-mix(in srgb,var(--ink) 34%,transparent);background:var(--bg);color:var(--ink);font:400 1.05rem/1.3 var(--font-body)}
.wfd .wq__chips{justify-content:flex-start}.wfd .wq__chips button{border-color:color-mix(in srgb,var(--ink) 34%,transparent);background:transparent;color:var(--ink)}.wfd .wq__chips button.on{background:#0a5fa3;border-color:#0a5fa3;color:#fff}
.wf__send{border-top:1px solid var(--line);margin-top:1.4rem;padding-top:1.3rem}.wf__send[hidden]{display:none}.wfd h3{margin:0 0 .4rem;font:600 1.2rem/1.25 var(--font-display);color:var(--ink)}
.ws__grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,17rem),1fr));gap:1rem;margin-top:1rem}
.ws__card{border:1px solid var(--line);border-radius:20px;padding:1.1rem 1.2rem;display:flex;flex-direction:column;gap:.7rem;background:color-mix(in srgb,var(--ink) 4%,transparent)}.ws__card.iscur{border-color:var(--cyan)}
.ws__head{display:flex;align-items:center;gap:.9rem}.ws__ring{flex:none;width:62px;aspect-ratio:1;border-radius:50%;background:conic-gradient(var(--ws-col,#1d97e3) calc(var(--ws-pct,0)*1%),color-mix(in srgb,var(--ink) 14%,transparent) 0);display:grid;place-items:center}
.ws__ringin{width:76%;aspect-ratio:1;border-radius:50%;background:var(--bg);display:grid;place-items:center;font:700 1.05rem/1 var(--font-display);color:var(--ink)}
.ws__name{margin:0;font-weight:700;font-size:1.12rem;color:var(--ink)}.ws__status{font-size:1rem;line-height:1.3;color:var(--muted)!important}.ws__meta{margin:0;font-size:1rem;color:var(--muted)}
.ws__flags{display:flex;gap:.4rem;flex-wrap:wrap}.ws__flag{font-size:.95rem;padding:.25rem .7rem;border-radius:99px;background:color-mix(in srgb,#d98a00 16%,transparent);color:var(--ink)}.ws__flag.bad{background:color-mix(in srgb,#d9402c 16%,transparent)}
.ws__acts{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:auto}.ws__acts button{min-height:46px;padding:.4rem 1rem;border-radius:99px;border:1.5px solid color-mix(in srgb,var(--ink) 34%,transparent);background:none;color:var(--ink);font:600 1rem/1.2 var(--font-body);cursor:pointer}.ws__acts .cur{border-color:#0a7a22;cursor:default}
.wsa__row{display:flex;gap:.5rem;flex-wrap:wrap;margin:.3rem 0 0}.wsa__chip{font-size:.98rem;padding:.35rem .8rem;border-radius:99px;background:color-mix(in srgb,#0a9a3c 16%,transparent);color:var(--ink)}.wsa__chip.off{background:none;border:1px solid var(--line);color:var(--muted)}
.wst{list-style:none;margin:.4rem 0 0;padding:0;display:grid;gap:.4rem}.wst li{margin:0;display:flex;gap:.9rem;color:var(--muted);font-size:1rem}.wst .t{flex:none;color:var(--ink);min-width:6.500em}
.wf__conn{border:1px solid var(--line);border-radius:20px;overflow:hidden;max-width:44rem;margin:0 auto;background:var(--glass)}.wf__crow[hidden]{display:none}.wf__crow{display:flex;justify-content:space-between;gap:1rem;padding:.95rem 1.3rem;border-bottom:1px solid var(--line)}.wf__crow:last-child{border-bottom:0}.wf__cl{color:var(--muted)}.wf__cv{color:var(--ink);font-weight:600;text-align:right}
.wfx-note{max-width:44rem;margin:1rem auto 0;text-align:center;color:var(--muted);font-size:1rem;line-height:1.55}
.wfx-can{max-width:52rem;margin:0 auto;display:grid;gap:1.2rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr))}

/* the full-screen survey: always navy, in light and dark */
.wq{--ink:#fff;--muted:#cfdef3;--faint:#b9cbe6;--line:rgba(150,195,255,.24);--glass:rgba(10,27,60,.6);--cyan:#8fd0ff;--cyan-soft:#a9d9ff;--warn:#ffc54d;--bad:#ff8372;--w:#fff;--s:#b9cbe6;--g:#46e08a;--a:#ffc54d;--p:#ff8372;--hl:rgba(150,195,255,.24);
position:fixed;inset:0;z-index:1200;display:flex;flex-direction:column;color:#fff;font-family:var(--font-body);background:radial-gradient(70% 60% at 50% 8%,#174a92 0,rgba(23,74,146,0) 72%),#081631;padding:max(.7rem,env(safe-area-inset-top)) clamp(.8rem,3vw,2rem) max(.8rem,env(safe-area-inset-bottom));overflow:hidden;transition:background-color .5s}
.wq[hidden]{display:none}.wq.tier-good{background-color:#08301f}.wq.tier-bad{background-color:#3a1218}
html.wq-lock :is(.site-header,.mobile-cta-bar,.a11y,.read-progress,.status-ticker){display:none!important}
.wq__glow{display:none}
.wq__top{flex:none;display:flex;align-items:center;gap:.8rem;position:relative;z-index:3;padding-bottom:.6rem}
.wq__x{appearance:none;flex:none;width:48px;height:48px;display:inline-grid;place-items:center;border-radius:50%;border:1.5px solid rgba(190,220,255,.6);background:rgba(10,27,60,.6);color:#fff;cursor:pointer;font:700 1rem/1 var(--font-body)}.wq__x svg{width:1.35rem;height:1.35rem}.wq__x:hover{background:rgba(143,208,255,.25)}.wq__x:focus-visible{outline:3px solid #ffd36b;outline-offset:2px}
.wq__x.wq__back{width:auto;display:inline-flex;align-items:center;gap:.35rem;padding:0 1.15rem 0 .75rem;border-radius:99px}
.wq__x.wq__exit{margin-left:auto}#wq-snd{margin-left:auto}#wq-snd+.wq__exit{margin-left:0}#wq-snd[aria-pressed=false] .on,#wq-snd[aria-pressed=true] .off{display:none}
@media (max-width:560px){.wq__cn{display:none}}.wq__count{color:var(--s);font-size:1rem;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.wq__rail{display:flex;gap:.4rem;overflow-x:auto;flex:1 1 0;min-width:0;scrollbar-width:none}.wq__rail::-webkit-scrollbar{display:none}.wq__pip{flex:none;padding:.35rem .8rem;border-radius:99px;background:var(--b,rgba(10,27,60,.7));color:#fff!important;font-weight:600;font-size:.98rem}
@media (max-width:699px){.wq__rail{display:none}}
.wq__body{flex:1 1 auto;min-height:0;overflow-y:auto;overscroll-behavior:contain;display:flex;flex-direction:column;-webkit-overflow-scrolling:touch}
.wq__step{width:100%;margin:auto;padding:.4rem 0 1rem;text-align:center}.wq__step[hidden]{display:none}
.wq__title{margin:0 0 .4rem;font:600 clamp(1.7rem,4.600vw,2.6rem)/1.1 var(--font-display);letter-spacing:-.02em;color:#fff}
.wq__sub{margin:0 auto 1.1rem;max-width:34em;color:#dce8f9;font-size:1.1rem;line-height:1.5}
.wq__note{margin:1rem auto 0;max-width:42em;color:var(--s);font-size:1rem;line-height:1.5}.wq__note a{color:#a9d9ff}
.wq__link{appearance:none;background:none;border:0;cursor:pointer;padding:.7rem .4rem;color:#a9d9ff;font:600 1rem/1.3 var(--font-body);text-decoration:underline;text-underline-offset:4px}.wq__link:hover{color:#fff}
.wq__pickg{display:grid;gap:1.1rem;max-width:1120px;margin:0 auto;align-items:center}
.wq__house{min-width:0}.wq__house .wh{margin:0 auto;width:min(100%,44vh*.969)}
.wq__side{display:grid;gap:1rem;min-width:0}
.wq__namerow{display:flex;gap:.6rem;flex-wrap:wrap;justify-content:center;max-width:30rem;width:100%;margin:0 auto}
.wq__foot{display:flex;flex-wrap:wrap;gap:.1rem 1.4rem;justify-content:center;align-items:center;margin-top:.6rem}
.wq[data-mode=business] .wq__house{display:none}
@media (min-width:700px){.wq__house .wh{width:min(100%,56vh*1.47)}}
@media (min-width:960px){.wq__pickg:not(.solo){grid-template-columns:minmax(0,1.75fr) minmax(0,1fr)}.wq[data-mode=business] .wq__pickg{grid-template-columns:minmax(0,44rem);justify-content:center}.wq__house .wh{width:min(100%,68vh*1.47)}}
.wq__modes{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));max-width:58rem;margin:1.4rem auto 0}
.wq__mode{appearance:none;cursor:pointer;display:grid;justify-items:center;gap:.45rem;padding:1.6rem 1.3rem;border-radius:26px;border:1.5px solid rgba(170,205,255,.45);background:rgba(10,27,60,.6);color:#fff;font-family:var(--font-body)}.wq__mode:hover{background:rgba(143,208,255,.2);border-color:#fff}.wq__mode:focus-visible{outline:3px solid #ffd36b;outline-offset:3px}
.wq__mode svg{width:3rem;height:3rem;color:#a9d9ff}.wq__mename{font:600 1.5rem/1.1 var(--font-display)}.wq__medesc{color:#dce8f9;font-size:1.05rem;line-height:1.4;margin:0}
.wq__room{margin:0 0 .9rem;font:600 clamp(1.7rem,4.600vw,2.4rem)/1.1 var(--font-display);color:#fff}
.wq__dial{width:min(58vw,40vh,280px);aspect-ratio:1;margin:0 auto 1.1rem;border-radius:50%;display:grid;place-items:center;background:conic-gradient(var(--wq-col,#1d97e3) calc(var(--wq-pct,0)*1%),rgba(170,205,255,.16) 0);box-shadow:0 0 70px rgba(80,170,255,.28)}
.wq__dialin{width:87%;aspect-ratio:1;border-radius:50%;background:#0a1d40;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.1rem}.wq__dialin svg{width:3.4rem;height:3.4rem;color:#a9d9ff}
.wq__num{font:700 clamp(3rem,11vw,4.600rem)/1 var(--font-display);letter-spacing:-.03em;font-variant-numeric:tabular-nums}.wq__unit{color:var(--s);font-size:1.05rem}
.wq__phase{margin:0 0 .3rem;font-size:1.3rem;font-weight:600;min-height:1.5em}.wq__tip{margin:0;color:#dce8f9;font-size:1.08rem;line-height:1.45}
.wq__stamp{display:inline-block;margin:0 0 .5rem;padding:.45rem 1.4rem;border-radius:99px;font:700 1.25rem/1.2 var(--font-body);color:#fff;background:#0a7a22}.wq__stamp.t-mid{background:#8a5a00}.wq__stamp.t-bad{background:#b3261e}
.wq__big{margin:0;font:700 clamp(5rem,20vh,9rem)/1 var(--font-display);letter-spacing:-.04em;font-variant-numeric:tabular-nums}
.wq__mini{margin:.3rem auto .6rem;color:#dce8f9;font-size:1.1rem;line-height:1.45;max-width:36em}.wq__verdictline{max-width:32em;margin:0 auto 1.1rem;color:#fff;font-size:1.15rem;line-height:1.5}
.wq__btns{display:flex;gap:.7rem;justify-content:center;flex-wrap:wrap;margin-top:1rem}
.wq__burst{position:absolute;inset:0;pointer-events:none;overflow:hidden}.wq__p{position:absolute;left:50%;top:42%;width:10px;height:10px;border-radius:3px;opacity:0;animation:wqburst 1s ease-out forwards}@keyframes wqburst{0%{transform:translate(0,0) rotate(0);opacity:1}100%{transform:translate(var(--dx),var(--dy)) rotate(540deg);opacity:0}}
.wq__repg{display:grid;gap:1.4rem;max-width:1060px;margin:0 auto;text-align:left;align-items:start}@media (min-width:900px){.wq__repg{grid-template-columns:1fr 1fr}}
.wq__grade{display:flex;align-items:center;justify-content:center;gap:1.1rem;margin:.2rem 0}.wq__gradenum{font:700 clamp(3.500rem,12vh,5.500rem)/1 var(--font-display);letter-spacing:-.03em;font-variant-numeric:tabular-nums}.wq__stars{display:inline-flex;gap:.2rem}.wq__star{width:30px;height:30px;opacity:0;transform:scale(.3) rotate(-40deg)}.wq__star.on{animation:wqstar .4s cubic-bezier(.2,1.7,.4,1) forwards}@keyframes wqstar{100%{opacity:1;transform:none}}
.wq__gradeline{margin:0 auto 1.3rem;max-width:36em;color:#fff;font-size:1.15rem;line-height:1.5}
.wq__reprooms,.wq__repadvice{display:grid;gap:.6rem;text-align:left}
.wq__can{list-style:none!important;margin:.6rem 0 0!important;padding:0!important;display:grid;gap:.35rem}.wq__can li{position:relative;margin:0!important;padding:0 0 0 1.7rem!important;line-height:1.45}.wq__can li::before{content:"";position:absolute;left:.25rem;top:.32em;width:.42rem;height:.8rem;border:solid var(--g);border-width:0 2.5px 2.5px 0;transform:rotate(42deg)}.wq__can li.no::before{content:"\00d7";border:0;transform:none;top:0;left:.1rem;width:auto;height:auto;color:var(--p);font:700 1.35rem/1.05 var(--font-body)}.wq__small{margin:.6rem 0 0!important;font-size:.95rem!important;color:var(--s)!important}
.wq__reprow{display:grid;grid-template-columns:1fr auto;gap:.25rem .9rem;padding:.8rem 1rem;border-radius:18px;border:1px solid var(--hl);background:rgba(10,27,60,.6)}.wq__reprow .rn{font-weight:600;font-size:1.1rem}.wq__reprow .rs{display:inline-flex;gap:.12rem}.wq__reprow .rs svg{width:18px;height:18px}.wq__reprow .rm{grid-column:1/-1;color:var(--s);font-size:1rem}.wq__rbar{grid-column:1/-1;height:8px;border-radius:99px;background:rgba(170,205,255,.16);overflow:hidden}.wq__rbar span{display:block;height:100%;border-radius:99px;width:0;transition:width .8s cubic-bezier(.22,1,.36,1)}
.wq .wf__ac{background:rgba(10,27,60,.6)}.wq .wf__ac.good{--k:#46e08a}.wq .wf__ac.warn{--k:#ffc54d}.wq .wf__ac.bad{--k:#ff8372}
.wq .wf__link{color:#a9d9ff}.wn__togrow{display:flex;align-items:center;gap:.6rem 1.4rem;flex-wrap:wrap;margin:0 0 .8rem}.wn__tog{display:flex;align-items:center;gap:.55rem;font-size:1.05rem;min-height:44px;cursor:pointer}.wn__tog input,.wq .wf__consent input{width:1.4rem;height:1.4rem;flex:none}
#wh-runs svg{width:18px;height:18px;margin-right:-.45rem}
#wn-mapbox{height:min(52vh,430px);border-radius:20px;border:1px solid var(--hl);background:#0d1526;overflow:hidden}#wn-mapbox:empty::after{content:"Loading the map";display:grid;place-items:center;height:100%;color:var(--s)}
.wn-pop{font:400 .95rem/1.5 var(--font-body);color:#16233c}.wn-pop b{font-size:1rem}.wn-pop a{color:#1d6fd1;font-weight:600}
.wq__wide{max-width:62rem;margin:auto;text-align:left}.wq .wf__send{border:1px solid var(--hl);border-radius:20px;padding:1.2rem 1.3rem;background:rgba(10,27,60,.6)}.wq .wf__consent{display:flex;gap:.7rem;align-items:flex-start;margin:.9rem 0 0;color:#dce8f9;line-height:1.5}
@media (prefers-reduced-motion:no-preference){.wq__step{animation:wqstep .35s ease}@keyframes wqstep{from{opacity:0;transform:translateY(12px)}}.wq.is-pulse .wq__dial{animation:wqpulse 1.6s ease-in-out infinite}@keyframes wqpulse{50%{transform:scale(1.03)}}.wq__stamp{animation:wqstamp .4s cubic-bezier(.2,1.6,.4,1)}@keyframes wqstamp{from{transform:scale(1.8);opacity:0}}}
@media (prefers-reduced-motion:reduce){.wq__star{opacity:1;transform:none;animation:none!important}.wq__rbar span,.wf__jbar span{transition:none}.wq__p{display:none}}
@media (max-width:560px){.wq__btns{display:grid;grid-template-columns:1fr 1fr}.wq__btns .tp__btn{padding-inline:.6rem}.wq__btns .tp__btn--w{grid-column:1/-1}.wq__count{font-size:.98rem}}
</style>'''

LIVE = '''<div class="wfx__live">
              <div class="wf__gauge"><svg viewBox="0 0 160 122" class="wf__svg" aria-hidden="true"><defs><linearGradient id="wf-grad" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff6a55"/><stop offset=".5" stop-color="#ffc54d"/><stop offset="1" stop-color="#2fdc78"/></linearGradient></defs><path class="wf__track" d="M21.543 113.750A67.500 67.500 0 1 1 138.457 113.750"/><path class="wf__arc" id="wf-arc" d="M21.543 113.750A67.500 67.500 0 1 1 138.457 113.750"/></svg>
              <div class="wf__readout"><span class="wf__score" id="wf-score">&mdash;</span><span class="wf__of">out of 100</span></div></div>
              <p class="wf__trend" id="wf-trend" aria-live="polite">Ready when you are</p>
              <p class="wfx__mean" id="wfx-mean"></p>
              <svg class="wf__spark" viewBox="0 0 300 54" preserveAspectRatio="none" aria-hidden="true"><polyline id="wf-sparkline" fill="none" stroke="#8fd0ff" stroke-width="3" vector-effect="non-scaling-stroke" stroke-linejoin="round" points=""/></svg>
              <div class="wf__stats"><div class="wf__stat"><span class="wf__sv" id="wf-lat">&mdash;</span><span class="wf__sl">Delay</span></div><div class="wf__stat"><span class="wf__sv" id="wf-jit">&mdash;</span><span class="wf__sl">Wobble</span></div><div class="wf__stat"><span class="wf__sv" id="wf-drop">&mdash;</span><span class="wf__sl">Dropouts</span></div></div>
            </div>'''

QUEST = '''      <div class="wq" id="wq" data-mode="home" hidden role="dialog" aria-modal="true" aria-label="Room-by-room WiFi survey">
        <div class="wq__top">
          <button type="button" class="wq__x wq__back" id="wq-back" aria-label="Back to the WiFi page">__BACK__Back</button>
          <span class="wq__count" id="wq-count">0 rooms</span>
          <span class="wq__rail" id="wq-rail" aria-label="Rooms tested so far"></span>
          <button type="button" class="wq__x" id="wq-snd" aria-pressed="false" aria-label="Sounds on or off" title="Sounds">__SND__</button>
          <button type="button" class="wq__x wq__exit" id="wq-x" aria-label="Finish and close the survey">__X__</button>
        </div>
        <div class="wq__body">
          <div class="wq__step" id="wq-mode" hidden>
            <p class="wq__title">What is this place?</p>
            <p class="wq__sub">It tunes the advice and the report. You can change it any time.</p>
            <div class="wq__modes">
              <button type="button" class="wq__mode" id="wq-mode-home">__HOME__<span class="wq__mename">Home</span><span class="wq__medesc">Films, video calls, homework, smart home</span></button>
              <button type="button" class="wq__mode" id="wq-mode-biz">__BIZ__<span class="wq__mename">Business</span><span class="wq__medesc">Video calls, card machines, cloud apps. Held to a higher bar</span></button>
              <button type="button" class="wq__mode" id="wq-mode-any">__ANY__<span class="wq__mename">Anywhere</span><span class="wq__medesc">Vans, caf&eacute;s, fields. Map the mobile signal with Signal Hunter</span></button>
            </div>
          </div>
          <div class="wq__step" id="wq-pick">
            <p class="wq__title">Where are you standing?</p>
            <p class="wq__sub">Press that room, then stand still for about 20 seconds.</p>
            <div class="wq__pickg">
              <div class="wq__house" id="wq-house"></div>
              <div class="wq__side">
                <div class="wq__chips" id="wq-chips"></div>
                <div class="wq__namerow"><input type="text" class="wq__in" id="wq-name" maxlength="40" placeholder="Or type another room" aria-label="Room name"><button type="button" class="tp__btn" id="wq-go">Test here</button></div>
                <p style="margin:0"><button type="button" class="tp__btn tp__btn--w" id="wq-viewrep" hidden>See my report</button></p>
              </div>
            </div>
            <div class="wq__foot"><button type="button" class="wq__link" id="wq-modeswap">Change mode</button><button type="button" class="wq__link" id="wq-bonus">On the move? Map the mobile signal with Signal Hunter</button></div>
            <p class="wq__note">Each room gets a real download <em>and</em> upload test, about 14&nbsp;MB together. It&rsquo;s happiest on WiFi: mind your allowance on mobile data.</p>
          </div>
          <div class="wq__step" id="wq-test" hidden>
            <p class="wq__room" id="wq-room">Kitchen</p>
            <div class="wq__dial" id="wq-dial"><div class="wq__dialin"><span class="wq__num" id="wq-num">&mdash;</span><span class="wq__unit" id="wq-unit">Signal</span></div></div>
            <p class="wq__phase" id="wq-phase" role="status" aria-live="polite">Checking the signal&hellip;</p>
            <p class="wq__tip" id="wq-tip">Stand still, like taking a photo.</p>
          </div>
          <div class="wq__step" id="wq-res" hidden>
            <p class="wq__stamp" id="wq-stamp">Excellent</p>
            <p class="wq__big" id="wq-score">92</p>
            <p class="wq__mini" id="wq-mini"></p>
            <p class="wq__verdictline" id="wq-vline"></p>
            <div class="wq__btns">
              <button type="button" class="tp__btn tp__btn--w" id="wq-next">Next room</button>
              <button type="button" class="tp__btn" id="wq-rep-btn">My report</button>
              <button type="button" class="tp__btn" id="wq-finish">Finish</button>
            </div>
            <p class="wq__note"><button type="button" class="wq__link" id="wq-photo">Add a photo of this room</button><br>It helps us judge the size. It stays on your device, and only travels inside the PDF if you send it.</p>
          </div>
          <div class="wq__step wq__repstep" id="wq-rep" hidden>
            <p class="wq__title">Your WiFi report</p>
            <div class="wq__grade"><span class="wq__gradenum" id="wq-gradenum">&mdash;</span><span class="wq__stars" id="wq-gradestars" aria-hidden="true"></span></div>
            <p class="wq__gradeline" id="wq-gradeline"></p>
            <div class="wq__btns" style="margin:0 0 1.4rem">
              <button type="button" class="tp__btn tp__btn--w" id="wq-pdf">Download it (PDF)</button>
              <button type="button" class="tp__btn" id="wq-email">Ask a techie</button>
              <button type="button" class="tp__btn" id="wq-rep-back">Test more rooms</button>
            </div>
            <div class="wq__repg"><div class="wq__reprooms" id="wq-reprooms"></div><div class="wq__repadvice" id="wq-repadvice"></div></div>
            <p class="wq__note">The PDF is yours to keep or send to anyone: branded, plain English, no jargon. Any room photos you added are in it. <button type="button" class="wq__link" id="wq-mail">Email the PDF to us instead</button></p>
          </div>
        </div>
        <div class="wq__burst" id="wq-burst" aria-hidden="true"></div>
      </div>
      <div class="wq" id="wh" hidden role="dialog" aria-modal="true" aria-label="Site history and past reports">
        <div class="wq__top">
          <button type="button" class="wq__x wq__back" id="wh-back" aria-label="Back to the WiFi page">__BACK__Back</button>
          <span class="wq__count" id="wh-count">History</span>
          <button type="button" class="wq__x wq__exit" id="wh-x" aria-label="Close history">__X__</button>
        </div>
        <div class="wq__body">
          <div class="wq__step wq__wide">
            <p class="wq__title" id="wh-name">Site</p>
            <p class="wq__medesc" style="margin:.2rem 0 1.2rem">Every survey run is kept here, on this device: the story of your connection over time. Hardware moved? New mesh node? Run the survey again and watch the verdict change.</p>
            <div id="wh-insights" style="display:grid;gap:.6rem;margin:0 0 1.2rem"></div>
            <label style="display:block;margin:0 0 1.2rem">What changed, or what were conditions like?<input class="wq__in" id="wh-note" maxlength="300" placeholder="e.g. moved the router to the hall" style="width:100%;box-sizing:border-box;margin-top:.4rem"></label>
            <div id="wh-runs" style="display:grid;gap:.6rem"></div>
          </div>
        </div>
      </div>
      <div class="wq" id="wn" hidden role="dialog" aria-modal="true" aria-label="Signal Hunter - mobile speed map">
        <div class="wq__top">
          <button type="button" class="wq__x wq__back" id="wn-back" aria-label="Back to the WiFi page">__BACK__Back</button>
          <span class="wq__count" id="wn-count">Signal Hunter</span>
          <button type="button" class="wq__x wq__exit" id="wn-x" aria-label="Close Signal Hunter">__X__</button>
        </div>
        <div class="wq__body">
          <div class="wq__step" id="wn-intro">
            <p class="wq__title">Signal Hunter</p>
            <p class="wq__sub">Work from anywhere? Go live from a field? Test the mobile signal <strong>right where you&rsquo;re standing</strong>, drop a pin on your map, and build your own atlas of the places worth working from.</p>
            <p style="margin:0 0 .6rem;font-weight:600">Which connection are you on?</p>
            <div class="wq__chips" id="wn-nets" aria-label="Which connection are you on?"></div>
            <p style="margin:1.4rem 0 0"><button type="button" class="tp__btn tp__btn--w wfx__go" id="wn-start">Test this spot</button></p>
            <p class="wq__note">Uses your location <strong>only if you allow it</strong>, and only to pin your own map on this device. Nothing is shared unless you choose to share a spot. Never share from home.</p>
          </div>
          <div class="wq__step" id="wn-loc" hidden>
            <p class="wq__title">Finding you&hellip;</p>
            <div class="wq__dial" style="width:min(40vw,160px)"><div class="wq__dialin">__SAT__</div></div>
            <p class="wq__phase" id="wn-locmsg" role="status" aria-live="polite">Waiting for location permission&hellip;</p>
            <div class="wq__btns">
              <button type="button" class="tp__btn" id="wn-locretry" hidden>Try again</button>
              <button type="button" class="tp__btn" id="wn-locskip" hidden>Test without a pin</button>
            </div>
          </div>
          <div class="wq__step" id="wn-test" hidden>
            <p class="wq__room" id="wn-where">This spot</p>
            <div class="wq__dial" id="wn-dial"><div class="wq__dialin"><span class="wq__num" id="wn-num">&mdash;</span><span class="wq__unit" id="wn-unit">PING</span></div></div>
            <p class="wq__phase" id="wn-phase" role="status" aria-live="polite">Checking response times&hellip;</p>
            <p class="wq__tip" id="wn-tip">Hold still: about 20 seconds of real testing.</p>
          </div>
          <div class="wq__step wq__repstep" id="wn-res" hidden>
            <p class="wq__stamp" id="wn-stamp">Work-ready</p>
            <p class="wq__big" id="wn-score">&mdash;</p>
            <p class="wq__mini" id="wn-mini"></p>
            <div class="wq__repadvice" id="wn-grades" style="max-width:44rem;margin:0 auto"></div>
            <div class="wq__btns">
              <button type="button" class="tp__btn tp__btn--w" id="wn-map-btn">See my map</button>
              <button type="button" class="tp__btn" id="wn-again">Test again</button>
            </div>
          </div>
          <div class="wq__step wq__repstep wq__wide" id="wn-mapstep" hidden>
            <div class="wn__togrow">
              <label class="wn__tog"><input type="checkbox" id="wn-tog-mine" checked> My spots</label>
              <label class="wn__tog"><input type="checkbox" id="wn-tog-comm"> Community spots</label>
              <button type="button" class="tp__btn" id="wn-testagain" style="margin-left:auto">Test here</button>
            </div>
            <div id="wn-mapbox" aria-label="Map of your tested spots"></div>
            <ol class="wf__spotlist" id="wn-list" style="margin-top:.8rem"></ol>
            <div class="wf__send" id="wn-share" hidden style="margin-top:.8rem">
              <p style="margin:0 0 .7rem;font-size:1.05rem;line-height:1.5"><b>Share this spot.</b> Add it to the public community map so other people find it. <strong>Public places only, never your home.</strong> No name, no account: just the place type, speeds and a rounded location.</p>
              <div class="wq__chips" id="wn-places"></div>
              <input type="text" id="wn-hp" tabindex="-1" autocomplete="off" style="position:absolute;left:-5000px" aria-hidden="true">
              <label class="wf__consent"><input type="checkbox" id="wn-consent"> Share this spot&rsquo;s rounded location, speeds and place type on the public map. It can&rsquo;t be edited later, only removed by asking us.</label>
              <p style="margin:.9rem 0 0"><button type="button" class="tp__btn tp__btn--w" id="wn-send">Share to the community map</button> <button type="button" class="wq__link" id="wn-sharecancel">Cancel</button></p>
              <p class="wf__verdict" id="wn-sharemsg" role="status" aria-live="polite" hidden></p>
            </div>
            <p class="wq__note">Map &copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> contributors. Every pin links to Google Maps for directions. Community pins are anonymous, rounded to about 11&nbsp;m, and place-type only.</p>
          </div>
        </div>
        <div class="wq__burst" id="wn-burst" aria-hidden="true"></div>
      </div>'''

HTML = '''    <section class="section" aria-label="Live signal finder" id="finder">
      <div class="wrap">
        <div class="tp-wrap">
          <div class="tp-card wfx-res" id="wf-resume" hidden></div>
          <div class="tp wf wfx wf__stage" id="wfx-panel" data-mode="home">
            <div class="wfx__say">
              <h2 class="wfx__h">How good is the WiFi where you are now?</h2>
              <p class="wfx__p">Press start, then walk about and watch your score out of 100 rise and fall.</p>
              __LIVE__
              <div class="tp__acts"><button type="button" class="tp__btn tp__btn--w wfx__go" id="wf-go">Start the test</button><button type="button" class="tp__btn" id="wf-mark" disabled><span>Save <span class="wfx__ws">this </span>room</span></button></div>
              <p class="wf__hint" id="wf-hint">Free, with nothing to install. Nothing is sent to us.</p>
              <p class="wfx__links"><button type="button" class="wfx__two" id="wf-sound" title="Ticks faster when the signal is better, so you can listen instead of looking">Turn sound on</button><button type="button" class="wfx__two" id="wq-open">Test every room, with speeds</button></p>
              <p class="sr-only" id="wf-sr" role="status" aria-live="polite"></p>
            </div>
            <div class="wfx__house">
              <div class="wfx__top"><div class="wfx__mode" role="group" aria-label="What are you testing?"><button type="button" data-m="home" aria-pressed="true">Home</button><button type="button" data-m="business" aria-pressed="false">Business</button></div></div>
              __HOUSE__
              <div class="wfx__biz"><p>Press the room you&rsquo;re in, and it&rsquo;s tested straight away.</p><div class="wf__chips" id="wfx-biz"></div></div>
              <div class="wfx__foot"><p class="wfx__cap" id="wfx-cap"><b>Press the room you&rsquo;re in.</b> It&rsquo;s tested, then it lights up.</p>
              <ul class="wfx__key" aria-label="What the colours mean"><li><i style="--c:#2fdc78"></i>Good</li><li><i style="--c:#ffb01e"></i>Fair</li><li><i style="--c:#ff5a46"></i>Weak</li></ul>
              <div class="wfx__more" id="wfx-more"></div></div>
            </div>
            <div class="wf__namer" id="wf-namer" hidden>
              <p class="wfx__q">Which room is this?</p>
              <div class="wf__chips" id="wf-roomchips"></div>
              <div class="wf__namerow"><input type="text" id="wf-roomname" maxlength="40" placeholder="Or type a room name" aria-label="Room name"><button type="button" class="tp__btn tp__btn--w" id="wf-roomsave">Save</button><button type="button" class="tp__btn" id="wf-roomcancel">Cancel</button></div>
            </div>
          </div>
          <noscript><p>The live test runs in your browser and needs JavaScript switched on. Everything below works without it.</p></noscript>
          <div class="tp-under wfx-under">
            <div class="tp-card tp-wide" id="wfx-yours" hidden>
              <div class="wfx-yours__g">
                <div id="wf-rooms" hidden><h2>Your rooms, best first</h2><ol class="wf__spotlist" id="wf-roomlist"></ol></div>
                <div id="wf-journey" hidden><div class="wf__jhead"><b>Your survey so far</b><span class="wf__save" id="wf-savestate" role="status" aria-live="polite"></span></div><div class="wf__jbar" aria-hidden="true"><span id="wf-jfill"></span></div><ul class="wf__jsteps" id="wf-jsteps"></ul></div>
              </div>
              <div class="wfx-cta" style="margin-top:1.3rem"><button type="button" class="button primary" data-do="wq-open">Test another room</button><button type="button" class="button tp-ghost" data-do="wf-pdf">Download my report (PDF)</button><a class="button tp-ghost" href="#wf-send">Ask a techie about it</a></div>
              <p class="wfx-fine" style="margin:1rem 0 0">Saved in this browser only. We never see it unless you choose to send it. Clearing your browsing data deletes it, so <a href="#report">keep a copy</a> if you want one.</p>
            </div>
            <div class="tp-card wfx-sp" id="speed">
              <h2>Run a real speed test</h2>
              <p>How fast is it in <em>this</em> spot? This downloads from Cloudflare&rsquo;s worldwide network and shows what you actually get, not what you&rsquo;re sold.</p>
              <button type="button" class="button primary" id="wf-speed" style="min-height:52px">Run the speed test</button>
              <div class="wf__stats" id="wf-speedres" hidden><div class="wf__stat"><span class="wf__sv" id="wf-dl">&mdash;</span><span class="wf__sl">Mbps download</span></div><div class="wf__stat"><span class="wf__sv" id="wf-sping">&mdash;</span><span class="wf__sl">Delay, ms</span></div><div class="wf__stat"><span class="wf__sv" id="wf-sjit">&mdash;</span><span class="wf__sl">Wobble, ms</span></div><div class="wf__stat" style="grid-column:1/-1"><span class="wf__sv" id="wf-score2">&mdash;</span><span class="wf__sl">Signal score</span></div></div>
              <p id="wf-speedverdict" class="wf__verdict" role="status" hidden></p>
              <p class="wfx-fine" style="margin:1rem 0 0">It downloads about 15&nbsp;MB, so mind your allowance on mobile data. A one-shot browser test can read a little low on very fast lines. Want upload and the full picture? Use our <a href="/broadband-speed-checker/">broadband speed checker</a>.</p>
            </div>
            <div class="tp-card wfx-ad">
              <h2>What your score means</h2>
              <div class="wf__advice" id="wf-advice"><ul class="wfx-g"><li><span style="--b:#0a7a22">75 to 100</span>Good. Video calls, films and working from home all hold up.</li><li><span style="--b:#8a5a00">45 to 74</span>Fair. Fine for email and browsing; video calls may stutter.</li><li><span style="--b:#b3261e">Under 45</span>Weak. Expect buffering and dropped calls here.</li></ul></div>
              <p class="wfx-fine" style="margin:1rem 0 0">Once you start the test, this turns into advice from your own readings, including when something <strong>won&rsquo;t</strong> help.</p>
            </div>
            <div class="ask" id="wf-send">
              <h2>Free: let a real person look at it</h2>
              <p class="ask__l">Send us your survey. A techie will look at your rooms, your speeds and your deal, and reply with honest advice, including &ldquo;you&rsquo;re fine, don&rsquo;t spend anything&rdquo; if that&rsquo;s the truth.</p>
              <div class="ask__f">
                <label class="field"><span>Your name</span><input type="text" id="wfs-name" maxlength="80" autocomplete="name"></label>
                <label class="field"><span>Phone number or email</span><input type="text" id="wfs-contact" maxlength="120" autocapitalize="none" spellcheck="false"></label>
                <label class="field ask__wide"><span>What&rsquo;s going wrong? (optional)</span><textarea class="wfs-t" id="wfs-ask" rows="2" maxlength="700"></textarea></label>
                <label class="wf__consent ask__wide"><input type="checkbox" id="wfs-consent"><span>Send my survey readings (room scores, speeds and the broadband details I typed) to 365 Techies so they can reply. Nothing is sent until you tick this and press send.</span></label>
                <div class="ask__go ask__wide"><button type="button" class="button primary" id="wfs-go">Send it to a techie</button><p class="ask__or">Rather talk? <a href="tel:+441202775566">01202 775566</a>, Monday to Friday, 9 to 5.</p></div>
                <p class="wf__verdict ask__wide" id="wfs-msg" role="status" aria-live="polite" style="margin:0!important" hidden></p>
              </div>
              <ol class="ask__next" aria-label="What happens next"><li><b>We read it.</b> A person, not a robot.</li><li><b>We get back to you</b> within one working day.</li><li><b>You decide.</b> There&rsquo;s no pressure either way.</li></ol>
            </div>
          </div>
        </div>
      </div>
__QUEST__
      __ASKCSS____CSS__
      <script>__JS__</script>
    </section>'''

JS = r'''(function(){
var D=document,P=__POSJS__,panel=D.getElementById('wfx-panel');if(!panel)return;
function $(s,r){return (r||D).querySelector(s)}function $$(s,r){return [].slice.call((r||D).querySelectorAll(s))}
function fire(n,d){try{D.dispatchEvent(new CustomEvent(n,{detail:d}))}catch(e){}}
var still=false,small={matches:false};try{still=matchMedia('(prefers-reduced-motion: reduce)').matches;small=matchMedia('(max-width:699px)')}catch(e){}
var KEY={router:'By the router',living:'Living room',kitchen:'Kitchen',bedroom:'Main bedroom',office:'Home office',garden:'Garden office',conservatory:'Conservatory',loft:'Loft'};
/* a room typed by hand still finds its place in the house */
var LIKE=[['garden',/garden|shed|summer ?house|outbuild|cabin/i],['conservatory',/conserv|sun ?room|orangery/i],['loft',/loft|attic/i],['router',/router|hall/i],['living',/living|lounge|sitting|front room|tv room|snug/i],['kitchen',/kitchen|dining|diner/i],['bedroom',/bedroom|master/i],['office',/office|study/i]];
var COL={g:'#14eb78',a:'#ffb01e',r:'#ff4634'},DARK={g:'#0a7a22',a:'#8a5a00',r:'#b3261e'};
var saved={},demo=null,hint=$('#wf-hint'),mean=$('#wfx-mean'),cap=$('#wfx-cap'),cap0=cap.innerHTML;
function tier(s){return s>=75?'g':s>=45?'a':'r'}
function place(l,k){var b=P[small.matches?'t':'w'][k];l.style.cssText='left:'+b[0]+'%;top:'+b[1]+'%;width:'+b[2]+'%;height:'+b[3]+'%;--c:'+l._c+';--m:url(/images/house/'+(small.matches?'t':'w')+'-'+k+'.webp?v=__V__)'}
function light(h,k,s){var b=$('.wh__r[data-k="'+k+'"]',h),box=$('.wh__ls',h),l=$('[data-l="'+k+'"]',box);
if(s==null){if(l){l._on=false;l.classList.remove('on')}b.removeAttribute('data-s');$('.wh__s',b).textContent='';b.setAttribute('aria-label',KEY[k]+', not tested yet');return}
if(!l){l=D.createElement('i');l.className='wh__l';l.setAttribute('data-l',k);box.appendChild(l)}
l._c=COL[tier(s)];l._on=true;place(l,k);b.setAttribute('data-s',tier(s));$('.wh__s',b).textContent=s;b.setAttribute('aria-label',KEY[k]+', '+s+' out of 100. Press to test it again');
var im=new Image();im.onload=im.onerror=function(){if(l._on)requestAnimationFrame(function(){requestAnimationFrame(function(){if(l._on)l.classList.add('on')})})};im.src='/images/house/'+(small.matches?'t':'w')+'-'+k+'.webp?v=__V__'}
function houses(){return $$('.wh')}
/* the same house again in the full-screen survey */
var first=$('.wh',panel),qh=D.getElementById('wq-house');if(qh&&first){var c=first.cloneNode(true),ci=$('img',c);ci.removeAttribute('fetchpriority');ci.setAttribute('loading','lazy');qh.appendChild(c)}
var ex=D.createElement('span');ex.className='wh__ex';ex.textContent='Example';if(first)first.appendChild(ex);
if(small.addEventListener)small.addEventListener('change',function(){houses().forEach(function(h){$$('.wh__l',h).forEach(function(l){place(l,l.getAttribute('data-l'))})})});
function chip(r){var b=D.createElement('button');b.type='button';b.textContent=r.n;b.setAttribute('data-n',r.n);if(r.s!=null){var s=D.createElement('span');s.className='sc';s.style.setProperty('--b',DARK[tier(r.s)]);s.textContent=r.s;b.appendChild(s)}return b}
/* which room of the house each saved room belongs in; the rest are listed underneath */
function seat(rooms,other){var o={};rooms.forEach(function(r){for(var k in KEY)if(KEY[k].toLowerCase()===r.n.toLowerCase())o[k]=r});
rooms.forEach(function(r){for(var k in o)if(o[k]===r)return;for(var i=0;i<LIKE.length;i++)if(LIKE[i][1].test(r.n)&&!o[LIKE[i][0]]){o[LIKE[i][0]]=r;return}if(other)other.push(r)});return o}
/* the top of the PDF report: this panel's navy, and the wide house with their rooms lit. Hands back a JPEG, or null after four seconds */
window.WF_HOUSE=function(rooms,cb){var S=3,W=595*S,H=284*S,hx=286*S,hw=300*S,hh=hw*1055/1551,hy=H-hh-10*S,o=seat(rooms),ks=Object.keys(o),left=ks.length+1,im={},done=false,to=setTimeout(function(){end(null)},4000);
function end(x){if(done)return;done=true;clearTimeout(to);cb(x)}
function get(n,u){var i=new Image();i.onload=function(){im[n]=i;if(!--left)try{draw()}catch(e){end(null)}};i.onerror=function(){end(null)};i.src=u}
function pill(c,t,s,x,y,up){c.font='600 '+7*S+'px '+(getComputedStyle(D.body).fontFamily||'sans-serif');var a=c.measureText(t).width,g=3.4*S;c.font=c.font.replace('600','800');var b=c.measureText(s).width,w=a+b+g+10*S,h=12.8*S;x-=w/2;y-=up?0:h;c.fillStyle='#fff';c.beginPath();if(c.roundRect)c.roundRect(x,y,w,h,h/2);else c.rect(x,y,w,h);c.fill();c.fillStyle='#0b2a55';c.textBaseline='middle';c.fillText(s,x+5*S+a+g,y+h/2+.5*S);c.font=c.font.replace('800','600');c.fillText(t,x+5*S,y+h/2+.5*S)}
function draw(){var v=D.createElement('canvas');v.width=W;v.height=H;var c=v.getContext('2d'),g;c.fillStyle='#081631';c.fillRect(0,0,W,H);
c.save();c.scale(W*.6,H*.7);g=c.createRadialGradient(.3,.43,0,.3,.43,1);g.addColorStop(0,'#174a92');g.addColorStop(.72,'rgba(23,74,146,0)');c.fillStyle=g;c.fillRect(0,0,2,2);c.restore();
c.save();c.scale(W*.46,H*.6);g=c.createRadialGradient(2.174,1.733,0,2.174,1.733,1);g.addColorStop(0,'rgba(14,122,92,.5)');g.addColorStop(.74,'rgba(14,122,92,0)');c.fillStyle=g;c.fillRect(0,0,3,2);c.restore();
c.imageSmoothingQuality='high';c.drawImage(im.house,hx,hy,hw,hh);
ks.forEach(function(k){var b=P.w[k],x=hx+hw*b[0]/100,y=hy+hh*b[1]/100,w=Math.round(hw*b[2]/100),h=Math.round(hh*b[3]/100),t=D.createElement('canvas');t.width=w;t.height=h;var q=t.getContext('2d');q.drawImage(im[k],0,0,w,h);q.globalCompositeOperation='source-in';
q.fillStyle='#04102a';q.fillRect(0,0,w,h);c.globalAlpha=.74;c.drawImage(t,x,y);q.fillStyle=COL[tier(o[k].s)];q.fillRect(0,0,w,h);c.globalAlpha=.82;c.globalCompositeOperation='screen';c.drawImage(t,x,y);c.globalAlpha=1;c.globalCompositeOperation='source-over'});
ks.forEach(function(k){var s=$('.wh__r[data-k="'+k+'"]',first).style,n=function(p){return parseFloat(s.getPropertyValue(p))/100};pill(c,$('.wh__r[data-k="'+k+'"] .wh__n',first).textContent,String(o[k].s),hx+hw*(n('--a')+n('--w')*.5),hy+hh*(n('--b')+n('--h')*(k==='router'?.05:.95)),k==='router')});
end(v.toDataURL('image/jpeg',.9))}
get('house','/images/house/home-w-1560.webp?v=__V__');ks.forEach(function(k){get(k,'/images/house/w-'+k+'.webp?v=__V__')})};
D.addEventListener('wf:rooms',function(e){var d=e.detail||{},rooms=d.rooms||[],biz=d.mode==='business',other=[];stopDemo();saved=biz?{}:seat(rooms,other);
houses().forEach(function(h){for(var k in KEY)light(h,k,saved[k]?saved[k].s:null)});
$$('[data-mode]').forEach(function(x){x.setAttribute('data-mode',biz?'business':'home')});$$('.wfx__mode button').forEach(function(b){b.setAttribute('aria-pressed',(b.getAttribute('data-m')==='business')===biz?'true':'false')});
var bx=D.getElementById('wfx-biz'),mo=D.getElementById('wfx-more');bx.textContent='';mo.textContent='';
if(biz){var have={};rooms.forEach(function(r){have[r.n.toLowerCase()]=1});(d.presets||[]).forEach(function(n){var m=null;rooms.forEach(function(r){if(r.n.toLowerCase()===n.toLowerCase())m=r});bx.appendChild(chip(m||{n:n}))});rooms.forEach(function(r){var p=(d.presets||[]).some(function(n){return n.toLowerCase()===r.n.toLowerCase()});if(!p)bx.appendChild(chip(r))})}
else other.forEach(function(r){mo.appendChild(chip(r))});
var y=D.getElementById('wfx-yours');y.hidden=$('#wf-rooms').hidden&&$('#wf-journey').hidden;$('#wf-rooms').parentNode.style.gridTemplateColumns=$('#wf-rooms').hidden?'1fr':'';
if(!rooms.length&&!d.any)startDemo()});
function live(){var L=window.WF_LAST;return panel.classList.contains('is-live')&&L&&L.run&&Date.now()-L.t<15000?L:null}
function press(n,inQ){var L=inQ?null:live();
if(!inQ&&panel.classList.contains('is-live')){if(!L||L.off||!L.settled){hint.textContent=L&&L.off?'Nothing is getting through here just now. Wait for it to come back, then press the room.':'Nearly there. Give it a few more seconds to settle, then press the room.';return}fire('wf:saveroom',n);panel.classList.remove('is-pick');return}
fire('wf:testroom',n)}
D.addEventListener('click',function(e){var t=e.target;if(!t.closest)return;var b=t.closest('.wh__r');stopDemo();
if(b){var k=b.getAttribute('data-k');press(saved[k]?saved[k].n:KEY[k],!!b.closest('.wq'));return}
if((b=t.closest('#wfx-biz button,#wfx-more button'))){press(b.getAttribute('data-n'),false);return}
if((b=t.closest('.wfx__mode button'))){fire('wf:mode',b.getAttribute('data-m'));return}
if((b=t.closest('[data-do]'))){var x=D.getElementById(b.getAttribute('data-do'));if(x)x.click()}});
/* the live test: plain words for the score, and rooms that ask to be pressed once it has settled */
function covered(){return D.documentElement.classList.contains('wq-lock')} /* the full-screen test uses the same engine: the panel behind it stays as it was */
D.addEventListener('wf:run',function(e){if(covered())return;if(e.detail){panel.classList.add('has-run');mean.textContent='Stand still for a few seconds.';var r=panel.getBoundingClientRect(),top=innerWidth<960?90:110;if(r.top<0||r.top>top+30&&r.top+Math.min(r.height,560)>innerHeight)panel.scrollIntoView({behavior:still?'auto':'smooth',block:'start'})}else{panel.classList.remove('is-pick');cap.innerHTML=cap0}});
D.addEventListener('wf:reading',function(e){if(covered())return;var L=e.detail,t=tier(L.s),ok=L.settled&&!L.off;panel.style.setProperty('--rc',L.off?'rgba(255,110,90,.5)':t==='g'?'rgba(60,235,140,.5)':t==='a'?'rgba(255,190,70,.5)':'rgba(255,100,80,.5)');
if(!panel.classList.contains('is-live'))return;panel.classList.toggle('is-pick',!!ok);
mean.textContent=L.off?'Nothing is getting through from this spot.':!L.settled?'Stand still for a few seconds.':t==='g'?'Good enough for video calls, films and working from home.':t==='a'?'Fine for email and browsing. Video calls may stutter.':'Expect buffering and dropped calls here.';
if(ok&&hint.getAttribute('data-k')!=='pick'){hint.setAttribute('data-k','pick');hint.textContent='That\u2019s settled. Which room is this?';cap.innerHTML='<b>Which room is this?</b> Press it to save your score.'}else if(!ok)hint.removeAttribute('data-k')});
/* once, for a first visit: what a finished house looks like. Marked "Example", and gone at the first press */
function startDemo(){if(demo||still||!first||panel.classList.contains('has-run')||!('IntersectionObserver' in window)||(navigator.connection&&navigator.connection.saveData))return;
demo={t:[],io:new IntersectionObserver(function(es){if(!demo||!es[0].isIntersecting)return;demo.io.disconnect();var ks=[['router',98],['living',94],['kitchen',88],['bedroom',81],['conservatory',63],['office',57],['loft',49],['garden',28]];
demo.t.push(setTimeout(function(){if(demo)panel.classList.add('is-demo')},700));ks.forEach(function(k,i){demo.t.push(setTimeout(function(){light(first,k[0],k[1])},1300+i*330))});demo.t.push(setTimeout(function(){stopDemo()},7600))},{threshold:.35})};demo.io.observe(first)}
function stopDemo(){if(!demo||demo===1)return;demo.io.disconnect();demo.t.forEach(clearTimeout);demo=1;panel.classList.remove('is-demo');for(var k in KEY)light(first,k,saved[k]?saved[k].s:null)}
/* a link to a part that is folded away opens it */
function unfold(){var id=location.hash.slice(1),t=id&&D.getElementById(id);if(!t)return;var d=t.closest('details');if(d&&!d.open){d.open=true;setTimeout(function(){t.scrollIntoView()},60)}}
addEventListener('hashchange',unfold);if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',unfold);else unfold();
D.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a&&a.getAttribute('href')===location.hash)unfold()});
})();'''


def tool():
    js = JS.replace('__POSJS__', json.dumps({k: POS[k]['light'] for k in ('w', 't')}, separators=(',', ':'))).replace('__V__', V)
    snd = ('<span class="on">' + _ico('<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a7.800 7.800 0 0 1 0 11"/>') + '</span>'
           '<span class="off">' + _ico('<path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM16 9.500l5 5M21 9.500l-5 5"/>') + '</span>')
    q = QUEST
    for k, v in (('BACK', I_BACK), ('X', I_X), ('SND', snd), ('HOME', I_HOME), ('BIZ', I_BIZ), ('ANY', I_ANY), ('SAT', I_SAT)):
        q = q.replace(f'__{k}__', v)
    return (HTML.replace('__LIVE__', LIVE).replace('__HOUSE__', house()).replace('__QUEST__', q).replace('__ASKCSS__', tool_ask.CSS)
            .replace('__CSS__', CSS).replace('__JS__', js))


def more():
    """Three jobs few people need every time, folded away under plain headings: the deal, more than one place, keeping it."""
    return '''    <section class="section section--alt" aria-label="Go further with your survey" id="survey-more">
      <div class="wrap"><div class="tp-wrap">
        <div class="section-head"><h2 class="section-title section-title--center" data-title>Go further with your survey<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>Finish with a <strong>branded PDF report</strong> anyone can understand, keep several places on one page, and see whether your broadband deal is living up to its promise. It all <strong>saves on your device as you go</strong>.</p></div>
        <details class="wfd" id="deal">
          <summary><h2>Is your deal keeping up with what you measured?</h2><p>Put what you pay next to what you get.</p></summary>
          <div class="wfd__in">
            <p style="margin:0 0 1.2rem">Type in what you currently pay and what was advertised, and we&rsquo;ll put it next to what you actually measured. It stays on your device with the rest of the survey.</p>
            <div class="wf__bbgrid">
              <label>Provider<input type="text" id="wfb-prov" maxlength="60" placeholder="e.g. BT, Sky, Virgin Media"></label>
              <label>Package <span class="wf__opt">(optional)</span><input type="text" id="wfb-pkg" maxlength="60" placeholder="e.g. Full Fibre 145"></label>
              <label>Advertised download, in Mbps<input type="number" id="wfb-down" min="0" max="10000" step="1" inputmode="numeric" placeholder="e.g. 145"></label>
              <label>Minimum guaranteed, in Mbps <span class="wf__opt">(optional, it&rsquo;s on your contract)</span><input type="number" id="wfb-ming" min="0" max="10000" step="1" inputmode="numeric" placeholder="e.g. 72"></label>
              <label>Price per month, inc VAT (&pound;)<input type="number" id="wfb-price" min="0" max="1000" step="0.01" inputmode="decimal" placeholder="e.g. 32.99"></label>
              <label>Contract ends<input type="month" id="wfb-end"></label>
              <label>Do you have any backup internet? <span class="wf__opt">(a 4G or 5G fallback, a second line)</span><select id="wfb-backup"><option value="">Not sure</option><option value="yes">Yes</option><option value="no">No</option></select></label>
            </div>
            <div id="wfb-biz" hidden style="margin-top:1.3rem;border-top:1px solid var(--line);padding-top:1.2rem">
              <h3>Your office, on a busy day</h3>
              <div class="wf__bbgrid">
                <label>Staff online at once<input type="number" id="wfb-staff" min="0" max="500" step="1" inputmode="numeric" placeholder="e.g. 8"></label>
                <label>Guests or customers online<input type="number" id="wfb-guests" min="0" max="500" step="1" inputmode="numeric" placeholder="e.g. 4"></label>
              </div>
              <p style="margin:1.1rem 0 .5rem;color:var(--ink);font-weight:600">What are they mostly doing?</p>
              <div class="wq__chips" id="wfb-acts"></div>
            </div>
            <div class="wf__advice" id="wfb-out" style="margin-top:1.2rem"></div>
            <p class="wfx-fine" style="margin:1.1rem 0 0"><strong>Honest labels:</strong> the <em>advertised</em> speed is a marketing average, the <em>minimum guaranteed</em> speed is the only number your provider commits to, and what you <em>measure</em> over WiFi is your WiFi in that spot, not the line. Test wired before blaming your provider. We don&rsquo;t compare live provider deals here because we won&rsquo;t show prices we can&rsquo;t verify, but <a href="#wf-send">send us your survey</a> and a person will genuinely look.</p>
          </div>
        </details>
        <details class="wfd" id="sites">
          <summary><h2>Every place, one glance</h2><p>Home and office, a shop and a store room, a couple of holiday lets.</p></summary>
          <div class="wfd__in">
            <p style="margin:0 0 1.2rem">More than one place to look after? Test each one and see them side by side: how good the connection is, what it all costs a month, which contracts are ending, and where there&rsquo;s no backup.</p>
            <div class="wf__advice" id="ws-totals"></div>
            <div class="ws__grid" id="ws-grid"></div>
            <div class="wf__namerow" id="ws-new" hidden style="max-width:32rem;margin:1.1rem 0 0"><input type="text" id="ws-name" maxlength="40" placeholder="Name it, e.g. Shop, Office, Home" aria-label="Name of the place" style="width:auto;margin:0"><button type="button" class="button primary" id="ws-create">Add it</button></div>
            <p style="margin:1.2rem 0 0"><button type="button" class="button tp-ghost" id="ws-add">Add another place</button></p>
            <p class="wfx-fine" style="margin:1rem 0 0">Your places live in this browser only, like the rest of your survey, and a survey file keeps a copy of all of them. Want them managed properly, with history kept and renewals watched for you? That&rsquo;s what <a href="/business-it-support-subscriptions/">monthly support</a> is for: we survey each place, keep the history, watch the contract renewals and flag the weak links. <a href="/business-wifi-installation/">Business WiFi</a> covers what a proper multi-site install looks like.</p>
          </div>
        </details>
        <details class="wfd" id="report">
          <summary><h2>Keep it, move it, or send it to a human</h2><p>A branded PDF, a file for another device, or your own 365 account.</p></summary>
          <div class="wfd__in">
            <div class="wf__advice" id="wf-repsum"><p style="margin:0">Test a few rooms above and your summary will appear here.</p></div>
            <div class="wfx-cta" style="margin-top:1.2rem"><button type="button" class="button primary" id="wf-pdf">Download the 365 report (PDF)</button><button type="button" class="button tp-ghost" id="wf-export">Save a survey file</button><label class="button tp-ghost" for="wf-import" style="cursor:pointer">Open a survey file<input type="file" id="wf-import" accept=".json,application/json" hidden></label></div>
            <p class="wfx-fine" style="margin:1rem 0 0">Your survey lives in this browser only. Save the file to keep a copy, or to open it on another device. Clearing your browsing data deletes the original.</p>
            <div class="wf__send" id="wf-portal" hidden>
              <h3>Keep it in your 365 account</h3>
              <p style="margin:0 0 .9rem" id="wfp-intro">You&rsquo;re signed in to your 365 portal. Save this survey, including any room photos, to your account so it&rsquo;s there on any device, our team can see it when they help you, and nothing is lost if this browser is cleared. Delete it from your portal any time.</p>
              <div class="wfx-cta"><button type="button" class="button primary" id="wfp-save">Save to my 365 portal</button><button type="button" class="button tp-ghost" id="wfp-restore" hidden>Restore my latest saved survey</button></div>
              <p class="wf__verdict" id="wfp-msg" role="status" aria-live="polite" hidden></p>
            </div>
            <p id="wf-portal-hint" hidden style="margin:1rem 0 0">365 member? <a href="/portal/">Sign in to your portal</a> and your surveys can live on your account: on any device, never lost with browser data. Membership is <a href="/join/">free</a>.</p>
            <p style="margin:.6rem 0 0"><a class="wf__link" href="#wf-send">Send it to a techie</a> &nbsp; <button type="button" class="wf__link" id="wf-feedback">Tell us how to improve this tool</button> &nbsp; <button type="button" class="wf__link" data-ttshare data-share-title="Free WiFi Signal Test" data-share-text="Find the best WiFi spot in your home - free test, no download:">Share this free tool</button></p>
          </div>
        </details>
      </div></div>
    </section>'''


def hunter():
    return '''    <section class="section" aria-label="Signal Hunter - work from anywhere" id="nomad">
      <div class="wrap">
        <div class="section-head">
          <h2 class="section-title section-title--center" data-title>Signal Hunter: map where the signal is actually good<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>For nomads, van-lifers, content creators and anyone who works from wherever the kettle is. Test the <strong>mobile signal where you&rsquo;re standing</strong> (delay, download <em>and</em> upload) and drop a pin on your own map. Build your personal atlas of laybys, caf&eacute;s and harbour walls that can actually hold a video call or a live stream. If you want, share the good ones to a <strong>community map</strong> so the next person finds them too.</p>
        </div>
        <p style="margin:0;text-align:center"><button type="button" class="button primary button--lg" id="wn-open">Start hunting</button></p>
        <p class="wfx-note">Location is used only with your permission and stays on this device. Pins go public only if you choose to share one: anonymous, rounded, place-type only. Every pin links to Google Maps for directions. Works on 4G, 5G and WiFi hotspots.</p>
      </div>
    </section>'''


def connection():
    return '''    <section class="section section--alt" aria-label="Your connection">
      <div class="wrap">
        <div class="section-head">
          <h2 class="section-title section-title--center" data-title>What we can genuinely see<span class="title-underline title-underline--center"></span></h2>
          <p class="lede lede--center" data-reveal>This is a free WiFi signal strength test for every room. A web page cannot read the signal bars themselves, so it measures what your WiFi signal actually delivers: real speed, where you are standing.</p>
        </div>
        <div class="wf__conn" id="wf-conn">
          <div class="wf__crow"><span class="wf__cl">Provider</span><span class="wf__cv" id="wf-isp">Checking&hellip;</span></div>
          <div class="wf__crow"><span class="wf__cl">Area</span><span class="wf__cv" id="wf-loc">Checking&hellip;</span></div>
          <div class="wf__crow" id="wf-typerow" hidden><span class="wf__cl">Connection</span><span class="wf__cv" id="wf-type"></span></div>
        </div>
        <p class="wfx-note">Provider and area are estimated from your IP address (via Cloudflare, who therefore see it) and can be approximate, especially on mobile data or a VPN. The speed test also runs against Cloudflare&rsquo;s network.</p>
        <div class="wfx-can" style="margin-top:1.8rem">
          <div class="tp-card"><h3>What this can&rsquo;t see</h3><p style="margin:0">Your WiFi name, whether you&rsquo;re on WiFi 5, 6 or 7, which band or channel you&rsquo;re using, or your mesh setup. No website can: browsers block it, because your network name can identify your home. Anyone showing you those on a web page is guessing.</p></div>
          <div class="tp-card"><h3>What it genuinely measures</h3><p style="margin:0">Real delay (latency), wobble (jitter) and dropouts from your device, plus a real download test. That tells you whether the internet actually works where you&rsquo;re standing, which is the thing that matters.</p></div>
        </div>
      </div>
    </section>'''
