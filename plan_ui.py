# -*- coding: utf-8 -*-
"""plan_ui.py - the parts the plan and price pages share (24 Dec 2026).

Why: the plan pages opened with a big gap, the price and button fell below the first screen, "Most popular" sat on top of
other words on a phone, "per person, per computer" left couples guessing, and the page then simply stopped.

card()       one plan card: price and button first, then what you get
household()  "Two of you, or more than one computer?": puts a home together and shows the total
six_weeks()  the service panel, with our laptop showing a written Service Report
steps()      three steps, in words big enough to read
who()        who a plan is for, in words, with a list beside it
also()       what else comes with a plan
dd()         the Direct Debit line

The home prices live here once (HOME, M365). Business prices live in software_offers.py. The look of the cards is in
css/stage.css, part 13; everything used on one or two pages only carries its own style here.
"""
import tool_ask

HOME, M365 = "18.25", "4.85"                       # a month: one person on one computer; one Microsoft 365 licence
HOME_M365 = f"{float(HOME) + float(M365):.2f}"     # 23.10
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.200l-5.700 3.100 1.200-6.400L2.800 9.500l6.400-.8z"/></svg>'


def _min(css):
    import re
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return re.sub(r"\s*([{};,>])\s*", r"\1", re.sub(r"\s+", " ", css)).replace(";}", "}").strip()


def card(name, desc, price, per, feats, label, href, note="", frm=False, top=False, badge="Most popular", unit="a month", frm_word="from", h="h3"):
    ext = ' target="_blank" rel="noopener"' if str(href).startswith("http") else ""
    b = f'<p class="plan-card__badge">{STAR}{badge}</p>' if top else ""
    items = "\n".join(f"              <li>{f}</li>" for f in feats)
    return f'''          <article class="plan-card{' is-top' if top else ''}" data-reveal>
            <div class="plan-card__top"><{h}>{name}</{h}>{b}</div>
            <p class="plan-card__desc">{desc}</p>
            <p class="plan-card__price">{'<span class="from">' + frm_word + '</span> ' if frm else ''}{f'<b>&pound;{price}</b> <span class="mo">{unit}</span>' if price[0].isdigit() else f'<b class="w">{price}</b>'} <span class="per">{per}</span></p>
            <a href="{href}" class="button primary plan-card__cta"{ext}>{label}</a>
            <p class="plan-card__note">{note}</p>
            <ul class="plan-card__features">
{items}
            </ul>
          </article>'''


# ---------------------------------------------------------------------------------------------- the household builder
_PP_CSS = """
.pp{padding:0 var(--pad-x) clamp(2.6rem,5vw,4rem)}
.pp__in{max-width:1180px;margin:0 auto;container-type:inline-size}
.pp__box{display:grid;gap:clamp(1.1rem,2.4cqw,2rem);border:1.5px solid var(--line);border-radius:clamp(26px,3.4vw,40px);background:var(--glass);box-shadow:var(--shadow-1);padding:clamp(1.2rem,2.8cqw,2rem)}
:root[data-theme="light"] .pp__box{background:#fff}
.pp h2{margin:0;font:600 clamp(1.5rem,3.1cqw,2.15rem)/1.12 var(--font-display);letter-spacing:-.02em;color:var(--ink);text-wrap:balance}
.pp__p{margin:.55rem 0 1.1rem;max-width:40em;color:var(--muted);font-size:1.04rem;line-height:1.55}
.pp__ppl{container:ppl/inline-size;list-style:none;margin:0;padding:0;display:grid;gap:.7rem}
.pp__row{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.5rem .9rem;align-items:center;margin:0;padding:.85rem .95rem;border:1.5px solid var(--line);border-radius:22px;background:color-mix(in srgb,var(--cyan) 4%,transparent)}
.pp__who{display:flex;align-items:center;gap:.7rem;min-width:0;color:var(--ink);font-weight:700;font-size:1.08rem}
.pp__who svg{flex:none;width:42px;height:42px;padding:9px;border-radius:50%;background:color-mix(in srgb,var(--cyan) 15%,transparent);fill:none;stroke:var(--cyan-soft);stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.pp__pcs{display:flex;align-items:center;height:42px}
.pp__pcs img{width:64px;height:43px;margin-left:-16px;filter:drop-shadow(0 5px 5px rgba(20,40,80,.22))}.pp__pcs img:first-child{margin-left:0}
.pp__pcs img:nth-child(n+4){margin-left:-38px}
.pp__f{grid-column:1/-1;display:flex;align-items:center;justify-content:space-between;gap:.8rem;min-height:52px;color:var(--ink);font-size:1.03rem;line-height:1.3}
.pp__f small{display:block;color:var(--muted);font-size:.93rem}
.pp__step{flex:none;display:inline-flex;align-items:center;gap:.2rem}
.pp__step button,.pp__del,.pp__add{appearance:none;cursor:pointer;font:700 1.45rem/1 var(--font-body);color:var(--ink)}
.pp__step button{width:50px;height:50px;border-radius:50%;border:1.5px solid color-mix(in srgb,var(--ink) 38%,transparent);background:var(--glass)}
.pp__step button:hover:not(:disabled){border-color:var(--cyan);background:color-mix(in srgb,var(--cyan) 12%,transparent)}
.pp__step button:disabled{opacity:.36;cursor:default}
.pp__step b{min-width:2.1ch;text-align:center;font:700 1.5rem/1 var(--font-body);font-variant-numeric:tabular-nums;color:var(--ink)}
.pp__sw{cursor:pointer}
.pp__sw input{position:absolute;opacity:0;width:1px;height:1px}
.pp__sw i{flex:none;position:relative;width:66px;height:38px;border-radius:99px;background:color-mix(in srgb,var(--ink) 34%,transparent);transition:background .18s ease}
.pp__sw i::after{content:"";position:absolute;left:4px;top:4px;width:30px;height:30px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(10,25,60,.35);transition:transform .18s ease}
.pp__sw input:checked~i{background:var(--green)}.pp__sw input:checked~i::after{transform:translateX(28px)}
.pp__sw input:focus-visible~i,.pp :is(button,a):focus-visible{outline:3px solid var(--cyan);outline-offset:3px}
.pp__del{grid-column:1/-1;justify-self:start;min-height:44px;padding:.2rem .1rem;border:0;background:none;color:var(--cyan-soft);font-size:1rem;font-weight:600;text-decoration:underline;text-underline-offset:3px}
.pp__row:first-child .pp__del{display:none}
.pp__add{display:flex;align-items:center;justify-content:center;gap:.5rem;width:100%;min-height:58px;margin-top:.7rem;border:2px dashed color-mix(in srgb,var(--cyan) 55%,transparent);border-radius:22px;background:none;color:var(--cyan-soft);font-size:1.08rem}
.pp__add:hover{background:color-mix(in srgb,var(--cyan) 8%,transparent)}.pp__add[hidden]{display:none}
.pp__r{position:relative;display:flex;flex-direction:column;border-radius:clamp(22px,2.8cqw,32px);padding:clamp(1.3rem,2.8cqw,2rem);color:#c3d5ee;background:radial-gradient(80% 60% at 15% 0,#1b5199 0,rgba(27,81,153,0) 75%),radial-gradient(70% 50% at 100% 105%,rgba(14,122,92,.6),rgba(14,122,92,0) 75%),#081631}
.pp__cap{margin:0;color:#a8d9ff;font-weight:600;font-size:1.04rem}
.pp__sum{margin:.3rem 0 0;color:#fff;font-size:1.15rem;line-height:1.1}
.pp__sum b{display:inline-block;transform-origin:0 70%;margin-right:.15rem;white-space:nowrap;font:600 clamp(min(2.75rem,14.5cqw),6cqw,4.1rem)/1 var(--font-display);letter-spacing:-.035em;font-variant-numeric:tabular-nums}.pp__sum span{white-space:nowrap;font-weight:600}
.pp__day{margin:.5rem 0 1.1rem;font-size:1.02rem;line-height:1.45}
.pp__ln{list-style:none;margin:0 0 1.2rem;padding:.3rem 0 0;border-top:1px solid rgba(160,205,255,.24)}
.pp__ln li{display:flex;justify-content:space-between;gap:1rem;margin:0;padding:.55rem 0;border-bottom:1px solid rgba(160,205,255,.24);font-size:1.03rem;line-height:1.4}.pp__ln b{color:#fff;font-variant-numeric:tabular-nums;white-space:nowrap}
.pp__all{margin:0 0 1.3rem;color:#c9d9ef;font-size:1.03rem;line-height:1.5}.pp__all b{color:#fff}
.pp__go{display:grid;gap:.65rem}.pp__go .tp__btn{min-height:58px}
.pp__fine{margin:.9rem 0 0;color:#b9cbe6;font-size:.97rem;line-height:1.5}
.pp .ask{margin-top:1.1rem}.pp .ask[hidden]{display:none}
.pp__f--pc{flex-wrap:wrap;row-gap:.3rem}
@container ppl (min-width:29rem){.pp__row{grid-template-columns:max-content minmax(0,1fr);column-gap:1.5rem;padding:1rem 1.15rem}.pp__pcs{justify-self:end}.pp__f{grid-column:auto}.pp__f--pc{justify-content:flex-start;flex-wrap:nowrap}.pp__f--pc .pp__step{margin-left:.3rem}.pp__sw{justify-content:flex-end}.pp__sw>span{flex:1 1 auto}.pp__del{min-height:32px}}
@container ppl (min-width:36rem){.pp__sw>span{flex:none}}
@container (min-width:900px){.pp__box{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr)}.pp__r{align-self:start;position:sticky;top:calc(var(--header-h) + var(--ticker-h) + 1rem);min-height:min(100%,34rem);justify-content:center}}
@media (prefers-reduced-motion:reduce){.pp__sw i,.pp__sw i::after{transition:none}}
"""

_WHO = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20.500c.9-4 3.900-6 7.500-6s6.600 2 7.500 6"/></svg>'
_PC = '<img src="/images/stage/pc-180.webp?v=1" width="180" height="120" alt="" loading="lazy" decoding="async">'


def _row(n):
    who = "You" if n == 1 else f"Person {n}"
    of = "for you" if n == 1 else f"for person {n}"
    return (f'<li class="pp__row"><div class="pp__who">{_WHO}<span>{who}</span></div><div class="pp__pcs" aria-hidden="true">{_PC}</div>'
            f'<div class="pp__f pp__f--pc"><span>Computers</span><span class="pp__step"><button type="button" data-d="-1" aria-label="One computer fewer {of}" disabled>&minus;</button><b>1</b>'
            f'<button type="button" data-d="1" aria-label="One more computer {of}">+</button></span></div>'
            f'<label class="pp__f pp__sw"><span>Microsoft 365 <small>Outlook, Word and Excel: &pound;{M365} more</small></span><input type="checkbox" role="switch"><i></i></label>'
            f'<button type="button" class="pp__del">Take person {n} off</button></li>')


def household(dd_plain, dd_365):
    """dd_plain / dd_365: the Direct Debit links for one person on one computer, without and with Microsoft 365."""
    ask = tool_ask.box('pp-ask', 'Home support plan', 'Shall we set this up for you?',
                       'Leave your name and one way to reach you. We&rsquo;ll check the details with you first, then send your secure Direct Debit link for the exact amount.',
                       ask='Anything we should know?', button='Send it to us', hidden=True, event='plan_household')
    two = f"{2 * float(HOME):.2f}"
    return f'''    <section class="pp" id="your-price" aria-labelledby="pp-h">
      <style data-no-theme>{_min(_PP_CSS)}</style>
      <div class="pp__in" data-home="{HOME}" data-m365="{M365}" data-dd="{dd_plain}" data-dd365="{dd_365}">
        <div class="pp__box">
          <div>
            <h2 id="pp-h">Two of you, or more than one computer?</h2>
            <p class="pp__p">Each person on each computer has their own plan, because everyone&rsquo;s email, files and settings are looked after separately. Put your household in and see the total. Sharing one computer, each with your own login? That&rsquo;s one computer each.</p>
            <ol class="pp__ppl">{_row(1)}{_row(2)}</ol>
            <button type="button" class="pp__add"><span aria-hidden="true">+</span> Add another person</button>
          </div>
          <div class="pp__r">
            <p class="pp__cap">Your home, looked after</p>
            <p class="pp__sum"><b>&pound;{two}</b> <span>a month</span></p>
            <p class="pp__day">That works out at <span>&pound;1.20</span> a day.</p>
            <ul class="pp__ln"><li><span>2 plans at &pound;{HOME}</span><b>&pound;{two}</b></li></ul>
            <p class="sr-only" aria-live="polite"></p>
            <p class="pp__all"><b>Everyone gets</b> unlimited remote help, a full service every six weeks and a written report each time.</p>
            <div class="pp__go"><a class="tp__btn tp__btn--w" href="/contact/?topic=home-it-support" data-go>Set this up for me</a><a class="tp__btn" href="tel:+441202775566">Call 01202 775566</a></div>
            <p class="pp__fine">No contract. Change it or cancel any month.</p>
          </div>
        </div>
        {ask}
      </div>
      <script>{_PP_JS}</script>
    </section>'''


_PP_JS = r"""(function(){var S=document.getElementById("your-price"),W=S&&S.querySelector(".pp__in");if(!W)return;
var D=W.dataset,H=+D.home,M=+D.m365,L=W.querySelector(".pp__ppl"),add=W.querySelector(".pp__add"),ask=document.getElementById("pp-ask"),go=W.querySelector("[data-go]"),sum=W.querySelector(".pp__sum b"),live=W.querySelector(".sr-only"),one=L.lastElementChild.cloneNode(true),PC=one.querySelector("img").outerHTML,MAXP=8,MAXC=6,t=0,was="";
function $(r,s){return r.querySelector(s)}function money(n){return "£"+n.toFixed(2)}function s(n,w){return n+" "+w+(n===1?"":"s")}
function rows(){return [].slice.call(L.children)}
function num(r){return +$(r,".pp__step b").textContent}
function draw(first){var R=rows(),c=0,m=0,each=[];
R.forEach(function(r,i){var n=num(r),k=i?"for person "+(i+1):"for you",B=r.querySelectorAll(".pp__step button"),box=$(r,".pp__pcs");
$(r,".pp__who span").textContent=i?"Person "+(i+1):"You";B[0].setAttribute("aria-label","One computer fewer "+k);B[1].setAttribute("aria-label","One more computer "+k);B[0].disabled=n<2;B[1].disabled=n>=MAXC;$(r,".pp__del").textContent="Take person "+(i+1)+" off";
while(box.children.length>n)box.lastElementChild.remove();while(box.children.length<n){box.insertAdjacentHTML("beforeend",PC);pop(box.lastElementChild,"translateY(-14px) scale(.7)")}
c+=n;if($(r,"input").checked)m++;each.push("person "+(i+1)+" has "+s(n,"computer")+($(r,"input").checked?" and Microsoft 365":""))});
var T=c*H+m*M,x=money(T),ul=$(W,".pp__ln");add.hidden=R.length>=MAXP;
if(x!==was){sum.textContent=x;if(!first){pop(sum,"scale(1.09)");clearTimeout(t);t=setTimeout(function(){live.textContent="Total "+x+" a month"},700)}was=x}
$(W,".pp__day span").textContent=T*12/365<1?Math.round(T*1200/365)+"p":money(Math.round(T*1200/365)/100);
ul.textContent="";line(ul,s(c,"plan")+" at "+money(H),money(c*H));if(m)line(ul,"Microsoft 365 for "+m,money(m*M));
var single=c===1;go.textContent=single?"Set up Direct Debit":"Set this up for me";go.href=single?(m?D.dd365:D.dd):"#pp-ask";if(single){go.target="_blank";go.rel="noopener";ask.hidden=true}else go.removeAttribute("target");
if(window.ttAskResult)window.ttAskResult("pp-ask","Home plan for "+(R.length===1?"1 person":R.length+" people")+", "+s(c,"plan")+" in all: "+each.join("; ")+".",(R.length===1?"1 person":R.length+" people")+", "+s(c,"plan")+(m?", Microsoft 365 for "+m:"")+", "+x+" a month")}
function line(ul,a,b){var li=document.createElement("li"),p=document.createElement("span"),q=document.createElement("b");p.textContent=a;q.textContent=b;li.appendChild(p);li.appendChild(q);ul.appendChild(li)}
function calm(){try{return matchMedia("(prefers-reduced-motion:reduce)").matches||!!JSON.parse(localStorage.getItem("tt_a11y")||"{}").reduce}catch(e){return false}}
function pop(el,from){if(el.animate&&!calm())el.animate([{transform:from},{transform:"none"}],{duration:260,easing:"cubic-bezier(.2,.9,.3,1.2)"})}
L.addEventListener("click",function(e){var b=e.target.closest("button"),r=b&&b.closest(".pp__row");if(!r)return;if(b.dataset.d){$(r,".pp__step b").textContent=Math.max(1,Math.min(MAXC,num(r)+ +b.dataset.d))}else{var p=r.previousElementSibling;r.remove();if(p)$(p,".pp__step button:last-child").focus()}draw()});
L.addEventListener("change",function(){draw()});
add.addEventListener("click",function(){var n=one.cloneNode(true);L.appendChild(n);pop(n,"translateY(14px)");draw();if(add.hidden)$(n,".pp__step button:last-child").focus()});
go.addEventListener("click",function(e){if(go.getAttribute("href")!=="#pp-ask")return;e.preventDefault();ask.hidden=false;ask.scrollIntoView({block:"center",behavior:calm()?"auto":"smooth"});setTimeout(function(){$(ask,"[name=name]").focus({preventScroll:true})},calm()?0:450)});
draw(true)})();"""


# --------------------------------------------------------------------------------------- the service, and what follows
_SIX_CSS = """
.sixw{padding:clamp(2.4rem,5vw,4.2rem) var(--pad-x) clamp(1rem,2.4vw,2rem)}
.sixw__box{max-width:1180px;margin:0 auto;container-type:inline-size}
.sixw .tp{overflow:visible;padding:clamp(1.5rem,4cqw,3.2rem)}
.sixw .tp::before{border-radius:inherit}
.sixw h2{margin:0;color:#fff;font:600 clamp(1.7rem,3.9cqw,2.9rem)/1.06 var(--font-display);letter-spacing:-.025em;text-wrap:balance}
.sixw__k{margin:0 0 .5rem;color:#8fd0ff;font-weight:600;font-size:1.05rem}
.sixw__p{margin:.8rem 0 0;color:#c9d9ef;font-size:1.08rem;line-height:1.55;max-width:33em}
.sixw ul{list-style:none;margin:1.2rem 0 0;padding:0;display:grid;gap:.6rem 1.4rem}
.sixw li{position:relative;margin:0;padding-left:2rem;color:#e6effb;font-size:1.04rem;line-height:1.4}
.sixw li::before{content:"";position:absolute;left:0;top:.12em;width:1.25rem;height:1.25rem;border-radius:50%;background:#2fae6c}
.sixw li::after{content:"";position:absolute;left:.44rem;top:.36em;width:.33rem;height:.6rem;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(42deg)}
.sixw picture,.sixw img{display:block;width:100%;height:auto}
.sixw picture{margin:-4.6rem auto 1.1rem;max-width:460px;filter:drop-shadow(0 26px 22px rgba(1,7,22,.5))}
.sixw .tp__acts{margin-top:1.5rem}
@container (max-width:859px){.sixw .tp{margin-top:3.6rem}}
@container (max-width:559px){.sixw .tp__acts{grid-template-columns:minmax(0,1fr)}}
@container (min-width:560px){.sixw ul{grid-template-columns:1fr 1fr}}
@container (min-width:860px){.sixw .tp{display:grid;grid-template-columns:minmax(0,1.06fr) minmax(0,1fr);column-gap:2.4rem;align-items:center}.sixw picture{order:2;max-width:none;width:118%;margin:-3.4rem 0 -1.4rem -4%}}
"""


def six_weeks(kicker="Every six weeks, on every plan", h="A full service, then a report you can read"):
    return f'''    <section class="sixw" aria-labelledby="sixw-h">
      <style data-no-theme>{_min(_SIX_CSS)}</style>
      <div class="sixw__box"><div class="tp">
        <picture><source type="image/avif" srcset="/images/stage/report-620.avif?v=1 620w, /images/stage/report-1150.avif?v=1 1150w" sizes="(min-width:900px) 600px, 460px"><img src="/images/stage/report-1150.webp?v=1" width="1150" height="768" alt="A laptop showing the written Service Report we leave after each service, with a health score of 81 per cent" loading="lazy" decoding="async"></picture>
        <div>
          <p class="sixw__k">{kicker}</p>
          <h2 id="sixw-h">{h}</h2>
          <p class="sixw__p">We ring you first, then connect while you watch. When we&rsquo;ve finished, the report says in plain English what we did and how your computer is doing.</p>
          <ul>
            <li>Cleaned up and tuned up, to keep it quick</li>
            <li>Windows, programs and drivers up to date</li>
            <li>Virus protection and security checked</li>
            <li>Your backup checked, in case you ever need it</li>
            <li>The drive checked for early signs of failing</li>
            <li>Your report emailed to you and kept in your portal</li>
          </ul>
          <p class="tp__acts"><a class="tp__btn tp__btn--w" href="/your-first-6-weekly-service/">See what happens on the day</a><a class="tp__btn" href="/preventative-maintenance/">Everything we check</a></p>
        </div>
      </div></div>
    </section>'''


_STEPS_CSS = """
.pst{padding:clamp(2.4rem,5vw,4rem) var(--pad-x)}
.pst__in{max-width:1180px;margin:0 auto}
.pst h2{margin:0 0 1.3rem;font:600 clamp(1.7rem,3.4vw,2.5rem)/1.1 var(--font-display);letter-spacing:-.02em;color:var(--ink)}
.pst ol{list-style:none;margin:0;padding:0;display:grid;gap:clamp(.8rem,1.6vw,1.2rem);counter-reset:s}
.pst li{counter-increment:s;margin:0;padding:1.4rem 1.5rem 1.5rem;border:1.5px solid var(--line);border-radius:26px;background:var(--glass);box-shadow:var(--shadow-1);color:var(--muted);font-size:1.05rem;line-height:1.5}
:root[data-theme="light"] .pst li{background:#fff}
.pst li::before{content:counter(s);display:grid;place-items:center;width:2.7rem;height:2.7rem;margin:0 0 .9rem;border-radius:50%;background:linear-gradient(135deg,#0a66a3,#0a7a22);color:#fff;font:700 1.2rem/1 var(--font-body)}
.pst b{display:block;margin-bottom:.25rem;color:var(--ink);font:600 1.3rem/1.2 var(--font-display);letter-spacing:-.01em}
@media (min-width:820px){.pst ol{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:819px){.pst li{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:1rem}.pst li::before{grid-row:1/3;margin:0}}
"""


def steps(h, items):
    li = "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in items)
    return f'''    <section class="pst" aria-labelledby="pst-h">
      <style data-no-theme>{_min(_STEPS_CSS)}</style>
      <div class="pst__in"><h2 id="pst-h" data-title>{h}</h2><ol data-stagger>{li}</ol></div>
    </section>'''



def who(label, eyebrow, h, paras, lead, items):
    """Who a plan is for (24 Dec 2026: what was worth keeping from the two subscriptions pages)."""
    p = "".join(f"          <p>{x}</p>\n" for x in paras)
    li = "".join(f"            <li>{x}</li>\n" for x in items)
    return f'''    <section class="section" id="who-its-for" aria-label="{label}">
      <div class="wrap split-2">
        <div data-reveal>
          <p class="eyebrow mono">{eyebrow}</p>
          <div class="prose">
          <h2 class="section-title" style="text-wrap:balance" data-title>{h}<span class="title-underline"></span></h2>
{p}          </div>
        </div>
        <div>
          <p class="eyebrow mono">{lead}</p>
          <ul class="checklist" data-stagger>
{li}          </ul>
        </div>
      </div>
    </section>'''


_ALSO_CSS = """
.pal{padding:clamp(2.2rem,4.6vw,3.6rem) var(--pad-x) clamp(1rem,2vw,1.6rem)}
.pal__in{max-width:1180px;margin:0 auto}
.pal h2{margin:0 0 1.2rem;font:600 clamp(1.5rem,2.9vw,2.1rem)/1.12 var(--font-display);letter-spacing:-.02em;color:var(--ink)}
.pal ul{list-style:none;margin:0;padding:0;display:grid;gap:.8rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}
.pal li{display:flex;flex-direction:column;margin:0;padding:1.25rem 1.3rem 1rem;border:1.5px solid var(--line);border-radius:24px;background:var(--glass);box-shadow:var(--shadow-1);color:var(--muted);font-size:1.02rem;line-height:1.5}
:root[data-theme="light"] .pal li{background:#fff}
.pal svg{width:44px;height:44px;margin-bottom:.8rem;padding:10px;border-radius:14px;background:color-mix(in srgb,var(--cyan) 13%,transparent);fill:none;stroke:var(--cyan-soft);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pal b{display:block;margin-bottom:.2rem;color:var(--ink);font:600 1.17rem/1.25 var(--font-display)}
.pal li p{margin:auto 0 0;padding-top:.5rem;display:flex;flex-wrap:wrap;gap:0 1.2rem}
.pal a{color:var(--cyan-soft);font-weight:600}.pal li a{display:inline-flex;align-items:center;min-height:44px}
@media (max-width:640px){.pal li{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:1rem;padding:1.05rem 1.1rem .55rem}.pal svg{grid-row:1/4;margin:0}.pal li p{padding-top:.1rem}}
.pal__more{margin:1.2rem 0 0;color:var(--muted);font-size:1.03rem;line-height:1.7}
"""
_AI = {
    "dash": '<path d="M3 4h18v12H3zM8 20h8M12 16v4"/><path d="M7 12l3-3 2.500 2L17 7.500"/>',
    "app": '<path d="M12 3l7.500 2.800v5.400c0 4.700-3.100 8-7.500 9.600-4.400-1.600-7.500-4.900-7.500-9.600V5.800z"/><path d="M8.600 12l2.400 2.400 4.400-4.600"/>',
    "door": '<path d="M6 3h9l4 4v14H6z"/><path d="M14.500 3v4.500H19M9 12.500h7M9 16.500h5"/>',
    "reach": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.600 2.600 3.900 5.700 3.900 9s-1.300 6.400-3.900 9c-2.600-2.600-3.900-5.700-3.900-9S9.400 5.600 12 3z"/>',
}


def also(h, demos, more, business=False):
    """demos: [(words, link)] for the dashboard. more: the closing line of links, as HTML."""
    svg = lambda k: f'<svg viewBox="0 0 24 24" aria-hidden="true">{_AI[k]}</svg>'
    links = "".join(f'<a href="{u}">{w}</a>' for w, u in [("Try it free", "/join/")] + demos)
    estate, app = (("Your own estate dashboard", "Every computer&rsquo;s health, backups and next visit on one screen."),
                   "Our own Windows app on every computer, kept up to date for you.") if business else (
                   ("Your own 365 dashboard", "Backups, health and your next visit on one screen."), "Our own free Windows app, kept up to date for you.")
    return f'''    <section class="pal" aria-labelledby="pal-h">
      <style data-no-theme>{_min(_ALSO_CSS)}</style>
      <div class="pal__in">
        <h2 id="pal-h" data-title>{h}</h2>
        <ul data-stagger>
          <li>{svg("dash")}<b>{estate[0]}</b><span>{estate[1]}</span><p>{links}</p></li>
          <li>{svg("app")}<b>365 PC Manager</b><span>{app}</span><p><a href="/free-pc-health-check/">See the app</a></p></li>
          <li>{svg("door")}<b>Your customer portal</b><span>Every Service Report kept for you, to read again whenever you like.</span><p><a href="/portal/">Go to the portal</a></p></li>
          <li>{svg("reach")}<b>Your own PC from anywhere</b><span>Reach your computer when you&rsquo;re away from it, if you&rsquo;d like that.</span><p><a href="/splashtop-business-guide/">How it works</a></p></li>
        </ul>
        <p class="pal__more">{more}</p>
      </div>
    </section>'''


_DD_CSS = """
.pdd{padding:clamp(1.4rem,3vw,2.2rem) var(--pad-x)}
.pdd__in{max-width:1180px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:1.1rem 2rem;padding:clamp(1.2rem,2.6vw,1.8rem) clamp(1.2rem,2.8vw,2rem);border:1.5px solid var(--line);border-radius:26px;background:var(--glass)}
.pdd h2{margin:0 0 .3rem;font:600 clamp(1.25rem,2.2vw,1.55rem)/1.2 var(--font-display);letter-spacing:-.01em;color:var(--ink)}
.pdd p{margin:0;max-width:41em;color:var(--muted);font-size:1.03rem;line-height:1.55}
.pdd__in>div{flex:1 1 min(100%,24rem)}.pdd__in>.gc-badge{flex:none;max-width:100%}
"""


def dd(badge):
    return f'''    <section class="pdd" aria-labelledby="pdd-h">
      <style data-no-theme>{_min(_DD_CSS)}</style>
      <div class="pdd__in"><div><h2 id="pdd-h">Pay monthly by Direct Debit</h2><p>Set up on GoCardless&rsquo;s secure page, regulated by the Financial Conduct Authority. There&rsquo;s no card to re-enter each month and no contract: change it or cancel any time. More than one person or computer? We&rsquo;ll send a link for the exact amount the same working day.</p></div>{badge}</div>
    </section>'''


# ------------------------------------------------------------------------------------- business: how many people?
TEAM_CSS = """
.swb-n{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:.6rem 1.1rem;margin:0 auto 1.4rem;color:var(--ink);font-size:1.12rem;font-weight:600}
.swb-n[hidden]{display:none}
.swb-n__c{display:inline-flex;align-items:center;gap:.2rem;padding:.3rem;border:1.5px solid var(--line);border-radius:99px;background:var(--glass)}
.swb-n button{appearance:none;cursor:pointer;width:50px;height:50px;border:0;border-radius:50%;background:color-mix(in srgb,var(--cyan) 14%,transparent);color:var(--ink);font:700 1.5rem/1 var(--font-body)}
.swb-n button:hover:not(:disabled){background:color-mix(in srgb,var(--cyan) 26%,transparent)}.swb-n button:disabled{opacity:.4;cursor:default}
.swb-n button:focus-visible{outline:3px solid var(--cyan);outline-offset:2px}
.swb-n b{min-width:2.6ch;text-align:center;font:700 1.6rem/1 var(--font-body);font-variant-numeric:tabular-nums}
.swb-t{margin:0;padding:.7rem 1rem;border-radius:16px;background:color-mix(in srgb,var(--green) 10%,transparent);color:var(--ink);font-size:1.04rem;line-height:1.4}.swb-t[hidden]{display:none}
.swb-t b{font-size:1.25rem;font-variant-numeric:tabular-nums}
"""
TEAM_JS = r"""(function(){var S=document.getElementById("bundles"),N=S&&S.querySelector(".swb-n");if(!N)return;var B=N.querySelectorAll("button"),out=N.querySelector("b"),n=5,T=[].slice.call(S.querySelectorAll("[data-each]"));
function f(x){return "£"+x.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g,",")}
function draw(){out.textContent=n;B[0].disabled=n<2;B[1].disabled=n>99;T.forEach(function(t){var e=+t.dataset.each;t.querySelector("b").textContent=f(e*n);t.querySelector("span").textContent=n===1?" a month for 1 person":" a month for "+n+" people";t.hidden=false;var a=t.parentNode.querySelector("a[href*='plan=']");if(a)a.href=a.href.replace(/&qty=\d+/,"")+"&qty="+n})}
N.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;n=Math.max(1,Math.min(100,n+ +b.dataset.d));draw()});N.hidden=false;draw()})();"""
