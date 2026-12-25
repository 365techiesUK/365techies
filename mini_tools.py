# -*- coding: utf-8 -*-
"""mini_tools.py - the smaller free tests, each in the site's navy tool panel (24 Dec 2026).

Before: a big heading, an empty right-hand side, and the test itself below the first screen in a narrow grey box; labels
touching buttons (".prose p" beat each tool's own spacing); and no answer to "so what do I do about it?".
Now: the test first, one lifelike thing to look at, then a plain verdict, what to do next and, when something is wrong, the
"ask a techie" box (tool_ask.py), which already knows the result.

Shared parts live in css/stage.css: .tp (panel), .tp__btn, .tp-under, .tp-card, and section 10 (.mt__h, .mt__p, .mt__ans...).
Every <style> here is data-no-theme: the panels are navy in light and dark alike, the cards under them use the tokens.

Used by free_tool_pages_data.py (keyboard, speaker, timer, dead pixel, refresh rate) through sections of kind 'tool'
(build_extra._sec_block) and by build_pages.py (AVTEST_TOOL, DOMEXP_TOOL)."""
import math

import tool_ask

# ================================================================ keyboard and mouse
# KeyboardEvent.code = the physical key, on a UK (ISO) picture. Nothing typed is kept: only which keys have worked, in memory.
_KB_HTML = r'''<div class="tp-wrap kb-w">
<div class="tp mt kb" id="kbt">
  <div class="kb__top">
    <div class="kb__head"><h2 class="mt__h" id="kbt-h">Press any letter to start</h2>
      <p class="mt__p" id="kbt-p" aria-live="polite">Then go along every row. Each key that works goes down and lights up.</p></div>
    <p class="kb__now" aria-hidden="true"><span class="kb__cap" id="kbt-key">?</span><span class="kb__cnt"><b id="kbt-n">0</b> of <span id="kbt-of">0</span><small>keys work</small></span></p>
  </div>
  <div class="kb__pad" id="kbt-pad" tabindex="0" role="application" aria-label="Keyboard test. Press each key on your keyboard. Press Escape three times to stop."><div class="kb__deck" id="kbt-deck"><div class="kb__board" id="kbt-board" aria-hidden="true"></div></div></div>
  <p class="mt__say" id="kbt-msg" role="status"></p>
  <p class="kb__other" id="kbt-otherwrap" hidden>Other keys that work: <span id="kbt-other"></span></p>
  <div class="tp__acts kb__acts">
    <button type="button" class="tp__btn tp__btn--w" id="kbt-go">Start the test</button>
    <button type="button" class="tp__btn" id="kbt-reset" hidden>Start again</button>
    <button type="button" class="tp__btn kb__send" data-ttshare data-share-title="Keyboard test" data-share-text="Open this on the computer to test its keyboard:">Send this page to your computer</button>
    <label class="mt__tick kb__np"><input type="checkbox" id="kbt-np" checked> My keyboard has a number pad</label>
  </div>
  <p class="mt__fine">Nothing you type is kept or sent. The page only notes which keys worked, until you close it. To stop, click away from the keyboard or press Esc three times.</p>
</div>
<div class="tp-under" id="kbt-under" hidden><div class="tp-card" id="kbt-res" tabindex="-1"></div>__ASK__</div>
<div class="tp mt ms" id="kbt-mouse" role="group" aria-label="Mouse test">
  <div class="ms__pic" aria-hidden="true">__MOUSE__</div>
  <div class="ms__txt"><h2 class="mt__h">Now the mouse</h2>
    <p class="mt__p">Click, right-click, double-click, roll the wheel and press any side buttons, anywhere in this panel.</p>
    <ul class="ms__l"><li data-m="0">Left button</li><li data-m="2">Right button</li><li data-m="dbl">Double-click</li><li data-m="up">Wheel up</li><li data-m="down">Wheel down</li><li data-m="1">Wheel click</li><li data-m="3">Back side button</li><li data-m="4">Forward side button</li></ul>
    <p class="mt__say" id="kbt-mmsg" role="status"></p></div>
</div>
</div>'''

# a mouse from above; the parts light up as they are pressed (data-p = the button number)
_MOUSE = ('<svg viewBox="0 0 220 344"><defs>'
          '<linearGradient id="msb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#dfe6ee"/><stop offset="1" stop-color="#a9b6c6"/></linearGradient>'
          '<linearGradient id="msw" x1="0" x2="1"><stop offset="0" stop-color="#1c2738"/><stop offset=".5" stop-color="#6d7f98"/><stop offset="1" stop-color="#1c2738"/></linearGradient>'
          '<radialGradient id="mss"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
          '<ellipse cx="114" cy="318" rx="104" ry="24" fill="url(#mss)"/>'
          '<path d="M13 146c-5 3-7 8-7 14v18c0 5 3 8 8 8h8v-44z" data-p="4" class="ms__side"/><path d="M14 192c-5 2-8 5-8 10v18c0 6 3 10 9 12l9 2v-42z" data-p="3" class="ms__side"/>'
          '<path d="M110 8c58 0 92 40 92 106v104c0 66-36 104-92 104S18 284 18 218V114C18 48 52 8 110 8z" fill="url(#msb)"/>'
          '<path d="M107 10C52 11 20 50 20 114v32c26 9 56 13 87 13z" data-p="0" class="ms__btn"/><path d="M113 10c55 1 87 40 87 104v32c-26 9-56 13-87 13z" data-p="2" class="ms__btn"/>'
          '<path d="M107 10v149M113 10v149" stroke="#8695a9" stroke-width="1.6" fill="none"/><path d="M20 146c26 9 57 13 90 13s64-4 90-13" stroke="#8695a9" stroke-width="2" fill="none"/>'
          '<rect x="95" y="44" width="30" height="72" rx="15" fill="#0b1524"/><rect x="99" y="48" width="22" height="64" rx="11" fill="url(#msw)" data-p="1" class="ms__wh"/>'
          '<g stroke="#0b1524" stroke-width="2.4" class="ms__rib"><path d="M99 58h22M99 67h22M99 76h22M99 85h22M99 94h22M99 103h22"/></g>'
          '<path d="M44 60C56 34 78 22 98 20" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".75"/>'
          '<path d="M48 236c8 34 30 56 62 58" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".35"/></svg>')

_KB_CSS = r'''<style data-no-theme>
.kb{--u:40px}.kb__top{display:flex;justify-content:space-between;align-items:center;gap:1rem 2rem}.kb__head{min-width:0;flex:1 1 20rem}
.kb__now{display:flex;align-items:center;gap:1rem;margin:0;flex:none}.kb__cnt{font-size:1.02rem;color:var(--s);line-height:1.15}.kb__cnt b{font:600 2rem/1 var(--font-display);color:#fff;font-variant-numeric:tabular-nums}.kb__cnt small{display:block;font-size:.95rem}
.kb__cap{display:grid;place-items:center;min-width:3.6rem;height:3.6rem;padding:0 .7rem;border-radius:12px;color:#14233c;font-weight:700;font-size:1.25rem;background:linear-gradient(180deg,#fff,#dde4ec);box-shadow:inset 0 1px 0 #fff,0 5px 0 #97a6b8,0 12px 20px -6px rgba(0,0,0,.6)}
.kb__cap.on{background:linear-gradient(180deg,#8dffc0,#22c971);box-shadow:inset 0 1px 0 #dcffec,0 2px 0 #0d7c43,0 0 26px rgba(70,224,138,.6);transform:translateY(3px)}
.kb__pad{margin:.9rem 0 0;outline:none;cursor:pointer;perspective:1500px;border-radius:26px}.kb__pad:focus-visible{outline:3px solid #ffd36b;outline-offset:8px}.kb__pad.is-on{cursor:default;outline:none}
.kb__deck{position:relative;width:max-content;margin:0 auto;padding:calc(var(--u)*.42) calc(var(--u)*.36) calc(var(--u)*.5);border-radius:calc(var(--u)*.42);background:linear-gradient(180deg,#f7f9fb 0,#d9e0e8 42%,#bcc7d4 100%);box-shadow:inset 0 2px 0 #fff,inset 0 calc(var(--u)*-.1) 0 #8e9db0,inset 0 calc(var(--u)*-.14) 0 #b1bdcb,0 calc(var(--u)*.9) calc(var(--u)*1.1) calc(var(--u)*-.5) rgba(0,0,0,.8),0 6px 14px rgba(0,0,0,.32);transform:rotateX(18deg);transform-origin:50% 100%;transition:transform .7s cubic-bezier(.2,.8,.2,1),box-shadow .7s}
.kb__pad.is-on .kb__deck{transform:rotateX(5deg);box-shadow:inset 0 2px 0 #fff,inset 0 calc(var(--u)*-.1) 0 #8e9db0,inset 0 calc(var(--u)*-.14) 0 #b1bdcb,0 calc(var(--u)*.9) calc(var(--u)*1.1) calc(var(--u)*-.5) rgba(0,0,0,.8),0 0 0 3px rgba(70,224,138,.85),0 0 46px rgba(70,224,138,.35)}
.kb__board{position:relative;width:calc(var(--u)*var(--bw));height:calc(var(--u)*6.25)}
.kb__board .w{position:absolute;left:calc(var(--u)*(var(--x) - .08));top:calc(var(--u)*(var(--y) - .08));width:calc(var(--u)*(var(--w) + .16));height:calc(var(--u)*(var(--h) + .16));border-radius:calc(var(--u)*.2);background:linear-gradient(180deg,#58677b,#7a899c);box-shadow:inset 0 calc(var(--u)*.06) calc(var(--u)*.12) rgba(10,22,42,.7),0 1px 0 rgba(255,255,255,.8)}
.kb__board .k{--g:calc(var(--u)*.05);--d:calc(var(--u)*.1);position:absolute;left:calc(var(--u)*var(--x) + var(--g));top:calc(var(--u)*var(--y) + var(--g));width:calc(var(--u)*var(--w) - var(--g)*2);height:calc(var(--u)*var(--h) - var(--g)*2);border-radius:calc(var(--u)*.14);background:#9aa8b9;color:#1b2b45;box-shadow:0 calc(var(--u)*.05) calc(var(--u)*.09) rgba(6,16,36,.65);user-select:none;-webkit-user-select:none;transition:background .12s,box-shadow .18s}
.kb__board .k::before{content:"";position:absolute;inset:0 0 var(--d);border-radius:inherit;background:linear-gradient(180deg,#e9eef3 0,#fcfdfe 45%,#eef2f6 100%);box-shadow:inset 0 1px 0 #fff,inset 0 0 0 1px rgba(120,136,156,.22);transition:transform .07s,background .12s}
.kb__board .k span{position:absolute;inset:0 0 var(--d);display:grid;place-content:center;justify-items:center;gap:.05em;font:700 calc(var(--u)*.34)/1.02 var(--font-body);text-align:center;transition:transform .07s}
.kb__board .k--t span{font-size:calc(var(--u)*.225);font-weight:600}.kb__board .k small{font:600 calc(var(--u)*.24)/1 var(--font-body);color:#51617a}
.kb__board .k--2 span{font-size:calc(var(--u)*.27)}
.kb__board .k.ok{background:#0b7a41;color:#032614;box-shadow:0 calc(var(--u)*.05) calc(var(--u)*.09) rgba(6,16,36,.5),0 0 calc(var(--u)*.38) rgba(60,228,140,.55)}.kb__board .k.ok::before{background:linear-gradient(180deg,#4fe39a,#7cf5b6 45%,#3fd98a);box-shadow:inset 0 1px 0 #d7ffe9}.kb__board .k.ok small{color:#0a5a32}
.kb__board .k.dn::before,.kb__board .k.dn span{transform:translateY(calc(var(--d)*.72))}.kb__board .k.dn::before{background:linear-gradient(180deg,#c3ffdf,#e4fff1)}.kb__board .k.dn{box-shadow:0 0 calc(var(--u)*.6) calc(var(--u)*.06) rgba(120,255,185,.95)}
.kb__board .k.held{background:#a5560b;box-shadow:0 0 calc(var(--u)*.5) rgba(255,176,80,.85)}.kb__board .k.held::before{background:linear-gradient(180deg,#ffc379,#ffd9a5)}
.kb__board .k.miss{background:#a93425;box-shadow:0 0 calc(var(--u)*.34) rgba(255,120,100,.75)}.kb__board .k.miss::before{background:linear-gradient(180deg,#ffd0c8,#ffe9e5)}
.kb__board .k.off{opacity:.62}
.kb__board .k--e,.kb__board .k--e.ok,.kb__board .k--e.dn,.kb__board .k--e.held,.kb__board .k--e.miss{background:none;box-shadow:none}.kb__board .k--e::before,.kb__board .k--e::after{clip-path:polygon(0 3%,1.2% .8%,4% 0,100% 0,100% 100%,17% 100%,17% 50%,4% 50%,1.2% 49.4%,0 47%)}
.kb__board .k--e::after{content:"";position:absolute;inset:var(--d) 0 0;z-index:-1;border-radius:inherit;background:#9aa8b9}.kb__board .k--e.ok::after{background:#0b7a41}.kb__board .k--e.held::after{background:#a5560b}.kb__board .k--e.miss::after{background:#a93425}.kb__board .k--e{isolation:isolate}.kb__board .k--e.ok{filter:drop-shadow(0 0 calc(var(--u)*.14) rgba(60,228,140,.6))}
.kb__board .k--e span{left:17%}
.kb__board .led{position:absolute;right:12%;top:14%;width:calc(var(--u)*.11);height:calc(var(--u)*.11);border-radius:50%;background:#a9b5c4}.kb__board .led.on{background:#12d66f;box-shadow:0 0 calc(var(--u)*.2) #12d66f}
.kb__other{margin:.8rem 0 0;color:var(--s);font-size:1rem}.kb__other[hidden]{display:none}.kb__other span span{display:inline-block;margin:.15rem .2rem;padding:.2rem .65rem;border-radius:8px;background:linear-gradient(180deg,#4fe39a,#7cf5b6);color:#032614;font-weight:700}
.kb__acts{align-items:center}.kb__np{margin-left:auto}.kb__send{display:none}
.kb-mode-phone .kb__np{display:none}
@media (hover:none) and (pointer:coarse){.kb__send{display:inline-flex}.ms{display:none}}@media (any-pointer:fine){.ms{display:grid}}
.kb__caps{display:flex;flex-wrap:wrap;gap:.6rem;margin:.2rem 0 1.1rem}.kb__caps span{display:grid;place-items:center;min-width:3.1rem;min-height:3.1rem;padding:.2rem .8rem;border-radius:11px;color:#5b1509;font-weight:700;font-size:1.1rem;background:linear-gradient(180deg,#ffe3de,#fff3f1);box-shadow:inset 0 0 0 1px #e9a094,0 4px 0 #c96f5f}
.ms{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:1.5rem clamp(1.5rem,4cqw,3.4rem);align-items:center;margin-top:1.2rem;user-select:none;-webkit-user-select:none}
.ms__pic{display:grid;place-items:center}.ms__pic svg{width:min(100%,205px);height:auto;overflow:visible}
.ms__btn{fill:transparent;transition:fill .12s}.ms__side{fill:#8b9aae;transition:fill .12s}.ms__btn.ok{fill:rgba(63,217,138,.45)}.ms__side.ok,.ms__wh.ok{fill:#3fd98a}.ms__btn.dn{fill:rgba(63,217,138,.92)}.ms__side.dn,.ms__wh.dn{fill:#b9ffd9}.ms__rib.go path{animation:msr .25s linear}@keyframes msr{to{transform:translateY(9px)}}
.ms__l{list-style:none;margin:1.1rem 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(12.5rem,1fr));gap:.55rem}.ms__l li{position:relative;margin:0;min-height:48px;display:flex;align-items:center;padding:.4rem .9rem .4rem 2.9rem;border-radius:14px;border:1px solid var(--hl);background:rgba(160,205,255,.06);color:#fff;font-weight:600;font-size:1.02rem}
.ms__l li::before{content:"";position:absolute;left:.85rem;top:50%;width:1.3rem;height:1.3rem;margin-top:-.65rem;border-radius:50%;border:2px solid rgba(160,200,255,.5);box-sizing:border-box}.ms__l li.ok{border-color:rgba(70,224,138,.6);background:rgba(70,224,138,.14)}.ms__l li.ok::before{border-color:var(--g);background:var(--g)}.ms__l li.ok::after{content:"";position:absolute;left:1.35rem;top:50%;width:.32rem;height:.6rem;margin-top:-.42rem;border:solid #04230f;border-width:0 2.5px 2.5px 0;transform:rotate(42deg)}.ms__l li.dn{background:rgba(70,224,138,.4)}
@container (max-width:760px){.kb__top{flex-wrap:wrap}.kb__now{gap:.8rem}.kb__np{margin-left:0}.ms{grid-template-columns:minmax(0,1fr)}.ms__pic svg{width:130px}}
@container (max-width:560px){.kb__acts{grid-template-columns:1fr!important}.kb__pad{perspective:900px}}
@media (prefers-reduced-motion:reduce){.kb__deck,.kb__board .k,.kb__board .k::before,.kb__board .k span{transition:none}.ms__rib.go path{animation:none}}
</style>'''

_KB_JS = r'''<script>(function(){
var pad=document.getElementById("kbt-pad"),board=document.getElementById("kbt-board"),root=document.getElementById("kbt");if(!pad||!board)return;
function $(i){return document.getElementById(i)}
// the UK (ISO) keyboard: code, label, shifted symbol, x, y, w, h in key widths, zone (0 main, 1 arrows and friends, 2 number pad)
var K=[],ZN;
function row(y,x,l,z){for(var i=0;i<l.length;i++){var k=l[i];if(k[0]==="_"){x+=k[1];continue}K.push({c:k[0],t:k[1],s:k[4]||"",x:x,y:y,w:k[2]||1,h:k[3]||1,z:z||0});x+=k[2]||1}}
function ch(s,p,u){var o=[];for(var i=0;i<s.length;i++)o.push([p+s.charAt(i),s.charAt(i),1,1,u?u.charAt(i):""]);return o}
var F=[];for(var f=1;f<=12;f++){F.push(["F"+f,"F"+f]);if(f===4||f===8)F.push(["_",.5])}
row(0,0,[["Escape","Esc"],["_",1]].concat(F));
row(1.25,0,[["Backquote","`",1,1,"\u00ac"]].concat(ch("1234567890","Digit","!\"\u00a3$%^&*()"),[["Minus","-",1,1,"_"],["Equal","=",1,1,"+"],["Backspace","Backspace",2]]));
row(2.25,0,[["Tab","Tab",1.5]].concat(ch("QWERTYUIOP","Key"),[["BracketLeft","[",1,1,"{"],["BracketRight","]",1,1,"}"],["Enter","Enter",1.5,2]]));
row(3.25,0,[["CapsLock","Caps Lock",1.75]].concat(ch("ASDFGHJKL","Key"),[["Semicolon",";",1,1,":"],["Quote","'",1,1,"@"],["Backslash","#",1,1,"~"]]));
row(4.25,0,[["ShiftLeft","Shift",1.25],["IntlBackslash","\\",1,1,"|"]].concat(ch("ZXCVBNM","Key"),[["Comma",",",1,1,"<"],["Period",".",1,1,">"],["Slash","/",1,1,"?"],["ShiftRight","Shift",2.75]]));
row(5.25,0,[["ControlLeft","Ctrl",1.25],["MetaLeft","Win",1.25],["AltLeft","Alt",1.25],["Space","Space",6.25],["AltRight","Alt Gr",1.25],["*Fn","Fn",1.25],["ContextMenu","Menu",1.25],["ControlRight","Ctrl",1.25]]);
row(0,15.5,[["PrintScreen","PrtSc"],["ScrollLock","ScrLk"],["Pause","Pause"]],1);
row(1.25,15.5,[["Insert","Ins"],["Home","Home"],["PageUp","PgUp"]],1);row(2.25,15.5,[["Delete","Del"],["End","End"],["PageDown","PgDn"]],1);
row(4.25,15.5,[["_",1],["ArrowUp","\u2191"]],1);row(5.25,15.5,[["ArrowLeft","\u2190"],["ArrowDown","\u2193"],["ArrowRight","\u2192"]],1);
row(1.25,19,[["NumLock","Num"],["NumpadDivide","/"],["NumpadMultiply","*"],["NumpadSubtract","-"]],2);
row(2.25,19,[["Numpad7","7"],["Numpad8","8"],["Numpad9","9"],["NumpadAdd","+",1,2]],2);row(3.25,19,[["Numpad4","4"],["Numpad5","5"],["Numpad6","6"]],2);
row(4.25,19,[["Numpad1","1"],["Numpad2","2"],["Numpad3","3"],["NumpadEnter","Enter",1,2]],2);row(5.25,19,[["Numpad0","0",2],["NumpadDecimal","."]],2);
// the recesses the keys sit in: x, y, w, h, zone
var W=[[0,0,1,1,0],[2,0,4,1,0],[6.5,0,4,1,0],[11,0,4,1,0],[0,1.25,15,5,0],[15.5,0,3,1,1],[15.5,1.25,3,2,1],[16.5,4.25,1,1,1],[15.5,5.25,3,1,1],[19,1.25,4,5,2]];
// keys plenty of keyboards don't have, or that Windows keeps for itself: never called faulty
var SOFT={PrintScreen:1,ScrollLock:1,Pause:1,Insert:1,Home:1,End:1,PageUp:1,PageDown:1,ContextMenu:1,MetaLeft:1,AltRight:1,ControlRight:1,IntlBackslash:1,NumLock:1};for(f=1;f<=12;f++)SOFT["F"+f]=1;
var NAME={"`":"the key left of 1",Win:"Windows key",PrtSc:"Print Screen",ScrLk:"Scroll Lock",Ins:"Insert",Del:"Delete",PgUp:"Page Up",PgDn:"Page Down","\\":"the key left of Z","#":"the # key","\u2191":"Up arrow","\u2193":"Down arrow","\u2190":"Left arrow","\u2192":"Right arrow",Num:"Num Lock"};
// friendly names for keys the picture doesn't have (media keys and the like)
var NM={AudioVolumeUp:"Volume up",AudioVolumeDown:"Volume down",AudioVolumeMute:"Mute",MediaPlayPause:"Play / pause",MediaTrackNext:"Next track",MediaTrackPrevious:"Previous track",MediaStop:"Stop",BrowserBack:"Back",BrowserForward:"Forward",BrowserHome:"Home page",BrowserSearch:"Search",BrowserRefresh:"Refresh",BrowserFavorites:"Favourites",LaunchMail:"Mail",LaunchApp1:"My computer",LaunchApp2:"Calculator",Power:"Power",Sleep:"Sleep",WakeUp:"Wake",MetaRight:"Right Win",Fn:"Fn",IntlRo:"Ro",IntlYen:"Yen"};
var el={},lab={},ok={},dn={},since={},up={},twice={},stuck={},other={},act=false,ever=false,escs=[],npBox=$("kbt-np"),np=true,mode="",led=null,capT;
try{var sv=localStorage.getItem("kbt_np");np=sv===null?window.innerWidth>=1000:sv==="1"}catch(e){}npBox.checked=np;
function layout(){var w=pad.clientWidth,m=w<560?"phone":np?"full":"small",bw=m==="phone"?15:m==="full"?23:18.5,u=Math.max(14,Math.min(58,Math.floor(w/(bw+.74)*20)/20));root.style.setProperty("--u",u+"px");board.style.setProperty("--bw",bw);root.classList.toggle("kb-mode-phone",m==="phone");if(m!==mode){mode=m;build()}}
function pos(s,o){s.style.setProperty("--x",o.x);s.style.setProperty("--y",o.y);s.style.setProperty("--w",o.w);s.style.setProperty("--h",o.h)}
function inPic(z){return z===0||(z===1&&mode!=="phone")||(z===2&&mode==="full")}
function build(){board.innerHTML="";el={};led=null;var i,s;
for(i=0;i<W.length;i++)if(inPic(W[i][4])){s=document.createElement("i");s.className="w";pos(s,{x:W[i][0],y:W[i][1],w:W[i][2],h:W[i][3]});board.appendChild(s)}
for(i=0;i<K.length;i++){var k=K[i];lab[k.c]=lab[k.c]||k.t;if(!inPic(k.z))continue;s=document.createElement("div");s.className="k"+(/^F\d+$/.test(k.t)?" k--2":k.t.length>2?" k--t":"")+(k.s?" k--2":"")+(k.c==="Enter"?" k--e":"")+(k.c==="*Fn"?" off":"")+(ok[k.c]?" ok":"");pos(s,k);
var t=document.createElement("span");if(k.s){var q=document.createElement("small");q.textContent=k.s;t.appendChild(q)}t.appendChild(document.createTextNode(k.t));s.appendChild(t);if(k.c==="CapsLock"){led=document.createElement("i");led.className="led";s.appendChild(led)}
if(k.c==="*Fn")s.title="Fn never tells the computer it was pressed, so it can't light up";board.appendChild(s);el[k.c]=s}count()}
function count(){var n=0,t=0;for(var c in el){if(c.charAt(0)==="*")continue;t++;if(ok[c])n++}$("kbt-n").textContent=n;$("kbt-of").textContent=t;return n}
function nice(e){var t=lab[e.code]||NM[e.code]||(e.key&&e.key.length===1?e.key.toUpperCase():e.key)||e.code||"?";return t}
function full(c){var t=lab[c]||c;return (c.indexOf("Numpad")===0?"Number pad ":c.indexOf("Left")>3&&!/Arrow|Bracket/.test(c)?"Left ":c.indexOf("Right")>3&&!/Arrow|Bracket/.test(c)?"Right ":"")+(NAME[t]||t)}
function say(t){$("kbt-msg").textContent=t}
function hit(e,down){var c=e.code||("key:"+e.key),t=Date.now(),s=el[c];ok[c]=1;
if(down&&!e.repeat&&up[c]&&t-up[c]<45){twice[c]=(twice[c]||0)+1;if(twice[c]>1)say(full(c)+" keeps registering twice from one press. That key is typing double: a clean may cure it, or the switch is wearing out.")}
if(!down)up[c]=t;
if(s){s.classList.add("ok");s.classList.remove("miss");s.classList.toggle("dn",down);if(!down)s.classList.remove("held");else if(e.repeat)s.classList.add("held")}
else if(!other[c]){other[c]=1;var o=document.createElement("span");o.textContent=nice(e);$("kbt-other").appendChild(o);$("kbt-otherwrap").hidden=false}
if(down){dn[c]=1;if(!since[c])since[c]=t}else{delete dn[c];delete since[c]}
if(led&&e.getModifierState)led.classList.toggle("on",e.getModifierState("CapsLock"));
var cap=$("kbt-key");cap.textContent=nice(e);cap.classList.toggle("on",down);count();
if(!ever){ever=true;$("kbt-go").textContent="I\u2019ve pressed every key";$("kbt-reset").hidden=false;window.ttToolDone&&window.ttToolDone("keyboard-test")}}
function talk(h,p){$("kbt-h").textContent=h;$("kbt-p").textContent=p}
function fit(){var r=$("kbt-deck").getBoundingClientRect(),over=r.bottom+24-innerHeight,room=$("kbt").getBoundingClientRect().top-120;if(over>0&&room>0)scrollBy({top:Math.min(over,room),behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})}   // bring the whole board into the window
function on(){if(!act)setTimeout(fit,350);act=true;pad.classList.add("is-on");talk("Now press every key","Go along each row in turn. Any key still white at the end didn\u2019t reach the computer.")}
function clearDown(){for(var c in dn)if(el[c])el[c].classList.remove("dn","held");dn={};since={};$("kbt-key").classList.remove("on")}
document.addEventListener("keydown",function(e){
if(!act){// a letter or number pressed while nothing else on the page is in use starts the test, so people can simply type
var a=document.activeElement,r=pad.getBoundingClientRect();if(e.ctrlKey||e.altKey||e.metaKey||!/^(Key[A-Z]|Digit\d|Numpad\d|Space)$/.test(e.code)||(a&&a!==document.body&&a!==pad)||r.bottom<80||r.top>window.innerHeight-120||document.querySelector('[role="dialog"]:not([hidden]) input:focus'))return;pad.focus({preventScroll:true})}
if(!act)return;e.preventDefault();e.stopPropagation();   // the site's own shortcuts (/ opens search) stay quiet while testing
if(e.code==="Escape"){var t=Date.now();escs.push(t);escs=escs.filter(function(x){return t-x<1500});if(escs.length>=3){escs=[];hit(e,false);pad.blur();return}}hit(e,true)},true);
document.addEventListener("keyup",function(e){if(!act)return;e.preventDefault();e.stopPropagation();hit(e,false)},true);
// a key that has been down for 3 seconds when nobody may be pressing it = the classic stuck key
setInterval(function(){var t=Date.now();for(var c in since){if(t-since[c]>1000&&el[c])el[c].classList.add("held");if(t-since[c]>3000){stuck[c]=1;say(full(c)+" has been down for a while. If you\u2019re not pressing it, it\u2019s stuck.")}}},500);
pad.addEventListener("focus",on);
pad.addEventListener("blur",function(){act=false;pad.classList.remove("is-on");clearDown();if(!$("kbt-under").hidden)return;talk(ever?"Paused":"Press any letter to start",ever?"Click the keyboard to carry on, or press the button when you\u2019ve tried every key.":"Then go along every row. Each key that works goes down and lights up.")});
pad.addEventListener("mousedown",function(){if(!act)setTimeout(function(){pad.focus({preventScroll:true})},0)});
window.addEventListener("blur",clearDown);
npBox.addEventListener("change",function(){np=npBox.checked;try{localStorage.setItem("kbt_np",np?"1":"0")}catch(e){}mode="";layout()});
$("kbt-go").addEventListener("click",function(){if(!ever){pad.focus();return}finish()});
$("kbt-reset").addEventListener("click",function(){ok={};other={};stuck={};twice={};ever=false;clearDown();$("kbt-other").innerHTML="";$("kbt-otherwrap").hidden=true;$("kbt-key").textContent="?";$("kbt-go").textContent="Start the test";$("kbt-reset").hidden=true;$("kbt-under").hidden=true;say("");build();pad.focus()});
function esc(s){var d=document.createElement("div");d.textContent=s;return d.innerHTML}
function finish(){var bad=[],soft=[],numOk=0,c,i,k;
for(i=0;i<K.length;i++)if(K[i].z===2&&ok[K[i].c])numOk++;
for(i=0;i<K.length;i++){k=K[i];c=k.c;if(c.charAt(0)==="*"||ok[c]||!inPic(k.z))continue;if(SOFT[c]||(k.z===2&&numOk<3))soft.push(c);else bad.push(c)}
var n=count(),st=Object.keys(stuck).filter(function(x){return since[x]}),tw=Object.keys(twice).filter(function(x){return twice[x]>1}),h,p="",li=[],R=$("kbt-res"),ask=$("kbt-ask"),softTxt=soft.length?"<p>"+(bad.length?"Also not seen: ":"Not seen: ")+esc(soft.slice(0,9).map(full).join(", "))+(soft.length>9?" and "+(soft.length-9)+" more":"")+". Many keyboards don\u2019t have these, or Windows uses them itself, so that\u2019s normal.</p>":"";
if(n<12&&bad.length>20){say("Press every key first, then this button tells you which ones didn\u2019t work.");pad.focus();return}
for(i=0;i<bad.length;i++)if(el[bad[i]])el[bad[i]].classList.add("miss");
var fault=bad.length||st.length||tw.length;
if(!fault){h="Good news: your keyboard works";p="<p>Every main key reached the computer.</p>"+softTxt;li=["If a key still types the wrong symbol, that\u2019s a setting. <a href=\"/how-to-turn-off-sticky-keys/#s6\">Put the keyboard back to United Kingdom</a>.","If a key only works sometimes, a clean between the keys usually helps."]}
else{h=bad.length?(bad.length===1?"One key didn\u2019t light up":bad.length+" keys didn\u2019t light up"):st.length?"A key looks stuck":"A key is typing twice";
p=(bad.length?"<div class=\"kb__caps\">"+bad.slice(0,24).map(function(x){return"<span>"+esc(full(x))+"</span>"}).join("")+(bad.length>24?"<span>and "+(bad.length-24)+" more</span>":"")+"</div><p>"+(bad.length>8?"If you did press them all, so many at once usually means a drink got in or a cable has come loose inside, not worn-out keys.":"Press "+(bad.length===1?"it":"each one")+" again, firmly. It turns green if it\u2019s only sticky.")+"</p>":"")+(st.length?"<p><b>"+esc(st.map(full).join(", "))+"</b> stays down by itself.</p>":"")+(tw.length?"<p><b>"+esc(tw.map(full).join(", "))+"</b> registers twice from one press.</p>":"")+softTxt;
li=["<b>Plug in another keyboard.</b> If that one works, this keyboard is the fault.","<b>On a laptop,</b> we can fit a new keyboard. We collect it free across Dorset and agree the price with you first.","<b>On a desktop,</b> a new keyboard usually costs less than a repair."];
window.ttAskResult&&window.ttAskResult("kbt-ask","Keyboard test: "+(bad.length?"keys not working: "+bad.slice(0,20).map(full).join(", ")+(bad.length>20?" and "+(bad.length-20)+" more":"")+". ":"")+(st.length?"Stuck down: "+st.map(full).join(", ")+". ":"")+(tw.length?"Typing twice: "+tw.map(full).join(", ")+". ":"")+n+" keys work.",(bad.length?bad.length+(bad.length===1?" key":" keys")+" not working":st.length?"a stuck key":"a key typing twice")+", "+n+" working")}
R.innerHTML="<h3>"+h+"</h3>"+p+"<ul>"+li.map(function(x){return"<li>"+x+"</li>"}).join("")+"</ul>"+(fault?"<p><a href=\"#fixflow\">Try the fixes one step at a time</a></p>":"");
ask.hidden=!fault;$("kbt-under").hidden=false;talk(h,fault?"The ones in red never reached the computer. Your answer is below.":"Everything reached the computer.");
try{R.focus({preventScroll:true});$("kbt-under").scrollIntoView({behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"})}catch(e){}}
if(window.matchMedia&&window.matchMedia("(hover:none) and (pointer:coarse)").matches){talk("Testing a computer\u2019s keyboard?","Open this page on that computer, or plug a keyboard into this phone or tablet and press any key.");$("kbt-go").hidden=true}
if(window.ResizeObserver)new ResizeObserver(layout).observe(pad);else window.addEventListener("resize",layout);layout();
// the mouse panel. The wheel is only held back after a click in the panel, so scrolling past never gets stuck on it
var mb=$("kbt-mouse"),last={},MN=["left","wheel","right","back","forward"],armed=false,rib=mb.querySelector(".ms__rib");
function part(m,d){var l=mb.querySelectorAll('[data-m="'+m+'"],[data-p="'+m+'"]');for(var i=0;i<l.length;i++){l[i].classList.add("ok");if(d!==undefined)l[i].classList.toggle("dn",d)}}
mb.addEventListener("mousedown",function(e){var b=e.button,t=Date.now();if(b>0)e.preventDefault();armed=true;part(b,true);
if(last[b]&&t-last[b]<70)$("kbt-mmsg").textContent="The "+(MN[b]||"")+" button just registered two clicks only "+(t-last[b])+" thousandths of a second apart. Try a few single clicks. If it keeps happening, the switch is wearing out and a new mouse is the cure.";last[b]=t});
window.addEventListener("mouseup",function(e){var d=mb.querySelectorAll(".dn");for(var i=0;i<d.length;i++)d[i].classList.remove("dn");if(armed&&e.button>2)e.preventDefault()});
mb.addEventListener("mouseleave",function(){armed=false});mb.addEventListener("auxclick",function(e){if(e.button>0)e.preventDefault()});mb.addEventListener("contextmenu",function(e){e.preventDefault()});mb.addEventListener("dblclick",function(){part("dbl")});
mb.addEventListener("wheel",function(e){if(armed)e.preventDefault();if(e.deltaY<0)part("up");else if(e.deltaY>0)part("down");var w=mb.querySelector(".ms__wh");w.classList.add("ok","dn");rib.classList.remove("go");void rib.getBoundingClientRect();rib.classList.add("go");clearTimeout(capT);capT=setTimeout(function(){w.classList.remove("dn")},160)},{passive:false});
})();</script>'''


def keyboard():
    ask = tool_ask.box('kbt-ask', 'Keyboard test', 'Want it sorted? Send us the result',
                       'We&rsquo;ll tell you whether it&rsquo;s a setting, a clean or a new keyboard, and what it would cost, before you decide.',
                       ask='What make of laptop or keyboard is it?', hidden=True)
    return _KB_CSS + _KB_HTML.replace('__ASK__', ask).replace('__MOUSE__', _MOUSE) + _KB_JS


# ================================================================ speakers and headphones
# Web Audio only: a three-note chime panned left / right / centre, twelve notes stepping across, a low (100 Hz) and a high
# (4 kHz, quieter) tone. The guided test asks where each sound came from, so the page can say what's wrong, not just play it.
_SPK_SVG = ('<svg viewBox="0 0 150 250" aria-hidden="true"><defs>'
            '<linearGradient id="spA__N__" x1="0" x2="1"><stop offset="0" stop-color="#7d4f2c"/><stop offset=".3" stop-color="#a9713f"/><stop offset=".62" stop-color="#8a5831"/><stop offset="1" stop-color="#5e3a1e"/></linearGradient>'
            '<linearGradient id="spB__N__" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#39455a"/><stop offset=".45" stop-color="#1c2534"/><stop offset="1" stop-color="#121926"/></linearGradient>'
            '<radialGradient id="spC__N__" cx=".42" cy=".36" r=".75"><stop offset="0" stop-color="#7f90aa"/><stop offset=".5" stop-color="#3d4a60"/><stop offset="1" stop-color="#161e2c"/></radialGradient>'
            '<radialGradient id="spD__N__" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#eef4fb"/><stop offset=".4" stop-color="#9db0c9"/><stop offset="1" stop-color="#3c4a60"/></radialGradient>'
            '<radialGradient id="spE__N__"><stop offset=".72" stop-color="#0c121c"/><stop offset=".86" stop-color="#2c384b"/><stop offset="1" stop-color="#0a0f18"/></radialGradient></defs>'
            '<ellipse cx="75" cy="240" rx="68" ry="9" fill="#000" opacity=".45"/>'
            '<rect x="8" y="4" width="134" height="232" rx="13" fill="url(#spA__N__)"/><g fill="none" stroke="#4d2f17" stroke-opacity=".35"><path d="M11 40c2 40-1 90 1 150M139 30c-3 50 1 100-1 170"/></g>'
            '<path d="M21 5h108c7 0 12 5 12 11" fill="none" stroke="#e2b27e" stroke-opacity=".7" stroke-width="1.4"/>'
            '<rect x="17" y="13" width="116" height="214" rx="8" fill="url(#spB__N__)"/><path d="M25 14h100" stroke="#fff" stroke-opacity=".25"/>'
            '<circle cx="75" cy="58" r="28" fill="#0b111b"/><circle cx="75" cy="58" r="27" fill="none" stroke="#8d9db4" stroke-width="1.6"/><g class="sp__cone"><circle cx="75" cy="58" r="19" fill="url(#spC__N__)"/><circle cx="75" cy="58" r="9.5" fill="url(#spD__N__)"/></g>'
            '<circle cx="75" cy="153" r="55" fill="#0b111b"/><circle cx="75" cy="153" r="54" fill="none" stroke="#8d9db4" stroke-width="2"/><g class="sp__cone sp__cone--b"><circle cx="75" cy="153" r="48" fill="url(#spE__N__)"/><circle cx="75" cy="153" r="37" fill="url(#spC__N__)"/><g fill="none" stroke="#0d1420" stroke-opacity=".28"><circle cx="75" cy="153" r="31"/><circle cx="75" cy="153" r="25"/><circle cx="75" cy="153" r="19"/></g><circle cx="75" cy="153" r="13" fill="url(#spD__N__)"/></g>'
            '<g fill="#aab8cc"><circle cx="33.500" cy="111.500" r="2"/><circle cx="116.500" cy="111.500" r="2"/><circle cx="33.500" cy="194.500" r="2"/><circle cx="116.500" cy="194.500" r="2"/></g></svg>')

_SP_HTML = r'''<div class="tp-wrap">
<div class="tp mt sp" id="spk">
  <div class="sp__st">
    <div class="sp__side" id="spk-l">__L__<b>Left</b></div>
    <div class="sp__mid"><p class="sp__step" id="spk-step">Half a minute, three sounds</p><h2 class="mt__h" id="spk-h">Can you hear both sides?</h2>
      <p class="mt__p" id="spk-msg" aria-live="polite">Turn the volume down a little first. Wearing headphones? L goes on your left ear.</p>
      <div class="mt__ans" id="spk-ans"><button type="button" class="tp__btn tp__btn--w is-wide" data-a="go">Start the test</button></div></div>
    <div class="sp__side" id="spk-r">__R__<b>Right</b></div>
  </div>
  <div class="sp__more">
    <div class="sp__one" role="group" aria-labelledby="spk-one"><p id="spk-one">Or play one sound at a time</p>
      <button type="button" data-t="left">Play left</button><button type="button" data-t="right">Play right</button><button type="button" data-t="both">Play both</button><button type="button" data-t="sweep">Left to right</button><button type="button" data-t="low">Low sound</button><button type="button" data-t="high">High sound</button><button type="button" data-t="stop">Stop</button></div>
    <label class="sp__vol"><span>Loudness</span><input type="range" id="spk-vol" min="5" max="100" value="40" aria-label="How loud the test sounds play"></label>
  </div>
  <p class="mt__fine">The sounds are made in your browser. Nothing is recorded or sent anywhere.</p>
</div>
<div class="tp-under" id="spk-under" hidden><div class="tp-card" id="spk-res" tabindex="-1"></div>__ASK__</div>
</div>'''

_SP_CSS = r'''<style data-no-theme>
.sp__st{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr) minmax(0,190px);gap:1.2rem clamp(1.2rem,4cqw,3.4rem);align-items:center}
.sp__mid{text-align:center;display:grid;justify-items:center}.sp__mid .mt__p,.sp__mid .mt__h{text-wrap:balance}.sp__mid .mt__ans{justify-content:center}.sp__step{margin:0 0 .5rem;color:var(--i);font-weight:600;font-size:1rem}
.sp__side{position:relative;display:grid;justify-items:center;gap:.7rem;color:#fff;font-size:1.1rem}.sp__side svg{width:100%;height:auto;overflow:visible;position:relative;filter:drop-shadow(0 18px 22px rgba(0,0,0,.45))}
.sp__side::before,.sp__side::after{content:"";position:absolute;left:50%;top:56%;width:64%;aspect-ratio:1;border-radius:50%;translate:-50% -50%;border:3px solid rgba(143,208,255,.75);opacity:0;pointer-events:none}
.sp__side.on::before{animation:spw 1s linear infinite}.sp__side.on::after{animation:spw 1s .5s linear infinite}@keyframes spw{from{transform:scale(.75);opacity:.9}to{transform:scale(2);opacity:0}}
.sp__cone{transform-box:fill-box;transform-origin:50% 50%}.sp__side.on .sp__cone{animation:spp .085s ease-in-out infinite alternate}@keyframes spp{from{transform:scale(.985)}to{transform:scale(1.035)}}
.sp__side.on svg{filter:drop-shadow(0 0 26px rgba(90,190,255,.7))}
.sp__side.good b::after,.sp__side.bad b::after{display:inline-grid;place-items:center;width:1.45rem;height:1.45rem;margin-left:.5rem;border-radius:50%;vertical-align:-.25rem;font-size:.95rem;font-weight:800;color:#04230f;background:var(--g);content:"\2713"}.sp__side.bad b::after{content:"!";background:var(--p);color:#3a0b03}
.sp__more{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:1rem 2rem;margin-top:1.6rem;padding-top:1.2rem;border-top:1px solid var(--hl)}
.sp__one{display:flex;flex-wrap:wrap;gap:.5rem}.sp__one p{flex:0 0 100%;margin:0 0 .1rem;color:#fff;font-weight:600}
.sp__one button{min-height:46px;padding:.4rem 1.05rem;border-radius:99px;border:1px solid var(--hl);background:rgba(160,205,255,.1);color:#fff;font:600 1rem var(--font-body);cursor:pointer}.sp__one button:hover{background:rgba(160,205,255,.22)}.sp__one button:focus-visible{outline:3px solid #ffd36b;outline-offset:2px}
.sp__vol{display:flex;align-items:center;gap:.9rem;min-height:46px;color:#fff;font-weight:600}.sp__vol input{width:min(15rem,46cqw);height:28px;accent-color:#46e08a}
@container (max-width:760px){.sp__st{grid-template-columns:1fr 1fr;gap:1.2rem}.sp__mid{grid-column:1/-1}.sp__side{order:2}.sp__side svg{width:min(100%,118px)}.sp__side::before,.sp__side::after{width:74px}}
@media (prefers-reduced-motion:reduce){.sp__side.on .sp__cone{animation:none}.sp__side.on::before{animation:none;opacity:.8;transform:scale(1.3)}.sp__side.on::after{animation:none}}
</style>'''

_SP_JS = r'''<script>(function(){var box=document.getElementById("spk");if(!box)return;function $(i){return document.getElementById(i)}
var ctx=null,cur=[],timers=[],step=-1,asking=false,A=[],M0=$("spk-msg").textContent;
function ac(){if(!ctx){var C=window.AudioContext||window.webkitAudioContext;if(!C)return null;ctx=new C()}if(ctx.state==="suspended")ctx.resume();return ctx}
function vol(){return +$("spk-vol").value/100*.5}
function panner(c,v){if(c.createStereoPanner){var p=c.createStereoPanner();p.pan.value=v;p.connect(c.destination);return p}
var q=c.createPanner();q.panningModel="equalpower";q.setPosition(v,0,1-Math.abs(v));q.connect(c.destination);return q}
function note(c,f,t,d,pv,g){var o=c.createOscillator(),e=c.createGain();o.type="sine";o.frequency.value=f;
e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(g,t+.03);e.gain.setValueAtTime(g,t+Math.max(.04,d-.09));e.gain.linearRampToValueAtTime(0,t+d);
o.connect(e);e.connect(panner(c,pv));o.start(t);o.stop(t+d+.03);cur.push(o)}
function light(l,r){$("spk-l").classList.toggle("on",!!l);$("spk-r").classList.toggle("on",!!r)}
function stop(){for(var i=0;i<cur.length;i++){try{cur[i].stop()}catch(e){}}cur=[];for(var j=0;j<timers.length;j++)clearTimeout(timers[j]);timers=[];light(0,0)}
function later(fn,ms){timers.push(setTimeout(fn,ms))}
var SAY={left:"You should hear that only on the left.",right:"You should hear that only on the right.",both:"You should hear that from both sides equally, in the middle.",sweep:"The notes should move from your left ear to your right.",
low:"A deep hum. Laptop and phone speakers can barely play it, and that\u2019s normal.",high:"A high whistle. If you can\u2019t hear it, try a little louder: many people hear very high sounds less well as they get older."};
// blind = in the guided test the picture must not give the answer away, so both speakers move
function play(t,blind){var c=ac();if(!c){$("spk-msg").textContent="This browser can\u2019t play test sounds. Try Chrome or Edge.";return false}stop();var n=c.currentTime+.05,g=vol(),i;if(t==="stop")return true;
if(t==="left"||t==="right"||t==="both"){var pv=t==="left"?-1:t==="right"?1:0,ch=[523.25,659.25,783.99];for(var r=0;r<2;r++)for(i=0;i<3;i++)note(c,ch[i],n+r*1.05+i*.3,.28,pv,g);light(blind||t!=="right",blind||t!=="left");later(function(){light(0,0)},2200)}
else if(t==="sweep"){for(i=0;i<12;i++)(function(i){var v=-1+i*2/11;note(c,i%2?659.25:523.25,n+i*.25,.22,v,g);later(function(){light(v<.3,v>-.3)},i*250)})(i);later(function(){light(0,0)},3200)}
else if(t==="low"){note(c,100,n,1.6,0,Math.min(1,g*1.6));light(1,1);later(function(){light(0,0)},1700)}
else if(t==="high"){note(c,4000,n,1.2,0,g*.35);light(1,1);later(function(){light(0,0)},1300)}return true}
function answers(l){var a=$("spk-ans");a.innerHTML="";l.forEach(function(x){var b=document.createElement("button");b.type="button";b.className="tp__btn"+(x[2]?" tp__btn--w":"")+(x[3]?" is-wide":"");b.setAttribute("data-a",x[0]);b.textContent=x[1];a.appendChild(b)})}
function mark(id,k){var s=$(id);s.classList.remove("good","bad");if(k)s.classList.add(k)}
function ask(n){step=n;asking=true;$("spk-step").textContent="Sound "+(n+1)+" of 3";
if(n<2){$("spk-h").textContent="Where did you hear that?";$("spk-msg").textContent="Three notes, played twice.";answers([["left","On the left"],["right","On the right"],["both","Both sides"],["none","I didn\u2019t"],["again","Play it again",0,1]]);play(n?"right":"left",1)}
else{$("spk-h").textContent="And a deep hum?";$("spk-msg").textContent="This one checks the bass.";answers([["yes","Yes, I heard it"],["no","Barely, or no"],["again","Play it again",0,1]]);play("low")}}
$("spk-ans").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var a=b.getAttribute("data-a");
if(a==="go"){A=[];mark("spk-l");mark("spk-r");$("spk-under").hidden=true;ask(0);return}
if(a==="again"){play(step===2?"low":step?"right":"left",1);return}
A[step]=a;stop();if(step===0)mark("spk-l",a==="left"?"good":"bad");if(step===1)mark("spk-r",a==="right"?"good":"bad");if(step<2)ask(step+1);else done()});
var W="Settings, System, Sound, then click your speakers or headphones";
function done(){asking=false;var L=A[0],R=A[1],h,t,li,ok=false,near=false,side="",low=A[2]==="yes";
if(L==="left"&&R==="right"){ok=true;h="Both sides work, the right way round";t=low?"And the bass is there too. Nothing needs doing.":"You barely heard the bass, which is normal for laptop, tablet and phone speakers. Headphones and proper speakers should play it.";
li=low?["If music still sounds wrong, try another song or programme first: it may be the recording.","Sounds muffled only on calls? <a href=\"/bluetooth-headphones-sound-muffled-on-pc/\">Bluetooth headphones do that</a>."]:["On proper speakers, check the bass control or the subwoofer\u2019s own power light.","Laptop sounding thin? That\u2019s the size of its speakers, not a fault."]}
else if(L==="none"&&R==="none"){h="No sound at all";t="Nothing reached your ears, so start with the simple things.";li=["<b>Volume and mute:</b> press Windows and A together and look at the slider.","<b>The right speakers chosen?</b> Windows often switches to a TV or monitor that has none.","Then follow <a href=\"/no-sound-on-computer/\">no sound on your computer</a>, one step at a time."]}
else if(L==="both"&&R==="both"){h="Both sides play the same thing";t="You\u2019re hearing one mixed sound, not a separate left and right.";li=["<b>One speaker or a soundbar?</b> Then this is normal.","<b>Mono audio may be on.</b> It helps if you hear better in one ear. To switch it off: Settings, Accessibility, Audio, Mono audio."]}
else if((L==="right"||L==="both")&&(R==="left"||R==="both")){h="Left and right are swapped";t="Both sides work, but they\u2019re the wrong way round.";li=["<b>Headphones:</b> turn them round so the L is on your left ear.","<b>Speakers:</b> swap the two speakers over, or swap their plugs at the back."]}
else if((L==="left"||L==="both")&&(R==="right"||R==="both")){ok=near=true;h="Both sides are playing";t="One of them was harder to place. On a laptop or small speakers that\u2019s common, because they sit so close together.";li=["Sit right in the middle and test again, or try headphones: it\u2019s much clearer.","Still unsure? Check the balance: "+W+", and match the Left channel and Right channel sliders."]}
else{var hl=L==="left"||L==="both"||R==="left"||R==="both",hr=L==="right"||L==="both"||R==="right"||R==="both";side=!hl?"left":!hr?"right":L==="none"?"left":"right";
h="The "+side+" side isn\u2019t working";t="Sound comes from the "+(side==="left"?"right":"left")+", but not from the "+side+" as it should.";li=["<b>Push the plug fully in.</b> Half in plays one side only.","<b>Check the balance.</b> "+W+", and match the Left channel and Right channel sliders.","<b>Try them on another device,</b> such as a phone. Still one side? The headphones or their cable are faulty. Both sides? It\u2019s the computer, and we can fix that."]}
mark("spk-l",ok||side==="right"?"good":"bad");mark("spk-r",ok||side==="left"?"good":"bad");
$("spk-step").textContent="Your result";$("spk-h").textContent=h;$("spk-msg").textContent=t;answers([["go","Test again",1,1]]);
$("spk-res").innerHTML="<h3>"+(near?"To be sure":ok?"What that means":"What to do")+"</h3><ul>"+li.map(function(x){return"<li>"+x+"</li>"}).join("")+"</ul>"+(ok?"":"<p><a href=\"#fixflow\">Try the fixes one step at a time</a></p>");
var q=$("spk-ask");q.hidden=ok;if(!ok&&window.ttAskResult){var N={left:"on the left",right:"on the right",both:"on both sides",none:"not at all"};window.ttAskResult("spk-ask","Speaker test: "+h+". Left sound heard "+N[L]+", right sound heard "+N[R]+", bass "+(low?"heard":"barely heard")+".",h)}
$("spk-under").hidden=false;window.ttToolDone&&window.ttToolDone("speaker-and-headphone-test")}
box.querySelector(".sp__one").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var t=b.getAttribute("data-t");if(!play(t))return;if(asking)return;   // part-way through the test the question stays put
if(t==="stop"){$("spk-msg").textContent=M0;return}$("spk-h").textContent=b.textContent;$("spk-msg").textContent=SAY[t];$("spk-step").textContent="One sound at a time"});
})();</script>'''


def speaker():
    ask = tool_ask.box('spk-ask', 'Speaker and headphone test', 'Still not right? Send us the result',
                       'We&rsquo;ll tell you whether it&rsquo;s a setting, the headphones or the computer, and what it would cost to fix, before you decide.',
                       ask='Is it a laptop, headphones or separate speakers?', hidden=True)
    return (_SP_CSS + _SP_HTML.replace('__L__', _SPK_SVG.replace('__N__', '1')).replace('__R__', _SPK_SVG.replace('__N__', '2')).replace('__ASK__', ask) + _SP_JS)


# ================================================================ visual timer
# A disc that shrinks as time runs out, minutes and seconds, presets, full screen with the screen kept on, a gentle chime,
# no flashing. Timing comes from the clock (an end time), so a background tab still ends on time. Choices in localStorage 'vt1'.
_VT_FACE = ('<div class="vt__face"><i class="vt__disc"></i><i class="vt__ticks"></i><i class="vt__hub"></i><i class="vt__glass"></i></div><div class="vt__time">10:00</div>')
_VT_HTML = ('<div class="tp-wrap"><div class="tp mt vt" id="vt">'
            '<div class="vt__show" id="vt-show" role="timer" aria-live="off">' + _VT_FACE + '</div>'
            '<div class="vt__side"><h2 class="mt__h" id="vt-h">How long for?</h2>'
            '<div class="vt__presets" role="group" aria-label="Choose a time">'
            + ''.join('<button type="button" class="vt__p" data-m="%d"><b>%d</b> min</button>' % (m, m) for m in (1, 2, 5, 10, 15, 20, 25, 30, 45, 60)) +
            '</div><label class="vt__min">Or type the minutes <input type="number" id="vt-min" min="1" max="240" step="1" value="10" inputmode="numeric"></label>'
            '<div class="tp__acts"><button type="button" class="tp__btn tp__btn--w vt__go" id="vt-go">Start</button>'
            '<button type="button" class="tp__btn" id="vt-full">Full screen</button><button type="button" class="tp__btn" id="vt-reset">Reset</button></div>'
            '<fieldset class="vt__opts"><legend>Colour</legend>'
            + ''.join('<label class="vt__col" style="--c:%s"><input type="radio" name="vt-col" value="%s"%s> <span>%s</span></label>' % (c, c, ' checked' if i == 0 else '', n)
                      for i, (c, n) in enumerate((('#e5484d', 'Red'), ('#2f80ed', 'Blue'), ('#2fb36d', 'Green'), ('#9b5de5', 'Purple')))) +
            '</fieldset><div class="vt__sw"><label class="mt__tick"><input type="checkbox" id="vt-snd" checked> Gentle sound at the end</label>'
            '<label class="mt__tick"><input type="checkbox" id="vt-num" checked> Show minutes and seconds</label></div></div>'
            '<p class="mt__fine vt__fine">Works on any computer, laptop or tablet. Your choices are remembered on this device only.</p></div></div>'
            '<div class="vt-full" id="vt-fullbox" role="dialog" aria-modal="true" aria-label="Visual timer" tabindex="-1" hidden>'
            '<div class="vt__show vt__show--big">' + _VT_FACE + '</div>'
            '<div class="vt-bar"><button type="button" id="vt-go2">Pause</button><button type="button" id="vt-x">Close</button></div></div>')

_VT_CSS = r'''<style data-no-theme>
.vt{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:1.4rem clamp(1.6rem,5cqw,4rem);align-items:center}.vt__fine{grid-column:1/-1;margin:0}
.vt__show{display:flex;flex-direction:column;align-items:center;gap:1.7rem;padding:.8rem 0}
.vt__face{position:relative;width:min(76cqw,370px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 40% 30%,#fff 0,#fdfefe 45%,#e6ebf1 100%);box-shadow:inset 0 0 0 2px #cfd8e3,inset 0 8px 26px rgba(20,38,70,.28),0 0 0 10px #f3f6f9,0 0 0 12px #aebaca,0 0 0 19px #dfe6ee,0 0 0 21px #8493a8,0 40px 60px -14px rgba(0,0,0,.75)}
.vt__face i{position:absolute;display:block;border-radius:50%}
.vt__disc{inset:9.5%;background:radial-gradient(circle,rgba(255,255,255,.2),rgba(255,255,255,0) 62%),conic-gradient(var(--vtc,#e5484d) var(--vtd,360deg),transparent 0);box-shadow:0 0 0 1px rgba(20,38,70,.08)}
.vt__ticks{inset:0;background:repeating-conic-gradient(from -.7deg,#22324c 0 1.4deg,transparent 1.4deg 30deg),repeating-conic-gradient(from -.35deg,#8d9bb0 0 .7deg,transparent .7deg 6deg);-webkit-mask:radial-gradient(closest-side,transparent 88%,#000 88.5% 96%,transparent 96.5%);mask:radial-gradient(closest-side,transparent 88%,#000 88.5% 96%,transparent 96.5%)}
.vt__hub{inset:44.5%;background:radial-gradient(circle at 38% 30%,#fff,#c9d3de 60%,#8c9bb0);box-shadow:0 3px 8px rgba(10,20,40,.5)}
.vt__glass{inset:0;background:linear-gradient(152deg,rgba(255,255,255,.5) 0,rgba(255,255,255,.08) 34%,rgba(255,255,255,0) 42%)}
.vt__time{font:700 clamp(2.8rem,9cqw,4.4rem)/1 var(--font-display);letter-spacing:-.02em;font-variant-numeric:tabular-nums;color:#fff}
.vt.no-num .vt__time,.vt-full.no-num .vt__time{visibility:hidden}.vt__done .vt__time{color:#ffd08a}
.vt__presets{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:.55rem;margin:1.1rem 0 0}
.vt__p{min-height:58px;padding:.3rem .2rem;border-radius:16px;border:1px solid var(--hl);background:rgba(160,205,255,.08);color:var(--s);font:600 .95rem/1.15 var(--font-body);cursor:pointer}.vt__p b{display:block;font-size:1.3rem;color:#fff}.vt__p:hover{background:rgba(160,205,255,.2)}.vt__p:focus-visible,.vt-bar button:focus-visible{outline:3px solid #ffd36b;outline-offset:2px}
.vt__p.on{background:#fff;border-color:#fff;color:#334a6e}.vt__p.on b{color:#0b2a55}
.vt__min{display:inline-flex;align-items:center;gap:.8rem;margin:1rem 0 0;color:#fff;font-weight:600;font-size:1.02rem}.vt__min input{width:6.2rem;min-height:50px;padding:.3rem .8rem;border-radius:13px;border:1.5px solid rgba(160,205,255,.45);background:rgba(4,14,34,.6);color:#fff;font:700 1.2rem var(--font-body)}
.vt .tp__acts{margin-top:1.1rem}.vt__go{min-width:9rem;font-size:1.15rem}
.vt__opts{display:flex;flex-wrap:wrap;gap:.5rem .6rem;margin:1.3rem 0 0;padding:0;border:0;min-width:0}.vt__opts legend{float:left;width:100%;margin:0 0 .5rem;padding:0;color:#fff;font-weight:600;font-size:1rem}
.vt__col{position:relative;display:inline-flex;align-items:center;gap:.55rem;min-height:46px;padding:.3rem 1rem .3rem .6rem;border-radius:99px;border:1px solid var(--hl);background:rgba(160,205,255,.08);color:#fff;font-size:1rem;cursor:pointer}.vt__col input{appearance:none;width:1.75rem;height:1.75rem;margin:0;border-radius:50%;background:var(--c);border:3px solid transparent;background-clip:padding-box;cursor:pointer;box-shadow:0 0 0 1px rgba(255,255,255,.35)}.vt__col input:checked{box-shadow:0 0 0 3px #fff}.vt__col input:focus-visible{outline:3px solid #ffd36b;outline-offset:4px}
.vt__sw{display:flex;flex-wrap:wrap;gap:.2rem 1.6rem;margin-top:.7rem}
.vt-full{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;background:radial-gradient(60% 60% at 50% 42%,#143a78,#081631 75%)}.vt-full[hidden]{display:none!important}.vt-full:focus{outline:none}
.vt__show--big .vt__face{width:min(62vh,80vw)}.vt__show--big .vt__time{font-size:clamp(2.4rem,9.5vh,6rem)}.vt__show--big{gap:min(5.5vh,2.8rem);padding:0 0 96px}
.vt-bar{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;gap:.6rem;padding:.6rem;border-radius:18px;background:rgba(10,24,52,.94);transition:opacity .4s}.vt-full.is-idle .vt-bar{opacity:0;pointer-events:none}.vt-full.is-idle{cursor:none}
.vt-bar button{min-height:54px;padding:.5rem 1.4rem;border-radius:13px;border:1px solid rgba(190,220,255,.5);background:rgba(160,205,255,.14);color:#fff;font:700 1.1rem var(--font-body);cursor:pointer}
@container (max-width:820px){.vt{grid-template-columns:minmax(0,1fr)}.vt__face{width:min(66cqw,300px)}.vt__side{text-align:left}}
@container (max-width:560px){.vt{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.55rem 1.1rem}.vt__show,.vt__side,.vt .tp__acts{display:contents}.vt__face{grid-column:1;grid-row:1/4;width:min(100% - 1.6rem,170px);margin:.9rem auto;align-self:center}.vt .mt__h{grid-column:2;grid-row:1;align-self:end;margin:0;font-size:1.15rem}.vt__time{grid-column:2;grid-row:2;font-size:2.5rem}.vt .tp__acts .vt__go{grid-column:2;grid-row:3;min-width:0;align-self:start}.vt__presets,.vt__min,.vt__opts,.vt__sw{grid-column:1/-1}.vt__p{min-height:54px}}
@media (prefers-reduced-motion:reduce){.vt-bar{transition:none}}
</style>'''

_VT_JS = r'''<script>(function(){var V=document.getElementById("vt"),FB=document.getElementById("vt-fullbox");if(!V||!FB||!document.body)return;document.body.appendChild(FB);
function $(i){return document.getElementById(i)}
var o={m:10,col:"#e5484d",snd:1,num:1};try{var s=JSON.parse(localStorage.getItem("vt1")||"null");if(s)for(var k in o)if(s.hasOwnProperty(k))o[k]=s[k]}catch(e){}
function save(){try{localStorage.setItem("vt1",JSON.stringify(o))}catch(e){}}
var total=o.m*60000,left=total,end=0,run=false,tm=null,lock=null,idle,title0=document.title,raf=0;
var discs=document.querySelectorAll(".vt__disc"),times=document.querySelectorAll(".vt__time"),shows=[V,FB],slow=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
function fmt(ms){var s=Math.ceil(ms/1000),h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return (h?h+":"+(m<10?"0":""):"")+m+":"+(x<10?"0":"")+x}
function disc(l){var d=total?Math.max(0,l)/total*360:0;for(var i=0;i<discs.length;i++){discs[i].style.setProperty("--vtd",d+"deg");discs[i].style.setProperty("--vtc",o.col)}}
function smooth(){if(!run)return;disc(end-Date.now());raf=requestAnimationFrame(smooth)}   // the disc glides; the numbers and the end still come from tick()
function draw(){var t=left>0?fmt(left):"Time\u2019s up";disc(left);
for(var j=0;j<times.length;j++)times[j].textContent=t;for(var q=0;q<2;q++){shows[q].classList.toggle("no-num",!o.num);shows[q].classList.toggle("vt__done",left<=0)}
document.title=run?fmt(left)+" \u2013 visual timer":title0;$("vt-go").textContent=run?"Pause":(left<total&&left>0?"Carry on":"Start");$("vt-go2").textContent=run?"Pause":"Start";$("vt-h").textContent=run?"Counting down":left<=0?"All done":left<total?"Paused":"How long for?"}
function tick(){left=end-Date.now();if(left<=0){left=0;run=false;clearInterval(tm);tm=null;cancelAnimationFrame(raf);chime();unlock();window.ttToolDone&&window.ttToolDone("visual-timer")}draw()}
function start(){if(left<=0)left=total;end=Date.now()+left;run=true;clearInterval(tm);tm=setInterval(tick,250);cancelAnimationFrame(raf);if(!slow)smooth();wake();draw()}
function pause(){if(!run)return;left=end-Date.now();run=false;clearInterval(tm);tm=null;cancelAnimationFrame(raf);unlock();draw()}
function reset(){pause();total=o.m*60000;left=total;draw()}
function setMin(m){m=Math.max(1,Math.min(240,Math.round(+m||10)));o.m=m;save();$("vt-min").value=m;var ps=V.querySelectorAll(".vt__p");for(var i=0;i<ps.length;i++){var on=+ps[i].getAttribute("data-m")===m;ps[i].classList.toggle("on",on);ps[i].setAttribute("aria-pressed",on)}reset()}
var ctx=null;function chimeReady(){try{var A=window.AudioContext||window.webkitAudioContext;if(A&&!ctx)ctx=new A();if(ctx&&ctx.state==="suspended")ctx.resume()}catch(e){}}   // a click unlocks sound for the end chime
function chime(){if(!o.snd)return;try{chimeReady();if(!ctx)return;
var n=ctx.currentTime+.05,f=[783.99,659.25,523.25];for(var r=0;r<2;r++)for(var i=0;i<3;i++){var os=ctx.createOscillator(),g=ctx.createGain(),t=n+r*1.4+i*.35;os.type="sine";os.frequency.value=f[i];
g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.2,t+.03);g.gain.exponentialRampToValueAtTime(.001,t+.9);os.connect(g);g.connect(ctx.destination);os.start(t);os.stop(t+.95)}}catch(e){}}
function wake(){try{if("wakeLock" in navigator&&!lock)navigator.wakeLock.request("screen").then(function(l){lock=l;l.addEventListener("release",function(){lock=null})},function(){})}catch(e){}}
function unlock(){if(lock){try{lock.release()}catch(e){}lock=null}}
document.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible"&&run){tick();wake()}});
// the presets, the minutes box, the buttons
var ps=V.querySelectorAll(".vt__p");for(var i=0;i<ps.length;i++)ps[i].addEventListener("click",function(){setMin(this.getAttribute("data-m"))});
$("vt-min").addEventListener("change",function(){setMin(this.value)});
$("vt-go").addEventListener("click",function(){chimeReady();run?pause():start()});
$("vt-reset").addEventListener("click",reset);
var cols=document.getElementsByName("vt-col");for(var c=0;c<cols.length;c++){cols[c].checked=cols[c].value===o.col;cols[c].addEventListener("change",function(){if(this.checked){o.col=this.value;save();draw()}})}
$("vt-snd").checked=!!o.snd;$("vt-snd").addEventListener("change",function(){o.snd=this.checked?1:0;save()});
$("vt-num").checked=!!o.num;$("vt-num").addEventListener("change",function(){o.num=this.checked?1:0;save();draw()});
// full screen: the same timer, filling the window (and the screen where the browser allows)
function fsEl(){return document.fullscreenElement||document.webkitFullscreenElement||null}
function bar(){FB.classList.remove("is-idle");clearTimeout(idle);idle=setTimeout(function(){FB.classList.add("is-idle")},4000)}
function openFull(){chimeReady();FB.hidden=false;document.documentElement.style.overflow="hidden";var r=FB.requestFullscreen||FB.webkitRequestFullscreen;if(r){try{var p=r.call(FB);if(p&&p.then)p.then(null,function(){})}catch(e){}}if(!run)start();bar();try{FB.focus()}catch(e){}}
function closeFull(){if(fsEl()){var x=document.exitFullscreen||document.webkitExitFullscreen;try{if(x)x.call(document)}catch(e){}}FB.hidden=true;document.documentElement.style.overflow="";try{$("vt-full").focus({preventScroll:true})}catch(e){}}
var wasFs=false;function fsc(){var on=!!fsEl();if(wasFs&&!on&&!FB.hidden)closeFull();wasFs=on}document.addEventListener("fullscreenchange",fsc);document.addEventListener("webkitfullscreenchange",fsc);
$("vt-full").addEventListener("click",openFull);$("vt-x").addEventListener("click",function(e){e.stopPropagation();closeFull()});
$("vt-go2").addEventListener("click",function(e){e.stopPropagation();run?pause():start();bar()});
FB.addEventListener("mousemove",bar);FB.addEventListener("touchstart",bar,{passive:true});FB.addEventListener("click",bar);
document.addEventListener("keydown",function(e){if(FB.hidden)return;if(e.key==="Escape")closeFull();else if((e.key===" "||e.code==="Space")&&!(e.target&&e.target.tagName==="BUTTON")){e.preventDefault();run?pause():start()}bar()});
setMin(o.m)})();</script>'''


def timer():
    return _VT_CSS + _VT_HTML + _VT_JS


# ================================================================ dead pixel / screen test
# Solid colours full screen, tap or arrow for the next; a black-to-white fade for banding. Deliberately NO flashing "pixel
# fixer": fast flashing can trigger seizures in photosensitive epilepsy. The laptop is our own picture (images/stage); LCD
# corners as in spec_panel.py, and the stripes lean 8.8 degrees to follow the screen's sides.
_DP_HTML = r'''<div class="tp-wrap">
<div class="tp mt dp" id="dpt">
  <div class="dp__pic" aria-hidden="true"><picture><source srcset="/images/stage/laptop-live-900.avif" type="image/avif"><img src="/images/stage/laptop-live-900.webp" width="900" height="645" alt="" decoding="async"></picture><i class="dp__lcd"></i><i class="dp__lens"><i></i></i></div>
  <div class="dp__txt"><p class="dp__step" id="dpt-step">Seven colours, one at a time</p><h2 class="mt__h" id="dpt-h">Fill the screen and look for dots</h2>
    <p class="mt__p" id="dpt-p" aria-live="polite">Wipe the screen with a soft, dry cloth first: dust looks just like a dead pixel. Then check each colour, corner to corner.</p>
    <div class="mt__ans" id="dpt-ans"><button type="button" class="tp__btn tp__btn--w is-wide" data-a="go">Start the full-screen test</button></div>
    <p class="mt__fine">Tap the screen, or press the space bar or an arrow key, for the next colour. Press Esc to stop. Nothing flashes.</p></div>
</div>
<div class="tp-under" id="dpt-under" hidden><div class="tp-card" id="dpt-res" tabindex="-1"></div>__ASK__</div>
</div>
<div class="dpt-full" id="dpt-full" role="dialog" aria-modal="true" aria-label="Screen test" tabindex="-1" hidden><p class="dpt-hint" id="dpt-hint"></p></div>'''

_DP_CSS = r'''<style data-no-theme>
.dp{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,1fr);gap:1.4rem clamp(1.4rem,4cqw,3.2rem);align-items:center}
.dp__pic{position:relative;align-self:center}.dp__pic img{display:block;width:100%;height:auto;filter:drop-shadow(0 26px 26px rgba(0,0,0,.5))}
.dp__lcd{position:absolute;inset:0;clip-path:polygon(37.471% 2.193%,97.809% 6.331%,91.25% 67.935%,31.261% 56.433%);background:linear-gradient(150deg,rgba(255,255,255,.2) 38%,rgba(255,255,255,0) 58%),linear-gradient(98.8deg,#05070a 0 40.7%,#f7fafc 40.7% 48%,#e11d24 48% 55.5%,#18b84a 55.5% 63.4%,#1b47e0 63.4% 71.5%,#838a93 71.5% 80%,#05070a 80%,#f7fafc 88.8%)}
.dp__lens{position:absolute;left:41%;top:28%;width:25%;aspect-ratio:1;border-radius:50%;border:clamp(5px,1.1cqw,11px) solid #dfe6ee;box-shadow:inset 0 0 0 2px #8494a9,inset 0 10px 22px rgba(10,24,52,.35),0 0 0 2px #7d8ca2,0 18px 26px rgba(0,0,0,.5);background:radial-gradient(circle at 32% 26%,rgba(255,255,255,.95),rgba(255,255,255,0) 46%),linear-gradient(#0a0e14,#0a0e14) 58% 60%/14.5% 14.5% no-repeat,linear-gradient(#cdd8e4 0 0) 0 0/16.66% 2px repeat,repeating-linear-gradient(90deg,#c3cfdc 0 1px,transparent 1px 16.66%),repeating-linear-gradient(0deg,#c3cfdc 0 1px,transparent 1px 16.66%),#fbfdff}
.dp__lens::after{content:"";position:absolute;left:92%;top:86%;width:26%;height:74%;border-radius:40px;background:linear-gradient(90deg,#1c2a40,#5a6c86 45%,#1c2a40);transform-origin:50% 0;transform:rotate(-43deg);z-index:-1;box-shadow:0 14px 18px rgba(0,0,0,.4)}.dp__lens>i{display:none}
.dp__step{margin:0 0 .5rem;color:var(--i);font-weight:600;font-size:1rem}
.dpt-full{position:fixed;inset:0;z-index:2147483000;cursor:pointer}.dpt-full[hidden]{display:none!important}.dpt-full:focus{outline:none}
.dpt-hint{position:absolute;left:50%;bottom:18px;transform:translateX(-50%);margin:0;padding:.7rem 1.2rem;border-radius:14px;background:rgba(8,18,40,.9);color:#fff;font:600 1.05rem/1.35 var(--font-body);width:max-content;max-width:calc(100% - 32px);text-align:center;transition:opacity .5s}.dpt-hint.gone{opacity:0}
@container (max-width:760px){.dp{grid-template-columns:minmax(0,1fr)}.dp__pic{width:min(100%,430px);margin-inline:auto;order:2}}
@media (prefers-reduced-motion:reduce){.dpt-hint{transition:none}}
</style>'''

_DP_JS = r'''<script>(function(){var F=document.getElementById("dpt-full"),H=document.getElementById("dpt-hint");if(!F||!document.body)return;document.body.appendChild(F);function $(i){return document.getElementById(i)}
var C=[["#000","Black: look for bright dots, and light leaking in at the edges"],["#fff","White: look for black or coloured dots"],["#f00","Red: look for dots of another colour"],["#0f0","Green: look for dots of another colour"],["#00f","Blue: look for dots of another colour"],["#808080","Grey: look for patches that are lighter or darker"],["linear-gradient(90deg,#000,#fff)","Black to white: look for stripes instead of a smooth fade"]],i=0,seen=0,ht;
function show(){F.style.background=C[i][0];seen=Math.max(seen,i+1);H.textContent=(i+1)+" of "+C.length+" \u00b7 "+C[i][1]+(i===C.length-1?" \u00b7 tap to finish":i===0?" \u00b7 tap for the next":"");H.classList.remove("gone");clearTimeout(ht);ht=setTimeout(function(){H.classList.add("gone")},3500)}
function fsEl(){return document.fullscreenElement||document.webkitFullscreenElement||null}
function open(){i=0;seen=0;F.hidden=false;document.documentElement.style.overflow="hidden";var r=F.requestFullscreen||F.webkitRequestFullscreen;if(r){try{var p=r.call(F);if(p&&p.then)p.then(null,function(){})}catch(e){}}show();try{F.focus()}catch(e){}}
function close(){if(fsEl()){var x=document.exitFullscreen||document.webkitExitFullscreen;try{if(x)x.call(document)}catch(e){}}F.hidden=true;document.documentElement.style.overflow="";if(seen>1)question()}
function next(d){i+=d;if(i>=C.length){close();return}if(i<0)i=0;show()}
var was=false;function fsc(){var on=!!fsEl();if(was&&!on&&!F.hidden)close();was=on}document.addEventListener("fullscreenchange",fsc);document.addEventListener("webkitfullscreenchange",fsc);
F.addEventListener("click",function(){next(1)});
document.addEventListener("keydown",function(e){if(F.hidden)return;var k=e.key;if(k==="Escape"){close();return}
if(k===" "||k==="ArrowRight"||k==="ArrowDown"||k==="Enter"){e.preventDefault();next(1)}else if(k==="ArrowLeft"||k==="ArrowUp"){e.preventDefault();next(-1)}});
var R={ok:["Your screen looks healthy","No dots, no patches, no lines. If it\u2019s a new screen, keep the receipt and check again after a week or two.",["Next, see whether it\u2019s <a href=\"/refresh-rate-test/\">running at its full speed</a>."]],
black:["That\u2019s a dead pixel","A dot that stays black on every colour has stopped working. It won\u2019t spread, but it usually can\u2019t be brought back.",["<b>Wipe it gently first,</b> in case it\u2019s dust.","<b>Bought in the last 30 days?</b> Speak to the shop straight away. Many makers allow a dot or two, so ask what their rule is.","<b>Several, or they\u2019re growing?</b> The screen is failing. On a laptop we can fit a new one, with the price agreed first."]],
colour:["That\u2019s a stuck pixel","A dot that stays red, green, blue or white is stuck, not dead.",["<b>Give it a few days.</b> Stuck pixels sometimes clear by themselves with normal use.","<b>Don\u2019t press on it,</b> and don\u2019t use a \u201cpixel fixer\u201d that flashes quickly. Pressing can damage the screen.","<b>Bought in the last 30 days?</b> Speak to the shop straight away."]],
edge:["That\u2019s light leaking in","It\u2019s called backlight bleed, and it shows most on black in a dark room.",["<b>A little is normal</b> on many screens, and won\u2019t get worse.","<b>Large bright patches aren\u2019t.</b> If the screen is new, send it back.","<b>Turn the brightness down</b> in the evening and you\u2019ll notice it far less."]],
stripe:["Stripes or patches","Stripes in the fade are often a setting or a cable. Patches on grey are usually the screen itself.",["<b>Try another cable or socket</b> on a separate monitor.","<b>Check it\u2019s at its own best resolution:</b> Settings, System, Display, the one marked Recommended.","<b>Dark or light patches on a laptop</b> usually mean a worn screen. We can fit a new one."]],
line:["A line usually means a fault","A line from top to bottom or side to side is the screen\u2019s cable coming loose, or the screen itself failing.",["<b>Laptop:</b> open and close the lid gently. If the line changes, it\u2019s probably the cable.","<b>Separate monitor:</b> try it on another computer. If the line follows it, the monitor is the fault.","<b>Back up your files now</b> if it\u2019s a laptop, while you can still see them."]]};
function answers(l){var a=$("dpt-ans");a.innerHTML="";l.forEach(function(x){var b=document.createElement("button");b.type="button";b.className="tp__btn"+(x[2]?" tp__btn--w":"")+(x[3]?" is-wide":"");b.setAttribute("data-a",x[0]);b.textContent=x[1];a.appendChild(b)})}
function question(){$("dpt-step").textContent="Your answer";$("dpt-h").textContent="What did you see?";$("dpt-p").textContent="Pick the closest. You can run it again if you\u2019re not sure.";$("dpt-under").hidden=true;
answers([["ok","Nothing, all clear",1,1],["black","A black dot"],["colour","A bright or coloured dot"],["edge","Light at the edges"],["stripe","Stripes or patches"],["line","A line across it"],["go","Not sure, run it again"]]);try{$("dpt").scrollIntoView({block:"nearest"});$("dpt-ans").firstChild.focus({preventScroll:true})}catch(e){}window.ttToolDone&&window.ttToolDone("dead-pixel-test")}
$("dpt-ans").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var a=b.getAttribute("data-a");if(a==="go"){open();return}if(a==="back"){question();return}var r=R[a];
$("dpt-step").textContent="Your result";$("dpt-h").textContent=r[0];$("dpt-p").textContent=r[1];answers([["go","Run it again",1],["back","Change my answer"]]);
$("dpt-res").innerHTML="<h3>"+(a==="ok"?"While you\u2019re here":"What to do")+"</h3><ul>"+r[2].map(function(x){return"<li>"+x+"</li>"}).join("")+"</ul>"+(a==="ok"?"":"<p><a href=\"#s2\">What each fault looks like</a></p>");
var q=$("dpt-ask");q.hidden=a==="ok";if(a!=="ok"&&window.ttAskResult)window.ttAskResult("dpt-ask","Screen test: "+{black:"a black dot (dead pixel)",colour:"a bright or coloured dot (stuck pixel)",edge:"light at the edges",stripe:"stripes or patches",line:"a line across the screen"}[a]+".",r[0]);$("dpt-under").hidden=false});
})();</script>'''


def dead_pixel():
    ask = tool_ask.box('dpt-ask', 'Screen test', 'Want it looked at? Send us the result',
                       'We&rsquo;ll tell you whether it&rsquo;s the screen, the cable or a setting, and what a new screen would cost, before you decide.',
                       ask='What make of laptop or monitor is it?', hidden=True)
    return _DP_CSS + _DP_HTML.replace('__ASK__', ask) + _DP_JS


# ================================================================ refresh rate
# The browser draws once per refresh (requestAnimationFrame), so the median gap between frames over ~2.5 s gives the Hz of the
# screen the window is on. Steadiness = share of gaps within 15% of the median. The top car moves on every refresh, the bottom
# one on every other (what half the Hz looks like). Reduced motion: the cars wait until asked.
def _hz_dial():
    def pt(r, d):
        a = math.radians(d); return 200 + r * math.cos(a), 200 + r * math.sin(a)

    def ang(hz):
        return 135 + 270 * hz / 240.0
    arc = lambda r, a, b: 'M%.2f %.2fA%g %g 0 %d 1 %.2f %.2f' % (*pt(r, ang(a)), r, r, 1 if ang(b) - ang(a) > 180 else 0, *pt(r, ang(b)))
    mn, mj, lb = [], [], []
    for hz in range(0, 241, 10):
        big = hz % 60 == 0
        (x0, y0), (x1, y1) = pt(151, ang(hz)), pt(134 if big else 143, ang(hz))
        (mj if big else mn).append('M%.1f %.1fL%.1f %.1f' % (x0, y0, x1, y1))
        if big:
            x, y = pt(113, ang(hz)); lb.append('<text x="%.1f" y="%.1f">%d</text>' % (x, y + 6, hz))
    return ('<svg class="rr__svg" viewBox="0 0 400 400" aria-hidden="true"><defs><linearGradient id="rrg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2f8dff"/><stop offset="1" stop-color="#6be3ff"/></linearGradient></defs>'
            f'<path d="{arc(168, 0, 240)}" class="rr__track"/><path d="{arc(168, 0, 240)}" class="rr__val" id="rrt-ring" pathLength="100"/>'
            f'<path d="{"".join(mn)}" class="rr__tk"/><path d="{"".join(mj)}" class="rr__tk rr__tk--b"/><g class="rr__lb">{"".join(lb)}</g></svg>')


def _car(c1, c2, n):
    return (f'<svg viewBox="0 0 120 40"><defs><linearGradient id="rrc{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<path d="M5 29c0-8 5-10 18-12L39 7.500C43 5 47 4 53 4h20c8 0 14 4 22 11 13 1 20 4 20 12v3c0 2-1 3-3 3H8c-2 0-3-1-3-3z" fill="url(#rrc{n})"/><path d="M41 15.500l9-6c2-1.500 4-2 7-2h7v8zM68 7.500h5c6 0 10 3 15 8H68z" fill="#d9f0ff" opacity=".92"/>'
            '<path d="M7 24h5M108 23h6" stroke="#fff6cf" stroke-width="3" stroke-linecap="round"/><g fill="#0a0f18"><circle cx="30" cy="32" r="7.500"/><circle cx="91" cy="32" r="7.500"/></g><g fill="#c5d0de"><circle cx="30" cy="32" r="3.600"/><circle cx="91" cy="32" r="3.600"/></g></svg>')


_RR_HTML = r'''<div class="tp-wrap">
<div class="tp mt rr" id="rrt">
  <div class="rr__dial">__DIAL__<p class="rr__num"><b id="rrt-hz">&ndash;</b><span>Hz</span></p></div>
  <div class="rr__txt"><h2 class="mt__h" id="rrt-h">Measuring your screen&hellip;</h2><p class="mt__p" id="rrt-msg" role="status">It takes about three seconds. Keep this window in view.</p>
    <div class="mt__ans"><button type="button" class="tp__btn tp__btn--w" id="rrt-go">Measure again</button><button type="button" class="tp__btn" id="rrt-slow" hidden>It should be faster</button></div>
    <p class="mt__fine">Two screens? Drag this window to the other one and measure again. Nothing is sent anywhere.</p></div>
  <div class="rr__lanes" id="rrt-lanes"><p class="rr__lab"><b>Every refresh:</b> your screen at full speed</p><div class="rr__lane" aria-hidden="true"><span class="rr__car" id="rrt-a">__CAR1__</span></div>
    <p class="rr__lab"><b>Every other refresh:</b> what half the speed looks like</p><div class="rr__lane" aria-hidden="true"><span class="rr__car" id="rrt-b">__CAR2__</span></div>
    <button type="button" class="tp__btn rr__stop" id="rrt-stop">Stop the cars</button></div>
</div>
<div class="tp-under" id="rrt-under" hidden><div class="tp-card" id="rrt-res" tabindex="-1"><h3>Getting it up to speed</h3><ul>
<li><b>Choose the higher rate in Windows:</b> Settings, System, Display, Advanced display, then Choose a refresh rate. Pick the highest number.</li>
<li><b>Use the right cable and socket:</b> DisplayPort, or the HDMI cable that came with the monitor, plugged into the graphics card, not the motherboard.</li>
<li><b>On a laptop,</b> plug the charger in and switch off battery saver.</li></ul><p>Then measure again. Every step in detail: <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a>.</p></div>__ASK__</div>
</div>'''

_RR_CSS = r'''<style data-no-theme>
.rr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:1.2rem clamp(1.4rem,4cqw,3.4rem);align-items:center}
.rr__dial{position:relative;width:min(100%,360px);aspect-ratio:1;margin:0 auto -8%}.rr__svg{position:absolute;inset:0;width:100%;height:100%}
.rr__track,.rr__val{fill:none;stroke-width:20;stroke-linecap:round}.rr__track{stroke:rgba(150,195,255,.16)}.rr__val{stroke:url(#rrg);stroke-dasharray:0 200;transition:stroke-dasharray 1s cubic-bezier(.2,.8,.2,1);filter:drop-shadow(0 0 10px rgba(80,180,255,.6))}
.rr__tk{stroke:rgba(190,220,255,.42);stroke-width:2}.rr__tk--b{stroke:#d9ebff;stroke-width:3}.rr__lb text{fill:#d5e4f8;font:600 17px var(--font-body);text-anchor:middle}
.rr__num{position:absolute;inset:0;margin:0;display:grid;place-content:center;justify-items:center;color:#fff}.rr__num b{font:600 clamp(3rem,8.4cqw,5rem)/1 var(--font-display);letter-spacing:-.03em;font-variant-numeric:tabular-nums}.rr__num span{color:var(--s);font-weight:700;font-size:1.3rem}
.rr__lanes{grid-column:1/-1;position:relative;padding-top:1.1rem;border-top:1px solid var(--hl)}.rr__lab{margin:.2rem 0 .5rem;color:var(--s);font-size:1.02rem}.rr__lab b{color:#fff}
.rr__lane{position:relative;height:66px;margin:0 0 .9rem;border-radius:18px;overflow:hidden;background:repeating-linear-gradient(90deg,rgba(255,255,255,.5) 0 34px,transparent 34px 78px) 0 84%/100% 3px no-repeat,linear-gradient(180deg,#1b2536,#111927);box-shadow:inset 0 2px 8px rgba(0,0,0,.6),inset 0 0 0 1px rgba(160,205,255,.14)}
.rr__car{position:absolute;left:0;top:8px;width:120px;will-change:transform}.rr__car svg{display:block;width:120px;height:40px}.rr__stop{min-height:46px;font-size:1rem}
@container (max-width:760px){.rr{grid-template-columns:minmax(0,1fr)}.rr__dial{width:min(74cqw,290px)}.rr__num b{font-size:3.4rem}}
@container (max-width:560px){.rr .mt__ans{grid-template-columns:1fr}}
</style>'''

_RR_JS = r'''<script>(function(){var R=document.getElementById("rrt");if(!R||!window.requestAnimationFrame)return;function $(i){return document.getElementById(i)}
var COMMON=[24,30,48,50,60,72,75,90,100,120,144,165,170,175,180,200,240,280,300,360,480],t=[],run=false,lastT=0,n=0,x=0,xb=0,hzNow=0,last=0,
go=!(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches);
function near(h){var b=COMMON[0];for(var i=0;i<COMMON.length;i++)if(Math.abs(COMMON[i]-h)<Math.abs(b-h))b=COMMON[i];return b}
function say(h,m){$("rrt-h").textContent=h;$("rrt-msg").textContent=m}
function finish(){run=false;var g=[];for(var i=11;i<t.length;i++)g.push(t[i]-t[i-1]);if(g.length<20){say("Couldn\u2019t measure it","Keep this window in view, then press Measure again.");return}
var s=g.slice().sort(function(a,b){return a-b}),med=s[Math.floor(s.length/2)],hz=1000/med,ok=0;for(var j=0;j<g.length;j++)if(Math.abs(g[j]-med)<med*.15)ok++;
var n2=near(hz),steady=ok/g.length>=.7;hzNow=Math.abs(n2-hz)<hz*.04?n2:Math.round(hz);$("rrt-hz").textContent=hzNow;$("rrt-ring").style.strokeDasharray=Math.min(100,hzNow/240*100)+" 200";$("rrt-slow").hidden=true;
if(!steady)say("About "+hzNow+" Hz, but it wobbled","Something is keeping the computer busy. Close other tabs and programs, then measure again.");
else if(hzNow<55){say("Slower than most screens","Your screen redraws "+hzNow+" times a second. Most run at 60 or more, so a setting or the cable is probably holding it back.");$("rrt-slow").hidden=false}
else if(hzNow<=62){say("Your screen runs at "+hzNow+" Hz","That\u2019s normal for most office monitors, TVs and everyday laptops. If yours was sold as 90, 120, 144 Hz or more, it\u2019s running slower than it can.");$("rrt-slow").hidden=false}
else if(hzNow<100)say("Your screen runs at "+hzNow+" Hz","A little smoother than the usual 60. If yours was sold as 120 Hz or more, check it\u2019s set to its full speed."),$("rrt-slow").hidden=false;
else say("Nice and smooth: "+hzNow+" Hz","That\u2019s a fast screen. Scrolling and games should look noticeably smoother than on an ordinary 60 Hz one.");
if(window.ttAskResult)window.ttAskResult("rrt-ask","Refresh rate test: the screen measured "+hzNow+" Hz and should be faster.","your screen measured "+hzNow+" Hz");window.ttToolDone&&window.ttToolDone("refresh-rate-test")}
function frame(ts){if(run){t.push(ts);if(ts-last>300)$("rrt-hz").textContent=t.length>6?Math.round(1000*(t.length-1)/(ts-t[0])):"\u2013",last=ts;if(ts-t[0]>2500)finish()}
if(go){var lane=R.querySelector(".rr__lane"),w=lane?lane.clientWidth+120:400,dt=lastT?Math.min(100,ts-lastT):16;x=(x+dt*.48)%Math.max(1,w);n++;if(n%2===0)xb=x;
$("rrt-a").style.transform="translateX("+(x-120).toFixed(1)+"px)";$("rrt-b").style.transform="translateX("+(xb-120).toFixed(1)+"px)"}lastT=ts;requestAnimationFrame(frame)}
function cars(){$("rrt-stop").textContent=go?"Stop the cars":"Start the cars"}
function start(){t=[];last=0;run=true;$("rrt-ring").style.strokeDasharray="0 200";say("Measuring your screen\u2026","It takes about three seconds. Keep this window in view.")}
$("rrt-go").addEventListener("click",start);$("rrt-stop").addEventListener("click",function(){go=!go;cars()});cars();
$("rrt-slow").addEventListener("click",function(){$("rrt-under").hidden=false;$("rrt-ask").hidden=false;try{$("rrt-under").scrollIntoView({behavior:go?"smooth":"auto",block:"start"});$("rrt-res").focus({preventScroll:true})}catch(e){}});
if(!go){$("rrt-a").style.transform=$("rrt-b").style.transform="translateX(40px)"}
document.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible"&&run)start()});setTimeout(start,600);requestAnimationFrame(frame)})();</script>'''


def refresh():
    ask = tool_ask.box('rrt-ask', 'Refresh rate test', 'Still stuck? Send us the result',
                       'We connect with your permission and set it to its full speed while you watch. If it&rsquo;s the cable or the screen, we&rsquo;ll say so.',
                       ask='What make of monitor or laptop is it?', hidden=True)
    return (_RR_CSS + _RR_HTML.replace('__DIAL__', _hz_dial()).replace('__CAR1__', _car('#7ff0b4', '#17a35c', 1)).replace('__CAR2__', _car('#ffd08a', '#e07b14', 2)).replace('__ASK__', ask) + _RR_JS)


# ================================================================ webcam, microphone and speakers
# getUserMedia + Web Audio, all on the device. One button tests the camera and the mic together, then each is judged on its
# own: blocked / not found / busy / black picture / too dark / silent / too quiet, with the fix for that fault. The speakers
# are checked by asking "did you hear it?". Nothing is recorded or sent; everything stops on leaving the page.
_VC_LV = ''.join('<i></i>' for _ in range(16))
_VC_HTML = r'''    <section class="section" aria-label="Webcam and microphone test" id="avtool">
      <div class="wrap"><div class="tp-wrap">
<div class="tp mt vc" id="av">
  <div class="vc__win">
    <div class="vc__bar"><i></i><i></i><i></i><b>Practice call</b><span id="av-clock" aria-hidden="true">00:00</span></div>
    <div class="vc__view" id="av-view"><video id="av-video" autoplay muted playsinline></video>
      <svg class="vc__who" viewBox="0 0 200 150" aria-hidden="true"><defs><linearGradient id="vcg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f7fb1"/><stop offset="1" stop-color="#24416f"/></linearGradient></defs><circle cx="100" cy="56" r="27" fill="url(#vcg)"/><path d="M44 150c2-36 26-56 56-56s54 20 56 56z" fill="url(#vcg)"/></svg>
      <button type="button" class="tp__btn tp__btn--w vc__go" id="av-go">Test my camera and mic</button>
      <span class="vc__me"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM6 11v1a6 6 0 0 0 12 0v-1M12 18v3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>You<span class="vc__lv" id="av-lv">__LV__</span></span></div>
    <div class="vc__ctl"><button type="button" class="vc__end" id="av-stop" disabled>Stop the test</button></div>
  </div>
  <div class="vc__side"><h2 class="mt__h" id="av-h">Test your webcam, mic and speakers</h2>
    <p class="mt__p" id="av-p" aria-live="polite">Your browser will ask if it can use them. Say yes: nothing is recorded, and nothing leaves your device.</p>
    <ul class="vc__l">
      <li id="av-cam"><i></i><div><b>Camera</b><span class="vc__s" id="av-cam-status">Not tested yet</span><select id="av-cam-pick" aria-label="Choose the camera" hidden></select></div></li>
      <li id="av-mic"><i></i><div><b>Microphone</b><span class="vc__s" id="av-mic-status">Not tested yet</span><select id="av-mic-pick" aria-label="Choose the microphone" hidden></select></div></li>
      <li id="av-spk"><i></i><div><b>Speakers</b><span class="vc__s" id="av-spk-status">Turn the volume to a comfortable level first</span><span class="vc__yn" id="av-spk-btns"><button type="button" data-s="play">Play a sound</button></span></div></li>
    </ul></div>
</div>
<div class="tp-under" id="av-under" hidden><div class="tp-card" id="av-res"></div>__ASK__</div>
<div class="prose toolnote" data-reveal><p><strong>Works here, but not in Teams or Zoom?</strong> Then your camera and mic are fine, and it&rsquo;s a setting: the meeting app is blocked, or it&rsquo;s using the wrong one. See <a href="/camera-or-microphone-not-working/">camera or microphone not working</a>, or we can sort it while you watch: that&rsquo;s everyday work for our <a href="/it-support-for-home-workers/">home worker support</a>.</p></div>
</div></div>'''

_VC_CSS = r'''      <style data-no-theme>
.vc{display:grid;grid-template-columns:minmax(0,1.28fr) minmax(0,1fr);gap:1.4rem clamp(1.4rem,3.6cqw,3rem);align-items:center}
.vc__win{border-radius:22px;overflow:hidden;background:#0c1320;box-shadow:0 0 0 1px rgba(170,205,255,.28),0 34px 50px -18px rgba(0,0,0,.75)}
.vc__bar{display:flex;align-items:center;gap:.45rem;padding:.7rem 1rem;background:linear-gradient(180deg,#26324a,#1a2336);color:#e8f1ff;font-size:.98rem}.vc__bar i{width:12px;height:12px;border-radius:50%;background:#ff6b5e}.vc__bar i:nth-child(2){background:#ffc14d}.vc__bar i:nth-child(3){background:#43d17a}.vc__bar b{margin-left:.6rem;font-weight:600}.vc__bar span{margin-left:auto;color:#b7c8e4;font-variant-numeric:tabular-nums}
.vc__view{position:relative;aspect-ratio:16/10;display:grid;place-items:center;overflow:hidden;background:radial-gradient(70% 90% at 50% 30%,#223a63,#0d1628 78%)}
.vc__view video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scaleX(-1);opacity:0;transition:opacity .5s}.vc__view.live video{opacity:1}
.vc__who{position:absolute;inset:auto 0 0;width:100%;height:92%;opacity:.55}.vc__view.live .vc__who,.vc__view.live .vc__go{visibility:hidden}
.vc__go{position:relative;z-index:1;min-height:60px;font-size:1.14rem;box-shadow:0 14px 34px rgba(0,0,0,.45)}
.vc__me{position:absolute;left:.8rem;bottom:.8rem;display:flex;align-items:center;gap:.5rem;padding:.4rem .8rem;border-radius:10px;background:rgba(6,14,28,.78);color:#fff;font-weight:600;font-size:.98rem}.vc__me svg{width:18px;height:18px}
.vc__lv{display:flex;align-items:center;gap:2px;height:18px;margin-left:.2rem}.vc__lv i{width:4px;height:5px;border-radius:2px;background:#5a6f92}.vc__lv i.on{height:16px;background:#46e08a}
.vc__ctl{display:flex;justify-content:center;padding:.75rem;background:linear-gradient(180deg,#161f31,#10182a)}.vc__end{min-height:46px;padding:.4rem 1.5rem;border-radius:99px;border:0;background:#d8362e;color:#fff;font:700 1rem var(--font-body);cursor:pointer}.vc__end:disabled{background:#2b3850;color:#9fb0cc;cursor:default}.vc__end:focus-visible,.vc__yn button:focus-visible,.vc__l select:focus-visible{outline:3px solid #ffd36b;outline-offset:2px}
.vc__l{list-style:none;margin:1.2rem 0 0;padding:0;display:grid;gap:.7rem}.vc__l li{display:grid;grid-template-columns:34px minmax(0,1fr);gap:.9rem;align-items:start;margin:0;padding:.95rem 1.05rem;border-radius:18px;border:1px solid var(--hl);background:rgba(160,205,255,.07)}
.vc__l li>i{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;border:2px solid #6d86ad;font:800 1.05rem/1 var(--font-body);font-style:normal}.vc__l li.ok{border-color:rgba(70,224,138,.6)}.vc__l li.ok>i{background:var(--g);border-color:var(--g);color:#04230f}.vc__l li.ok>i::before{content:"\2713"}
.vc__l li.warn{border-color:rgba(255,197,77,.6)}.vc__l li.warn>i{background:var(--a);border-color:var(--a);color:#3a2500}.vc__l li.bad{border-color:rgba(255,131,114,.7)}.vc__l li.bad>i{background:var(--p);border-color:var(--p);color:#3a0b03}.vc__l li:is(.warn,.bad)>i::before{content:"!"}
.vc__l li.wait>i{border-top-color:#fff;animation:vcs .9s linear infinite}@keyframes vcs{to{transform:rotate(360deg)}}
.vc__l b{display:block;color:#fff;font-size:1.08rem;line-height:1.3}.vc__s{display:block;margin-top:.1rem;color:var(--s);font-size:1rem;line-height:1.45}.vc__l select{width:100%;min-height:46px;margin-top:.6rem;padding:.4rem .7rem;border-radius:12px;border:1px solid rgba(160,205,255,.45);background:#0c1c3a;color:#fff;font:500 1rem var(--font-body)}.vc__l select[hidden]{display:none}
.vc__yn{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.6rem}.vc__yn button{min-height:46px;padding:.35rem 1.15rem;border-radius:99px;border:1.5px solid rgba(190,220,255,.6);background:transparent;color:#fff;font:700 1rem var(--font-body);cursor:pointer}.vc__yn button:hover{background:rgba(190,220,255,.16)}
.tp-wrap>.toolnote{margin:1.6rem 0 0;max-width:62rem;padding:0}
@container (max-width:860px){.vc{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.vc__view video{transition:none}.vc__l li.wait>i{animation:none}}
      </style>'''

_VC_JS = r'''      <script>(function(){var R=document.getElementById("av");if(!R)return;function $(i){return document.getElementById(i)}
var cam=null,mic=null,ac=null,an=null,buf,raf=0,t0=0,tick=0,maxv=0,loud=0,micAt=0,dark=0,spk="",S={cam:"",mic:""},FX={},V=$("av-video"),bars=$("av-lv").children,cv=document.createElement("canvas");cv.width=48;cv.height=30;
var md=navigator.mediaDevices,FIX={
blocked:"<b>Your browser is blocking it.</b> Click the small icon at the left of the web address, switch Camera and Microphone on, then test again.",
win:"<b>Windows can block it too.</b> Settings, Privacy &amp; security, then Camera or Microphone: switch it on for desktop apps.",
nocam:"<b>No camera found.</b> Unplug it and try another USB socket. On a laptop, look for a camera switch on the side, or a camera key on the top row.",
nomic:"<b>No microphone found.</b> Plug the headset in again, or try another socket. A desktop PC often has no microphone at all until you add one.",
busy:"<b>Something else is using it.</b> Close Teams, Zoom, Skype and other browser tabs, then test again.",
black:"<b>The picture is black.</b> Slide the cover off the lens, or press the camera key on the keyboard. Some laptops have both.",
silent:"<b>We can\u2019t hear you.</b> Check the mute switch or key, then Settings, System, Sound, Input: choose the right microphone and turn it up.",
quiet:"<b>You\u2019re very quiet.</b> Move closer, or turn the input volume up: Settings, System, Sound, then Input.",
nosound:"<b>No sound?</b> Press Windows and A together and check the slider, then follow <a href=\"/no-sound-on-computer/\">no sound on your computer</a>.",
other:"<b>It wouldn\u2019t start.</b> Restart the computer, or try the page in Chrome or Edge."};
function set(k,c,t,f){var l=$("av-"+k);l.className=c;$("av-"+k+"-status").textContent=t;S[k]=c;FX[k]=f||[];sum()}
function err(k,e){var n=e&&e.name||"",c=k==="cam";if(n==="NotAllowedError"||n==="PermissionDeniedError"||n==="SecurityError")set(k,"bad","Blocked: not allowed to use it",["blocked","win"]);
else if(n==="NotFoundError"||n==="DevicesNotFoundError"||n==="OverconstrainedError")set(k,"bad",c?"No camera found":"No microphone found",[c?"nocam":"nomic","win"]);
else if(n==="NotReadableError"||n==="TrackStartError"||n==="AbortError")set(k,"bad","Busy: something else is using it",["busy","win"]);else set(k,"bad","It wouldn\u2019t start",["other"])}
function sum(){var bad=[],known=/ok|warn|bad/;["cam","mic","spk"].forEach(function(k){(FX[k]||[]).forEach(function(f){if(bad.indexOf(f)<0)bad.push(f)})});
if(known.test(S.cam)&&known.test(S.mic)){if(!bad.length){$("av-h").textContent=spk==="yes"?"You\u2019re ready for your call":"Your camera and mic work";$("av-p").textContent=spk==="yes"?"Camera, microphone and speakers all work. Close this page before you join, so the call can use them.":"Now play a sound to check the speakers, and you\u2019re ready."}
else{$("av-h").textContent=bad.length>1?"Let\u2019s sort that out":"One thing to sort out";$("av-p").textContent="What to do is just below. Then press Stop and test again."}}
var u=$("av-under");u.hidden=!bad.length;if(bad.length){$("av-res").innerHTML="<h3>What to do</h3><ul>"+bad.map(function(b){return"<li>"+FIX[b]+"</li>"}).join("")+"</ul><p>Every step in detail: <a href=\"/camera-or-microphone-not-working/\">camera or microphone not working</a>.</p>";
var tx=function(k){return $("av-"+k+"-status").textContent};window.ttAskResult&&window.ttAskResult("av-ask","Camera and mic test. Camera: "+tx("cam")+". Microphone: "+tx("mic")+". Speakers: "+(spk==="yes"?"heard":spk==="no"?"not heard":"not tested")+".",[S.cam!=="ok"?"camera: "+tx("cam").toLowerCase():"",S.mic!=="ok"?"microphone: "+tx("mic").toLowerCase():"",spk==="no"?"no sound from the speakers":""].filter(Boolean).join("; "))}}
function fill(k,kind,id){if(!md.enumerateDevices)return;md.enumerateDevices().then(function(l){var s=$("av-"+k+"-pick");l=l.filter(function(d){return d.kind===kind&&d.label&&d.deviceId!=="default"&&d.deviceId!=="communications"});s.innerHTML="";l.forEach(function(d){var o=document.createElement("option");o.value=d.deviceId;o.textContent=d.label.replace(/\s*\([0-9a-f]{4}:[0-9a-f]{4}\)$/i,"");o.selected=d.deviceId===id;s.appendChild(o)});s.hidden=l.length<2},function(){})}
function stopS(s){if(s)s.getTracks().forEach(function(t){t.stop()})}
function useCam(s){stopS(cam);cam=new MediaStream(s.getVideoTracks());dark=0;V.srcObject=cam;$("av-view").classList.add("live");var t=cam.getVideoTracks()[0],g=t.getSettings?t.getSettings():{};cam.sz=g.height?(g.height>=1080?"Full HD":g.height>=720?"HD":g.width+" by "+g.height):"";set("cam","ok","Working"+(cam.sz?", "+cam.sz+" picture":""));fill("cam","videoinput",g.deviceId);t.onended=function(){set("cam","bad","It stopped: unplugged, or taken by another program",["busy","nocam"])}}
function useMic(s){stopS(mic);mic=new MediaStream(s.getAudioTracks());var C=window.AudioContext||window.webkitAudioContext;ac=ac||new C();if(ac.state==="suspended")ac.resume();an=ac.createAnalyser();an.fftSize=1024;buf=new Uint8Array(an.fftSize);ac.createMediaStreamSource(mic).connect(an);maxv=loud=0;micAt=Date.now();set("mic","wait","Say something: \u201cHello, can you hear me?\u201d");var t=mic.getAudioTracks()[0],g=t.getSettings?t.getSettings():{};fill("mic","audioinput",g.deviceId)}
function loop(){raf=requestAnimationFrame(loop);var now=Date.now(),s=Math.floor((now-t0)/1000);$("av-clock").textContent=(s<600?"0":"")+Math.floor(s/60)+":"+(s%60<10?"0":"")+s%60;
if(mic&&an){an.getByteTimeDomainData(buf);var q=0;for(var i=0;i<buf.length;i++){var v=(buf[i]-128)/128;q+=v*v}var r=Math.sqrt(q/buf.length),n=Math.min(16,Math.round(Math.sqrt(r)*34));maxv=Math.max(maxv,r);if(r>.025)loud++;for(i=0;i<16;i++)bars[i].className=i<n?"on":"";
if(S.mic!=="ok"&&loud>12)set("mic","ok","We can hear you");else if(S.mic==="wait"&&now-micAt>9000)maxv<.004?set("mic","bad","Nothing coming through",["silent","win"]):set("mic","warn","Very quiet",["quiet"])}
if(cam&&now-tick>700&&V.videoWidth){tick=now;try{var x=cv.getContext("2d",{willReadFrequently:true});x.drawImage(V,0,0,48,30);var d=x.getImageData(0,0,48,30).data,y=0;for(var j=0;j<d.length;j+=4)y+=.3*d[j]+.59*d[j+1]+.11*d[j+2];y/=1440;dark=y<9?dark+1:0;var base="Working"+(cam.sz?", "+cam.sz+" picture":"");
if(dark>3&&S.cam==="ok")set("cam","bad","On, but the picture is black",["black"]);else if(y>=12&&S.cam==="bad"&&FX.cam[0]==="black")set("cam","ok",base);else if(S.cam==="ok"){var l=$("av-cam-status"),m=base+(y<46?". A bit dark: face a window or a lamp":"");if(l.textContent!==m)l.textContent=m}}catch(e){}}}
function go(){if(!(md&&md.getUserMedia)){set("cam","bad","This browser can\u2019t test it",["other"]);set("mic","bad","This browser can\u2019t test it",["other"]);return}
$("av-h").textContent="Say yes to your browser";$("av-p").textContent="It\u2019s asking whether this page may use your camera and microphone.";set("cam","wait","Waiting for you to allow it");set("mic","wait","Waiting for you to allow it");$("av-stop").disabled=false;$("av-go").disabled=true;t0=Date.now();
var vq={width:{ideal:1280},height:{ideal:720}};function on(){cancelAnimationFrame(raf);t0=Date.now();loop();window.ttToolDone&&window.ttToolDone("webcam-mic-test")}
function say(){if(cam||mic){$("av-h").textContent="Say hello";$("av-p").textContent="The bars beside \u201cYou\u201d should jump when you speak."}sum()}
md.getUserMedia({video:vq,audio:true}).then(function(s){useCam(s);useMic(s);on();say()},function(){   // one of the two failed: find out which
md.getUserMedia({video:vq}).then(function(s){useCam(s);on()},function(e){err("cam",e)}).then(function(){return md.getUserMedia({audio:true}).then(function(s){useMic(s);on()},function(e){err("mic",e)})}).then(function(){if(!cam&&!mic){$("av-go").disabled=false;$("av-go").textContent="Test again";$("av-stop").disabled=true}else say()})})}
function stop(){cancelAnimationFrame(raf);stopS(cam);stopS(mic);cam=mic=an=null;V.srcObject=null;$("av-view").classList.remove("live");for(var i=0;i<16;i++)bars[i].className="";$("av-stop").disabled=true;$("av-go").disabled=false;$("av-go").textContent="Test again";$("av-clock").textContent="00:00"}
$("av-go").addEventListener("click",go);$("av-stop").addEventListener("click",stop);window.addEventListener("pagehide",stop);
$("av-cam-pick").addEventListener("change",function(){var id=this.value;stopS(cam);md.getUserMedia({video:{deviceId:{exact:id}}}).then(useCam,function(e){err("cam",e)})});
$("av-mic-pick").addEventListener("change",function(){var id=this.value;stopS(mic);md.getUserMedia({audio:{deviceId:{exact:id}}}).then(useMic,function(e){err("mic",e)})});
$("av-spk-btns").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var a=b.getAttribute("data-s"),B=$("av-spk-btns");
if(a==="play"){try{var C=window.AudioContext||window.webkitAudioContext;ac=ac||new C();if(ac.state==="suspended")ac.resume();[523.25,659.25,783.99].forEach(function(f,i){var o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime+.05+i*.3;o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.22,t+.03);g.gain.linearRampToValueAtTime(0,t+.28);o.connect(g);g.connect(ac.destination);o.start(t);o.stop(t+.3)});
$("av-spk-status").textContent="Three notes. Did you hear them?";B.innerHTML="<button type=\"button\" data-s=\"yes\">Yes</button><button type=\"button\" data-s=\"no\">No</button><button type=\"button\" data-s=\"play\">Play again</button>"}catch(x){set("spk","warn","This browser can\u2019t play a test sound",["nosound"])}return}
spk=a;set("spk",a==="yes"?"ok":"bad",a==="yes"?"Working":"You couldn\u2019t hear it",a==="yes"?[]:["nosound"]);B.innerHTML="<button type=\"button\" data-s=\"play\">Play again</button>"});
})();</script>
    </section>'''


def webcam():
    ask = tool_ask.box('av-ask', 'Camera and mic test', 'Call coming up? Send us the result',
                       'We connect while you watch and get your camera, sound and Teams or Zoom working. We&rsquo;ll tell you what it costs before you decide.',
                       ask='When is your call, and which app is it on?')
    return _VC_HTML.replace('__LV__', _VC_LV).replace('__ASK__', ask) + '\n' + _VC_CSS + '\n' + _VC_JS


# ================================================================ what a PC costs to run
# watts x hours x price. The answer shows on a home energy display, the kind that comes with a smart meter.
_PM_ICONS = {
    'laptop': '<path d="M5 5h14v10H5zM2.500 18.500h19"/>',
    'desk': '<path d="M3 4h12v9H3zM7 17h4M9 13v4M18 4h3.500v13H18zM19 7h1.500"/>',
    'tower': '<path d="M7 3h10v18H7z"/><circle cx="12" cy="9" r="2.600"/><circle cx="12" cy="16" r="2.600"/>',
}
_PM_KINDS = (('laptop', 'Laptop', 'email and browsing', 30), ('laptop', 'Laptop', 'working hard', 60), ('desk', 'Office PC', 'with its screen', 80),
             ('tower', 'Gaming PC', 'just browsing', 120), ('tower', 'Gaming PC', 'playing games', 380), ('tower', 'High-end PC', 'playing games', 550))
_PM_CSS = r'''<style data-no-theme>
.pm{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,1fr);gap:1.5rem clamp(1.6rem,4.4cqw,3.8rem);align-items:center}
.pm__k{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem;margin:1rem 0 0;padding:0;border:0;min-width:0}.pm__k legend{float:left;grid-column:1/-1;margin:0;padding:0}
.pm__k label{position:relative;display:grid;align-content:start;gap:.1rem;padding:.8rem .85rem;border-radius:18px;border:1.5px solid var(--hl);background:rgba(160,205,255,.07);color:var(--s);font-size:.95rem;line-height:1.3;cursor:pointer}.pm__k input{position:absolute;opacity:0;inset:0;width:100%;height:100%;margin:0;cursor:pointer}
.pm__k svg{width:28px;height:28px;fill:none;stroke:var(--i);stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}.pm__k b{color:#fff;font-size:1.05rem}.pm__k label:hover{background:rgba(160,205,255,.16)}
.pm__k label:has(:checked){background:#fff;border-color:#fff;color:#3c5273}.pm__k label:has(:checked) b{color:#0b2a55}.pm__k label:has(:checked) svg{stroke:#0b6cc4}.pm__k label:has(:focus-visible){outline:3px solid #ffd36b;outline-offset:3px}
.pm__h{display:grid;grid-template-columns:1fr auto;gap:.2rem 1rem;align-items:baseline;margin:1.2rem 0 0;color:#fff;font-weight:600;font-size:1.05rem}.pm__h output{font-size:1.25rem;font-weight:700}.pm__h input{grid-column:1/-1;width:100%;height:34px;margin:0;accent-color:#46e08a}
.pm__n{display:flex;flex-wrap:wrap;gap:.8rem 1.6rem;margin:.9rem 0 0}.pm__n label{display:flex;align-items:center;gap:.7rem;color:#fff;font-weight:600;font-size:1.02rem}.pm__n input{width:6.4rem;min-height:48px;padding:.3rem .8rem;border-radius:13px;border:1.5px solid rgba(160,205,255,.45);background:rgba(4,14,34,.6);color:#fff;font:700 1.1rem var(--font-body)}
.pm :is(.pm__h input,.pm__n input):focus-visible{outline:3px solid #ffd36b;outline-offset:3px}
.pm__dev{position:relative;width:min(100%,430px);margin:0 auto;padding:clamp(14px,3cqw,24px) clamp(14px,3cqw,24px) clamp(30px,5cqw,44px);border-radius:44px;background:linear-gradient(160deg,#fff 0,#eef2f6 45%,#c9d2dd 100%);box-shadow:inset 0 2px 0 #fff,inset 0 -6px 12px rgba(60,80,110,.28),0 0 0 1px #9aa8ba,0 44px 50px -20px rgba(0,0,0,.75)}
.pm__dev::before{content:"";position:absolute;left:18%;right:18%;bottom:-16px;height:26px;z-index:-1;border-radius:0 0 30px 30px;background:linear-gradient(180deg,#8f9caf,#5d6a7e)}
.pm__scr{position:relative;overflow:hidden;border-radius:26px;padding:clamp(1.1rem,3.4cqw,1.7rem);background:linear-gradient(160deg,#10202e,#071019);box-shadow:inset 0 0 0 2px #000,inset 0 8px 26px rgba(0,0,0,.8);color:#cfe9f6;text-align:center}
.pm__scr::after{content:"";position:absolute;inset:0;background:linear-gradient(140deg,rgba(255,255,255,.16) 0,rgba(255,255,255,.03) 34%,transparent 35%);pointer-events:none}
.pm__scr p{margin:0;font-size:1.02rem}.pm__yr{display:block;margin:.1rem 0 .15rem;color:#fff;font:600 clamp(3.4rem,11cqw,5.4rem)/1 var(--font-display);letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.pm__row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.4rem;margin:1rem 0 0;padding:.9rem 0 0;border-top:1px solid rgba(160,215,255,.22);color:#a9c9dc;font-size:.98rem}.pm__row b{display:block;color:#fff;font-size:1.35rem;font-variant-numeric:tabular-nums}
.pm__led{display:flex;gap:6px;margin:1.1rem 4px 0}.pm__led i{flex:1;height:10px;border-radius:9px;background:#b9c4d1;box-shadow:inset 0 1px 2px rgba(40,60,90,.35)}.pm__led i.on{background:var(--c);box-shadow:0 0 12px var(--c)}
.pm__tip{margin:1.9rem auto 0;max-width:27rem;text-align:center;color:#fff;font-size:1.08rem;line-height:1.45}
.pm__fine{grid-column:1/-1}
@container (max-width:860px){.pm{grid-template-columns:minmax(0,1fr)}.pm__dev{width:min(100%,400px)}}
@container (max-width:560px){.pm__k{grid-template-columns:1fr 1fr}.pm__h{grid-template-columns:1fr}}
</style>'''
_PM_JS = r'''<script>(function(){var P=document.getElementById("pcc");if(!P)return;function $(i){return document.getElementById(i)}var w=$("pcc-w"),h=$("pcc-h"),p=$("pcc-p"),ks=P.querySelectorAll("[name=pcc-kind]"),led=$("pcc-led").children;
function m(x){if(!isFinite(x)||x<0)return"\u2013";if(x<100)return x.toFixed(1)+"p";var l=x/100;return"\u00a3"+(l<10?l.toFixed(2):Math.round(l).toLocaleString("en-GB"))}
function go(){var W=+w.value,H=+h.value,hr=W/1000*(+p.value),day=hr*H,yr=day*365;$("pcc-ho").textContent=H===24?"24 hours, day and night":H+(H===1?" hour":" hours");$("pcc-hr").textContent=m(hr);$("pcc-day").textContent=m(day);$("pcc-mo").textContent=m(yr/12);$("pcc-yr").textContent=m(yr);
var l=yr/100,n=!isFinite(l)?0:Math.max(1,Math.min(10,Math.ceil(l/25)));for(var i=0;i<10;i++){led[i].className=i<n?"on":"";led[i].style.setProperty("--c",i<4?"#2fd07a":i<7?"#ffb52e":"#ff5a4a")}
$("pcc-tip").textContent=H>=24?"Switched off for 8 hours overnight, you\u2019d save about "+m(hr*8*365)+" a year.":H>=2?"Each hour less a day saves about "+m(hr*365)+" a year. Left on day and night, it would cost "+m(hr*24*365)+".":"Left on day and night instead, it would cost "+m(hr*24*365)+" a year."}
for(var i=0;i<ks.length;i++)ks[i].addEventListener("change",function(){w.value=this.value;go()});
[w,h,p].forEach(function(x){x.addEventListener("input",function(){if(x===w)for(var i=0;i<ks.length;i++)ks[i].checked=ks[i].value===w.value;go()});x.addEventListener("change",function(){window.ttToolDone&&window.ttToolDone("how-much-does-it-cost-to-run-a-pc-uk")})});go()})();</script>'''


def pc_cost(price, frm, src):
    kinds = ''.join(f'<label><input type="radio" name="pcc-kind" value="{w}"{" checked" if w == 80 else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{_PM_ICONS[i]}</svg><b>{a}</b><span>{b}, about {w}&nbsp;W</span></label>'
                    for i, a, b, w in _PM_KINDS)
    return (_PM_CSS + '<div class="tp-wrap"><div class="tp mt pm" id="pcc"><div><h2 class="mt__h">What kind of computer is it?</h2>'
            f'<fieldset class="pm__k"><legend class="sr-only">Kind of computer</legend>{kinds}</fieldset>'
            '<label class="pm__h"><span>How long is it on each day?</span><output id="pcc-ho" for="pcc-h">8 hours</output><input id="pcc-h" type="range" min="0.5" max="24" step="0.5" value="8"></label>'
            '<div class="pm__n"><label>Watts <input id="pcc-w" type="number" min="1" max="3000" step="1" value="80" inputmode="numeric"></label>'
            f'<label>Price a unit, in pence <input id="pcc-p" type="number" min="1" max="100" step="0.01" value="{price}" inputmode="decimal"></label></div></div>'
            '<div><div class="pm__dev"><div class="pm__scr" aria-live="polite"><p>It costs about</p><b class="pm__yr" id="pcc-yr">&ndash;</b><p>a year</p>'
            '<div class="pm__row"><span><b id="pcc-hr">&ndash;</b>an hour</span><span><b id="pcc-day">&ndash;</b>a day</span><span><b id="pcc-mo">&ndash;</b>a month</span></div></div>'
            '<div class="pm__led" id="pcc-led" aria-hidden="true">' + '<i></i>' * 10 + '</div></div><p class="pm__tip" id="pcc-tip"></p></div>'
            f'<p class="mt__fine pm__fine">The price filled in is the price cap for {frm} ({src}, Direct Debit, average across Great Britain). Your bill shows your own. '
            'The standing charge isn&rsquo;t included: you pay that whether the PC is on or not. Nothing you type leaves this page.</p></div></div>' + _PM_JS)


# ================================================================ domain expiry (RDAP through /api/domain-check.php)
_DX_HTML = r'''    <section class="section" aria-label="Domain expiry checker" id="dxtool">
      <div class="wrap"><div class="tp-wrap">
<div class="tp mt dx" id="dx">
  <form class="dx__win" id="dx-form" novalidate><div class="dx__bar"><i></i><i></i><i></i><label class="dx__addr"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>
    <input type="text" id="dx-domain" inputmode="url" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="yourbusiness.co.uk" aria-label="Web address to check"></label><button type="submit" class="tp__btn tp__btn--w" id="dx-go">Check it</button></div>
    <div class="dx__page"><div class="dx__cal" id="dx-cal" aria-hidden="true"><b id="dx-m">RENEW BY</b><strong id="dx-d">?</strong><span id="dx-y">day, month, year</span></div>
      <div class="dx__say" aria-live="polite"><h2 class="mt__h" id="dx-h">When does your domain run out?</h2><p class="mt__p" id="dx-p">Type the web address and press Check it. The date comes straight from the official registry.</p><dl id="dx-rows"></dl></div></div></form>
  <p class="mt__fine">Free, with no sign-up. It works for any address: yours, or one you&rsquo;re thinking of buying.</p>
</div>
<div class="tp-under" id="dx-under" hidden><div class="tp-card"><h3>Never lose it by accident</h3><ul><li><b>Switch on auto-renew</b> with the company it&rsquo;s registered with.</li><li><b>Check the card on file</b> hasn&rsquo;t expired. That&rsquo;s the usual reason a renewal fails.</li><li><b>Check the account&rsquo;s email address</b> is one you still read, so you see the reminders.</li></ul><p>Registered with a company you don&rsquo;t recognise? <a href="/website-held-hostage/">How to get your own domain back</a>.</p></div>__ASK__</div>
</div></div>'''
_DX_CSS = r'''      <style data-no-theme>
.dx__win{margin:0;border-radius:24px;overflow:hidden;background:linear-gradient(180deg,#fdfefe,#eaf0f6);box-shadow:0 0 0 1px rgba(255,255,255,.7),0 36px 50px -20px rgba(0,0,0,.7)}
.dx__bar{display:flex;align-items:center;gap:.55rem;padding:.85rem 1rem;background:linear-gradient(180deg,#e3e9f0,#cdd6e1);border-bottom:1px solid #b2bfce}.dx__bar i{flex:none;width:13px;height:13px;border-radius:50%;background:#ff6b5e;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12)}.dx__bar i:nth-child(2){background:#ffbf47}.dx__bar i:nth-child(3){background:#3ecb72}
.dx__addr{flex:1;min-width:0;display:flex;align-items:center;gap:.6rem;margin-left:.5rem;padding:0 1.1rem;border-radius:99px;background:#fff;box-shadow:inset 0 0 0 1.5px #a9b8ca,inset 0 2px 5px rgba(40,60,90,.14)}.dx__addr:focus-within{box-shadow:inset 0 0 0 2.5px #0b6cc4}.dx__addr svg{flex:none;width:24px;height:24px;fill:none;stroke:#54688a;stroke-width:1.7}
.dx__addr input{flex:1;min-width:0;min-height:56px;padding:0;border:0;background:none;color:#0d1f3c;font:600 1.2rem var(--font-body);outline:none}.dx .dx__addr input:is(:focus,:focus-visible){outline:0!important;box-shadow:none!important;border:0}.dx__addr input::placeholder{color:#64748d;opacity:1;font-weight:500}
.dx .tp__btn--w{background:#0b6cc4;border-color:#0b6cc4;color:#fff;min-height:56px}.dx .tp__btn--w:hover{background:#095aa3}.dx .tp__btn--w:disabled{opacity:.7;cursor:default}
.dx__page{display:grid;grid-template-columns:auto minmax(0,1fr);gap:1.4rem clamp(1.4rem,4cqw,3rem);align-items:center;padding:clamp(1.4rem,4cqw,2.8rem)}
.dx__cal{--c:#5b6f8f;position:relative;width:clamp(150px,20cqw,214px);padding-bottom:1rem;border-radius:18px;background:linear-gradient(180deg,#fff,#f0f4f8);text-align:center;color:#101c33;box-shadow:0 0 0 1px #cdd7e3,0 4px 0 -1px #e4eaf1,0 5px 0 0 #c4cfdc,0 9px 0 -1px #e4eaf1,0 10px 0 0 #c4cfdc,0 26px 26px -10px rgba(20,40,80,.4)}
.dx__cal::before,.dx__cal::after{content:"";position:absolute;top:-13px;width:12px;height:30px;border-radius:8px;background:linear-gradient(90deg,#8492a6,#f4f7fa 45%,#6d7c92);box-shadow:0 2px 3px rgba(0,0,0,.3);left:24%}.dx__cal::after{left:auto;right:24%}
.dx__cal b{display:block;padding:1.35rem .4rem .6rem;border-radius:18px 18px 0 0;background:var(--c);color:#fff;font-size:1.05rem;letter-spacing:.06em}.dx__cal strong{display:block;font:600 clamp(4rem,9.5cqw,6.2rem)/1.12 var(--font-display);letter-spacing:-.04em}.dx__cal span{color:#51627e;font-size:1.05rem;font-weight:600}
.dx__cal.good{--c:#0b7a43}.dx__cal.avg{--c:#a85b00}.dx__cal.poor{--c:#c22a20}.dx__cal.turn{animation:dxt .5s ease}@keyframes dxt{from{transform:perspective(700px) rotateX(-70deg);transform-origin:50% 0;opacity:.2}}
.dx__say .mt__h{color:#0d1f3c}.dx__say .mt__p{color:#3e5170;font-size:1.1rem}.dx__say dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:.35rem 1.1rem;margin:1rem 0 0;color:#3e5170;font-size:1.02rem}.dx__say dl:empty{display:none}.dx__say dt{color:#0d1f3c;font-weight:700}.dx__say dd{margin:0;overflow-wrap:anywhere}
@container (max-width:760px){.dx__bar{flex-wrap:wrap}.dx__bar i{display:none}.dx__addr{flex:1 1 100%;margin:0}.dx__bar .tp__btn{flex:1 1 100%}.dx__page{grid-template-columns:minmax(0,1fr);justify-items:center;text-align:center}.dx__say dl{text-align:left}}
@media (prefers-reduced-motion:reduce){.dx__cal.turn{animation:none}}
      </style>'''
_DX_JS = r'''      <script>(function(){var F=document.getElementById("dx-form");if(!F)return;function $(i){return document.getElementById(i)}var I=$("dx-domain"),B=$("dx-go"),C=$("dx-cal"),busy=false;
var ST={"client transfer prohibited":"locked, so nobody can move it away","clienttransferprohibited":"locked, so nobody can move it away","active":"active","registered until expiry date":"registered","server hold":"on hold","serverhold":"on hold","client hold":"on hold","clienthold":"on hold","pending delete":"about to be deleted","redemption period":"expired, but can still be rescued"};
function cal(c,m,d,y){C.className="dx__cal "+c;$("dx-m").textContent=m;$("dx-d").textContent=d;$("dx-y").textContent=y;void C.offsetWidth;C.classList.add("turn")}
function say(h,p){$("dx-h").textContent=h;$("dx-p").textContent=p}
function row(k,v){if(!v)return;var a=document.createElement("dt"),b=document.createElement("dd");a.textContent=k;b.textContent=v;$("dx-rows").appendChild(a);$("dx-rows").appendChild(b)}
function no(h,p){cal("","NO DATE","?","");say(h,p);$("dx-under").hidden=true}
F.addEventListener("submit",function(e){e.preventDefault();var v=I.value.trim();if(!v||busy){I.focus();return}busy=true;B.disabled=true;B.textContent="Checking\u2026";$("dx-rows").textContent="";say("Asking the registry\u2026","It usually takes a few seconds.");
fetch("/api/domain-check.php?domain="+encodeURIComponent(v),{cache:"no-store"}).then(function(r){return r.json()}).then(function(j){
if(!j||!j.ok){var k=j&&j.error;k==="bad-domain"?no("That doesn\u2019t look right","Type just the web address, such as yourbusiness.co.uk."):k==="not-found"?no("No record of that one","Check the spelling. If it\u2019s right, nobody has registered it, or its registry doesn\u2019t publish its records."):k==="rate"?no("It\u2019s busy right now","Try again in a minute."):no("That didn\u2019t work","Something went wrong at our end. Please try again.");return}
var d=j.daysLeft,x=(j.expires||"").split(" "),c="good",h,t;
if(d==null){c="";h="It\u2019s registered";t="This registry doesn\u2019t publish the renewal date, so ask "+(j.registrar||"the company it\u2019s registered with")+"."}
else if(d<0){c="poor";h="It has run out";t="If it\u2019s yours, ring the company it\u2019s registered with today. There\u2019s often a short time when you can still save it."}
else if(d<30){c="poor";h=d===0?"It runs out today":"Only "+d+(d===1?" day left":" days left");t="Renew it now. If it lapses, the website and every email address on it stop working."}
else if(d<60){c="avg";h=d+" days left";t="It\u2019s coming up. Take two minutes to check auto-renew is on and the card on file is still good."}
else{h="Safe for "+(d>730?Math.floor(d/365)+" years":d+" days");t="Nothing to do for now, as long as auto-renew is on and the card on file is up to date."}
x.length===3?cal(c,x[1].toUpperCase(),x[0],x[2]):cal("","NO DATE","\u2013","not published");say(h,t);row("Address",j.domain);row("Registered with",j.registrar);row("First registered",j.created);
var s=[];(j.statuses||[]).forEach(function(q){var z=ST[String(q).toLowerCase()];if(z&&s.indexOf(z)<0)s.push(z)});row("Status",s.join(", "));
window.ttAskResult&&window.ttAskResult("dx-ask","Domain check: "+j.domain+(j.expires?" runs out on "+j.expires+" ("+d+" days)":" is registered, no date published")+(j.registrar?", registered with "+j.registrar:"")+".",j.domain+(j.expires?", renewal "+j.expires:""));$("dx-under").hidden=false;window.ttToolDone&&window.ttToolDone("domain-expiry-checker")
},function(){no("That didn\u2019t work","We couldn\u2019t run the check just now. Please try again.")}).then(function(){busy=false;B.disabled=false;B.textContent="Check it"})})})();</script>
    </section>'''


def domain():
    ask = tool_ask.box('dx-ask', 'Domain expiry check', 'Want it looked after for you?',
                       'We look after web addresses, renewals and email settings for businesses, and we can untangle one that&rsquo;s registered with a company you&rsquo;ve lost track of.',
                       ask='What would you like us to do?')
    return _DX_HTML.replace('__ASK__', ask) + '\n' + _DX_CSS + '\n' + _DX_JS
