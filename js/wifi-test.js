/* wifi-test.js - the WiFi Signal Test on /wifi-signal-test/ (what you see is wifi_panel.py).
   Two parts. 1: the engine: one small request a second, scored on delay, wobble and dropouts. 2: the survey: rooms, saving,
   the full-screen room test, the report, the deal check, sites and Signal Hunter. Lived inside the page until 24 Dec 2026.
   Everything stays in THIS browser (IndexedDB) unless the visitor presses Send.
   The two parts and the house (wifi_panel.py) talk through events on document:
   wf:run, wf:reading, wf:rooms (told) and wf:testroom, wf:saveroom, wf:mode, wf:reset (asked). */
(function(){
  var PING='/api/ping.php', META='https://speed.cloudflare.com/meta', DOWN='https://speed.cloudflare.com/__down?bytes=', ARC=282.743;
  var $=function(s){return document.querySelector(s);};
  var wf=document.querySelector('.wf'), arc=$('#wf-arc'), scoreEl=$('#wf-score'), trendEl=$('#wf-trend');
  var latEl=$('#wf-lat'), jitEl=$('#wf-jit'), dropEl=$('#wf-drop'), spark=$('#wf-sparkline');
  var goBtn=$('#wf-go'), soundBtn=$('#wf-sound'), markBtn=$('#wf-mark'), hint=$('#wf-hint');
  if(!wf||!goBtn) return;
  var running=false, timer=null, samples=[], hist=[], drops=0, attempts=0, consecFail=0, dropWin=[], sound=false, actx=null, tickT=null, best=-1, shown=0, lastCat='', lastSr=0;
  var reduce=false; try{reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){}
  function med(a){ if(!a.length) return 0; var b=a.slice().sort(function(x,y){return x-y;}); return b[Math.floor(b.length/2)]; }
  // Wobble. With six readings or more, the single furthest one is left out: one freak reading is nearly always the
  // phone or computer being busy for a moment, and it used to turn a perfect room "Fair". Two or more still count, and so does any reply that never came.
  function jitter(a){ if(a.length<2) return 0;
    if(a.length>=6){ var md=med(a), far=0; for(var k=1;k<a.length;k++){ if(Math.abs(a[k]-md)>Math.abs(a[far]-md)) far=k; } if(a[far]<4000) a=a.slice(0,far).concat(a.slice(far+1)); }
    var m=a.reduce(function(s,v){return s+v;},0)/a.length, d=0;
    for(var i=0;i<a.length;i++){ d+=Math.abs(a[i]-m); } return d/a.length; }
  function scoreOf(lat,jit,dropRate){
    var L = lat<=25?100 : lat<=60?100-(lat-25)*0.85 : lat<=140?70-(lat-60)*0.55 : lat<=320?26-(lat-140)*0.13 : 3;
    var J = jit<=4?100 : jit<=14?100-(jit-4)*2.6 : jit<=40?74-(jit-14)*2.1 : 18;
    var s = L*0.55 + J*0.45 - dropRate*45;
    return Math.max(0,Math.min(100,Math.round(s)));
  }
  function colFor(s){ return s>=75?'#46e08a':(s>=45?'#ffc54d':'#ff8372'); }
  function paint(s){
    arc.style.strokeDashoffset=(ARC*(1-s/100)).toFixed(1);
    var step=(s-shown)/6;
    clearInterval(paint._t);
    paint._t=setInterval(function(){ shown+=step; if((step>=0&&shown>=s)||(step<0&&shown<=s)||reduce){ shown=s; clearInterval(paint._t); }
      scoreEl.textContent=Math.round(shown); scoreEl.style.color=colFor(s); }, 40);
  }
  function drawSpark(){
    if(!hist.length) return;
    var n=hist.length, pts=[];
    for(var i=0;i<n;i++){ var x=(i/(Math.max(n-1,1)))*300, y=54-(hist[i]/100)*50-2; pts.push(x.toFixed(1)+','+y.toFixed(1)); }
    spark.setAttribute('points', pts.join(' '));
  }
  function announce(txt){
    var sr=$('#wf-sr'); if(!sr) return;
    var now=Date.now(); if(now-lastSr<3500) return;
    lastSr=now; sr.textContent=txt;
  }
  function setTrend(s){
    if(consecFail>=2){
      trendEl.textContent='Nothing is getting through';
      trendEl.className='wf__trend down';
      if(lastCat!=='off'){ lastCat='off'; lastSr=0; }
      announce('No response. You may be offline or out of range.');
      return;
    }
    if(hist.length<6){ trendEl.textContent='Measuring\u2026'; trendEl.className='wf__trend same'; return; }
    var recent=hist.slice(-3), prior=hist.slice(-7,-3);
    var a=recent.reduce(function(x,y){return x+y;},0)/recent.length;
    var b=prior.reduce(function(x,y){return x+y;},0)/prior.length;
    var d=a-b, cat;
    if(d>=4){ trendEl.textContent='Getting stronger'; trendEl.className='wf__trend up'; cat='up'; }
    else if(d<=-4){ trendEl.textContent='Getting weaker'; trendEl.className='wf__trend down'; cat='down'; }
    else { trendEl.textContent=(s>=75?'Good here, and steady':(s>=45?'Fair here, and steady':'Weak here')); trendEl.className='wf__trend same'; cat='s'+(s>=75?'a':(s>=45?'b':'c')); }
    if(cat!==lastCat){ lastCat=cat; lastSr=0; }
    announce('Connection score '+s+' out of 100. '+trendEl.textContent+'. Latency '+latEl.textContent+' milliseconds.');
    if(s>best){ best=s; if(hist.length>4){ try{ if(navigator.vibrate) navigator.vibrate(35); }catch(e){} } }
  }
  function tickSound(s){
    if(!sound||!actx) return;
    try{
      var o=actx.createOscillator(), g=actx.createGain();
      o.frequency.value=520+s*7; g.gain.value=.05;
      o.connect(g); g.connect(actx.destination); o.start();
      g.gain.exponentialRampToValueAtTime(.0001, actx.currentTime+.06);
      o.stop(actx.currentTime+.07);
    }catch(e){}
  }
  function scheduleTicks(s){
    clearTimeout(tickT);
    if(!sound||!running) return;
    var gap=Math.max(110, 1100 - s*9);
    tickT=setTimeout(function(){ tickSound(s); scheduleTicks(s); }, gap);
  }
  // The browser's own stopwatch for that one request, asked to answered, so a busy phone doesn't read as bad WiFi.
  // Where it isn't on offer, our own timing (which counts the phone's thinking time too) stands in.
  function netTime(url,wall){
    try{ var e=performance.getEntriesByName(url).pop(), t=e&&e.requestStart>0?e.responseStart-e.requestStart:0; return t>0&&t<=wall+1?t:wall; }catch(x){ return wall; }
  }
  window.WF_NET=netTime;
  var runNo=0, warm=false; // the first request only wakes the WiFi up (phones let it doze): it counts if it fails, never as a slow reading
  function sample(){
    var t0=performance.now(), done=false, first=!warm, my=runNo, url=new URL(PING+'?r='+Math.random().toString(36).slice(2),location.href).href;
    if(!first) attempts++;
    function miss(){ if(done||my!==runNo) return; done=true; clearTimeout(to); if(first) attempts++; drops++; dropWin.push(1); after(null); }
    var to=setTimeout(miss, 4000);
    fetch(url, {cache:'no-store'})
      .then(function(r){ var wall=performance.now()-t0; return r.text().catch(function(){ return ''; }).then(function(){ if(done||my!==runNo) return; done=true; clearTimeout(to); // any answer at all means the WiFi did its job
        if(first){ warm=true; if(running) timer=setTimeout(sample,60); return; }
        setTimeout(function(){ if(!running||my!==runNo) return; dropWin.push(0); after(netTime(url,wall)); },20); }); })
      .catch(miss);
  }
  function after(rtt){
    // A failed probe must DEGRADE the reading, never leave the last good one on screen.
    if(rtt!=null){ consecFail=0; samples.push(rtt); }
    else { consecFail++; samples.push(4000); }
    if(samples.length>12) samples.shift();
    if(dropWin.length>12) dropWin.shift();
    var lat=Math.round(med(samples)), jit=Math.round(jitter(samples));
    var dropRate=attempts?drops/attempts:0;
    var winDrops=dropWin.reduce(function(a,b){return a+b;},0);
    var off=consecFail>=2;
    var s=scoreOf(lat,jit,dropRate);
    if(off) s=Math.min(s,5);
    hist.push(s); if(hist.length>60) hist.shift();
    latEl.textContent=off?'\u2014':lat;
    jitEl.textContent=off?'\u2014':jit;
    dropEl.textContent=winDrops;
    paint(off?0:s); drawSpark(); setTrend(s); scheduleTicks(off?0:s); advise(lat,jit,s,null,winDrops,off);
    if(!off)window.ttToolDone&&window.ttToolDone("wifi-signal-test");
    // read-only snapshot for the survey layer (see the survey script below)
    window.WF_LAST={s:off?0:s,lat:lat,jit:jit,drops:winDrops,off:off,settled:hist.length>=6,run:running,t:Date.now()};
    emit('wf:reading',window.WF_LAST);
    var s2=$('#wf-score2'); if(s2&&!off) s2.textContent=s;
    // chain the next probe so only one is ever in flight (a fixed interval overlaps on slow links)
    if(running){ clearTimeout(timer); timer=setTimeout(sample, Math.max(250, 1000-(rtt||0))); }
  }
  // each spot starts clean, so one bad room never contaminates the next one's reading
  function wipe(){
    samples=[]; hist=[]; drops=0; attempts=0; consecFail=0; dropWin=[]; best=-1; lastCat=''; lastSr=0;
    if(window.WF_LAST) window.WF_LAST.settled=false;
    latEl.textContent='\u2014'; jitEl.textContent='\u2014'; dropEl.textContent='0';
    spark.setAttribute('points',''); trendEl.textContent='Measuring\u2026'; trendEl.className='wf__trend same';
  }
  // people walk about with the phone in their hand: ask it not to go to sleep half way through
  var awake=null;
  function stayAwake(on){
    try{
      if(on&&navigator.wakeLock){ navigator.wakeLock.request('screen').then(function(w){ if(running) awake=w; else w.release(); },function(){}); }
      else if(awake){ awake.release(); awake=null; }
    }catch(e){}
  }
  function start(){
    running=true; window.WF_RUN=true; wf.classList.add('is-live');
    runNo++; warm=false; try{ performance.setResourceTimingBufferSize(3000); }catch(e){}
    shown=0; wipe(); scoreEl.textContent='\u2014'; scoreEl.style.color=''; arc.style.strokeDashoffset=ARC;
    goBtn.textContent='Stop'; markBtn.disabled=false;
    hint.textContent='Walk slowly, and give it a few seconds in each spot to settle.';
    emit('wf:run',true); stayAwake(true);
    sample();
  }
  function stop(){
    running=false; window.WF_RUN=false; wf.classList.remove('is-live');
    clearTimeout(timer); clearTimeout(tickT);
    goBtn.textContent='Start again';
    emit('wf:run',false); stayAwake(false);
  }
  document.addEventListener('wf:reset',function(){ if(running){ clearTimeout(timer); runNo++; wipe(); sample(); } }); // a request still out belongs to the last spot
  goBtn.addEventListener('click', function(){ running?stop():start(); });
  soundBtn.addEventListener('click', function(){
    sound=!sound; soundBtn.textContent=sound?'Turn sound off':'Turn sound on';
    if(sound){
      // iOS/Safari only unlock audio when the context is created AND resumed inside the tap itself
      try{
        var AC=window.AudioContext||window.webkitAudioContext;
        if(AC){
          if(!actx) actx=new AC();
          if(actx.state==='suspended' && actx.resume) actx.resume();
          var o=actx.createOscillator(), g=actx.createGain();
          g.gain.value=0.0001; o.connect(g); g.connect(actx.destination);
          o.start(); o.stop(actx.currentTime+0.02);
        }
      }catch(e){}
      if(running) scheduleTicks(hist.length?hist[hist.length-1]:0);
    } else { clearTimeout(tickT); }
  });
  function emit(type,detail){
    try{ document.dispatchEvent(new CustomEvent(type,{detail:detail})); }
    catch(e){ try{ var ev=document.createEvent('CustomEvent'); ev.initCustomEvent(type,false,false,detail); document.dispatchEvent(ev); }catch(e2){} }
  }
  markBtn.addEventListener('click', function(){
    if(!hist.length) return;
    // the survey layer owns naming + storage now
    emit('wf:mark');
  });
  function advise(lat,jit,s,dl,winDrops,off){
    var box=$('#wf-advice'); if(!box) return;
    var out=[];
    if(off){
      out.push(['bad','No response from the network','Either you are out of range here, or the connection has dropped entirely. Walk back towards the router and watch for it to recover.']);
    } else {
    if(!samples.length){ return; }
    if(s>=75) out.push(['good','This is a good spot','It answers quickly and holds steady here. If this is where you actually use the computer, you are sorted.']);
    else if(s>=45) out.push(['warn','Usable, but not great here','It will work, but you may notice video calls stuttering or pages hesitating. Try a spot closer to the router and compare the score.']);
    else out.push(['bad','Weak here','This spot is struggling. Walk back towards the router and watch the score climb to find where it recovers.']);
    if(jit>=18) out.push(['warn','It wobbles: that is interference, or a busy network','The delay keeps bouncing around, the classic sign of a crowded channel or something interfering. Switching to the 5GHz network usually helps more than any gadget.']);
    if(lat>=140) out.push(['bad','It is slow to answer','Everything feels laggy at this level. If it is fine next to the router, this is a coverage problem: mesh, not a new router.']);
    if(winDrops>=3) out.push(['bad','You are dropping connections here','Several requests have actually failed in the last few seconds in this spot, not just slowed down. That is a genuine black-spot.']);
    if(dl!=null){
      if(dl<10) out.push(['warn','Speed is low here','Under 10 Mbps struggles with modern video. If it is just as slow standing next to the router, the line or the package is the problem, not the WiFi.']);
      else if(dl>=60) out.push(['good','Speed here is healthy','Plenty for streaming, calls and working from home.']);
    }
    }
    box.innerHTML='';
    out.forEach(function(a){
      var d=document.createElement('div'); d.className='wf__ac '+a[0];
      var b=document.createElement('b'); b.textContent=a[1];
      var p=document.createElement('p'); p.textContent=a[2];
      d.appendChild(b); d.appendChild(p); box.appendChild(d);
    });
  }
  var meta=$('#wf-isp');
  if(meta){
    fetch(META,{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){
      $('#wf-isp').textContent=d.asOrganization||'Unknown';
      $('#wf-loc').textContent=[d.city,d.country].filter(Boolean).join(', ')||'Unknown';
    }).catch(function(){ $('#wf-isp').textContent='Cloudflare isn\u2019t sharing this right now'; $('#wf-loc').textContent='\u2014'; });
  }
  var tEl=$('#wf-type');
  if(tEl){
    var c=navigator.connection||navigator.mozConnection||navigator.webkitConnection;
    var kind=c&&{wifi:'WiFi',cellular:'Mobile data',ethernet:'Cable'}[c.type]; /* most browsers won't say: then the row stays hidden */
    if(kind){ tEl.textContent=kind; tEl.parentNode.hidden=false; }
  }
  var spBtn=$('#wf-speed');
  function pings(n,done){ // a few quick requests first, when the live test hasn't been run
    if(samples.length>=4&&running) return done(samples.slice());
    var got=[], woke=false; (function one(){
      if(got.length>=n) return done(got);
      var url=new URL(PING+'?r='+Math.random().toString(36).slice(2),location.href).href, t0=performance.now(), c=window.AbortController?new AbortController():null, to=setTimeout(function(){ if(c) c.abort(); },4000);
      fetch(url,{cache:'no-store',signal:c?c.signal:undefined}).then(function(r){ var wall=performance.now()-t0; return r.text().then(function(){ clearTimeout(to);
        if(!woke){ woke=true; return one(); } setTimeout(function(){ got.push(netTime(url,wall)); one(); },20); }); })
        ['catch'](function(){ clearTimeout(to); got.push(4000); one(); });
    })();
  }
  if(spBtn) spBtn.addEventListener('click', function(){
    var dl=$('#wf-dl'), v=$('#wf-speedverdict'), res=$('#wf-speedres'), bytes=15000000, got=0, t0=0, last=0;
    function show(m){ dl.textContent=m>=100?Math.round(m):m.toFixed(1); }
    spBtn.disabled=true; spBtn.textContent='Testing\u2026'; res.hidden=false; v.hidden=true; res.classList.add('is-on');
    dl.textContent='\u2026'; $('#wf-sping').textContent='\u2026'; $('#wf-sjit').textContent='\u2026'; $('#wf-score2').textContent='\u2026';
    pings(6,function(ps){
      var use=ps.length>5?ps.slice(1):ps, lat=Math.round(med(use)), jit=Math.round(jitter(use)), dead=lat>=3900, sc=scoreOf(lat,jit,0);
      $('#wf-sping').textContent=dead?'\u2014':lat; $('#wf-sjit').textContent=dead?'\u2014':jit; $('#wf-score2').textContent=dead?'\u2014':sc;
      t0=performance.now();
      fetch(DOWN+bytes+'&r='+Math.random().toString(36).slice(2),{cache:'no-store'}).then(function(r){
        if(!r.ok) throw 0;
        if(!r.body||!r.body.getReader) return r.arrayBuffer().then(function(b){ got=b.byteLength; });
        var rd=r.body.getReader();
        return (function pump(){ return rd.read().then(function(x){
          if(x.done) return;
          got+=x.value.length; var n=performance.now();
          if(n-t0>25000&&got>400000){ try{ rd.cancel(); }catch(e){} return; }
          if(n-last>120&&n-t0>250){ last=n; show(got*8/((n-t0)/1000)/1e6); }
          return pump();
        }); })();
      }).then(function(){
        var mbps=got*8/((performance.now()-t0)/1000)/1e6;
        show(mbps); v.hidden=false;
        v.textContent = mbps>=100?'Excellent. That is a fast connection in this spot.'
          : mbps>=30?'Healthy. Fine for streaming, calls and working from home.'
          : mbps>=10?'Workable, but not generous. Test again next to the router, to see if it is the WiFi or the line.'
          : 'Slow here. Test again standing next to the router: if it is just as slow there, it is the line, not the WiFi.';
        if(!samples.length&&!dead) samples=use;
        advise(lat,jit,sc,mbps,dropWin.reduce(function(a,b){return a+b;},0),dead);
        emit('wf:speed',{mbps:mbps});
        spBtn.textContent='Run it again';
      })['catch'](function(){
        dl.textContent='\u2014'; v.hidden=false; v.textContent='The speed test could not finish. Check you are online and try again.'; spBtn.textContent='Try again';
      }).then(function(){ spBtn.disabled=false; res.classList.remove('is-on'); });
    });
  });
  document.addEventListener('visibilitychange', function(){
    if(document.hidden&&running){
      stop();
      trendEl.textContent='Paused while you were away';
      trendEl.className='wf__trend same';
      hint.textContent='It stops when your screen goes off or you change page. Press Start again when you are ready.';
    }
  });
})();

/* ===== 365 WiFi Survey layer: rooms, persistence, resume, deal check, report =====
   Everything stays in THIS browser (IndexedDB) unless the visitor presses Send.
   No cookies. No localStorage surveys (only a one-time import of the old spots). */
(function(){
  'use strict';
  var $=function(s){return document.querySelector(s);};
  var resume=$('#wf-resume');
  if(!resume) return;
  function fire(n,d){ try{ document.dispatchEvent(new CustomEvent(n,{detail:d})); }catch(e){} }
  function darkFor(s){ return s>=75?'#0a7a22':(s>=45?'#8a5a00':'#b3261e'); } /* solid, for white writing on top */
  function hintTo(t){ var h=$('#wf-hint'); if(h){ h.textContent=t; h.removeAttribute('data-k'); } }
  function el(t,c,x){ var d=document.createElement(t); if(c)d.className=c; if(x!=null)d.textContent=x; return d; }
  function colFor(s){ return s>=75?'#46e08a':(s>=45?'#ffc54d':'#ff8372'); }

  /* ---------- storage (IndexedDB, in-memory fallback for private mode) ---------- */
  var SK='survey', idb=null, memDoc=null, doc=null, saveT=null, bbT=null, booted=false;
  var saveEl=$('#wf-savestate');
  function setSave(cls,txt){ if(saveEl){ saveEl.className='wf__save '+cls; saveEl.textContent=txt; } }
  function dbOpen(cb){
    var done=false, fin=function(){ if(!done){ done=true; cb(); } };
    try{
      var rq=indexedDB.open('wf365',1);
      rq.onupgradeneeded=function(e){ e.target.result.createObjectStore('kv'); };
      rq.onsuccess=function(e){
        // if the 2.5s failsafe already fired we have booted memory-only; adopting the
        // connection NOW would let the next save() overwrite a stored survey we never
        // loaded. Stay memory-only for this session instead - nothing is lost.
        if(done){ try{ e.target.result.close(); }catch(x){} return; }
        idb=e.target.result; fin();
      };
      rq.onerror=fin; rq.onblocked=fin;
      setTimeout(fin,2500);
    }catch(e){ fin(); }
  }
  function dbGet(cb){
    if(!idb){ cb(memDoc); return; }
    try{ var rq=idb.transaction('kv','readonly').objectStore('kv').get(SK);
      rq.onsuccess=function(){ cb(rq.result||null); }; rq.onerror=function(){ cb(memDoc); };
    }catch(e){ cb(memDoc); }
  }
  function dbPut(d,cb){
    memDoc=d;
    if(!idb){ if(cb)cb(false); return; }
    try{ var tx=idb.transaction('kv','readwrite'); tx.objectStore('kv').put(d,SK);
      tx.oncomplete=function(){ if(cb)cb(true); }; tx.onerror=function(){ if(cb)cb(false); };
      tx.onabort=function(){ if(cb)cb(false); }; /* quota errors can surface only as abort */
    }catch(e){ if(cb)cb(false); }
  }
  function dbDel(cb){
    memDoc=null;
    if(!idb){ cb(); return; }
    try{ var tx=idb.transaction('kv','readwrite'); tx.objectStore('kv')['delete'](SK);
      tx.oncomplete=function(){ cb(); }; tx.onerror=function(){ cb(); };
    }catch(e){ cb(); }
  }
  function uuid(){ try{ if(window.crypto&&crypto.randomUUID) return crypto.randomUUID(); }catch(e){}
    return 'wf-'+Date.now().toString(36)+'-'+Math.random().toString(36).slice(2,10); }
  function homeName(m){ return m==='business'?'My business':'My home'; }
  function plainName(n){ return !n||/^My (site|home|business)$/.test(n); } /* nobody has named it yet */
  function setPlace(m){ doc.mode=m; if(plainName(doc.siteName)) doc.siteName=homeName(m); }
  function fresh(){ return {id:uuid(),created:Date.now(),updated:Date.now(),ver:0,siteName:'My home',mode:null,snd:false,rooms:[],bb:{},dl:null,sent:false,events:[],sites:[],pins:[],drafts:[],runs:[],photos:{},note:''}; }
  /* site activity timeline: small, capped, local-only */
  var EVK={added:'Site created',room:'Room tested',speed:'Speed test',deal:'Broadband details updated',sent:'Survey sent to 365 Techies',imp:'Survey imported',sw:'Switched to this site',pdf:'Report downloaded',hunt:'Mobile spot tested',share:'Spot shared to the community map'};
  var lastDealLog=0;
  function logE(k,x){
    if(!doc) return;
    doc.events=doc.events||[];
    doc.events.push({t:Date.now(),k:k,x:(x!=null?String(x).slice(0,40):undefined)});
    if(doc.events.length>40) doc.events.shift();
  }
  function save(){
    if(!doc||!booted) return;
    doc.updated=Date.now(); doc.ver++;
    setSave('saving','Saving\u2026');
    clearTimeout(saveT);
    saveT=setTimeout(function(){
      try{ doc.drafts.push({ver:doc.ver,updated:doc.updated,rooms:JSON.parse(JSON.stringify(doc.rooms)),bb:JSON.parse(JSON.stringify(doc.bb))});
           if(doc.drafts.length>3) doc.drafts.shift(); }catch(e){}
      dbPut(doc,function(ok){ setSave(ok?'saved':'nosave', ok?'Saved on this device':'Not saved. Private browsing?'); });
    },350);
  }

  function hhmm(t){ var d2=new Date(t); return ('0'+d2.getHours()).slice(-2)+':'+('0'+d2.getMinutes()).slice(-2); }
  /* ---------- journey ---------- */
  var journey=$('#wf-journey'), jfill=$('#wf-jfill'), jsteps=$('#wf-jsteps');
  var STEPS=[['baseline','Test standing by the router'],
             ['rooms3','Test the rooms that matter, three or more'],
             ['speed','Run a speed test'],
             ['deal','Add what you pay for broadband','#deal'],
             ['report','Your report is ready to keep or send','#report']];
  function stepDone(k){
    if(k==='baseline') return doc.rooms.some(function(r){ return /router/i.test(r.n); });
    if(k==='rooms3')   return doc.rooms.length>=3;
    if(k==='speed')    return !!doc.dl;
    if(k==='deal')     return !!(doc.bb&&doc.bb.prov&&doc.bb.price);
    if(k==='report')   return doc.rooms.length>=3&&!!doc.dl&&!!(doc.bb&&doc.bb.prov);
    return false;
  }
  function pctDone(){ var n=0; for(var i=0;i<STEPS.length;i++){ if(stepDone(STEPS[i][0])) n++; } return Math.round(n/STEPS.length*100); }
  function nextStep(){ for(var i=0;i<STEPS.length;i++){ if(!stepDone(STEPS[i][0])) return STEPS[i][1]; } return 'nothing, you have done the lot'; }
  function renderJourney(){
    if(!journey) return;
    var any=doc.rooms.length||doc.dl||(doc.bb&&(doc.bb.prov||doc.bb.price));
    journey.hidden=!any;
    if(!any) return;
    if(jfill) jfill.style.width=pctDone()+'%';
    jsteps.innerHTML='';
    STEPS.forEach(function(st){
      var done=stepDone(st[0]);
      var li=el('li',done?'done':'');
      li.appendChild(el('span','tick',done?'\u2713':''));
      var tx=el('span',''); li.appendChild(tx);
      if(st[2]&&!done&&st[0]==='deal'){ var la=el('a','',st[1]); la.href=st[2]; tx.appendChild(la); } else tx.textContent=st[1];
      tx.appendChild(el('span','sr-only',done?' (done)':' (still to do)'));
      jsteps.appendChild(li);
    });
  }

  /* ---------- rooms ---------- */
  var roomsWrap=$('#wf-rooms'), roomList=$('#wf-roomlist');
  var namer=$('#wf-namer'), chipsBox=$('#wf-roomchips'), nameIn=$('#wf-roomname');
  var PRESETS_HOME=['By the router','Living room','Kitchen','Main bedroom','Home office','Garden office','Conservatory','Loft'];
  var PRESETS_BIZ=['By the router','Reception','Main office','Meeting room','Workshop','Warehouse / store','Till / counter','Staff room','Consulting room','Yard / outside'];
  function presetsFor(){ return (doc&&doc.mode==='business')?PRESETS_BIZ:PRESETS_HOME; }
  function renderNamerChips(){
    if(!chipsBox) return;
    chipsBox.innerHTML='';
    presetsFor().forEach(function(p){
      var b=el('button','',p); b.type='button';
      b.addEventListener('click',function(){ saveRoom(p); });
      chipsBox.appendChild(b);
    });
  }
  renderNamerChips();
  function ago(t){
    var m=Math.round((Date.now()-t)/60000);
    if(m<1) return 'just now'; if(m<60) return m+' min ago';
    var h=Math.round(m/60); if(h<24) return h+'h ago';
    return Math.round(h/24)+'d ago';
  }
  function upsert(name,r){
    for(var i=0;i<doc.rooms.length;i++){
      if(doc.rooms[i].n.toLowerCase()===name.toLowerCase()){
        var old=doc.rooms[i];
        old.hist=old.hist||[]; old.hist.push({s:old.s,lat:old.lat,jit:old.jit,t:old.t});
        if(old.hist.length>5) old.hist.shift();
        old.s=r.s; old.lat=r.lat; old.jit=r.jit; old.drops=r.drops; old.t=Date.now();
        if(r.dl!=null) old.dl=r.dl;
        if(r.ul!=null) old.ul=r.ul;
        return;
      }
    }
    if(doc.rooms.length>=20) return;
    doc.rooms.push({n:name,s:r.s,lat:r.lat,jit:r.jit,drops:r.drops,dl:(r.dl!=null?r.dl:null),ul:(r.ul!=null?r.ul:null),t:Date.now(),hist:[]});
  }
  function renderRooms(){
    if(!roomsWrap) return;
    prunePhotos();
    roomsWrap.hidden=!doc.rooms.length;
    if(!doc.rooms.length){ roomList.innerHTML=''; return; }
    var a=doc.rooms.slice().sort(function(x,y){ return y.s-x.s; });
    roomList.innerHTML='';
    a.forEach(function(r){
      var li=document.createElement('li');
      var b=el('span','wf__badge',String(r.s)); b.style.setProperty('--b',darkFor(r.s));
      li.appendChild(b); li.appendChild(el('span','wf__rn',r.n));
      li.appendChild(el('span','wf__rm',(r.dl!=null?r.dl+' Mbps'+(r.ul!=null?', '+r.ul+' up':'')+' \u00b7 ':'')+r.lat+' ms delay \u00b7 '+ago(r.t)+(r.hist&&r.hist.length?' \u00b7 tested '+(r.hist.length+1)+' times':'')));
      var act=el('span','wf__ra'); li.appendChild(act);
      function btn(t,aria,fn){ var x=el('button','wf__link',t); x.type='button'; x.setAttribute('aria-label',aria); x.addEventListener('click',fn); act.appendChild(x); return x; }
      var ph=(doc.photos||{})[r.n];
      if(ph){
        var im=document.createElement('img');
        im.src=ph; im.alt='Your photo of '+r.n+'. Press to remove it'; im.loading='lazy'; im.title='Press to remove this photo';
        im.addEventListener('click',function(){ if(confirm('Remove the photo of '+r.n+'?')){ delete doc.photos[r.n]; save(); renderAll(); } });
        act.appendChild(im);
      }
      btn('Test again','Test '+r.n+' again',function(){ fire('wf:testroom',r.n); });
      if(!ph) btn('Add photo','Add a photo of '+r.n+'. It helps us judge the size. It stays on your device, and only travels inside the PDF if you send it',function(){ photoPick(r.n); });
      btn('Remove','Remove '+r.n,function(){ doc.rooms=doc.rooms.filter(function(q){return q!==r;}); if(doc.photos) delete doc.photos[r.n]; save(); renderAll(); });
      roomList.appendChild(li);
    });
  }
  /* ---------- room photos: captured on the device, downscaled hard, stored locally.
     A photo of the room helps us judge the size of the area when a report reaches us. */
  var photoRoom='';
  var photoIn=document.createElement('input');
  photoIn.type='file'; photoIn.accept='image/*'; photoIn.hidden=true;
  try{ photoIn.setAttribute('capture','environment'); }catch(e){}
  document.body.appendChild(photoIn);
  function photoPick(room){
    if(!doc) return;
    doc.photos=doc.photos||{};
    /* canonicalise to the STORED room name (rooms match case-insensitively) so a
       re-test typed as "kitchen" never orphans the photo of "Kitchen" */
    for(var i=0;i<doc.rooms.length;i++){
      if(doc.rooms[i].n.toLowerCase()===String(room).toLowerCase()){ room=doc.rooms[i].n; break; }
    }
    if(Object.keys(doc.photos).length>=12&&!doc.photos[room]){ alert('That is the limit: 12 photos for each place. Remove one first.'); return; }
    photoRoom=room; photoIn.value=''; photoIn.click();
  }
  function prunePhotos(){
    /* photos for rooms that no longer exist quietly eat the 12-photo cap - drop them */
    if(!doc||!doc.photos) return;
    var names={};
    doc.rooms.forEach(function(r){ names[r.n]=1; });
    for(var k in doc.photos){ if(!names[k]) delete doc.photos[k]; }
  }
  photoIn.addEventListener('change',function(){
    var f=photoIn.files&&photoIn.files[0]; if(!f||!photoRoom) return;
    var img=new Image();
    var url=URL.createObjectURL(f);
    img.onload=function(){
      try{
        var scale=Math.min(1,1024/Math.max(img.width,img.height));
        var cv=document.createElement('canvas');
        cv.width=Math.max(1,Math.round(img.width*scale));
        cv.height=Math.max(1,Math.round(img.height*scale));
        cv.getContext('2d').drawImage(img,0,0,cv.width,cv.height);
        var dat=cv.toDataURL('image/jpeg',0.72);
        if(dat.length>420000){
          cv.width=Math.max(1,Math.round(cv.width*0.7)); cv.height=Math.max(1,Math.round(cv.height*0.7));
          cv.getContext('2d').drawImage(img,0,0,cv.width,cv.height);
          dat=cv.toDataURL('image/jpeg',0.55);
        }
        if(dat.indexOf('data:image/jpeg')===0&&dat.length<=420000){
          doc.photos[photoRoom]=dat; save(); renderAll();
          var resPh=$('#wq-photo'); if(resPh) resPh.textContent='Photo saved. Press to replace it';
        } else alert('That photo is too big to keep. Try another one.');
      }catch(e){ alert('Sorry, this browser refused the photo.'); }
      URL.revokeObjectURL(url);
    };
    img.onerror=function(){ URL.revokeObjectURL(url); };
    img.src=url;
  });
  function staleL(L){
    if(!L) return true;
    var age=Date.now()-L.t;
    // while the test is running, probes on a very slow link can legitimately be ~5s
    // apart (4s timeout + 1s reschedule) and mobile timer throttling stretches that -
    // so allow 15s while running, 6s once stopped
    return age>(L.run?15000:6000);
  }
  function notReady(L){
    if(staleL(L)) return 'Start the test first, then save the room while it is running.';
    if(L.off) return 'Nothing is getting through here just now. Wait for it to come back before you save.';
    if(!L.settled) return 'Nearly there. Give it a few more seconds to settle.';
    return '';
  }
  function saveRoom(name){
    var L=window.WF_LAST, no=notReady(L);
    name=String(name||'').replace(/\s+/g,' ').trim().slice(0,40);
    if(!booted||!doc||!name) return false;
    if(no){ hintTo(no); return false; }
    var isNew=!doc.rooms.some(function(q){ return q.n.toLowerCase()===name.toLowerCase(); });
    if(isNew&&doc.rooms.length>=20){ hintTo('That is the limit: 20 rooms. Remove one from the list below first.'); return false; }
    upsert(name,L); logE('room',name);
    if(nameIn) nameIn.value='';
    if(namer) namer.hidden=true;
    save(); renderAll(); fire('wf:reset');
    hintTo(name+' is saved: '+L.s+' out of 100. Now walk to the next room.');
    return true;
  }
  document.addEventListener('wf:saveroom',function(e){ saveRoom(e.detail); });
  document.addEventListener('wf:mark',function(){
    var no=notReady(window.WF_LAST);
    if(no){ hintTo(no); return; }
    if(namer){ renderNamerChips(); namer.hidden=false; if(nameIn&&!nameIn.value&&matchMedia('(pointer:fine)').matches) nameIn.focus({preventScroll:true}); namer.scrollIntoView({behavior:'smooth',block:'nearest'}); }
  });
  var saveRoomBtn=$('#wf-roomsave'), cancelBtn=$('#wf-roomcancel');
  if(saveRoomBtn) saveRoomBtn.addEventListener('click',function(){ if(!nameIn||!nameIn.value.trim()){ if(nameIn) nameIn.focus(); return; } saveRoom(nameIn.value); });
  if(nameIn) nameIn.addEventListener('keydown',function(e){ if(e.key==='Enter'){ e.preventDefault(); saveRoomBtn.click(); } });
  if(cancelBtn) cancelBtn.addEventListener('click',function(){ if(namer) namer.hidden=true; });

  /* ---------- speed test feeds the survey ---------- */
  document.addEventListener('wf:speed',function(e){
    var m=e&&e.detail?e.detail.mbps:null; if(m==null) return;
    m=Math.round(m*10)/10;
    if(!doc.dl) doc.dl={best:m,last:m,t:Date.now()};
    else { doc.dl.last=m; if(m>doc.dl.best) doc.dl.best=m; doc.dl.t=Date.now(); }
    save(); renderAll();
  });

  /* ---------- broadband deal ---------- */
  var BB=['prov','pkg','down','ming','price','end','backup','staff','guests'];
  function bbEl(k){ return $('#wfb-'+k); }
  function readBB(){
    var o={};
    BB.forEach(function(k){
      var e=bbEl(k); if(!e) return;
      var v=(e.value||'').trim();
      if(k==='down'||k==='ming'||k==='price'){ var n=parseFloat(v); o[k]=(isFinite(n)&&n>=0)?n:null; }
      else if(k==='staff'||k==='guests'){ var n2=parseInt(v,10); o[k]=(isFinite(n2)&&n2>=0&&n2<=500)?n2:null; }
      else o[k]=v.slice(0,60);
    });
    o.acts=(doc&&doc.bb&&doc.bb.acts)?doc.bb.acts:[];
    return o;
  }
  function fillBB(){
    BB.forEach(function(k){ var e=bbEl(k); if(e&&doc.bb&&doc.bb[k]!=null&&doc.bb[k]!=='') e.value=doc.bb[k]; });
    renderActs(); bizPanel();
  }
  function card(cls,head,body){
    var d=el('div','wf__ac '+cls); d.appendChild(el('b','',head));
    var p=el('p','',body||''); d.appendChild(p);
    return {d:d,p:p};
  }
  function link(p,href,txt){ var a=document.createElement('a'); a.href=href; a.textContent=txt; p.appendChild(a); }
  function renderBB(){
    var out=$('#wfb-out'); if(!out) return;
    out.innerHTML='';
    var b=doc.bb||{};
    var any=b.prov||b.price!=null||b.down!=null;
    if(!any) return;
    if(b.price!=null){
      var yr=Math.round(b.price*12*100)/100;
      out.appendChild(card('', 'What this deal really costs', '\u00a3'+b.price+' a month is \u00a3'+yr+' a year'+(b.prov?' with '+b.prov:'')+'.').d);
    }
    if(b.end){
      /* the month input degrades to free text on desktop Safari/Firefox - never do
         date maths on a shape we haven't verified, or we invent claims */
      var em=/^(\d{4})-(0?[1-9]|1[0-2])$/.exec(b.end), sw=/^(0?[1-9]|1[0-2])[\/\-](\d{4})$/.exec(b.end);
      var yy=em?+em[1]:(sw?+sw[2]:null), mo=em?+em[2]:(sw?+sw[1]:null);
      if(yy!=null&&yy>=2000&&yy<2100){
        var now=new Date();
        var months=(yy-now.getFullYear())*12+(mo-1-now.getMonth());
        if(!isFinite(months)){}
        else if(months<0) out.appendChild(card('bad','You are out of contract','Out-of-contract prices are nearly always worse than new-customer prices for the same line. This is exactly the moment to compare or haggle: you have nothing to lose.').d);
        else if(months<=3) out.appendChild(card('warn','Up for renewal: '+months+' month'+(months===1?'':'s')+' left','Providers price for people who don\u2019t look. Get comparison quotes now so you can renew, switch or haggle from strength.').d);
        else out.appendChild(card('','Contract has '+months+' months to run','Note the end date somewhere you\u2019ll see it. The month before it ends is when comparing pays.').d);
      } else {
        out.appendChild(card('','We couldn\u2019t read that end date','Type it as year and month, for example 2027-01, and the countdown will appear.').d);
      }
    }
    if(doc.dl&&b.down!=null&&b.down>0){
      var pct=Math.round(doc.dl.best/b.down*100);
      var c=card(pct>=70?'good':(pct>=40?'warn':'bad'),
        'Measured '+doc.dl.best+' Mbps at '+hhmm(doc.dl.t)+' vs '+b.down+' Mbps advertised ('+pct+'%)',
        'Measured over WiFi, this is what the room delivers: your WiFi\u2019s limit in that spot, not the line\u2019s. Test plugged in by the router before blaming '+(b.prov||'your provider')+'. ');
      if(pct<40) link(c.p,'/wifi-troubleshooting/','If wired is also slow, start here.');
      out.appendChild(c.d);
    }
    if(doc.mode==='business'&&b.staff!=null&&b.staff>0){
      var users=b.staff+(b.guests||0);
      var acts=b.acts||[];
      var perDown=1;
      if(acts.indexOf('Video calls')>=0) perDown=Math.max(perDown,3);
      if(acts.indexOf('Streaming')>=0) perDown=Math.max(perDown,5);
      var needDown=Math.round(users*perDown);
      var needUp=Math.round(users*(acts.indexOf('Video calls')>=0?2:0.4)+(acts.indexOf('Large uploads')>=0?5:0));
      var have=doc.dl?doc.dl.best:null;
      var bestUl=null; doc.rooms.forEach(function(r){ if(r.ul!=null&&(bestUl==null||r.ul>bestUl)) bestUl=r.ul; });
      var body='By our rule of thumb, '+users+' people doing '+(acts.length?acts.join(', ').toLowerCase():'ordinary office work')+' wants roughly '+needDown+' Mbps down and '+Math.max(needUp,2)+' Mbps up on a busy day.';
      if(have!=null) body+=' You measured '+have+' Mbps down'+(bestUl!=null?' and '+bestUl+' up':'')+' over WiFi: '+(have>=needDown*1.2?'comfortable headroom':(have>=needDown?'workable, but no slack at peak':'short of it; expect the afternoon complaints'))+'.';
      else body+=' Run a speed test above and we’ll put your real number against it.';
      body+=' These are our planning figures, not physics. A proper survey beats any rule of thumb.';
      out.appendChild(card(have!=null&&have<needDown?'warn':'','Can the line carry your office?',body).d);
      if((b.guests||0)>0) out.appendChild(card('','Guests on the same network?','Give visitors a separate guest network isolated from your card machines and office systems. It is the single cheapest security win for a business, and most routers already support it.').d);
      if(acts.indexOf('Card machine / EPOS')>=0&&b.backup!=='yes') out.appendChild(card('warn','Card machines with no backup line','If the broadband drops, payments stop with it. A 4G/5G failover router is the honest first answer, and a written plan beats improvising on the day.').d);
    }
    if(doc.dl){
      out.appendChild(card('','Time of day matters','Your measurements are stamped with when you took them for a reason: broadband and mobile networks change by the hour, and an 8pm reading can be half your 9am one. Re-test at the times that actually matter to you, such as the school-run video call or the evening film, before drawing conclusions.').d);
    }
    if(b.ming!=null&&b.ming>0){
      out.appendChild(card('','Your minimum guaranteed speed is '+b.ming+' Mbps','That\u2019s the only number your provider commits to. If a WIRED test stays below it, Ofcom\u2019s speed codes may give you the right to leave. Advertised averages carry no such promise.').d);
    }
    if(b.backup==='no'){
      var c2=card('warn','No backup internet','After the analogue phone switch-off (currently 31 January 2027) a broadband fault also takes your calls with it. A 4G or 5G failover router is the honest first answer for a business: ');
      link(c2.p,'/business-continuity-internet/','here\u2019s how to plan it');
      c2.p.appendChild(document.createTextNode(', and '));
      link(c2.p,'/emergency-internet/','what we do when it really goes wrong');
      c2.p.appendChild(document.createTextNode('.'));
      out.appendChild(c2.d);
    }
  }
  var ACTS=['Video calls','Streaming','Large uploads','Cloud apps / browsing','Card machine / EPOS'];
  function renderActs(){
    var box=$('#wfb-acts'); if(!box) return;
    box.innerHTML='';
    var cur=(doc&&doc.bb&&doc.bb.acts)?doc.bb.acts:[];
    ACTS.forEach(function(a){
      var b=el('button','',a); b.type='button';
      var on=cur.indexOf(a)>=0; if(on) b.className='on'; b.setAttribute('aria-pressed',on?'true':'false');
      b.addEventListener('click',function(){
        var c2=(doc.bb.acts||[]).slice();
        var i2=c2.indexOf(a);
        if(i2>=0) c2.splice(i2,1); else c2.push(a);
        doc.bb.acts=c2; save(); renderActs(); renderBB();
      });
      box.appendChild(b);
    });
  }
  function bizPanel(){
    var bp=$('#wfb-biz'); if(bp) bp.hidden=(doc&&doc.mode)!=='business';
  }
  BB.forEach(function(k){
    var e=bbEl(k); if(!e) return;
    e.addEventListener('input',function(){
      clearTimeout(bbT);
      bbT=setTimeout(function(){ doc.bb=readBB();
        if(Date.now()-lastDealLog>600000){ lastDealLog=Date.now(); logE('deal'); }
        save(); renderBB(); renderJourney(); renderRep(); renderSites(); },400);
    });
    /* saved at once, drawn a moment later: on an iPhone the tap that takes you out of this box also fires "change", and
       redrawing the page in the middle of that tap lost it - the button you pressed did nothing until you pressed it again */
    e.addEventListener('change',function(){ doc.bb=readBB(); if(Date.now()-lastDealLog>600000){ lastDealLog=Date.now(); logE('deal'); } save();
      clearTimeout(bbT); bbT=setTimeout(function(){ renderBB(); renderJourney(); renderRep(); renderSites(); },300); });
  });

  /* ---------- report, export, import, send ---------- */
  function bestWorst(){
    if(!doc.rooms.length) return null;
    var a=doc.rooms.slice().sort(function(x,y){ return y.s-x.s; });
    return {best:a[0],worst:a[a.length-1]};
  }
  function renderRep(){
    var box=$('#wf-repsum'); if(!box) return;
    if(!doc.rooms.length){
      box.innerHTML=''; var p=el('p','','Test a few rooms above and your summary will appear here.'); p.style.margin='0'; box.appendChild(p); return;
    }
    box.innerHTML='';
    var bw=bestWorst();
    var target=(doc.mode==='business')?60:45;
    var head=doc.rooms.length+' room'+(doc.rooms.length===1?'':'s')+' tested \u00b7 best: '+bw.best.n+' ('+bw.best.s+') \u00b7 weakest: '+bw.worst.n+' ('+bw.worst.s+')';
    var c=card(bw.worst.s>=target?'good':'warn',head,
      doc.dl?('Best measured download so far: '+doc.dl.best+' Mbps. '):'');
    if(bw.worst.s<45){
      c.p.appendChild(document.createTextNode('Your weak spot is '+bw.worst.n+'. If it matters, the fix is usually where the router sits, or one well-placed extra access point. See '));
      link(c.p,'/mesh-wifi-systems-uk/','the honest mesh guide');
      c.p.appendChild(document.createTextNode(' and '));
      link(c.p,'/wifi-uk-buildings-heat/','what your walls cost you');
      c.p.appendChild(document.createTextNode('.'));
    }
    box.appendChild(c.d);
    if(doc.sent) box.appendChild(card('good','Sent to 365 Techies','Thank you. We have this survey and will come back to you. Feel free to keep testing rooms: you can send an update any time.').d);
    /* optional achievements - never in front of warnings, just a quiet row */
    var ach=[
      ['Whole-place surveyed', doc.rooms.length>=5],
      ['Video-call ready everywhere', doc.rooms.length>=3&&doc.rooms.every(function(r){return r.s>=60;})],
      ['Contract on file', !!(doc.bb&&doc.bb.prov&&doc.bb.price!=null)],
      ['Backup sorted', doc.bb&&doc.bb.backup==='yes']
    ];
    var row=el('div','wsa__row');
    ach.forEach(function(a){ row.appendChild(el('span','wsa__chip'+(a[1]?'':' off'),(a[1]?'\u2713 ':'')+a[0])); });
    box.appendChild(row);
    /* site timeline - last 8 events, local only */
    if(doc.events&&doc.events.length){
      var tl=document.createElement('ul'); tl.className='wst';
      doc.events.slice(-8).reverse().forEach(function(ev){
        var li=document.createElement('li');
        var d2=new Date(ev.t);
        li.appendChild(el('span','t',d2.toLocaleDateString('en-GB',{day:'numeric',month:'short'})+' '+('0'+d2.getHours()).slice(-2)+':'+('0'+d2.getMinutes()).slice(-2)));
        li.appendChild(el('span','',(EVK[ev.k]||ev.k)+(ev.x?': '+ev.x:'')));
        tl.appendChild(li);
      });
      box.appendChild(tl);
    }
  }
  function cleanPins(a){
    var out=[];
    if(!a||!a.forEach) return out;
    a.forEach(function(pn){
      if(!pn||typeof pn!=='object'||out.length>=100) return;
      var lat=+pn.lat, lng=+pn.lng;
      if(!isFinite(lat)||!isFinite(lng)||lat<-90||lat>90||lng<-180||lng>180) return;
      out.push({lat:Math.round(lat*10000)/10000,lng:Math.round(lng*10000)/10000,
        down:(isFinite(+pn.down)&&+pn.down>=0)?Math.min(Math.round(+pn.down*10)/10,2000):0,
        up:(isFinite(+pn.up)&&+pn.up>=0)?Math.min(Math.round(+pn.up*10)/10,2000):0,
        ping:(isFinite(+pn.ping)&&+pn.ping>=0)?Math.min(Math.round(+pn.ping),4000):0,
        net:(['4G','5G','WiFi','Other'].indexOf(pn.net)>=0)?pn.net:'Other',
        t:(+pn.t>0&&+pn.t<4102444800000)?+pn.t:Date.now(),
        shared:!!pn.shared});
    });
    return out;
  }
  /* run-history + room-photo sanitizers: imported/stored data must never be able
     to crash rendering (stored DoS) or smuggle non-image payloads in */
  function cleanRuns(a){
    var out=[];
    if(!a||!a.forEach) return out;
    a.forEach(function(rn){
      if(!rn||typeof rn!=='object'||out.length>=40) return;
      var rr=[];
      (rn.rooms&&rn.rooms.forEach?rn.rooms:[]).forEach(function(r){
        if(!r||rr.length>=20) return;
        var n=String(r.n==null?'':r.n).replace(/\s+/g,' ').trim().slice(0,40);
        if(!n) return;
        rr.push({n:n,s:Math.max(0,Math.min(100,Math.round(+r.s)||0)),
          lat:Math.max(0,Math.round(+r.lat)||0),jit:Math.max(0,Math.round(+r.jit)||0),
          dl:(isFinite(+r.dl)&&+r.dl>=0&&+r.dl<10000)?Math.round(+r.dl*10)/10:null,
          ul:(isFinite(+r.ul)&&+r.ul>=0&&+r.ul<10000)?Math.round(+r.ul*10)/10:null});
      });
      if(!rr.length) return;
      var sum=0; rr.forEach(function(r){sum+=r.s;});
      out.push({t:(+rn.t>0&&+rn.t<4102444800000)?+rn.t:Date.now(),
        mode:(rn.mode==='business'?'business':'home'),
        avg:Math.max(0,Math.min(100,Math.round(+rn.avg)||Math.round(sum/rr.length))),
        note:String(rn.note==null?'':rn.note).slice(0,200),rooms:rr});
    });
    out.sort(function(x,y){return x.t-y.t;});
    return out.slice(-40);
  }
  function cleanPhotos(o){
    var out={}, n=0;
    if(!o||typeof o!=='object'||Array.isArray(o)) return out;
    for(var k in o){
      if(!Object.prototype.hasOwnProperty.call(o,k)||n>=12) continue;
      var key=String(k).replace(/\s+/g,' ').trim().slice(0,40);
      var v=o[k];
      if(!key||typeof v!=='string') continue;
      if(v.indexOf('data:image/jpeg;base64,')!==0||v.length>420000) continue;
      if(!/^data:image\/jpeg;base64,[A-Za-z0-9+\/=]+$/.test(v)) continue;
      out[key]=v; n++;
    }
    return out;
  }
  function cleanSites(a){
    var out=[];
    if(!a||!a.forEach) return out;
    a.forEach(function(st){
      if(!st||typeof st!=='object'||out.length>=8) return;
      var rooms=[];
      (st.rooms&&st.rooms.forEach?st.rooms:[]).forEach(function(r){
        if(!r||rooms.length>=20) return;
        var rn=String(r.n==null?'':r.n).replace(/\s+/g,' ').trim().slice(0,40);
        if(!rn) return;
        rooms.push({n:rn,s:Math.max(0,Math.min(100,Math.round(+r.s)||0)),
          lat:Math.max(0,Math.round(+r.lat)||0),jit:Math.max(0,Math.round(+r.jit)||0),
          drops:Math.max(0,Math.round(+r.drops)||0),
          dl:(isFinite(+r.dl)&&+r.dl>=0&&+r.dl<10000)?Math.round(+r.dl*10)/10:null,
          ul:(isFinite(+r.ul)&&+r.ul>=0&&+r.ul<10000)?Math.round(+r.ul*10)/10:null,
          t:(+r.t>0&&+r.t<4102444800000)?+r.t:Date.now(),hist:[]});
      });
      var sb=(st.bb&&typeof st.bb==='object')?st.bb:{}, bb={};
      ['prov','pkg','end','backup'].forEach(function(k){ bb[k]=String(sb[k]==null?'':sb[k]).slice(0,60); });
      ['down','ming','price'].forEach(function(k){ var v=parseFloat(sb[k]); bb[k]=(isFinite(v)&&v>=0&&v<100000)?v:null; });
      ['staff','guests'].forEach(function(k){ var v2=parseInt(sb[k],10); bb[k]=(isFinite(v2)&&v2>=0&&v2<=500)?v2:null; });
      bb.acts=(sb.acts&&sb.acts.filter)?sb.acts.filter(function(a){return typeof a==='string';}).slice(0,6):[];
      var sdl=(st.dl&&isFinite(+st.dl.best))?{best:Math.round(+st.dl.best*10)/10,last:+st.dl.best,t:Date.now()}:null;
      out.push({n:String(st.n==null?'Site':st.n).slice(0,40)||'Site',rooms:rooms,bb:bb,dl:sdl,sent:!!st.sent,events:[],updated:(+st.updated>0?+st.updated:Date.now()),runs:cleanRuns(st.runs),photos:cleanPhotos(st.photos),note:String(st.note==null?'':st.note).slice(0,300)});
    });
    return out;
  }
  function hash(s){ var h=5381; for(var i=0;i<s.length;i++){ h=((h<<5)+h+s.charCodeAt(i))|0; } return (h>>>0).toString(36); }
  function buildPack(){
    /* a CLEAN copy: drafts hold prior snapshots, including rooms the visitor
       explicitly removed - they must not resurrect inside a file that gets shared */
    var cl=JSON.parse(JSON.stringify(doc)); cl.drafts=[];
    var body=JSON.stringify(cl);
    return {app:'365-wifi-survey',v:1,exported:new Date().toISOString(),check:hash(body),survey:cl};
  }
  function doExport(){
    try{
      var pack=buildPack();
      var blob=new Blob([JSON.stringify(pack,null,1)],{type:'application/json'});
      var a=document.createElement('a');
      a.href=URL.createObjectURL(blob);
      a.download='365-wifi-survey.json';
      document.body.appendChild(a); a.click();
      setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); },800);
    }catch(e){ alert('Sorry, this browser refused to save the file.'); }
  }
  var expBtn=$('#wf-export'); if(expBtn) expBtn.addEventListener('click',doExport);
  var fbBtn=$('#wf-feedback');
  if(fbBtn) fbBtn.addEventListener('click',function(){
    var msg=prompt('What should we improve about the WiFi test? (Goes straight to the team. Add your email if you\u2019d like a reply.)','');
    if(msg==null) return;
    msg=String(msg).trim().slice(0,1200);
    if(!msg) return;
    fbBtn.disabled=true;
    fetch('/api/slack-lead.php',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({name:'WiFi tool visitor',email:'',phone:'',topic:'WiFi tool feedback',message:msg,page:'/wifi-signal-test/'})})
      .then(function(r){ return r.json(); })
      .then(function(j){ fbBtn.disabled=false; fbBtn.textContent=(j&&j.ok)?'Thank you, we have it':'That didn\u2019t send. Try again shortly'; })
      ['catch'](function(){ fbBtn.disabled=false; fbBtn.textContent='That didn\u2019t send. Check you\u2019re online'; });
  });
  var impIn=$('#wf-import');
  if(impIn) impIn.addEventListener('change',function(){
    var f=impIn.files&&impIn.files[0]; if(!f) return;
    var rd=new FileReader();
    rd.onload=function(){
      var ok=false, pack=null;
      try{ pack=JSON.parse(String(rd.result)); ok=pack&&pack.app==='365-wifi-survey'&&pack.survey&&Array.isArray(pack.survey.rooms); }catch(e){}
      if(!ok){ alert('That doesn\u2019t look like a 365 WiFi survey file.'); impIn.value=''; return; }
      if(pack.check&&pack.check!==hash(JSON.stringify(pack.survey))){
        if(!confirm('This file looks edited or damaged (its integrity check doesn\u2019t match). Import anyway?')){ impIn.value=''; return; }
      }
      if(doc.rooms.length&&!confirm('Replace the survey on this device with the imported one?')){ impIn.value=''; return; }
      doc=sanitizePack(pack.survey);
      logE('imp');
      fillBB(); save(); renderAll(); impIn.value='';
    };
    rd.readAsText(f);
  });
  /* sanitize EVERY imported field: a hand-edited file (or a pack restored from the
     portal) must never be able to crash rendering on future loads (stored DoS)
     or smuggle odd types in. Shared by file-import and portal-restore. */
  function sanitizePack(sv){
    var rooms=[];
    (sv.rooms||[]).slice(0,20).forEach(function(r){
      if(!r) return;
      var n=String(r.n==null?'':r.n).replace(/\s+/g,' ').trim().slice(0,40);
      if(!n) return;
      rooms.push({n:n,
        s:Math.max(0,Math.min(100,Math.round(+r.s)||0)),
        lat:Math.max(0,Math.round(+r.lat)||0),
        jit:Math.max(0,Math.round(+r.jit)||0),
        drops:Math.max(0,Math.round(+r.drops)||0),
        dl:(isFinite(+r.dl)&&+r.dl>=0&&+r.dl<10000)?Math.round(+r.dl*10)/10:null,
        ul:(isFinite(+r.ul)&&+r.ul>=0&&+r.ul<10000)?Math.round(+r.ul*10)/10:null,
        t:(+r.t>0&&+r.t<4102444800000)?+r.t:Date.now(), hist:[]});
    });
    var sb=(sv.bb&&typeof sv.bb==='object')?sv.bb:{}, bb={};
    ['prov','pkg','end','backup'].forEach(function(k){ bb[k]=String(sb[k]==null?'':sb[k]).slice(0,60); });
    ['down','ming','price'].forEach(function(k){ var v=parseFloat(sb[k]); bb[k]=(isFinite(v)&&v>=0&&v<100000)?v:null; });
    ['staff','guests'].forEach(function(k){ var v2=parseInt(sb[k],10); bb[k]=(isFinite(v2)&&v2>=0&&v2<=500)?v2:null; });
    bb.acts=(sb.acts&&sb.acts.filter)?sb.acts.filter(function(a){return typeof a==='string';}).slice(0,6):[];
    var sdl=sv.dl, dl=null;
    if(sdl&&isFinite(+sdl.best)) dl={best:Math.round((+sdl.best)*10)/10,last:isFinite(+sdl.last)?+sdl.last:+sdl.best,t:Date.now()};
    return {id:(typeof sv.id==='string'&&sv.id?sv.id.slice(0,60):uuid()),
         created:(+sv.created>0?+sv.created:Date.now()),updated:Date.now(),
         ver:(+sv.ver>0?Math.round(+sv.ver):0),
         siteName:String(sv.siteName==null?'My home':sv.siteName).slice(0,40)||'My home',
         mode:(sv.mode==='business'?'business':(sv.mode==='home'?'home':null)),snd:!!sv.snd,
         rooms:rooms,bb:bb,dl:dl,sent:!!sv.sent,events:[],
         sites:cleanSites(sv.sites),pins:cleanPins(sv.pins),drafts:[],
         runs:cleanRuns(sv.runs),photos:cleanPhotos(sv.photos),
         note:String(sv.note==null?'':sv.note).slice(0,300)};
  }
  var sendBtn=$('#wfs-go'), sendMsg=$('#wfs-msg');
  function say(t){ if(sendMsg){ sendMsg.hidden=false; sendMsg.textContent=t; } }
  if(sendBtn) sendBtn.addEventListener('click',function(){
    var nameF=$('#wfs-name'), contactF=$('#wfs-contact'), consent=$('#wfs-consent');
    var name=(nameF&&nameF.value?nameF.value:'').trim().slice(0,80);
    var contact=(contactF&&contactF.value?contactF.value:'').trim().slice(0,120);
    var askF=$('#wfs-ask'), ask=(askF&&askF.value?askF.value:'').replace(/\s+/g,' ').trim().slice(0,700);
    if(!contact){ say('Add a phone number or an email, so we can reply.'); contactF.focus(); return; }
    if(!consent||!consent.checked){ say('Please tick the box above first. Nothing is sent without it.'); return; }
    if(!doc.rooms.length&&!doc.bb.prov&&!ask){ say('Tell us what\u2019s going wrong, or test a room, so there\u2019s something for us to look at.'); if(askF) askF.focus(); return; }
    var lines=ask?['They say: '+ask]:[];
    if(doc.rooms.length||doc.bb.prov) lines.push('WiFi survey, '+doc.siteName+' ('+doc.rooms.length+' rooms, '+pctDone()+'% complete'+(doc.sites&&doc.sites.length?', +'+doc.sites.length+' more place(s) saved on their device':'')+'):');
    else lines.push('(No rooms tested yet)');
    doc.rooms.slice().sort(function(x,y){return y.s-x.s;}).slice(0,15).forEach(function(r){
      lines.push('- '+r.n+': '+r.s+'/100, '+r.lat+'ms'+(r.dl!=null?', '+r.dl+' Mbps down':'')+(r.ul!=null?', '+r.ul+' up':'')+(r.jit?', jitter '+r.jit+'ms':'')+' (at '+hhmm(r.t)+')');
    });
    if(doc.dl) lines.push('Best measured download: '+doc.dl.best+' Mbps');
    var phN=doc.photos?Object.keys(doc.photos).length:0;
    if(phN) lines.push(phN+' room photo'+(phN===1?'':'s')+' saved locally (not sent: they travel inside the customer\u2019s PDF report)');
    var b=doc.bb||{};
    if(b.prov||b.price!=null) lines.push('Deal: '+(b.prov||'?')+(b.pkg?' '+b.pkg:'')+(b.down!=null?', advertised '+b.down+' Mbps':'')+(b.ming!=null?', min guaranteed '+b.ming:'')+(b.price!=null?', '+b.price+' pounds a month':'')+(b.end?', ends '+b.end:'')+(b.backup?', backup: '+b.backup:''));
    var isEmail=contact.indexOf('@')>0;
    sendBtn.disabled=true; say('Sending\u2026');
    fetch('/api/slack-lead.php',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({name:name,email:isEmail?contact:'',phone:isEmail?'':contact,
        topic:'WiFi survey review',message:lines.join('\n').slice(0,2400),page:'/wifi-signal-test/'})})
      .then(function(r){ return r.json()['catch'](function(){ return null; }).then(function(j){ return {code:r.status,j:j}; }); })
      .then(function(res){
        sendBtn.disabled=false;
        if(res.j&&res.j.ok){ doc.sent=true; logE('sent'); save(); renderRep(); say('Sent, thank you. A techie will look at it and get back to you within one working day.'); if(askF) askF.value=''; }
        else if(res.code===429){ say('We\u2019re getting a lot of messages this minute. Please try again shortly.'); }
        else { say('That didn\u2019t send. Please call us on 01202 775566 and mention the WiFi test.'); }
      })
      .catch(function(){ sendBtn.disabled=false; say('That didn\u2019t send. Check you\u2019re online, or call 01202 775566.'); });
  });

  /* ---------- portal bridge: keep surveys on the customer's 365 account ----------
     A visitor who becomes a member never starts from scratch: signed-in customers
     save the whole survey (incl. photos) to their account and restore it on any
     device. Restores go through the SAME hostile-import sanitizer as files. */
  function portalSess(){
    try{
      var S=JSON.parse(localStorage.getItem('p365')||'{}');
      var m=localStorage.getItem('p365mid')||'';
      if(S&&S.wtoken&&!S.staff) return {wtoken:String(S.wtoken),machine:String(m)};
    }catch(e){}
    return null;
  }
  function portalCall(body,cb){
    var s=portalSess(); if(!s){ cb(null); return; }
    body.wtoken=s.wtoken; body.machine=s.machine;
    fetch('/api/pcm-wifi.php',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
      .then(function(r){ return r.json(); }).then(cb)['catch'](function(){ cb(null); });
  }
  (function(){
    var box=$('#wf-portal'), hint=$('#wf-portal-hint'), saveB=$('#wfp-save'), restB=$('#wfp-restore'), msg=$('#wfp-msg');
    if(!box||!saveB) return;
    var sess=portalSess();
    if(!sess){ if(hint) hint.hidden=false; return; }
    box.hidden=false;
    function psay(t){ if(msg){ msg.hidden=false; msg.textContent=t; } }
    /* offer restore if the account already holds surveys */
    portalCall({action:'list'},function(j){
      if(j&&j.ok&&j.surveys&&j.surveys.length&&restB){
        restB.hidden=false;
        var w=j.surveys[0];
        restB.textContent='Restore \u201c'+w.site+'\u201d ('+w.rooms+' rooms, saved '+new Date(w.t*1000).toLocaleDateString('en-GB',{day:'numeric',month:'short'})+')';
        restB.setAttribute('data-id',w.id);
      }
    });
    saveB.addEventListener('click',function(){
      if(!doc||!doc.rooms.length){ psay('Test at least one room first, then there\u2019s something worth saving.'); return; }
      saveB.disabled=true; psay('Saving to your account\u2026');
      portalCall({action:'save',pack:buildPack()},function(j){
        saveB.disabled=false;
        if(j&&j.ok){ psay('Saved. It\u2019s on your 365 account now. Find it in your portal under WiFi surveys.'); logE('psave'); }
        else if(j&&j.error==='expired'){ psay('Your portal sign-in has expired. Sign in again at 365techies.co.uk/portal/ then come back.'); }
        else if(j&&j.error==='too_big'){ psay('This survey is too large to save (photo-heavy). Remove a photo or two and try again.'); }
        else if(j&&j.error==='slow_down'){ psay('One save every 30 seconds, please. Give it a moment, then press save again.'); }
        else if(j&&j.error==='storage_full'){ psay('Our survey storage is full right now. Your survey is still safe on this device, and the 365 team has been alerted. Try again tomorrow or call 01202 775566.'); }
        else { psay('That didn\u2019t save. Check you\u2019re online, or call 01202 775566.'); }
      });
    });
    if(restB) restB.addEventListener('click',function(){
      var id=restB.getAttribute('data-id'); if(!id) return;
      if(doc.rooms.length&&!confirm('Replace the survey on this device with the one saved on your account?')) return;
      restB.disabled=true; psay('Fetching your saved survey\u2026');
      portalCall({action:'get',id:id},function(j){
        restB.disabled=false;
        if(j&&j.ok&&j.pack&&j.pack.app==='365-wifi-survey'&&j.pack.survey&&typeof j.pack.survey==='object'){
          doc=sanitizePack(j.pack.survey);
          logE('prest'); fillBB(); save(); renderAll();
          var rz1=$('#wf-resume'); if(rz1) rz1.hidden=true; /* banner text is pre-restore - stale */
          psay('Restored: your survey, history and photos are back on this device.');
        } else psay('Couldn\u2019t fetch it. Try again, or open your portal to check it\u2019s still there.');
      });
    });
    /* deep link from the portal: /wifi-signal-test/?portal-restore=<id> */
    try{
      var pm=/[?&]portal-restore=([a-f0-9]{6,24})/.exec(location.search);
      if(pm){
        var waited=0, tick=setInterval(function(){
          waited++;
          if(booted&&doc){
            clearInterval(tick);
            if(!doc.rooms.length||confirm('Load the survey saved on your 365 account onto this device? (Replaces the survey currently here.)')){
              portalCall({action:'get',id:pm[1]},function(j){
                if(j&&j.ok&&j.pack&&j.pack.app==='365-wifi-survey'&&j.pack.survey&&typeof j.pack.survey==='object'){
                  doc=sanitizePack(j.pack.survey);
                  logE('prest'); fillBB(); save(); renderAll();
                  var rz2=$('#wf-resume'); if(rz2) rz2.hidden=true;
                  psay('Restored from your portal: your survey, history and photos are on this device.');
                  box.scrollIntoView({behavior:'smooth',block:'center'});
                } else psay('Couldn\u2019t fetch that saved survey. Open your portal to check it\u2019s still there.');
              });
            }
          } else if(waited>40) clearInterval(tick);
        },250);
      }
    }catch(e){}
  })();

  /* ---------- overlay chrome: escape main's stacking trap, hide site chrome,
     and make the PHONE BACK BUTTON close the overlay instead of leaving the
     page - nobody should ever feel stuck inside game mode ---------- */
  ['wq','wn','wh'].forEach(function(oid){
    var o=document.querySelector('#'+oid);
    if(o&&document.body&&o.parentNode!==document.body){ try{ document.body.appendChild(o); }catch(e){} }
  });
  function ovLock(on){ try{ document.documentElement.classList[on?'add':'remove']('wq-lock'); }catch(e){} }
  var ovIgnorePop=false, ovClosers={};
  function ovOpen(tag){ ovLock(true); try{ history.pushState({ov:tag},''); }catch(e){} }
  function ovDone(tag){
    ovLock(false);
    try{ if(history.state&&history.state.ov===tag){ ovIgnorePop=true; history.back(); } }catch(e){}
  }
  try{
    window.addEventListener('popstate',function(){
      if(ovIgnorePop){ ovIgnorePop=false; return; }
      for(var k in ovClosers){
        if(ovClosers[k]&&ovClosers[k].isOpen()){ ovLock(false); ovClosers[k].close(); return; }
      }
    });
  }catch(e){}

  /* ---------- upload test with LIVE progress: fetch can't observe upload bytes,
     XHR can (upload.onprogress). Live figures are indicative - the network stack
     buffers ahead so early readings flatter - but the FINAL saved figure is still
     computed from total bytes / total time, exactly as before. Falls back to
     fetch where XHR is unavailable. ---------- */
  function upTest(o){
    var t0=performance.now(), done=false, to=null;
    function finish(ok){
      if(done) return; done=true;
      if(to) clearTimeout(to);
      if(!ok){ o.onDone(null); return; }
      var secs=(performance.now()-t0)/1000;
      o.onDone(secs>0?Math.min(Math.round((o.bytes*8)/secs/1e6*10)/10,2000):0);
    }
    to=setTimeout(function(){ finish(false); },o.timeoutMs||20000);
    var canXhr=false; try{ canXhr=typeof XMLHttpRequest!=='undefined'; }catch(e){}
    if(canXhr){
      try{
        var xhr=new XMLHttpRequest();
        xhr.open('POST','/api/up-sink.php');
        xhr.timeout=o.timeoutMs||20000;
        if(xhr.upload) xhr.upload.onprogress=function(ev){
          if(done) return;
          if(o.isCancelled&&o.isCancelled()){ try{ xhr.abort(); }catch(e){} return; }
          var secs=(performance.now()-t0)/1000, sent=ev.loaded||0;
          o.onLive(secs>0.15?Math.min((sent*8)/secs/1e6,2000):0, ev.total?sent/ev.total:0);
        };
        xhr.onload=function(){ finish(true); };
        xhr.onerror=function(){ finish(false); };
        xhr.onabort=function(){ finish(false); };
        xhr.ontimeout=function(){ finish(false); };
        xhr.send(o.body);
        return;
      }catch(e){}
    }
    fetch('/api/up-sink.php',{method:'POST',body:o.body,cache:'no-store'})
      .then(function(){ finish(true); })
      ['catch'](function(){ finish(false); });
  }

  /* ---------- game sounds: tiny synth, opt-in, unlocked inside a tap ---------- */
  var snd={ctx:null,on:false};
  function sndInit(){
    try{
      var AC=window.AudioContext||window.webkitAudioContext; if(!AC) return false;
      if(!snd.ctx) snd.ctx=new AC();
      if(snd.ctx.state==='suspended'&&snd.ctx.resume) snd.ctx.resume();
      var o=snd.ctx.createOscillator(),g=snd.ctx.createGain();
      g.gain.value=0.0001; o.connect(g); g.connect(snd.ctx.destination);
      o.start(); o.stop(snd.ctx.currentTime+0.02);
      return true;
    }catch(e){ return false; }
  }
  function tone(f,dur,delay,type,vol){
    if(!snd.on||!snd.ctx) return;
    try{
      if(snd.ctx.state!=='running'&&snd.ctx.resume) snd.ctx.resume();
      var t=snd.ctx.currentTime+(delay||0);
      var o=snd.ctx.createOscillator(),g=snd.ctx.createGain();
      o.type=type||'sine'; o.frequency.value=f;
      g.gain.setValueAtTime(vol||0.05,t);
      g.gain.exponentialRampToValueAtTime(0.0001,t+dur);
      o.connect(g); g.connect(snd.ctx.destination);
      o.start(t); o.stop(t+dur+0.03);
    }catch(e){}
  }
  function sTick(){ tone(880,0.05,0,'square',0.018); }
  function sPop(){ tone(600,0.09,0,'triangle',0.05); }
  function sGood(){ tone(523,0.12,0,'triangle',0.05); tone(659,0.14,0.09,'triangle',0.05); tone(784,0.22,0.18,'triangle',0.06); }
  function sGreat(){ tone(523,0.1,0,'triangle',0.05); tone(659,0.1,0.08,'triangle',0.05); tone(784,0.1,0.16,'triangle',0.05); tone(1047,0.32,0.24,'triangle',0.07); }
  function sLow(){ tone(233,0.22,0,'sine',0.06); tone(185,0.3,0.12,'sine',0.05); }
  function sStar(i){ tone(700+i*130,0.09,0,'triangle',0.045); }
  function sScan(p){ tone(260+p*640,0.05,0,'sine',0.022); } /* ghost-detector sweep: pitch rises with progress */
  function sWhoosh(){ tone(880,0.07,0,'sine',0.03); tone(660,0.07,0.05,'sine',0.03); tone(440,0.12,0.1,'sine',0.035); }
  function sLock(){ tone(1175,0.06,0,'square',0.03); tone(1568,0.1,0.06,'square',0.035); }

  /* ---------- stars ---------- */
  function starHalves(score){ return Math.max(0,Math.min(10,Math.round(score/10))); } /* 0-10 half-stars */

  /* ---------- history insights: pure functions over the per-site run history.
     Everything hedges honestly - these are patterns in YOUR measurements, not lab claims. */
  function trendOf(runs){
    if(!runs||runs.length<3) return {dir:'none',delta:0,line:'Test a few more times and the trend will show here.'};
    /* windows must never overlap, or "recent vs before" compares a run against itself */
    var rec=runs.length>=6?runs.slice(-3):runs.slice(-2);
    var pri=runs.slice(0,runs.length-rec.length).slice(-5);
    var ra=0; rec.forEach(function(r){ra+=r.avg;}); ra/=rec.length;
    var pa=0; pri.forEach(function(r){pa+=r.avg;}); pa/=pri.length;
    var d=Math.round(ra-pa);
    if(d>=6) return {dir:'up',delta:d,line:'Getting better: recent surveys average '+d+' points higher than before. If you changed your setup, it\u2019s working.'};
    if(d<=-6) return {dir:'down',delta:d,line:'Getting worse: recent surveys average '+(-d)+' points lower than before. Something has changed, and it\u2019s worth finding out what.'};
    return {dir:'same',delta:d,line:'Steady: the results are much the same each time.'};
  }
  function bestBucket(runs){
    if(!runs||runs.length<3) return null;
    var B={morning:[6,12,'mornings'],afternoon:[12,17,'afternoons'],evening:[17,23,'evenings'],night:[23,30,'nights']};
    var acc={};
    runs.forEach(function(r){
      var h=new Date(r.t).getHours(); if(h<6) h+=24;
      for(var k in B){ if(h>=B[k][0]&&h<B[k][1]){ (acc[k]=acc[k]||[]).push(r.avg); break; } }
    });
    var keys=Object.keys(acc); if(keys.length<2) return null;
    var best=null,worst=null;
    keys.forEach(function(k){
      var a=acc[k], m=a.reduce(function(x,y){return x+y;},0)/a.length;
      if(!best||m>best.m) best={k:k,m:m,n:a.length};
      if(!worst||m<worst.m) worst={k:k,m:m,n:a.length};
    });
    if(!best||!worst||best.k===worst.k||Math.round(best.m-worst.m)<5) return null;
    return {best:B[best.k][2],worst:B[worst.k][2],gap:Math.round(best.m-worst.m),
      line:'In your tests so far, '+B[best.k][2]+' score about '+Math.round(best.m-worst.m)+' points higher than '+B[worst.k][2]+'. Busy times often mean a congested line or a busy network.'};
  }
  function spikeScan(runs){
    if(!runs||runs.length<4) return null;
    var lats=[]; runs.forEach(function(r){ var s2=0,c2=0; r.rooms.forEach(function(x){ if(x.lat){s2+=x.lat;c2++;} }); if(c2) lats.push({t:r.t,v:s2/c2}); });
    if(lats.length<4) return null;
    var m=lats.reduce(function(a,b){return a+b.v;},0)/lats.length;
    var sd=Math.sqrt(lats.reduce(function(a,b){return a+(b.v-m)*(b.v-m);},0)/lats.length);
    var sp=lats.filter(function(x){ return sd>4&&x.v>m+2*sd&&x.v>m+25; });
    if(!sp.length) return null;
    var when=sp.slice(-2).map(function(x){ return hhmm(x.t); }).join(' and ');
    return {count:sp.length,line:'The delay jumped well above your normal (around '+when+'). Common causes: a microwave, powerline WiFi adapters, a neighbour\u2019s network, or something heavy running on your own connection.'};
  }
  /* honest capacity guide: what a measured speed supports. Rules of thumb, clearly
     framed as guidance - roughly 10 Mbps down per active person for everyday use;
     HD stream ~5, 4K ~25 per TV; video calls ~1.5-4 Mbps BOTH ways and jitter-sensitive. */
  function capacityFor(dl,ul,mode){
    if(dl==null) return null;
    var ppl=Math.max(1,Math.floor(dl/10)); if(ppl>50) ppl=50;
    var can=[],cant=[];
    if(dl>=25) can.push('Films in 4K, on '+(dl>=50?Math.min(10,Math.floor(dl/25))+' TVs at once':'one TV'));
    else if(dl>=5) can.push('Films in HD'); else if(dl>=3) can.push('Films in basic quality only'); else cant.push('Films without buffering');
    if(ul!=null){
      if(ul>=4) can.push('Group video calls in HD');
      else if(ul>=1.5) can.push('One-to-one video calls, though group calls may struggle');
      else cant.push('Reliable video calls: the upload is too slow');
      if(ul>=10) can.push('Sending big files, and backing up photos and videos');
      else if(ul>=3) can.push('Backing up online, if you leave it running');
      else cant.push('Sending large files without long waits');
    }
    if(dl>=10) can.push('Browsing, email and shopping for about '+ppl+' '+(mode==='business'?'staff':(ppl===1?'person':'people'))+' at once');
    else cant.push('More than a couple of people online at once');
    if(mode==='business'){
      if(ul!=null&&ul<2) cant.push('Hosting video meetings while others upload');
      if(dl<30) cant.push('A whole team on cloud apps at peak times without slowdowns');
    }
    return {people:ppl,can:can.slice(0,5),cant:cant.slice(0,4),
      line:'As a guide, that is enough speed for about '+ppl+' '+(mode==='business'?'staff':(ppl===1?'person':'people'))+' doing everyday things at once.'};
  }
  try{ window.__wfIns={trendOf:trendOf,bestBucket:bestBucket,spikeScan:spikeScan,capacityFor:capacityFor,cleanRuns:cleanRuns,cleanPhotos:cleanPhotos}; }catch(e){}
  function starSvg(state){ /* state: 2 full, 1 half, 0 empty */
    var NS='http://www.w3.org/2000/svg';
    var sv=document.createElementNS(NS,'svg'); sv.setAttribute('viewBox','0 0 20 19');
    var path=document.createElementNS(NS,'path');
    path.setAttribute('d','M10 1.5l2.6 5.3 5.8.8-4.2 4 1 5.7-5.2-2.7-5.2 2.7 1-5.7-4.2-4 5.8-.8z');
    path.setAttribute('fill', state===2?'#e8c35a':(state===1?'rgba(232,195,90,.45)':'rgba(125,170,220,.22)'));
    sv.appendChild(path); return sv;
  }
  function starRowInto(elm,score,cls){
    var h=starHalves(score);
    for(var i=0;i<5;i++){
      var st=h>=(i+1)*2?2:(h===i*2+1?1:0);
      var sv=starSvg(st); if(cls) sv.setAttribute('class',cls);
      elm.appendChild(sv);
    }
  }

  /* ---------- the advice engine: honest, mode-aware ---------- */
  function adviceFor(v,mode){
    var biz=mode==='business', out=[], rooms=v.rooms||[];
    if(!rooms.length) return out;
    var worst=rooms[0],sum=0,lowUp=[],hiJit=[],hiLat=[];
    rooms.forEach(function(r){
      sum+=r.s; if(r.s<worst.s) worst=r;
      if(r.ul!=null&&r.ul<(biz?10:3)) lowUp.push(r.n);
      if(r.jit>=18) hiJit.push(r.n);
      if(r.lat>=100) hiLat.push(r.n);
    });
    var target=biz?60:45;
    if(worst.s<target){
      out.push(['warn',(biz?'Below our business bar in ':'Weak WiFi in ')+worst.n.slice(0,24),
        'Start with the free fix: move the router higher, more central and out of any cupboard, then test again. If '+worst.n+' still scores under '+target+', one well-placed access point or mesh unit usually solves it. A cheap plug-in booster usually doesn\u2019t.'+(biz?' We ask for 60 or more in every room, because calls and card machines don\u2019t forgive weak spots.':'')]);
    } else {
      out.push(['good','No weak spots where you tested',
        'Honestly, don\u2019t spend money on WiFi kit. Your lowest room ('+worst.n+', '+worst.s+' out of 100) is still '+(biz?'fit for video calls and card machines':worst.s>=75?'comfortable for films and video calls':'fine for browsing and films')+'.']);
    }
    if(hiJit.length) out.push(['warn','Unsteady in '+hiJit.slice(0,3).map(function(x){return x.slice(0,24);}).join(', '),
      'The connection wobbles there, the classic sign of interference or a busy channel. Use the 5GHz network where you can, and keep the router away from microwaves, TVs and mirrors.']);
    if(lowUp.length) out.push([biz?'bad':'warn','Upload is tight in '+lowUp.slice(0,3).map(function(x){return x.slice(0,24);}).join(', '),
      biz?'Video calls live and die on upload. Below about 10 Mbps up, two calls at once start fighting each other. Check your package\u2019s upload speed before blaming the WiFi.'
         :'Upload matters for video calls and backing up photos. If calls stutter in these rooms, this is why.']);
    if(hiLat.length&&!hiJit.length) out.push(['warn','Slow to respond in '+hiLat.slice(0,3).map(function(x){return x.slice(0,24);}).join(', '),
      'A long delay makes everything feel slow, even when the speed looks fine. If it\u2019s quick next to the router, the WiFi isn\u2019t reaching this room well, and a faster broadband package won\u2019t help.']);
    if(biz&&v.bb&&v.bb.backup==='no') out.push(['bad','No backup internet',
      'One broadband fault stops card payments, calls and cloud apps together. The first fix is a router that switches to 4G or 5G by itself, and we fit them. See the broadband emergency plan on 365techies.co.uk.']);
    if(v.dl&&v.bb&&v.bb.down>0){
      var pct=Math.round(v.dl.best/v.bb.down*100);
      if(pct<50) out.push(['warn','Measured '+v.dl.best+' Mbps, against '+v.bb.down+' advertised',
        'That was measured over WiFi, so test plugged in at the router before blaming '+(v.bb.prov||'your provider')+'. If that is slow too, it\u2019s the line or the package, and no WiFi kit will fix it.']);
    }
    return out;
  }
  function gradeLineFor(avg,mode,rooms){
    var biz=mode==='business', low=101, weak=0; rooms.forEach(function(r){ low=Math.min(low,r.s); if(r.s<45) weak++; });
    if(biz) return low>=75?'Business-grade everywhere you tested. A network to be proud of.':low>=60?'Solid. Every room clears our business bar of 60.':avg>=60?'Solid, with a room or two to put right before we\u2019d call it business-grade.':avg>=40?'Workable, but it will let you down on busy days. Start with the advice below.':'This network is holding the business back. It\u2019s nearly always fixable.';
    if(low>=75) return 'Good WiFi everywhere you tested.';
    if(avg>=60) return weak?'Good overall, but '+(weak===1?'one room is':weak+' rooms are')+' letting you down.':'Good overall, with a room or two that could be better.';
    return avg>=40?'Workable, but you\u2019re living with compromises. Start with the advice below.':'Your WiFi is holding you back. It\u2019s nearly always fixable, and rarely by spending a fortune.';
  }

  /* ---------- the report people keep: a PDF drawn here by hand, no libraries. On top, the page's own navy panel, dial and
     house with their rooms lit (drawn by wifi_panel.py's script, WF_HOUSE); then rooms, what the speed can do, what to do ---- */
  var BS=String.fromCharCode(92), NL=String.fromCharCode(10), MAPPED={8217:146,8216:145,8220:147,8221:148,8212:151,8211:150,8230:133,8226:149};
  function pdfStr(t){
    t=String(t);
    var out='', i, ch, cc;
    for(i=0;i<t.length;i++){
      cc=MAPPED[t.charCodeAt(i)]||t.charCodeAt(i);
      if(cc>255) continue;
      if(cc===t.charCodeAt(i)&&(cc<32||(cc>=127&&cc<=159))) continue; /* unmapped controls: never into the PDF */
      ch=String.fromCharCode(cc);
      out+=(ch===BS||ch==='('||ch===')')?BS+ch:ch;
    }
    return out;
  }
  /* Arial and the PDF's own Helvetica are the same widths, so the browser can do the measuring */
  var mctx=null;
  function textW(t,size,bold){
    try{
      if(!mctx){ mctx=document.createElement('canvas').getContext('2d'); if('fontKerning' in mctx) mctx.fontKerning='none'; }
      mctx.font=(bold?'700':'400')+' 100px Arial,Helvetica,"Liberation Sans",sans-serif';
      return mctx.measureText(String(t)).width*size/100;
    }catch(e){ return String(t).length*size*(bold?0.58:0.53); }
  }
  function wrapTo(t,w,size,bold){
    var lines=[], cur='';
    String(t).split(' ').forEach(function(word){
      while(word.length>1&&textW(word,size,bold)>w){ /* a room named with one endless word never runs off the page */
        var k=word.length; while(k>1&&textW(word.slice(0,k),size,bold)>w) k--;
        if(cur){ lines.push(cur); cur=''; }
        lines.push(word.slice(0,k)); word=word.slice(k);
      }
      if(cur&&textW(cur+' '+word,size,bold)>w){ lines.push(cur); cur=word; }
      else cur=cur?cur+' '+word:word;
    });
    if(cur) lines.push(cur);
    return lines;
  }
  function buildPdf(v,mode,pic){
    var W=595, H=842, M=40, IN=W-2*M, FOOT=56, HERO=pic?284:236, K=0.5523, biz=mode==='business';
    function hex(h){ var n=parseInt(h.slice(1),16); return [n>>16&255,n>>8&255,n&255].map(function(x){ return (x/255).toFixed(3); }).join(' '); }
    var NAVY=hex('#081631'), PANEL=hex('#12264b'), INK=hex('#0f1b33'), GREY=hex('#4f5d78'), RULE=hex('#dbe3ef'), CARD=hex('#f2f6fc'),
        WHITE='1 1 1', SOFT=hex('#b9cbe6'), SKY=hex('#8fd0ff'), BLUE=hex('#1d97e3'), GOLD=hex('#ffc54d'), GOK=hex('#0a6b1f'), NOK=hex('#a3271c');
    function lit(s){ return hex(s>=75?'#22c065':(s>=45?'#f2a71b':'#ea5540')); }
    function deep(s){ return hex(darkFor(s)); }
    function word(s){ return s>=90?'Excellent':(s>=75?'Good':(s>=45?'Fair':'Weak')); }
    var pages=[], c=[], y=0, imgs=[];
    var site=String(v.n||homeName(mode)), when=new Date().toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'});
    function f(n){ return n.toFixed(2); }
    function day(t){ return new Date(t).toLocaleDateString('en-GB',{day:'numeric',month:'short'}); }
    function rect(x,yy,w,h,col){ c.push(col+' rg '+f(x)+' '+f(H-yy-h)+' '+f(w)+' '+f(h)+' re f'); }
    function round(x,yy,w,h,r,col){
      r=Math.min(r,w/2,h/2); var b=H-yy-h, t=H-yy, k=r*(1-K), R=x+w;
      c.push(col+' rg '+f(x+r)+' '+f(b)+' m '+f(R-r)+' '+f(b)+' l '+[R-k,b,R,b+k,R,b+r].map(f).join(' ')+' c '+f(R)+' '+f(t-r)+' l '+[R,t-k,R-k,t,R-r,t].map(f).join(' ')+' c '
        +f(x+r)+' '+f(t)+' l '+[x+k,t,x,t-k,x,t-r].map(f).join(' ')+' c '+f(x)+' '+f(b+r)+' l '+[x,b+k,x+k,b,x+r,b].map(f).join(' ')+' c f');
    }
    function txt(x,yy,size,bold,col,t){ c.push('BT /'+(bold?'F2':'F1')+' '+size+' Tf '+col+' rg 1 0 0 1 '+f(x)+' '+f(H-yy)+' Tm ('+pdfStr(t)+') Tj ET'); }
    function rtxt(x,yy,size,bold,col,t){ txt(x-textW(t,size,bold),yy,size,bold,col,t); }
    function ctxt(x,yy,size,bold,col,t){ txt(x-textW(t,size,bold)/2,yy,size,bold,col,t); }
    function fit(t,w,size,bold){ t=String(t); if(textW(t,size,bold)<=w) return t; while(t&&textW(t+'\u2026',size,bold)>w) t=t.slice(0,-1); return t.replace(/[\s(&,\-]+$/,'')+'\u2026'; }
    function pounds(n){ n=Math.round(n*100)/100; return '\u00a3'+(n%1?n.toFixed(2):n); }
    function path(pts,col,w){ c.push('1 J 1 j '+col+' RG '+w+' w '+pts.map(function(p,i){ return f(p[0])+' '+f(H-p[1])+(i?' l':' m'); }).join(' ')+' S 0 J 0 j'); }
    function arc(cx,cy,r,a0,a1,col,w,cap){
      var n=Math.max(1,Math.ceil(Math.abs(a1-a0)/(Math.PI/4))), da=(a1-a0)/n, k=4/3*Math.tan(da/4), cyP=H-cy, s=a0, i, e, d=f(cx+r*Math.cos(s))+' '+f(cyP+r*Math.sin(s))+' m';
      for(i=0;i<n;i++){
        e=s+da;
        d+=' '+[cx+r*(Math.cos(s)-k*Math.sin(s)),cyP+r*(Math.sin(s)+k*Math.cos(s)),cx+r*(Math.cos(e)+k*Math.sin(e)),cyP+r*(Math.sin(e)-k*Math.cos(e)),cx+r*Math.cos(e),cyP+r*Math.sin(e)].map(f).join(' ')+' c';
        s=e;
      }
      c.push((cap?'1':'0')+' J '+col+' RG '+f(w)+' w '+d+' S 0 J');
    }
    /* the page's dial: red to amber to green round two thirds of a circle */
    function dial(cx,cy,r,s){
      var A0=Math.PI*7/6, SW=Math.PI*4/3, w=r*0.2, stops=[[0,255,106,85],[0.5,255,192,77],[1,54,221,124]], n=Math.max(1,Math.round(s*0.7)), i;
      function ramp(t){ var a=t<0.5?stops[0]:stops[1], b=t<0.5?stops[1]:stops[2], q=(t-a[0])/(b[0]-a[0]); return [1,2,3].map(function(j){ return ((a[j]+(b[j]-a[j])*q)/255).toFixed(3); }).join(' '); }
      arc(cx,cy,r,A0,A0-SW,hex('#2a3f66'),w,true);
      if(s<1) return;
      var end=SW*s/100, st=end/n;
      arc(cx,cy,r,A0,A0-0.01,ramp(0),w,true); arc(cx,cy,r,A0-end+0.01,A0-end,ramp(s/100),w,true);
      for(i=0;i<n;i++) arc(cx,cy,r,A0-i*st,A0-Math.min(end,(i+1)*st+(i<n-1?0.015:0)),ramp((i+0.5)/n*s/100),w,false);
    }
    function star(cx,cy,r,col){
      var d='', k, ang, rad;
      for(k=0;k<10;k++){ ang=-Math.PI/2+k*Math.PI/5; rad=k%2?r*0.46:r; d+=f(cx+Math.cos(ang)*rad)+' '+f(H-cy-Math.sin(ang)*rad)+(k?' l ':' m '); }
      c.push(col+' rg '+d+'h f');
    }
    function stars(x,yy,score,r,off){
      var h=starHalves(score), i;
      for(i=0;i<5;i++) star(x+r+i*r*2.35,yy,r,h>=(i+1)*2?GOLD:(h===i*2+1?hex('#a98a4c'):off));
    }
    function tick(x,yy,ok){ if(ok) path([[x,yy-3],[x+2.8,yy],[x+8,yy-7]],GOK,1.7); else { path([[x+0.6,yy-7],[x+7.2,yy-0.4]],NOK,1.7); path([[x+7.2,yy-7],[x+0.6,yy-0.4]],NOK,1.7); } }
    function logo(x,yy){
      arc(x+9,yy-6,8,0,Math.PI*2,BLUE,2); star(x+9,yy-6,0.01,BLUE);
      [[0,-3.6],[-3.4,2.2],[3.4,2.2]].forEach(function(p){ round(x+7.2+p[0],yy-7.8+p[1],3.6,3.6,1.8,SKY); });
      path([[x+5.600,yy-3.800],[x+9,yy-9.600],[x+12.400,yy-3.800]],SKY,0.8);
      txt(x+24,yy,17,true,hex('#5fb8f5'),'365'); txt(x+24+textW('365',17,true)+0.5,yy,17,true,WHITE,'techies');
    }
    function page(first){ c=[]; c.links=[]; pages.push(c); if(first) return; rect(0,0,W,50,NAVY); logo(M,32); rtxt(W-M,31,9.5,false,SOFT,'WiFi report  \u00b7  '+fit(site,190,9.5,false)+'  \u00b7  '+when); y=66; }
    function need(h){ if(y+h>H-FOOT-12){ page(); return true; } return false; }
    function head(t,sub,h){ need(34+h); y+=26; txt(M,y,14,true,INK,t); if(sub) txt(M+textW(t,14,true)+9,y,9.5,false,GREY,sub); y+=12; }
    function footer(no,total){
      rect(0,H-FOOT,W,FOOT,NAVY);
      txt(M,H-FOOT+23,10.5,true,WHITE,'Questions about this report? Ring 01202 775566, Monday to Friday, 9 to 5.');
      txt(M,H-FOOT+39,8.5,false,SOFT,'Measured over WiFi, where you stood. Only a test plugged into the router measures the broadband line itself.');
      rtxt(W-M,H-FOOT+23,9,true,SKY,'365techies.co.uk'); rtxt(W-M,H-FOOT+39,8.5,false,SOFT,'Page '+no+' of '+total);
      c.links.push([M,H-FOOT+10,400,18,'tel:+441202775566'],[W-M-90,H-FOOT+10,90,18,'https://365techies.co.uk/wifi-signal-test/']);
    }
    function jpegDims(bin){
      var i=2;
      while(i<bin.length-9){
        if(bin.charCodeAt(i)!==0xFF){ i++; continue; }
        var m2=bin.charCodeAt(i+1);
        if(m2>=0xC0&&m2<=0xC3) return {h:(bin.charCodeAt(i+5)<<8)|bin.charCodeAt(i+6), w:(bin.charCodeAt(i+7)<<8)|bin.charCodeAt(i+8)};
        i+=2+((bin.charCodeAt(i+2)<<8)|bin.charCodeAt(i+3));
      }
      return null;
    }
    function addImg(dataUrl){
      var bin=null, dm; try{ bin=atob(String(dataUrl).split(',')[1]||''); }catch(e){}
      dm=bin&&jpegDims(bin); if(!dm||!dm.w||!dm.h) return null;
      imgs.push({name:'Im'+(imgs.length+1),w:dm.w,h:dm.h,data:bin});
      return imgs[imgs.length-1];
    }
    function drawImg(im,x,yy,w,h){ c.push('q '+f(w)+' 0 0 '+f(h)+' '+f(x)+' '+f(H-yy-h)+' cm /'+im.name+' Do Q'); }

    var rooms=(v.rooms||[]).slice().sort(function(a,b){return b.s-a.s;});
    var sum=0; rooms.forEach(function(r){sum+=r.s;});
    var avg=rooms.length?Math.round(sum/rooms.length):0, low=rooms[rooms.length-1];
    var bestDl=(v.dl&&v.dl.best)?v.dl.best:null, bestUl=null;
    rooms.forEach(function(r){ if(r.dl!=null&&(bestDl==null||r.dl>bestDl)) bestDl=r.dl; if(r.ul!=null&&(bestUl==null||r.ul>bestUl)) bestUl=r.ul; });
    var cap=capacityFor(bestDl,bestUl,mode), runs=v.runs||[];

    /* the top: dial and verdict on the left, their own house on the right */
    page(true);
    var hero=pic?addImg(pic):null;
    if(hero) drawImg(hero,0,0,W,HERO); else rect(0,0,W,HERO,NAVY);
    logo(M,46); rtxt(W-M,38,12,true,WHITE,fit(site,270,12,true)); rtxt(W-M,53,9.5,false,SOFT,when);
    var gx=M+48, gy=135;
    dial(gx,gy,43,avg);
    ctxt(gx,gy+9,avg>99?26:31,true,hex(colFor(avg)),String(avg)); ctxt(gx,gy+22,8,false,SOFT,'out of 100');
    txt(M+112,107,17,true,WHITE,biz?'Business WiFi':'Your home WiFi'); stars(M+112,121,avg,6.2,hex('#33476e'));
    txt(M+112,145,9.5,false,SOFT,rooms.length+' room'+(rooms.length===1?'':'s')+' tested');
    if(rooms.length>1) txt(M+112,158,9.5,false,SOFT,'Lowest: '+fit(low.n,hero?96:104,9.5,false)+', '+low.s);
    var vy=hero?206:207;
    wrapTo(gradeLineFor(avg,mode,rooms),hero?244:IN,13.5,true).slice(0,3).forEach(function(l){ txt(M,vy,13.5,true,WHITE,l); vy+=17; });
    if(cap){ vy+=2; wrapTo(cap.line,hero?240:IN,9.5,false).slice(0,3).forEach(function(l){ txt(M,vy,9.5,false,SOFT,l); vy+=12.5; }); }
    if(!hero&&rooms.length){ /* no house for a business: the three figures that matter instead */
      [['Best room',rooms[0].n,String(rooms[0].s)],['Lowest room',low.n,String(low.s)],['Best download',bestUl!=null?'and '+bestUl+' Mbps up':'measured over WiFi',bestDl!=null?bestDl+' Mbps':'Not tested']].forEach(function(t,i){
        var x=300, yy=78+i*35.500; round(x,yy,W-M-x,31,9,PANEL); txt(x+13,yy+14,9.5,true,WHITE,t[0]); txt(x+13,yy+25,8.5,false,SOFT,fit(t[1],130,8.5,false)); rtxt(W-M-13,yy+20.5,13,true,WHITE,t[2]);
      });
    }

    y=HERO; head(rooms.length>1?'Your rooms':'Your room',rooms.length>1?'best first':'',42);
    rooms.forEach(function(r){
      need(44);
      round(M,y,IN,39,10,CARD);
      round(M+10,y+7.5,36,24,12,deep(r.s)); ctxt(M+28,y+24,12.5,true,WHITE,String(r.s));
      txt(M+58,y+17,11.5,true,INK,fit(r.n,250,11.5,true));
      var m=[]; if(r.dl!=null) m.push(r.dl+' Mbps down'); if(r.ul!=null) m.push(r.ul+' up'); m.push(r.lat+' ms delay'); if(r.jit>=18) m.push('unsteady'); if(r.drops) m.push(r.drops+' dropout'+(r.drops===1?'':'s'));
      while(m.length>1&&textW(m.join('  \u00b7  '),9,false)>262) m.pop();
      txt(M+58,y+30.5,9,false,GREY,m.join('  \u00b7  '));
      round(W-M-186,y+16.5,112,6,3,RULE); round(W-M-186,y+16.5,Math.max(6,1.12*r.s),6,3,lit(r.s));
      rtxt(W-M-14,y+23,10,true,deep(r.s),word(r.s));
      y+=44;
    });

    if(cap){
      var cw=(IN-14)/2, wrap=function(L){ return L.map(function(t){ return wrapTo(t,cw-46,9.5,false); }); }, colH=function(L){ return L.reduce(function(h,ls){ return h+ls.length*12+5; },38); };
      var lc=rooms.length>1&&low.dl!=null&&low.dl<bestDl*0.6?capacityFor(low.dl,low.ul,mode):null; /* the same questions, asked of the lowest room */
      var good=wrap(cap.can), okR=wrap(lc?lc.can.slice(0,3):[]), noR=wrap(lc?lc.cant:cap.cant);
      var none=okR.length||noR.length?null:wrapTo('Films, video calls, big files and a busy '+(biz?'office':'household')+' should all be fine at this speed.',cw-32,9.5,false);
      var bh=Math.max(colH(good),none?44+none.length*12.5:colH(okR.concat(noR)));
      head('What this speed can do',null,bh+22);
      round(M,y,cw,bh,12,hex('#e8f6ed')); round(M+cw+14,y,cw,bh,12,noR.length?hex('#fdeeeb'):CARD);
      txt(M+16,y+22,11,true,GOK,lc?'At its best':'Works well'); txt(M+cw+30,y+22,11,true,noR.length?NOK:INK,fit(lc?'In the lowest room, '+low.n:noR.length?'Will struggle':'No obvious limits',cw-32,11,true));
      var yy=y+41, rows2=function(L,x,ok){ L.forEach(function(ls){ tick(x,yy,ok); ls.forEach(function(l,i){ txt(x+15,yy+i*12,9.5,false,INK,l); }); yy+=ls.length*12+5; }); };
      rows2(good,M+16,true); yy=y+41;
      if(none) none.forEach(function(l,i){ txt(M+cw+30,y+40+i*12.5,9.5,false,GREY,l); }); else { rows2(okR,M+cw+30,true); rows2(noR,M+cw+30,false); }
      y+=bh+14;
      txt(M,y,8.5,false,GREY,'A guide, not a promise, from the best speed measured in this survey'+(bestDl!=null?': '+bestDl+' Mbps down'+(bestUl!=null?', '+bestUl+' up':''):'')+'.');
    }

    var adv=adviceFor({n:v.n,rooms:rooms,bb:v.bb,dl:v.dl},mode);
    if(adv.length){
      adv=adv.map(function(a){ var h=wrapTo(a[1],IN-34,11.5,true), b=wrapTo(a[2],IN-34,9.5,false); return {k:a[0],h:h,b:b,t:21+h.length*14.5+b.length*12.5}; });
      head('What we would do',null,adv[0].t);
      adv.forEach(function(a){
        if(need(a.t)) y+=14;
        round(M,y,24,a.t-7,10,a.k==='good'?lit(80):(a.k==='bad'?lit(10):lit(50))); round(M+4,y,IN-4,a.t-7,10,CARD);
        a.h.forEach(function(l,i){ txt(M+18,y+18+i*14.5,11.5,true,INK,l); });
        a.b.forEach(function(l,i){ txt(M+18,y+18.5+a.h.length*14.5+i*12.5,9.5,false,GREY,l); });
        y+=a.t;
      });
    }

    var b=v.bb||{};
    if(b.prov||b.price!=null){
      var rows=[]; /* £ is typed as its number so the file's encoding can never spoil it */
      if(b.prov) rows.push(['Provider',b.prov+(b.pkg?', '+b.pkg:'')]);
      if(b.price!=null) rows.push(['Price',pounds(b.price)+' a month, '+pounds(b.price*12)+' a year']);
      if(b.down!=null) rows.push(['Advertised',b.down+' Mbps'+(b.ming!=null?', at least '+b.ming+' guaranteed':'')]);
      if(v.dl) rows.push(['Best measured here',v.dl.best+' Mbps, over WiFi']);
      if(b.end) rows.push(['Contract ends',/^\d{4}-\d\d$/.test(b.end)?new Date(b.end+'-01T12:00').toLocaleDateString('en-GB',{month:'long',year:'numeric'}):b.end]);
      if(b.backup) rows.push(['Backup internet',b.backup==='no'?'None':b.backup==='yes'?'Yes':b.backup]);
      head('Your broadband deal',null,rows.length*17+20);
      round(M,y,IN,rows.length*17+15,12,CARD);
      rows.forEach(function(r,i){ txt(M+16,y+20+i*17,9.5,false,GREY,r[0]); txt(M+140,y+20+i*17,10,true,INK,fit(r[1],IN-156,10,true)); });
      y+=rows.length*17+19;
    }

    if(runs.length>=2){
      var n2=runs.length, chW=IN-150, chH=74, tr=trendOf(runs), bt=bestBucket(runs), sp=spikeScan(runs);
      head('How it has changed',n2+' surveys saved',chH+60);
      round(M,y,IN,chH+26,12,CARD);
      var pts=runs.map(function(rn,i){ return [M+18+(chW-24)*i/(n2-1), y+14+(chH-14)*(1-rn.avg/100)]; });
      [0,0.5,1].forEach(function(g){ rect(M+18,y+14+(chH-14)*g,chW-24,0.6,RULE); });
      path(pts,BLUE,1.8); pts.forEach(function(p,i){ round(p[0]-3,p[1]-3,6,6,3,lit(runs[i].avg)); });
      txt(M+18,y+chH+16,8.5,false,GREY,day(runs[0].t)); rtxt(M+chW-6,y+chH+16,8.5,false,GREY,day(runs[n2-1].t));
      txt(M+chW+18,y+32,13,true,tr.dir==='up'?deep(80):(tr.dir==='down'?deep(10):INK),tr.dir==='up'?'Improving':(tr.dir==='down'?'Getting worse':'Steady'));
      txt(M+chW+18,y+47,9.5,false,GREY,'Latest survey: '+runs[n2-1].avg);
      y+=chH+42;
      [tr.line,bt?'Best time of day: '+bt.line:'',sp?'Sudden bad patches: '+sp.line:''].forEach(function(t){ if(t) wrapTo(t,IN,9.5,false).forEach(function(l){ need(14); txt(M,y,9.5,false,INK,l); y+=12.5; }); });
      var noted=runs.filter(function(rn){ return rn.note; }).slice(-4).map(function(rn){ return day(rn.t)+': \u201c'+rn.note.slice(0,90)+'\u201d, scored '+rn.avg; });
      if(v.note) noted.unshift(String(v.note).slice(0,140));
      if(noted.length){ need(20+noted.length*13); y+=8; txt(M,y,10.5,true,INK,'Notes'); y+=14; noted.forEach(function(t){ wrapTo(t,IN,9.5,false).slice(0,2).forEach(function(l){ txt(M,y,9.5,false,GREY,l); y+=12.5; }); }); }
    }

    var shots=rooms.filter(function(r){ return v.photos&&v.photos[r.n]; }).slice(0,6).map(function(r){ return {r:r,im:addImg(v.photos[r.n])}; }).filter(function(p){ return p.im; });
    if(shots.length){
      var pw=(IN-24)/3, ph=pw*0.72, i0;
      head('Room photos','taken during the survey',ph+20);
      for(i0=0;i0<shots.length;i0+=3){
        if(need(ph+22)) y+=14; /* each row of photos moves to a new page whole, so nothing is cut */
        shots.slice(i0,i0+3).forEach(function(p,ci){
          var a=p.im.h/p.im.w, dw=pw, dh=pw*a; if(dh>ph){ dh=ph; dw=ph/a; }
          drawImg(p.im,M+ci*(pw+12),y,dw,dh); txt(M+ci*(pw+12),y+dh+12,9,true,GREY,fit(p.r.n,pw-24,9,true)+', '+p.r.s);
        });
        y+=ph+24;
      }
    }

    /* an open door, if there is room for it on the page */
    if(y+20+58<=H-FOOT-12){
      y+=16; round(M,y,IN,54,14,NAVY);
      txt(M+18,y+22,12,true,WHITE,'Want a hand with any of it?');
      txt(M+18,y+38,9.5,false,SOFT,'We fix black-spots and fit mesh WiFi properly across Dorset, and a techie will look at this report for free.');
      c.links.push([M,y,IN,54,'https://365techies.co.uk/wifi-support/']);
    }
    pages.forEach(function(pc,i4){ c=pc; footer(i4+1,pages.length); });

    /* put the file together: two built-in fonts, any pictures, then a page, its drawing and its links */
    var out='', offs=[], imgBase=5, ids=imgBase+imgs.length, plan=pages.map(function(pc){ var p={page:ids,stream:pc.join(NL),links:pc.links}; ids+=2+pc.links.length; return p; });
    function push(str){ offs.push(out.length); out+=str; }
    out='%PDF-1.4'+NL;
    var res='<</Font<</F1 3 0 R/F2 4 0 R>>'+(imgs.length?'/XObject<<'+imgs.map(function(im,ii){ return '/'+im.name+' '+(imgBase+ii)+' 0 R'; }).join('')+'>>':'')+'>>';
    push('1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj'+NL);
    push('2 0 obj<</Type/Pages/Kids['+plan.map(function(p){ return p.page+' 0 R'; }).join(' ')+']/Count '+pages.length+'>>endobj'+NL);
    push('3 0 obj<</Type/Font/Subtype/Type1/BaseFont/Helvetica/Encoding/WinAnsiEncoding>>endobj'+NL);
    push('4 0 obj<</Type/Font/Subtype/Type1/BaseFont/Helvetica-Bold/Encoding/WinAnsiEncoding>>endobj'+NL);
    imgs.forEach(function(im,ii){
      push((imgBase+ii)+' 0 obj<</Type/XObject/Subtype/Image/Width '+im.w+'/Height '+im.h+'/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length '+im.data.length+'>>stream'+NL+im.data+NL+'endstream endobj'+NL);
    });
    plan.forEach(function(p){
      push(p.page+' 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 '+W+' '+H+']/Resources'+res+'/Contents '+(p.page+1)+' 0 R/Annots['+p.links.map(function(l,i){ return (p.page+2+i)+' 0 R'; }).join(' ')+']>>endobj'+NL);
      push((p.page+1)+' 0 obj<</Length '+p.stream.length+'>>stream'+NL+p.stream+NL+'endstream endobj'+NL);
      p.links.forEach(function(l,i){ push((p.page+2+i)+' 0 obj<</Type/Annot/Subtype/Link/Border[0 0 0]/Rect['+[l[0],H-l[1]-l[3],l[0]+l[2],H-l[1]].map(f).join(' ')+']/A<</S/URI/URI('+l[4]+')>>>>endobj'+NL); });
    });
    var xrefPos=out.length, count=offs.length+1;
    out+='xref'+NL+'0 '+count+NL+'0000000000 65535 f '+NL;
    offs.forEach(function(o){ out+=('0000000000'+o).slice(-10)+' 00000 n '+NL; });
    out+='trailer<</Size '+count+'/Root 1 0 R>>'+NL+'startxref'+NL+xrefPos+NL+'%%EOF';
    var bytes=new Uint8Array(out.length);
    for(var bi=0;bi<out.length;bi++) bytes[bi]=out.charCodeAt(bi)&0xFF;
    return bytes;
  }
  function pdfSave(bytes,fname){
    var blob=new Blob([bytes],{type:'application/pdf'});
    var a=document.createElement('a');
    a.href=URL.createObjectURL(blob);
    a.download=fname||'365-techies-wifi-report.pdf';
    document.body.appendChild(a); a.click();
    setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); },900);
  }
  function pdfDownloadFor(v,mode){
    if(!v||!v.rooms||!v.rooms.length) return false;
    function go(pic){ try{ pdfSave(buildPdf(v,mode,pic)); }catch(e){ if(pic) go(null); } } /* a picture that fails never costs them the report */
    logE('pdf');
    if(mode!=='business'&&window.WF_HOUSE) window.WF_HOUSE(v.rooms,go); else go(null);
    return true;
  }
  function curView(){
    return {n:doc.siteName,rooms:doc.rooms,bb:doc.bb,dl:doc.dl,runs:doc.runs||[],photos:doc.photos||{},note:doc.note||''};
  }
  function pdfDownload(){
    if(!doc||!doc.rooms.length) return false;
    return pdfDownloadFor(curView(),doc.mode||'home');
  }
  try{ window.__wfPdf=function(){ return doc&&doc.rooms.length?buildPdf(curView(),doc.mode||'home'):null; }; }catch(e){}
  var pagePdfBtn=$('#wf-pdf');
  if(pagePdfBtn) pagePdfBtn.addEventListener('click',function(){
    if(!pdfDownload()){
      var t=pagePdfBtn.textContent;
      pagePdfBtn.textContent='Test a room first, then the report unlocks';
      setTimeout(function(){ pagePdfBtn.textContent=t; },1900);
    }
  });

  /* ---------- multi-site: local sites, dashboard cards, totals ---------- */
  function stashCur(){
    return {n:doc.siteName,rooms:doc.rooms,bb:doc.bb,dl:doc.dl,sent:doc.sent,events:doc.events,updated:doc.updated,runs:doc.runs||[],photos:doc.photos||{},note:doc.note||''};
  }
  function loadSiteObj(st){
    doc.siteName=st.n||'Site'; doc.rooms=st.rooms||[]; doc.bb=st.bb||{};
    doc.dl=st.dl||null; doc.sent=!!st.sent; doc.events=st.events||[];
    doc.runs=st.runs||[]; doc.photos=st.photos||{}; doc.note=st.note||'';
    BB.forEach(function(k){ var e=bbEl(k); if(e) e.value=''; });
    fillBB();
  }
  function siteViews(){
    var v=[{n:doc.siteName,rooms:doc.rooms,bb:doc.bb,dl:doc.dl,sent:doc.sent,cur:true,idx:-1}];
    (doc.sites||[]).forEach(function(st,i){ v.push({n:st.n,rooms:st.rooms||[],bb:st.bb||{},dl:st.dl,sent:!!st.sent,cur:false,idx:i}); });
    return v;
  }
  function pctOf(v){
    var d=0;
    if(v.rooms.some(function(r){return /router/i.test(r.n);})) d++;
    if(v.rooms.length>=3) d++;
    if(v.dl) d++;
    if(v.bb&&v.bb.prov&&v.bb.price!=null) d++;
    if(v.rooms.length>=3&&v.dl&&v.bb&&v.bb.prov) d++;
    return Math.round(d/5*100);
  }
  function statusOf(v){
    if(v.rooms.length<3) return [v.rooms.length?'Survey part done':'Not tested yet','#8a9ab5'];
    var worst=101,sum=0;
    v.rooms.forEach(function(r){ sum+=r.s; if(r.s<worst) worst=r.s; });
    var avg=sum/v.rooms.length;
    var tgt=(doc&&doc.mode==='business')?60:45;
    if(avg<45) return ['Weak','#d9402c'];
    if(worst<tgt||v.bb.backup==='no') return ['Worth a look','#d98a00'];
    if(avg>=75) return ['Good','#0a9a3c'];
    return ['Fair','#0a9a3c'];
  }
  function addSite(name){
    if((doc.sites||[]).length>=8) return;
    doc.sites=doc.sites||[];
    doc.sites.push(stashCur());
    doc.siteName=name; doc.rooms=[]; doc.bb={}; doc.dl=null; doc.sent=false; doc.events=[];
    logE('added');
    BB.forEach(function(k){ var e=bbEl(k); if(e) e.value=''; });
    save(); renderAll();
    var st=document.querySelector('.wf__stage'); if(st) st.scrollIntoView({behavior:'smooth',block:'center'});
  }
  function switchSite(i){
    var target=(doc.sites||[])[i]; if(!target) return;
    doc.sites[i]=stashCur();
    loadSiteObj(target);
    logE('sw');
    save(); renderAll();
  }
  function renderSites(){
    var grid=$('#ws-grid'), tot=$('#ws-totals'); if(!grid||!doc) return;
    var views=siteViews();
    grid.innerHTML='';
    views.forEach(function(v){
      var cardEl=el('div','ws__card'+(v.cur?' iscur':''));
      var head=el('div','ws__head');
      var ring=el('div','ws__ring');
      var st=statusOf(v), pct=pctOf(v);
      ring.style.setProperty('--ws-pct',String(pct));
      ring.style.setProperty('--ws-col',st[1]);
      ring.appendChild(el('div','ws__ringin',v.rooms.length?String(pct):'\u2013'));
      var hb=el('div','');
      hb.appendChild(el('p','ws__name',v.n));
      var stEl=el('span','ws__status',st[0]);
      hb.appendChild(stEl);
      head.appendChild(ring); head.appendChild(hb);
      cardEl.appendChild(head);
      var bits=v.rooms.length?[v.rooms.length+' room'+(v.rooms.length===1?'':'s')]:[];
      if(v.bb&&v.bb.price!=null) bits.push('£'+v.bb.price+' a month');
      if(v.dl) bits.push(v.dl.best+' Mbps best');
      if(bits.length) cardEl.appendChild(el('p','ws__meta',bits.join(' · ')));
      var flags=el('div','ws__flags');
      if(v.bb&&v.bb.backup==='no') flags.appendChild(el('span','ws__flag bad','no backup'));
      if(v.bb&&v.bb.end){
        var em=/^(\d{4})-(0?[1-9]|1[0-2])$/.exec(v.bb.end);
        if(em){ var now=new Date(); var m=(+em[1]-now.getFullYear())*12+(+em[2]-1-now.getMonth());
          if(m<0) flags.appendChild(el('span','ws__flag bad','out of contract'));
          else if(m<=3) flags.appendChild(el('span','ws__flag',m?'ends in '+m+' month'+(m===1?'':'s'):'ends this month'));
        }
      }
      if(flags.children.length) cardEl.appendChild(flags);
      var acts=el('div','ws__acts');
      var hb2=el('button','','History'); hb2.type='button';
      hb2.addEventListener('click',function(){ openHistory(v.cur?-1:v.idx); });
      var rb2=el('button','','Rename'); rb2.type='button';
      rb2.addEventListener('click',function(){ renameSite(v.cur?-1:v.idx); });
      if(v.cur){
        var cb=el('button','cur','This one'); cb.type='button'; acts.appendChild(cb);
        acts.appendChild(hb2); acts.appendChild(rb2);
        var dc=el('button','','Remove'); dc.type='button';
        dc.addEventListener('click',function(){
          if(!confirm('Remove “'+v.n+'” and its survey from this device?'+(doc.sites&&doc.sites.length?' Your next site will take its place.':' You’ll get a fresh empty survey.'))) return;
          if(doc.sites&&doc.sites.length){ var t2=doc.sites.splice(0,1)[0]; loadSiteObj(t2); }
          else {
            doc.siteName=homeName(doc.mode); doc.rooms=[]; doc.bb={}; doc.dl=null; doc.sent=false; doc.events=[];
            doc.runs=[]; doc.photos={}; doc.note='';
            BB.forEach(function(k){ var e2=bbEl(k); if(e2) e2.value=''; });
            fillBB();
          }
          save(); renderAll();
        });
        acts.appendChild(dc);
      }
      else {
        var ob=el('button','','Open'); ob.type='button';
        ob.addEventListener('click',function(){ switchSite(v.idx); });
        acts.appendChild(ob);
        acts.appendChild(hb2); acts.appendChild(rb2);
        var db=el('button','','Remove'); db.type='button';
        db.addEventListener('click',function(){
          if(confirm('Remove the site “'+v.n+'” and its survey from this device?')){ doc.sites.splice(v.idx,1); save(); renderSites(); }
        });
        acts.appendChild(db);
      }
      cardEl.appendChild(acts);
      grid.appendChild(cardEl);
    });
    /* totals strip: only meaningful with data */
    if(tot){
      tot.innerHTML='';
      var withPrice=views.filter(function(v){return v.bb&&v.bb.price!=null;});
      var noBackup=views.filter(function(v){return v.bb&&v.bb.backup==='no';}).length;
      var renew=0;
      views.forEach(function(v){ if(v.bb&&v.bb.end){ var em=/^(\d{4})-(0?[1-9]|1[0-2])$/.exec(v.bb.end);
        if(em){ var now=new Date(); var m=(+em[1]-now.getFullYear())*12+(+em[2]-1-now.getMonth()); if(m<=3) renew++; } } });
      if(views.length>1||withPrice.length){
        var mo=0; withPrice.forEach(function(v){ mo+=v.bb.price; });
        mo=Math.round(mo*100)/100;
        var bodyBits=[];
        if(withPrice.length) bodyBits.push('Broadband across '+withPrice.length+' place'+(withPrice.length===1?'':'s')+': £'+mo+' a month, £'+(Math.round(mo*12*100)/100)+' a year.');
        if(renew) bodyBits.push(renew+' contract'+(renew===1?'':'s')+' in the renewal window.');
        if(noBackup) bodyBits.push(noBackup+' place'+(noBackup===1?'':'s')+' with no backup connection.');
        if(bodyBits.length) tot.appendChild(card(noBackup||renew?'warn':'', views.length+' place'+(views.length===1?'':'s')+' on this device', bodyBits.join(' ')).d);
      }
    }
  }
  /* ---------- per-site history panel: runs, insights, per-run reports ---------- */
  var wh=$('#wh'), whTarget=-1; /* -1 = current site, else doc.sites index */
  function whSiteObj(){ return whTarget<0?null:(doc.sites||[])[whTarget]; }
  function whView(){
    if(whTarget<0) return curView();
    var st=whSiteObj(); if(!st) return null;
    return {n:st.n,rooms:st.rooms||[],bb:st.bb||{},dl:st.dl,runs:st.runs||[],photos:st.photos||{},note:st.note||''};
  }
  function openHistory(idx){
    if(!wh||!doc) return;
    whTarget=(idx==null?-1:idx);
    var v=whView(); if(!v) return;
    var wasHidden=wh.hidden;
    wh.hidden=false;
    try{ document.documentElement.style.overflow='hidden'; }catch(e){}
    if(wasHidden) ovOpen('wh'); /* re-renders (note saves) must not stack history */
    $('#wh-name').textContent=v.n;
    $('#wh-count').textContent=(v.runs.length||'No')+' saved run'+(v.runs.length===1?'':'s');
    var noteEl=$('#wh-note'); if(noteEl) noteEl.value=v.note||'';
    var ins=$('#wh-insights'); ins.innerHTML='';
    var tr=trendOf(v.runs);
    ins.appendChild(card(tr.dir==='down'?'warn':(tr.dir==='up'?'good':''),
      tr.dir==='up'?'Improving':(tr.dir==='down'?'Getting worse':'The trend'),tr.line).d);
    var bt=bestBucket(v.runs); if(bt) ins.appendChild(card('','Best time of day',bt.line).d);
    var sp=spikeScan(v.runs); if(sp) ins.appendChild(card('warn','Sudden bad patches',sp.line).d);
    if(v.rooms.length>1){
      var rk=v.rooms.slice().sort(function(a,b){return b.s-a.s;});
      ins.appendChild(card('good','Best room to worst',
        rk.map(function(r,i){ return (i+1)+'. '+r.n+' ('+r.s+')'; }).join(' \u00b7 ')+'. Lowest: '+rk[rk.length-1].n+'.').d);
    }
    var runsEl=$('#wh-runs'); runsEl.innerHTML='';
    if(!v.runs.length) runsEl.appendChild(card('','No runs saved yet','Finish a survey and look at its report. Each one lands here by itself, and together they tell the real story.').d);
    v.runs.slice().reverse().forEach(function(rn,ri){
      var i0=v.runs.length-1-ri, prev=i0>0?v.runs[i0-1]:null;
      var row=el('div','ws__card');
      var head=el('div','');
      head.style.cssText='display:flex;align-items:center;gap:.6rem;flex-wrap:wrap';
      var d2=new Date(rn.t);
      head.appendChild(el('span','ws__name',d2.toLocaleDateString('en-GB',{day:'numeric',month:'short'})+' '+hhmm(rn.t)));
      var sc=el('span','',String(rn.avg)); sc.style.cssText='font-weight:800;color:'+colFor(rn.avg);
      head.appendChild(sc);
      starRowInto(head,rn.avg);
      if(prev){
        var dd=rn.avg-prev.avg;
        var ar=el('span','',dd>2?'\u25b2 +'+dd:(dd<-2?'\u25bc '+dd:'\u25a0'));
        ar.style.cssText='font-size:1rem;color:'+(dd>2?'#46e08a':(dd<-2?'#ff8372':'#b9cbe6'));
        head.appendChild(ar);
      }
      head.appendChild(el('span','ws__meta',rn.rooms.length+' room'+(rn.rooms.length===1?'':'s')+(rn.note?' \u00b7 \u201c'+rn.note+'\u201d':'')));
      row.appendChild(head);
      var det=el('div',''); det.hidden=true; det.style.cssText='margin-top:.6rem;display:grid;gap:.35rem';
      row.appendChild(det);
      var acts=el('div','ws__acts');
      var vb=el('button','','View'); vb.type='button';
      vb.addEventListener('click',function(){
        if(!det.hidden){ det.hidden=true; vb.textContent='View'; return; }
        det.hidden=false; vb.textContent='Hide'; det.innerHTML='';
        rn.rooms.slice().sort(function(a,b){return b.s-a.s;}).forEach(function(r){
          var l=el('div','');
          l.style.cssText='display:grid;grid-template-columns:minmax(70px,1fr) 3fr auto;gap:.6rem;align-items:center;font-size:1rem';
          l.appendChild(el('span','',r.n));
          var bar=el('div',''); bar.style.cssText='height:8px;border-radius:999px;background:rgba(170,205,255,.16);overflow:hidden';
          var fill=el('span',''); fill.style.cssText='display:block;height:100%;width:0;border-radius:999px;transition:width .8s ease;background:'+colFor(r.s);
          bar.appendChild(fill); l.appendChild(bar);
          l.appendChild(el('span','',r.s+(r.dl!=null?' \u00b7 '+r.dl+'Mb':'')));
          det.appendChild(l);
          setTimeout(function(){ fill.style.width=Math.max(3,r.s)+'%'; },40);
        });
      });
      acts.appendChild(vb);
      var pb=el('button','','PDF'); pb.type='button';
      pb.addEventListener('click',function(){
        var vv=whView()||v; /* re-read so a just-edited conditions note is included */
        pdfDownloadFor({n:vv.n,rooms:rn.rooms,bb:vv.bb,dl:vv.dl,runs:vv.runs.slice(0,i0+1),photos:vv.photos,note:vv.note},rn.mode||'home');
      });
      acts.appendChild(pb);
      var nb=el('button','','Note'); nb.type='button';
      nb.addEventListener('click',function(){
        var t3=prompt('A note for this survey: what changed, or what conditions were like (e.g. \u201cnew mesh node\u201d, \u201cheatwave\u201d):',rn.note||'');
        if(t3==null) return;
        rn.note=String(t3).slice(0,200); save(); openHistory(whTarget);
      });
      acts.appendChild(nb);
      row.appendChild(acts);
      runsEl.appendChild(row);
    });
  }
  function whCloseCore(){
    wh.hidden=true;
    try{ document.documentElement.style.overflow=''; }catch(e){}
  }
  function whClose(){ whCloseCore(); ovDone('wh'); }
  if(wh){
    ovClosers.wh={isOpen:function(){return !wh.hidden;},close:whCloseCore};
    var whX=$('#wh-x'); if(whX) whX.addEventListener('click',whClose);
    var whBack=$('#wh-back'); if(whBack) whBack.addEventListener('click',whClose);
    document.addEventListener('keydown',function(e){ if(!wh.hidden&&e.key==='Escape') whClose(); });
    var whNote=$('#wh-note');
    if(whNote) whNote.addEventListener('change',function(){
      var val=String(whNote.value||'').slice(0,300);
      if(whTarget<0) doc.note=val; else if(whSiteObj()) whSiteObj().note=val;
      save();
    });
  }
  function renameSite(idx){
    var cur=idx==null||idx<0;
    var oldN=cur?doc.siteName:((doc.sites||[])[idx]||{}).n;
    var t=prompt('New name for this site:',oldN||'');
    if(t==null) return;
    var nm=String(t).replace(/\s+/g,' ').trim().slice(0,40);
    if(!nm) return;
    if(cur) doc.siteName=nm; else if((doc.sites||[])[idx]) doc.sites[idx].n=nm;
    save(); renderAll();
  }
  var wsAdd=$('#ws-add'), wsNew=$('#ws-new'), wsName=$('#ws-name'), wsCreate=$('#ws-create');
  if(wsAdd) wsAdd.addEventListener('click',function(){
    if(!booted||!doc) return;
    if((doc.sites||[]).length>=8){ wsAdd.textContent='That\u2019s the most it can hold (9)'; return; }
    if(wsNew){ wsNew.hidden=false; if(wsName) wsName.focus(); }
  });
  if(wsCreate) wsCreate.addEventListener('click',function(){
    var nm=(wsName&&wsName.value?wsName.value:'').replace(/\s+/g,' ').trim().slice(0,40);
    if(!nm){ if(wsName) wsName.focus(); return; }
    if(wsName) wsName.value='';
    if(wsNew) wsNew.hidden=true;
    addSite(nm);
  });

  /* ---------- room quest: the one-screen game mode ---------- */
  var wq=$('#wq'), wqOpen=$('#wq-open');
  var qPending=false, qPendRoom='', qGo=null; /* pressed before the saved survey had loaded */
  if(wq&&wqOpen){(function(){
    var DOWNQ='https://speed.cloudflare.com/__down?bytes=';
    var q={on:false,room:'',poll:null,cancel:false,count:null,fx:[]};
    var E={pick:$('#wq-pick'),test:$('#wq-test'),res:$('#wq-res'),chips:$('#wq-chips'),name:$('#wq-name'),
           go:$('#wq-go'),roomEl:$('#wq-room'),dial:$('#wq-dial'),num:$('#wq-num'),unit:$('#wq-unit'),
           phase:$('#wq-phase'),tip:$('#wq-tip'),stamp:$('#wq-stamp'),score:$('#wq-score'),mini:$('#wq-mini'),
           vline:$('#wq-vline'),next:$('#wq-next'),fin:$('#wq-finish'),x:$('#wq-x'),rail:$('#wq-rail'),
           count:$('#wq-count'),burst:$('#wq-burst'),mode:$('#wq-mode'),modeHome:$('#wq-mode-home'),
           modeBiz:$('#wq-mode-biz'),modeSwap:$('#wq-modeswap'),viewRep:$('#wq-viewrep'),sndBtn:$('#wq-snd'),
           rep:$('#wq-rep'),repBtn:$('#wq-rep-btn'),repBack:$('#wq-rep-back'),pdfBtn:$('#wq-pdf'),
           gradeNum:$('#wq-gradenum'),gradeStars:$('#wq-gradestars'),gradeLine:$('#wq-gradeline'),
           repRooms:$('#wq-reprooms'),repAdvice:$('#wq-repadvice')};
    for(var k in E){ if(!E[k]) return; }
    var reduceQ=false; try{reduceQ=matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){}
    var engineGo=$('#wf-go');
    function engineRunning(){ return !!window.WF_RUN; }
    function qShow(step){ E.mode.hidden=(step!=='mode'); E.pick.hidden=(step!=='pick'); E.test.hidden=(step!=='test'); E.res.hidden=(step!=='res'); E.rep.hidden=(step!=='rep'); }
    function qDial(pct,col){
      E.dial.style.setProperty('--wq-pct',String(Math.max(0,Math.min(100,pct))));
      if(col) E.dial.style.setProperty('--wq-col',col);
    }
    function qRail(){
      E.count.textContent=''; E.count.appendChild(el('span','wq__cn',doc.siteName+' \u00b7 ')); E.count.appendChild(document.createTextNode(doc.rooms.length?doc.rooms.length+' room'+(doc.rooms.length===1?'':'s'):'no rooms yet'));
      E.rail.innerHTML='';
      doc.rooms.slice().sort(function(a,b){return b.t-a.t;}).forEach(function(r){
        var p=el('span','wq__pip',r.n+' '+r.s);
        p.style.setProperty('--b',darkFor(r.s));
        E.rail.appendChild(p);
      });
    }
    function qChips(){
      E.chips.innerHTML='';
      presetsFor().forEach(function(p){
        var match=null;
        for(var i=0;i<doc.rooms.length;i++){ if(doc.rooms[i].n.toLowerCase()===p.toLowerCase()){ match=doc.rooms[i]; break; } }
        var b=el('button','',''); b.type='button';
        b.appendChild(document.createTextNode(p));
        if(match){ b.className='isdone'; var sc=el('span','sc',String(match.s)); sc.style.setProperty('--b',darkFor(match.s)); b.appendChild(sc); }
        b.addEventListener('click',function(){ qStart(p); });
        E.chips.appendChild(b);
      });
      if(E.viewRep) E.viewRep.hidden=!doc.rooms.length;
      if(E.modeSwap) E.modeSwap.textContent=doc.mode==='business'?'Set up for a business. Change it':'Set up for a home. Change it';
    }
    function sndUi(){
      if(!E.sndBtn) return;
      E.sndBtn.setAttribute('aria-pressed',snd.on?'true':'false');
    }
    var qLabel=wqOpen.textContent;
    function qOpenFn(){
      if(!booted||!doc){ qPending=true; wqOpen.textContent='One moment\u2026'; return; }
      wq.hidden=false; q.on=true; wq.className='wq';
      try{ document.documentElement.style.overflow='hidden'; }catch(e){}
      ovOpen('wq');
      if(doc.snd&&!snd.on){ if(sndInit()) snd.on=true; }
      sndUi();
      if(!doc.mode){ qShow('mode'); } else { qShow('pick'); qChips(); }
      qRail();
      try{ E.x.focus(); }catch(e){}
    }
    function qCloseCore(){
      q.cancel=true; clearInterval(q.poll); clearInterval(q.count); qFxClear();
      wq.hidden=true; q.on=false;
      try{ document.documentElement.style.overflow=''; }catch(e){}
      if(engineRunning()&&engineGo) engineGo.click();
      save(); renderAll();
    }
    function qClose(){ qCloseCore(); ovDone('wq'); }
    ovClosers.wq={isOpen:function(){return q.on;},close:qCloseCore};
    wqOpen.addEventListener('click',qOpenFn);
    /* a room pressed on the house: straight into that room's test */
    function qRoom(n){
      n=String(n||'').slice(0,40);
      if(!booted||!doc){ qPendRoom=n; qOpenFn(); return; }
      if(!doc.mode) doc.mode='home';
      if(!q.on) qOpenFn();
      if(q.on&&n) qStart(n);
    }
    document.addEventListener('wf:testroom',function(e){ qRoom(e.detail); });
    document.addEventListener('wf:mode',function(e){ if(!booted||!doc) return; setPlace(e.detail==='business'?'business':'home'); save(); renderNamerChips(); renderAll(); if(q.on) qChips(); });
    qGo=function(){ wqOpen.textContent=qLabel; if(qPendRoom){ var n=qPendRoom; qPendRoom=''; qRoom(n); } else qOpenFn(); };
    E.x.addEventListener('click',qClose);
    E.fin.addEventListener('click',qClose);
    var backB=$('#wq-back');
    if(backB) backB.addEventListener('click',qClose);
    document.addEventListener('keydown',function(e){ if(q.on&&e.key==='Escape') qClose(); });
    E.go.addEventListener('click',function(){
      var n=(E.name.value||'').replace(/\s+/g,' ').trim().slice(0,40);
      if(!n){ E.name.focus(); return; }
      E.name.value=''; qStart(n);
    });
    E.next.addEventListener('click',function(){ wq.className='wq'; qShow('pick'); qChips(); qRail(); });
    function setMode(m){ setPlace(m); save(); sPop(); wq.className='wq'; qShow('pick'); qChips(); renderNamerChips(); renderAll(); }
    if(E.modeHome) E.modeHome.addEventListener('click',function(){ setMode('home'); });
    if(E.modeBiz) E.modeBiz.addEventListener('click',function(){ setMode('business'); });
    if(E.modeSwap) E.modeSwap.addEventListener('click',function(){ qShow('mode'); });
    var exitBtn=$('#wq-exit');
    if(exitBtn) exitBtn.addEventListener('click',qClose);
    if(E.sndBtn) E.sndBtn.addEventListener('click',function(){
      if(!snd.on){ if(sndInit()){ snd.on=true; sPop(); } }
      else snd.on=false;
      doc.snd=snd.on; save(); sndUi();
    });
    if(E.viewRep) E.viewRep.addEventListener('click',function(){ qReport(); });
    if(E.repBtn) E.repBtn.addEventListener('click',function(){ qReport(); });
    var resPhoto=$('#wq-photo');
    if(resPhoto) resPhoto.addEventListener('click',function(){ if(q.room) photoPick(q.room); });
    if(E.repBack) E.repBack.addEventListener('click',function(){ qFxClear(); clearInterval(q.count); wq.className='wq'; qShow('pick'); qChips(); qRail(); });
    if(E.pdfBtn) E.pdfBtn.addEventListener('click',function(){
      if(pdfDownload()) sGood();
    });
    var emailBtn=$('#wq-email');
    if(emailBtn) emailBtn.addEventListener('click',function(){
      qClose();
      setTimeout(function(){ var f=$('#wf-send'), n=$('#wfs-name'); if(f) f.scrollIntoView({behavior:reduceQ?'auto':'smooth',block:'start'}); if(n&&matchMedia('(pointer:fine)').matches) n.focus({preventScroll:true}); },120);
    });
    var mailBtn=$('#wq-mail');
    if(mailBtn) mailBtn.addEventListener('click',function(){
      if(!doc.rooms.length) return;
      pdfDownload(); /* the PDF saves first so the visitor can attach it */
      mailBtn.textContent='The PDF has been saved. Attach it to the email that just opened.';
      var rooms3=doc.rooms.slice().sort(function(a,b){return b.s-a.s;});
      var sum3=0; rooms3.forEach(function(r){sum3+=r.s;});
      var body3='Hi 365 Techies,%0A%0AMy WiFi survey for "'+encodeURIComponent(doc.siteName)+'" scored '+Math.round(sum3/rooms3.length)+'/100 across '+rooms3.length+' rooms.%0A%0AI\u2019m attaching the PDF report this tool just downloaded. Please take a look and reply with honest advice.%0A%0AThanks';
      location.href='mailto:help@365techies.co.uk?subject='+encodeURIComponent('WiFi survey report \u2014 '+doc.siteName)+'&body='+body3;
    });
    function qFx(fn,ms){ q.fx.push(setTimeout(fn,ms)); }
    function qFxClear(){ q.fx.forEach(function(t){ clearTimeout(t); }); q.fx=[]; }
    function qReport(){
      if(!doc.rooms.length){ qShow('pick'); qChips(); return; }
      qFxClear();
      wq.className='wq';
      qShow('rep');
      var rooms=doc.rooms.slice().sort(function(a,b){return b.s-a.s;});
      var sum=0; rooms.forEach(function(r){sum+=r.s;});
      var avg=Math.round(sum/rooms.length);
      /* snapshot this run into the site history (dedupe: skip if nothing changed) */
      try{
        doc.runs=doc.runs||[];
        var rkey=JSON.stringify(rooms.map(function(r){return [r.n,r.s,r.dl];}));
        var last=doc.runs.length?doc.runs[doc.runs.length-1]:null;
        var lkey=last?JSON.stringify(last.rooms.map(function(r){return [r.n,r.s,r.dl];})):null;
        if(rkey!==lkey){
          doc.runs.push({t:Date.now(),mode:doc.mode||'home',avg:avg,note:'',
            rooms:rooms.map(function(r){return {n:r.n,s:r.s,lat:r.lat,jit:r.jit,dl:r.dl,ul:r.ul};})});
          if(doc.runs.length>40) doc.runs.shift();
          save();
        }
      }catch(e){}
      /* graded count-up with ticks */
      E.gradeNum.style.color=colFor(avg);
      clearInterval(q.count);
      if(reduceQ) E.gradeNum.textContent=String(avg);
      else {
        var shown=0, step=Math.max(1,Math.round(avg/24)), tick=0;
        E.gradeNum.textContent='0';
        q.count=setInterval(function(){
          shown+=step; tick++;
          if(tick%3===0) sTick();
          if(shown>=avg){ shown=avg; clearInterval(q.count); }
          E.gradeNum.textContent=String(shown);
        },28);
      }
      /* star row pops in with sounds */
      E.gradeStars.innerHTML='';
      var halves=starHalves(avg), i;
      for(i=0;i<5;i++){
        (function(i2){
          var st=halves>=(i2+1)*2?2:(halves===i2*2+1?1:0);
          var sv=starSvg(st); sv.setAttribute('class','wq__star');
          E.gradeStars.appendChild(sv);
          qFx(function(){
            sv.setAttribute('class','wq__star on');
            if(st>0) sStar(i2);
          }, reduceQ?0:350+i2*160);
        })(i);
      }
      E.gradeLine.textContent=gradeLineFor(avg,doc.mode||'home',rooms);
      /* room rows slide in, bars grow */
      E.repRooms.innerHTML='';
      rooms.forEach(function(r,idx){
        var row=el('div','wq__reprow');
        var nEl=el('span','rn',r.n);
        var stEl=el('span','rs');
        starRowInto(stEl,r.s);
        var meta=el('span','rm',(r.dl!=null?r.dl+' Mbps down, ':'')+(r.ul!=null?r.ul+' up \u00b7 ':'')+r.lat+' ms delay');
        var bar=el('div','wq__rbar');
        var fill=document.createElement('span');
        fill.style.background=colFor(r.s);
        bar.appendChild(fill);
        row.appendChild(nEl); row.appendChild(stEl); row.appendChild(meta); row.appendChild(bar);
        if(!reduceQ) row.style.animationDelay=(0.15+idx*0.09)+'s';
        row.className='wq__reprow in';
        E.repRooms.appendChild(row);
        qFx(function(){ fill.style.width=Math.max(3,r.s)+'%'; }, reduceQ?0:250+idx*90);
      });
      /* honest capacity card first: what this speed actually supports */
      E.repAdvice.innerHTML='';
      var bd2=(doc.dl&&doc.dl.best)?doc.dl.best:null, bu2=null;
      rooms.forEach(function(r){ if(r.dl!=null&&(bd2==null||r.dl>bd2)) bd2=r.dl; if(r.ul!=null&&(bu2==null||r.ul>bu2)) bu2=r.ul; });
      var cap2=capacityFor(bd2,bu2,doc.mode||'home');
      if(cap2){
        var cc2=card(cap2.cant.length?'':'good','What this speed can do',cap2.line), ul2=el('ul','wq__can');
        cap2.can.forEach(function(t){ ul2.appendChild(el('li','',t)); }); cap2.cant.forEach(function(t){ var li=el('li','no'); li.appendChild(el('span','sr-only','Will struggle: ')); li.appendChild(document.createTextNode(t)); ul2.appendChild(li); });
        cc2.d.appendChild(ul2); cc2.d.appendChild(el('p','wq__small','A guide, not a promise, from the best speed measured over WiFi.')); E.repAdvice.appendChild(cc2.d);
      }
      /* history verdict card, when there is a story to tell */
      if((doc.runs||[]).length>=3){
        var tr2=trendOf(doc.runs);
        E.repAdvice.appendChild(card(tr2.dir==='down'?'warn':(tr2.dir==='up'?'good':''),
          'Your history says',tr2.line+' The full story is under \u201cEvery place, one glance\u201d, in History.').d);
      }
      adviceFor({n:doc.siteName,rooms:rooms,bb:doc.bb,dl:doc.dl},doc.mode||'home').forEach(function(a){
        E.repAdvice.appendChild(card(a[0],a[1],a[2]).d);
      });
      var mc=card('','Want it looked after for you?','With monthly support you get honest WiFi advice from a real local team, your surveys saved in your own portal, and a full computer service every 6 weeks. '); link(mc.p,'/monthly-it-support/','See the plans'); mc.p.appendChild(document.createTextNode(', or ring ')); link(mc.p,'tel:+441202775566','01202 775566'); mc.p.appendChild(document.createTextNode('.')); E.repAdvice.appendChild(mc.d);
      if(avg>=75&&!reduceQ){ qFx(qBurst,900); qFx(sGreat,350); }
      else if(!reduceQ) qFx(sGood,350);
    }
    function qStart(room){
      var isNew=!doc.rooms.some(function(r){ return r.n.toLowerCase()===room.toLowerCase(); });
      if(isNew&&doc.rooms.length>=20){
        E.name.placeholder='That is 20 rooms, the limit'; qShow('pick');
        return;
      }
      q.room=room; q.cancel=false;
      E.roomEl.textContent=room;
      qShow('test'); wq.className='wq is-pulse';
      E.unit.textContent='Signal'; E.num.textContent='\u2014'; E.num.style.color='#fff'; qDial(0,'#4fb4f5');
      E.phase.textContent='Checking the signal\u2026';
      E.tip.textContent='Stand still, like taking a photo.';
      /* restart the engine so this room gets a clean measurement window */
      if(engineGo){ if(engineRunning()) engineGo.click(); engineGo.click(); }
      var need=7, t0=Date.now(), seen=0, lastT=(window.WF_LAST&&window.WF_LAST.t)||0; /* never the last room's reading */
      clearInterval(q.poll);
      q.poll=setInterval(function(){
        if(q.cancel){ clearInterval(q.poll); return; }
        var L=window.WF_LAST;
        if(L&&L.t>lastT){
          lastT=L.t; seen++; sTick();
          E.num.textContent=L.off?'\u2014':String(L.s);
          E.num.style.color=colFor(L.off?0:L.s);
          qDial(seen/need*100, colFor(L.off?0:L.s));
          if(seen===3) E.phase.textContent='Getting a steady reading\u2026';
        }
        if(seen>=need){
          clearInterval(q.poll);
          var snap=window.WF_LAST||{s:0,lat:0,jit:0,drops:0,off:true};
          qSpeed(snap);
        } else if(Date.now()-t0>30000){
          clearInterval(q.poll);
          E.phase.textContent='That took too long. Check you\u2019re online and try again.';
          setTimeout(function(){ if(q.on&&!q.cancel){ wq.className='wq'; qShow('pick'); qChips(); } },1600);
        }
      },350);
    }
    function qSpeed(snap){
      sLock();
      E.phase.textContent='Got it. Now the download speed\u2026';
      E.tip.textContent='This part uses about 10\u00a0MB.';
      E.unit.textContent='Mbps down'; E.num.textContent='0'; E.num.style.color='#fff'; qDial(0,'#4fb4f5');
      var bytes=10000000, t0=performance.now(), got=0, phaseDone=false, lastScan=0;
      /* a black-spot room can drip for many minutes - cap the phase and keep the partial */
      var phaseTO=setTimeout(function(){
        if(!phaseDone&&!q.cancel){ phaseDone=true; qUpload(snap,got>400000?Math.min(Math.round(((got*8)/((performance.now()-t0)/1000)/1e6)*10)/10,2000):null); }
      },25000);
      fetch(DOWNQ+bytes+'&r='+Math.random().toString(36).slice(2),{cache:'no-store'})
        .then(function(r){
          if(r.body&&r.body.getReader){
            var rd=r.body.getReader();
            var pump=function(){
              if((performance.now()-t0)>20000){ try{ rd.cancel(); }catch(e){} return got; }
              return rd.read().then(function(res){
                if(q.cancel||phaseDone){ try{ rd.cancel(); }catch(e){} return null; }
                if(res.done) return got;
                got+=res.value.length;
                var secs=(performance.now()-t0)/1000;
                var live=secs>0?(got*8)/secs/1e6:0;
                E.num.textContent=live>=100?String(Math.round(live)):live.toFixed(1);
                qDial(got/bytes*100,'#4fb4f5');
                var nowT=performance.now();
                if(nowT-lastScan>320){ lastScan=nowT; sScan(got/bytes); }
                return pump();
              });
            };
            return pump();
          }
          return r.arrayBuffer().then(function(b){ got=b.byteLength; return got; });
        })
        .then(function(total){
          clearTimeout(phaseTO);
          if(q.cancel||phaseDone||total==null) return;
          phaseDone=true;
          var secs=(performance.now()-t0)/1000;
          var mbps=secs>0?(total*8)/secs/1e6:0;
          mbps=Math.min(Math.round(mbps*10)/10,2000);
          qUpload(snap,mbps);
        })
        ['catch'](function(){ clearTimeout(phaseTO); if(!q.cancel&&!phaseDone){ phaseDone=true; qUpload(snap,null); } });
    }
    function qUpload(snap,dl){
      sWhoosh();
      E.phase.textContent='And the upload speed\u2026';
      E.tip.textContent='Uploads matter most for video calls.';
      E.unit.textContent='Mbps up'; E.num.textContent='0'; qDial(0,'#a78bff');
      var bytes=4000000, body=null, lastScan=0;
      try{ body=new Uint8Array(bytes); }catch(e){}
      if(!body){ qResult(snap,dl,null); return; }
      upTest({bytes:bytes,body:body,timeoutMs:20000,
        isCancelled:function(){ return q.cancel; },
        onLive:function(live,frac){
          if(q.cancel) return;
          E.num.textContent=live>=100?String(Math.round(live)):live.toFixed(1);
          qDial(frac*100,'#a78bff');
          var nowT=performance.now();
          if(nowT-lastScan>320){ lastScan=nowT; sScan(frac); }
        },
        onDone:function(ul){
          if(q.cancel) return;
          if(ul!=null){ E.num.textContent=ul>=100?String(Math.round(ul)):ul.toFixed(1); qDial(100,'#a78bff'); }
          qResult(snap,dl,ul);
        }});
    }
    function qResult(snap,mbps,ul){
      var s=snap.off?0:snap.s;
      upsert(q.room,{s:s,lat:snap.lat,jit:snap.jit,drops:snap.drops,dl:mbps,ul:ul});
      logE('room',q.room);
      if(mbps!=null){ try{ document.dispatchEvent(new CustomEvent('wf:speed',{detail:{mbps:mbps}})); }catch(e){} }
      save(); qRail(); renderAll();
      qShow('res');
      var tier=s>=75?['t-good',s>=90?'Excellent':'Good','tier-good']:(s>=45?['t-mid','Fair','']:['t-bad','Weak spot','tier-bad']);
      if(s>=75) sGreat(); else if(s>=45) sGood(); else sLow();
      wq.className='wq'+(tier[2]?' '+tier[2]:'');
      E.stamp.className='wq__stamp '+tier[0]; E.stamp.textContent=tier[1];
      E.score.style.color=colFor(s);
      clearInterval(q.count);
      if(reduceQ){ E.score.textContent=String(s); }
      else {
        var shown=0, step=Math.max(1,Math.round(s/22));
        E.score.textContent='0';
        q.count=setInterval(function(){
          shown+=step;
          if(shown>=s){ shown=s; clearInterval(q.count); }
          E.score.textContent=String(shown);
        },30);
      }
      E.mini.textContent=(mbps!=null?(mbps>=100?Math.round(mbps):mbps)+' Mbps down'+(ul!=null?', '+(ul>=100?Math.round(ul):ul)+' up':''):'The speed test didn\u2019t finish')+' \u00b7 '+(snap.off?'no response':snap.lat+' ms delay');
      E.vline.textContent= snap.off?'Nothing is getting through in this room: a genuine black-spot. Test the rooms either side to see where it comes back.'
        : s>=75?'Good enough for video calls, films and working from home. On to the next room.'
        : s>=45?'Fine for browsing and TV, but video calls may stutter now and then. Try again a few steps away: WiFi can change within a single room.'
        : 'You\u2019ve found a weak spot. Try again a few steps away, as that can change everything. Then test the rooms either side to see exactly where the signal gives up.';
      var phBtn=$('#wq-photo');
      if(phBtn) phBtn.textContent=(doc.photos&&doc.photos[q.room])?'Photo saved. Press to replace it':'Add a photo of this room';
      if(s>=75&&!reduceQ) qBurst();
    }
    function qBurst(){
      E.burst.innerHTML='';
      var cols=['#46e08a','#4fb4f5','#ffc54d','#8fd0ff','#ffffff'];
      for(var i=0;i<16;i++){
        var p=el('span','wq__p','');
        var ang=Math.random()*Math.PI*2, dist=90+Math.random()*160;
        p.style.setProperty('--dx',(Math.cos(ang)*dist).toFixed(0)+'px');
        p.style.setProperty('--dy',(Math.sin(ang)*dist-60).toFixed(0)+'px');
        p.style.background=cols[i%cols.length];
        p.style.animationDelay=(Math.random()*0.15).toFixed(2)+'s';
        E.burst.appendChild(p);
      }
      setTimeout(function(){ E.burst.innerHTML=''; },1400);
    }
  })();}

  /* ---------- Signal Hunter: mobile speed pins + map + community share ---------- */
  var wn=$('#wn');
  if(wn){(function(){
    var PINGU='/api/ping.php', DOWN2='https://speed.cloudflare.com/__down?bytes=', UP2='/api/up-sink.php';
    var MAPI='/api/wifi-map.php';
    var NETS2=['4G','5G','WiFi','Other'];
    var PLACES2=['Cafe','Coworking','Library','Car park / layby','Campsite','Beach / outdoors','Van spot','Harbour / marina','Other'];
    var N={intro:$('#wn-intro'),loc:$('#wn-loc'),test:$('#wn-test'),res:$('#wn-res'),map:$('#wn-mapstep'),
           nets:$('#wn-nets'),start:$('#wn-start'),locmsg:$('#wn-locmsg'),locretry:$('#wn-locretry'),locskip:$('#wn-locskip'),
           where:$('#wn-where'),dial:$('#wn-dial'),num:$('#wn-num'),unit:$('#wn-unit'),phase:$('#wn-phase'),tip:$('#wn-tip'),
           stamp:$('#wn-stamp'),score:$('#wn-score'),mini:$('#wn-mini'),grades:$('#wn-grades'),
           mapBtn:$('#wn-map-btn'),again:$('#wn-again'),testagain:$('#wn-testagain'),
           mapbox:$('#wn-mapbox'),list:$('#wn-list'),togMine:$('#wn-tog-mine'),togComm:$('#wn-tog-comm'),
           share:$('#wn-share'),places:$('#wn-places'),consent:$('#wn-consent'),hp:$('#wn-hp'),
           send:$('#wn-send'),shareMsg:$('#wn-sharemsg'),shareCancel:$('#wn-sharecancel'),
           x:$('#wn-x'),count:$('#wn-count'),burst:$('#wn-burst')};
    for(var k in N){ if(!N[k]) return; }
    var st={on:false,net:'4G',geo:null,cancel:false,map:null,L:null,mine:null,comm:null,commPins:null,shareIdx:-1,fx:[]};
    function nFx(fn,ms){ st.fx.push(setTimeout(fn,ms)); }
    function nFxClear(){ st.fx.forEach(function(t){clearTimeout(t);}); st.fx=[]; }
    function nShow(step){ ['intro','loc','test','res','map'].forEach(function(kk){ N[kk].hidden=(kk!==step); }); }
    function nDial(pct,col){ N.dial.style.setProperty('--wq-pct',String(Math.max(0,Math.min(100,pct)))); if(col) N.dial.style.setProperty('--wq-col',col); }
    function nScore(pn){
      var upS=Math.min(pn.up/10,1)*45, pingS=Math.max(0,Math.min(1,(150-pn.ping)/130))*30, downS=Math.min(pn.down/50,1)*25;
      return Math.round(upS+pingS+downS);
    }
    /* auto-suggest the network chip, but the user knows best */
    function netChips(){
      N.nets.innerHTML='';
      var guess='4G';
      try{ var c2=navigator.connection; if(c2&&c2.type==='wifi') guess='WiFi'; }catch(e){}
      if(st.net==null) st.net=guess;
      NETS2.forEach(function(nt){
        var b=el('button','',nt+(nt==='WiFi'?' hotspot':'')); b.type='button';
        b.setAttribute('aria-pressed',nt===st.net?'true':'false'); if(nt===st.net) b.className='on';
        b.addEventListener('click',function(){ st.net=nt; netChips(); sPop(); });
        N.nets.appendChild(b);
      });
    }
    function nOpen(){
      if(!booted||!doc) return;
      wn.hidden=false; st.on=true;
      try{ document.documentElement.style.overflow='hidden'; }catch(e){}
      ovOpen('wn');
      if(doc.snd&&!snd.on){ if(sndInit()) snd.on=true; }
      N.count.textContent='Signal Hunter · '+doc.pins.length+' pin'+(doc.pins.length===1?'':'s');
      nShow('intro'); netChips();
    }
    function nCloseCore(){
      st.cancel=true; nFxClear();
      wn.hidden=true; st.on=false;
      try{ document.documentElement.style.overflow=''; }catch(e){}
      save(); renderAll();
    }
    function nClose(){ nCloseCore(); ovDone('wn'); }
    ovClosers.wn={isOpen:function(){return st.on;},close:nCloseCore};
    N.x.addEventListener('click',nClose);
    var nBack=$('#wn-back');
    if(nBack) nBack.addEventListener('click',nClose);
    document.addEventListener('keydown',function(e){ if(st.on&&e.key==='Escape') nClose(); });
    var pageOpen=$('#wn-open');
    if(pageOpen) pageOpen.addEventListener('click',nOpen);
    var anyTile=$('#wq-mode-any');
    if(anyTile) anyTile.addEventListener('click',function(){
      var wqx=$('#wq-x'); if(wqx&&!$('#wq').hidden){ try{ wqx.click(); }catch(e){} }
      nOpen(); sPop();
    });
    var bonus=$('#wq-bonus');
    if(bonus) bonus.addEventListener('click',function(){
      var wqx=$('#wq-x'); if(wqx&&!$('#wq').hidden){ try{ wqx.click(); }catch(e){} }
      nOpen(); sPop();
    });
    /* -------- locate -------- */
    N.start.addEventListener('click',function(){ st.cancel=false; nLocate(); });
    N.locretry.addEventListener('click',function(){ nLocate(); });
    N.locskip.addEventListener('click',function(){ st.geo=null; nTest(); });
    function nLocate(){
      nShow('loc');
      N.locmsg.textContent='Waiting for location permission…';
      N.locretry.hidden=true; N.locskip.hidden=true;
      if(!navigator.geolocation){ st.geo=null; N.locmsg.textContent='This browser doesn’t share its location, so this one won’t have a pin.'; nFx(nTest,900); return; }
      var done=false;
      var giveUp=setTimeout(function(){ if(!done){ done=true; N.locmsg.textContent='Location is taking a while.'; N.locretry.hidden=false; N.locskip.hidden=false; } },14000);
      navigator.geolocation.getCurrentPosition(function(pos){
        if(done) return; done=true; clearTimeout(giveUp);
        st.geo={lat:Math.round(pos.coords.latitude*10000)/10000,lng:Math.round(pos.coords.longitude*10000)/10000};
        N.locmsg.textContent='Got you. Starting the test.';
        sPop(); nFx(nTest,500);
      },function(err){
        if(done) return; done=true; clearTimeout(giveUp);
        st.geo=null;
        N.locmsg.textContent=(err&&err.code===1)?'No problem. You said no to location, so this test won’t drop a pin.':'Couldn’t get a location here.';
        N.locretry.hidden=(err&&err.code===1); N.locskip.hidden=false;
      },{enableHighAccuracy:true,timeout:12000,maximumAge:30000});
    }
    /* -------- the test: ping burst -> down -> up -------- */
    function nTest(){
      nShow('test'); wn.className='wq is-pulse';
      N.where.textContent=st.geo?'This spot':'This spot (no pin)';
      N.unit.textContent='ms delay'; N.num.textContent='—'; nDial(0,'#4fb4f5');
      N.phase.textContent='Checking response times…';
      var pings=[], i=0;
      function onePing(){
        if(st.cancel) return;
        if(i>=6){ var srt=pings.slice().sort(function(a,b){return a-b;}); nDown(srt.length?srt[Math.floor(srt.length/2)]:999); return; }
        i++;
        var t0=performance.now(), fin=false;
        var to=setTimeout(function(){ if(!fin){ fin=true; pings.push(3000); step(); } },3000);
        fetch(PINGU+'?r='+Math.random().toString(36).slice(2),{cache:'no-store'})
          .then(function(){ if(fin) return; fin=true; clearTimeout(to); pings.push(Math.round(performance.now()-t0)); step(); })
          ['catch'](function(){ if(fin) return; fin=true; clearTimeout(to); pings.push(3000); step(); });
        function step(){
          var last=pings[pings.length-1];
          N.num.textContent=String(last); sTick();
          nDial(i/6*100, last<=80?'#46e08a':(last<=150?'#ffc54d':'#ff8372'));
          onePing();
        }
      }
      onePing();
      function nDown(ping){
        if(st.cancel) return;
        N.phase.textContent='Now the download speed…'; N.unit.textContent='Mbps down'; N.num.textContent='0'; nDial(0,'#4fb4f5');
        var bytes=10000000, t0=performance.now(), got=0, fin=false;
        var to=setTimeout(function(){ if(!fin){ fin=true; wrap(); } },25000);
        function wrap(){ var secs=(performance.now()-t0)/1000; nUp(ping, got>400000&&secs>0?Math.min(Math.round((got*8)/secs/1e6*10)/10,2000):0); }
        fetch(DOWN2+bytes+'&r='+Math.random().toString(36).slice(2),{cache:'no-store'})
          .then(function(r){
            if(r.body&&r.body.getReader){
              var rd=r.body.getReader();
              var pump=function(){
                if(fin||st.cancel){ try{rd.cancel();}catch(e){} return null; }
                if((performance.now()-t0)>20000){ try{rd.cancel();}catch(e){} return got; }
                return rd.read().then(function(res){
                  if(res.done) return got;
                  got+=res.value.length;
                  var secs=(performance.now()-t0)/1000, live=secs>0?(got*8)/secs/1e6:0;
                  N.num.textContent=live>=100?String(Math.round(live)):live.toFixed(1);
                  nDial(got/bytes*100,'#4fb4f5');
                  return pump();
                });
              };
              return pump();
            }
            return r.arrayBuffer().then(function(b){ got=b.byteLength; return got; });
          })
          .then(function(){ if(!fin&&!st.cancel){ fin=true; clearTimeout(to); wrap(); } })
          ['catch'](function(){ if(!fin&&!st.cancel){ fin=true; clearTimeout(to); wrap(); } });
      }
      function nUp(ping,down){
        if(st.cancel) return;
        N.phase.textContent='And the upload, the one that matters for going live…';
        N.unit.textContent='Mbps up'; N.num.textContent='0'; nDial(0,'#a78bff');
        var bytes=4000000, body=null;
        try{ body=new Uint8Array(bytes); }catch(e){}
        if(!body){ nResult(ping,down,0); return; }
        upTest({bytes:bytes,body:body,timeoutMs:20000,
          isCancelled:function(){ return st.cancel; },
          onLive:function(live,frac){
            if(st.cancel) return;
            N.num.textContent=live>=100?String(Math.round(live)):live.toFixed(1);
            nDial(frac*100,'#a78bff');
          },
          onDone:function(ul){
            if(st.cancel) return;
            var up=ul==null?0:ul;
            N.num.textContent=up>=100?String(Math.round(up)):up.toFixed(1); nDial(100,'#a78bff');
            nResult(ping,down,up);
          }});
      }
    }
    function nResult(ping,down,up){
      var pn={lat:st.geo?st.geo.lat:null,lng:st.geo?st.geo.lng:null,down:down,up:up,ping:ping,net:st.net,t:Date.now(),shared:false};
      var sc=nScore(pn);
      if(st.geo){ doc.pins.push(pn); if(doc.pins.length>100) doc.pins.shift(); logE('hunt'); save(); }
      N.count.textContent='Signal Hunter · '+doc.pins.length+' pin'+(doc.pins.length===1?'':'s');
      nShow('res');
      var tier=sc>=70?['t-good','Work-ready','tier-good']:(sc>=40?['t-mid','Usable','']:['t-bad','Emergency only','tier-bad']);
      wn.className='wq'+(tier[2]?' '+tier[2]:'');
      if(sc>=70) sGreat(); else if(sc>=40) sGood(); else sLow();
      N.stamp.className='wq__stamp '+tier[0]; N.stamp.textContent=tier[1];
      N.score.style.color=colFor(sc); N.score.textContent=String(sc);
      N.mini.textContent=ping+' ms · '+down+' Mbps down · '+up+' Mbps up · '+st.net+(st.geo?'':' · no pin (no location)');
      N.grades.innerHTML='';
      var callC=(ping<=80&&up>=3)?['good','Video calls: solid here','Latency and upload both clear our bar for a steady call.']:
                (ping<=150&&up>=1.5)?['warn','Video calls: workable','Expect the odd freeze if the network gets busy. Keep a local recording if it matters.']:
                ['bad','Video calls: risky here','This spot will drop or garble calls. Fine for a quick message, not for a meeting.'];
      var liveC=(up>=8)?['good','Going live: 1080p comfortable','Enough upload headroom to stream 1080p with margin. Always record locally too.']:
                (up>=4.5)?['warn','Going live: 720p yes, 1080p marginal','Stream at 720p and it should hold. Push 1080p and you’re gambling.']:
                (up>=2.5)?['warn','Going live: audio or low-res only','Enough for an audio stream or a low-res feed, not a clean video stream.']:
                ['bad','Going live: not from here','Uploads this thin won’t sustain a stream. Great spot to scout, wrong spot to broadcast.'];
      var mins=up>0?Math.round(1024*8/up/60):0;
      var rushC=['','Uploading footage',(up>0?'A 1 GB file from here takes roughly '+(mins<1?'under a minute':mins+' minutes'):'Nothing would upload from here just now, so find another spot')+'. Mobile networks change by the hour, so test at the time you’d actually work.'];
      [callC,liveC,rushC].forEach(function(g){ N.grades.appendChild(card(g[0],g[1],g[2]).d); });
      if(sc>=70) nFx(function(){ nBurst2(); },700);
    }
    function nBurst2(){
      N.burst.innerHTML='';
      var cols=['#00ce1b','#1d97e3','#e8c35a','#4fb4f5'];
      for(var i=0;i<14;i++){
        var p2=el('span','wq__p','');
        var ang=Math.random()*Math.PI*2, dist=80+Math.random()*150;
        p2.style.setProperty('--dx',(Math.cos(ang)*dist).toFixed(0)+'px');
        p2.style.setProperty('--dy',(Math.sin(ang)*dist-50).toFixed(0)+'px');
        p2.style.background=cols[i%cols.length];
        N.burst.appendChild(p2);
      }
      setTimeout(function(){ N.burst.innerHTML=''; },1300);
    }
    N.again.addEventListener('click',function(){ st.cancel=false; wn.className='wq'; st.geo?nTest():nLocate(); });
    N.testagain.addEventListener('click',function(){ st.cancel=false; wn.className='wq'; nLocate(); });
    N.mapBtn.addEventListener('click',function(){ nMap(); });
    /* -------- the map (self-hosted Leaflet, lazy) -------- */
    function loadLeaflet(cb){
      if(window.L){ cb(true); return; }
      try{
        var head=document.head||document.getElementsByTagName('head')[0];
        if(!head){ cb(false); return; }
        var css=document.createElement('link'); css.rel='stylesheet'; css.href='/js/leaflet/leaflet.css?v=194';
        head.appendChild(css);
        var sc=document.createElement('script'); sc.src='/js/leaflet/leaflet.js?v=194';
        var done=false;
        sc.onload=function(){ if(!done){ done=true; cb(!!window.L); } };
        sc.onerror=function(){ if(!done){ done=true; cb(false); } };
        setTimeout(function(){ if(!done){ done=true; cb(!!window.L); } },9000);
        head.appendChild(sc);
      }catch(e){ cb(false); }
    }
    function gmaps(lat,lng){ return 'https://www.google.com/maps?q='+lat+','+lng; }
    function gdir(lat,lng){ return 'https://www.google.com/maps/dir/?api=1&destination='+lat+','+lng; }
    function popupFor(pn,mine,idx){
      var d=el('div','wn-pop');
      d.appendChild(el('b','',(mine?'My spot':pn.place||'Community spot')+' · '+pn.net));
      d.appendChild(el('div','',pn.down+' Mbps down · '+pn.up+' up · '+pn.ping+' ms'));
      d.appendChild(el('div','',new Date(pn.t).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})+' at '+hhmm(pn.t)));
      var links=el('div','');
      var a1=document.createElement('a'); a1.href=gmaps(pn.lat,pn.lng); a1.target='_blank'; a1.rel='noopener'; a1.textContent='Google Maps';
      var a2=document.createElement('a'); a2.href=gdir(pn.lat,pn.lng); a2.target='_blank'; a2.rel='noopener'; a2.textContent='Directions'; a2.style.marginLeft='.7em';
      links.appendChild(a1); links.appendChild(a2);
      d.appendChild(links);
      if(mine&&!pn.shared){
        var sb=document.createElement('button'); sb.type='button'; sb.textContent='Share to community map';
        sb.style.cssText='margin-top:.5em;min-height:40px;padding:.3em .9em;font:inherit;font-weight:600;cursor:pointer';
        sb.addEventListener('click',function(){ st.shareIdx=idx; nSharePanel(pn); });
        d.appendChild(sb);
      } else if(mine&&pn.shared){ d.appendChild(el('div','','✓ shared')); }
      return d;
    }
    function nList(){
      N.list.innerHTML='';
      var pins=doc.pins.slice().reverse().slice(0,20);
      pins.forEach(function(pn){
        var li=document.createElement('li');
        var b=el('span','wf__badge',String(nScore(pn)));
        b.style.setProperty('--b',darkFor(nScore(pn)));
        var t2=el('span','wf__rn',pn.down+' Mbps down, '+pn.up+' up'), t3=el('span','wf__rm',pn.net+' · '+pn.ping+' ms delay · '+new Date(pn.t).toLocaleDateString('en-GB',{day:'numeric',month:'short'}));
        var a=document.createElement('a'); a.href=gmaps(pn.lat,pn.lng); a.target='_blank'; a.rel='noopener';
        a.textContent='Google Maps'; a.className='wf__link wf__ra';
        li.appendChild(b); li.appendChild(t2); li.appendChild(t3); li.appendChild(a);
        N.list.appendChild(li);
      });
    }
    function nMap(){
      nShow('map'); wn.className='wq';
      nList();
      loadLeaflet(function(ok){
        if(!ok||st.cancel) return;   /* the list below the map is the graceful fallback */
        try{
          var L2=window.L;
          if(!st.map){
            st.map=L2.map(N.mapbox,{zoomControl:true,attributionControl:true});
            L2.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap contributors'}).addTo(st.map);
            st.mine=L2.layerGroup().addTo(st.map);
            st.comm=L2.layerGroup();
            N.togMine.addEventListener('change',function(){ N.togMine.checked?st.mine.addTo(st.map):st.map.removeLayer(st.mine); });
            N.togComm.addEventListener('change',function(){
              if(N.togComm.checked){ st.comm.addTo(st.map); nComm(); } else st.map.removeLayer(st.comm);
            });
          }
          st.mine.clearLayers();
          var last=null;
          doc.pins.forEach(function(pn,idx){
            var sc=nScore(pn);
            var m=L2.circleMarker([pn.lat,pn.lng],{radius:9,color:'#fff',weight:2,fillColor:darkFor(sc),fillOpacity:.95});
            m.bindPopup(popupFor(pn,true,idx));
            st.mine.addLayer(m); last=pn;
          });
          if(last) st.map.setView([last.lat,last.lng],14);
          else st.map.setView([54.5,-2.5],5);
          setTimeout(function(){ try{ st.map.invalidateSize(); }catch(e){} },250);
        }catch(e){}
      });
    }
    function nComm(){
      if(st.commPins){ nCommDraw(); return; }
      fetch(MAPI,{cache:'no-store'}).then(function(r){ return r.json(); }).then(function(j){
        if(j&&j.ok&&j.pins){ st.commPins=j.pins; nCommDraw(); }
      })['catch'](function(){});
    }
    function nCommDraw(){
      if(!st.comm||!window.L) return;
      st.comm.clearLayers();
      (st.commPins||[]).forEach(function(pn){
        var sc=nScore(pn);
        var m=window.L.circleMarker([pn.lat,pn.lng],{radius:7,color:darkFor(sc),weight:2,fillColor:darkFor(sc),fillOpacity:.3});
        m.bindPopup(popupFor(pn,false,-1));
        st.comm.addLayer(m);
      });
    }
    /* -------- share flow -------- */
    function nSharePanel(pn){
      N.share.hidden=false;
      N.consent.checked=false; N.shareMsg.hidden=true;
      st.sharePlace=null;
      N.places.innerHTML='';
      PLACES2.forEach(function(pl){
        var b=el('button','',pl); b.type='button';
        b.addEventListener('click',function(){
          st.sharePlace=pl;
          var kids=N.places.children,i2;
          for(i2=0;i2<kids.length;i2++) kids[i2].className='';
          b.className='on'; sPop();
        });
        N.places.appendChild(b);
      });
      N.share.scrollIntoView({behavior:'smooth',block:'nearest'});
    }
    if(N.shareCancel) N.shareCancel.addEventListener('click',function(){ N.share.hidden=true; st.shareIdx=-1; });
    N.send.addEventListener('click',function(){
      var pn=doc.pins[st.shareIdx];
      function sayS(t){ N.shareMsg.hidden=false; N.shareMsg.textContent=t; }
      if(!pn){ sayS('Pick one of your pins on the map first.'); return; }
      if(!st.sharePlace){ sayS('Pick what kind of place it is. That’s all the community map shows.'); return; }
      if(!N.consent.checked){ sayS('Tick the box first. Nothing is shared without it.'); return; }
      N.send.disabled=true; sayS('Sharing…');
      fetch(MAPI,{method:'POST',headers:{'Content-Type':'application/json'},
        body:JSON.stringify({lat:pn.lat,lng:pn.lng,down:pn.down,up:pn.up,ping:pn.ping,net:pn.net,place:st.sharePlace,hp:(N.hp.value||'')})})
        .then(function(r){ return r.json()['catch'](function(){return null;}).then(function(j){ return {code:r.status,j:j}; }); })
        .then(function(res){
          N.send.disabled=false;
          if(res.j&&res.j.ok){
            pn.shared=true; st.commPins=null; logE('share'); save();
            sayS('It’s on the map, thank you. The next person owes you a coffee.'); sGood();
            N.togComm.checked=true;
            if(st.comm&&st.map){ st.comm.addTo(st.map); nComm(); }
            nFx(function(){ N.share.hidden=true; },1800);
          }
          else if(res.code===429) sayS('The map is busy this minute. Try again shortly.');
          else sayS('That didn’t share. Try again in a moment.');
        })
        ['catch'](function(){ N.send.disabled=false; sayS('That didn’t share. Check you’re online.'); });
    });
  })();}

  /* ---------- welcome back / boot ---------- */
  function renderAll(){ bizPanel(); renderJourney(); renderRooms(); renderBB(); renderRep(); renderSites();
    fire('wf:rooms',{rooms:doc.rooms.map(function(r){ return {n:r.n,s:r.s}; }),mode:doc.mode,presets:presetsFor(),any:!!(doc.dl||(doc.bb&&(doc.bb.prov||doc.bb.price)))}); }
  /* written here, not in the page: only someone with a saved survey should ever meet "Welcome back" - search engines and
     AI assistants read hidden words too, and this was the first heading on the page */
  var BACK='<h2>Welcome back</h2><p id="wf-resume-sub" style="margin:0"></p><div class="wfx-cta"><button type="button" class="button primary" id="wf-resume-go">Carry on</button><button type="button" class="button tp-ghost" id="wf-resume-export">Save a copy</button><button type="button" class="button tp-ghost" id="wf-resume-fresh">Start fresh</button><button type="button" class="wf__link" id="wf-resume-del">Delete it from this device</button></div>';
  function showResume(){
    resume.innerHTML=BACK;
    var sub=$('#wf-resume-sub'); if(!sub) return;
    var d=new Date(doc.updated);
    sub.textContent=(plainName(doc.siteName)?'Your survey':'Your \u201c'+doc.siteName+'\u201d survey')+' from '+d.toLocaleDateString('en-GB',{day:'numeric',month:'short'})+
      ' is still here, with '+doc.rooms.length+' room'+(doc.rooms.length===1?'':'s')+' tested. Next: '+nextStep().charAt(0).toLowerCase()+nextStep().slice(1)+'.';
    resume.hidden=false;
    var go=$('#wf-resume-go'), ex=$('#wf-resume-export'), fr=$('#wf-resume-fresh'), del=$('#wf-resume-del');
    if(go) go.addEventListener('click',function(){ resume.hidden=true;
      var st=document.querySelector('.wf__stage'); if(st) st.scrollIntoView({behavior:'smooth',block:'center'}); });
    if(ex) ex.addEventListener('click',doExport);
    if(fr) fr.addEventListener('click',function(){
      if(!confirm('Start a fresh survey? The current one will be replaced on this device. Press \u201cSave a copy\u201d first if you want to keep it.')) return;
      clearTimeout(saveT); clearTimeout(bbT);
      doc=fresh(); fillBB(); BB.forEach(function(k){ var e=bbEl(k); if(e) e.value=''; });
      save(); renderAll(); resume.hidden=true;
    });
    if(del) del.addEventListener('click',function(){
      if(!confirm('Delete your survey data from this device? This cannot be undone.')) return;
      /* cancel any pending debounced writes FIRST and swap in an empty doc, or a
         queued save() could re-persist the data straight after the delete */
      clearTimeout(saveT); clearTimeout(bbT);
      doc=fresh();
      try{ localStorage.removeItem('wf_spots'); }catch(e){}
      dbDel(function(){ BB.forEach(function(k){ var e=bbEl(k); if(e) e.value=''; });
        renderAll(); resume.hidden=true; setSave('','' ); });
    });
  }
  /* two tabs on this page write the same key last-writer-wins; converge on focus by
     merging the stored rooms in by name rather than silently clobbering them */
  window.addEventListener('focus',function(){
    if(!booted||!idb||!doc) return;
    dbGet(function(st){
      if(!st||!st.rooms||!(st.updated>doc.updated)) return;
      var changed=false;
      st.rooms.forEach(function(r){
        if(!r||r.n==null) return;
        var found=null;
        for(var i=0;i<doc.rooms.length;i++){ if(doc.rooms[i].n.toLowerCase()===String(r.n).toLowerCase()){ found=doc.rooms[i]; break; } }
        if(!found){ if(doc.rooms.length<20){ doc.rooms.push(r); changed=true; } }
        else if((+r.t||0)>(+found.t||0)){ found.s=r.s; found.lat=r.lat; found.jit=r.jit; found.drops=r.drops; if(r.dl!=null) found.dl=r.dl; if(r.ul!=null) found.ul=r.ul; found.t=r.t; changed=true; }
      });
      if(!doc.dl&&st.dl){ doc.dl=st.dl; changed=true; }
      if((!doc.bb||!doc.bb.prov)&&st.bb&&st.bb.prov){ doc.bb=st.bb; fillBB(); changed=true; }
      if(changed){ save(); renderAll(); }
    });
  });
  dbOpen(function(){
    dbGet(function(existing){
      if(existing&&existing.rooms){ doc=existing; doc.bb=doc.bb||{}; doc.drafts=doc.drafts||[]; if(plainName(doc.siteName)) doc.siteName=homeName(doc.mode); doc.sites=doc.sites||[]; doc.events=doc.events||[]; if(doc.mode!=='home'&&doc.mode!=='business') doc.mode=doc.mode||null; doc.snd=!!doc.snd; doc.pins=doc.pins||[]; }
      else {
        doc=fresh();
        /* one-time import of the old best-spots feature */
        try{
          var old=JSON.parse(localStorage.getItem('wf_spots')||'[]');
          if(old&&old.length){ old.slice(0,12).forEach(function(sp){
            if(sp&&sp.n!=null) doc.rooms.push({n:String(sp.n).slice(0,40),s:+sp.s||0,lat:+sp.l||0,jit:0,drops:0,t:Date.now(),hist:[]});
          }); }
        }catch(e){}
      }
      booted=true;
      fillBB(); renderAll();
      if(qPending&&qGo){ qPending=false; qGo(); }
      if(idb) setSave('saved', doc.rooms.length?'Saved on this device':'');
      else setSave('nosave','Private browsing: this goes when you close the window');
      if(doc.rooms.length||doc.dl||(doc.bb&&doc.bb.prov)) showResume();
    });
  });
})();
