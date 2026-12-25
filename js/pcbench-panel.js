/* PC benchmark (markup and styles: pcbench_panel.py; on /pc-benchmark/, /computer-spec-checker/ and /free-pc-health-check/).
   Source of truth: this file. Minified into pcbench-panel.min.js; the page links it with a content-hash ?v=.
   24 Dec 2026: the instrument panel. The six tests and the scoring are exactly as they were (scores stay comparable with
   earlier runs and with the community chart); what changed is what people see while it runs and what they are told after. */
(function(){
  var root=document.getElementById('bm'); if(!root) return;
  function $(q){ return root.querySelector(q); }
  var KERNEL="function K(seed,n){var x=seed>>>0,acc=0;for(var i=0;i<n;i++){x^=(x<<13);x=x>>>0;x^=(x>>>17);x^=(x<<5);x=x>>>0;acc+=(x&255);if((i&1023)===0){acc+=Math.sqrt(x%1000)|0;}}return acc>>>0;}";
  var CPUW=KERNEL+"onmessage=function(e){var ms=e.data,t0=performance.now(),it=0,last=t0;for(;;){K(12345+it,200000);it+=200000;var now=performance.now();if(now-last>140){postMessage({t:0,v:it/((now-t0)/1000)});last=now;}if(now-t0>=ms)break;}postMessage({t:1,v:it/((performance.now()-t0)/1000)});};";
  var MEMW="onmessage=function(){var MB=1048576,src=new Uint8Array(16*MB),dst=new Uint8Array(16*MB),i;for(i=0;i<src.length;i+=4096)src[i]=i&255;var t0=performance.now(),bytes=0,acc=0,last=t0;for(;;){dst.set(src);bytes+=src.length;for(i=0;i<dst.length;i+=65536)acc+=dst[i];var now=performance.now();if(now-last>160){postMessage({t:0,v:(bytes/MB)/((now-t0)/1000)});last=now;}if(now-t0>=1400)break;}postMessage({t:1,v:(bytes/MB)/((performance.now()-t0)/1000)+(acc&0)});};";
  var panel=$('#bm-panel'), startBtn=$('#bm-start'), read=$('#bm-read'), numEl=$('#bm-score'), labEl=$('#bm-read-l'), phaseEl=$('#bm-phase');
  var ring=$('#bm-ring'), needle=$('#bm-needle'), verdict=$('#bm-verdict'), results=$('#bm-results'), canvas=$('#bm-canvas'), ask=$('#bm-ask'), busy=false;
  var cores=navigator.hardwareConcurrency||4, LAST={}, CHART=null, PCT=null, CARD=null;
  var STILL=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function gpuName(){ try{ var gl=document.createElement('canvas').getContext('webgl'); if(!gl) return null; var ext=gl.getExtension('WEBGL_debug_renderer_info'); return ext?String(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL)):null; }catch(e){ return null; } }
  function osName(){ var u=navigator.userAgent; if(/Windows/i.test(u))return 'Windows'; if(/Android/i.test(u))return 'Android'; if(/iPhone|iPad/i.test(u))return 'iOS'; if(/Mac/i.test(u))return 'macOS'; if(/CrOS/i.test(u))return 'ChromeOS'; if(/Linux/i.test(u))return 'Linux'; return null; }
  function browserName(){ var u=navigator.userAgent; if(/Edg\//.test(u))return 'Edge'; if(/OPR|Opera/.test(u))return 'Opera'; if(/SamsungBrowser/.test(u))return 'Samsung Internet'; if(/Chrome\//.test(u))return 'Chrome'; if(/Firefox\//.test(u))return 'Firefox'; if(/Safari\//.test(u))return 'Safari'; return null; }
  function esc(t){ return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;'); }
  /* "ANGLE (NVIDIA, NVIDIA GeForce RTX 3090 (0x00002204) Direct3D11 vs_5_0 ps_5_0, D3D11)" -> "NVIDIA GeForce RTX 3090" */
  function gpuNice(){ var g=gpuName(); if(!g) return null; var m=/^ANGLE \((.*)\)$/.exec(g); if(m){ var b=m[1].split(','); g=(b[1]||b[0]); }
    g=g.replace(/\(0x[0-9a-f]+\)/ig,'').replace(/\s*(Direct3D|OpenGL|Vulkan|Metal|vs_|ps_).*$/i,'').replace(/\((R|TM)\)/ig,'').replace(/\s+/g,' ').trim(); return g?g.slice(0,46):null; }
  var OS=osName(), BR=browserName(), WIN=OS==='Windows'||!OS;
  var THING=WIN||OS==='Linux'?'computer':(OS==='macOS'?'Mac':(OS==='ChromeOS'?'Chromebook':'phone or tablet'));
  var ABROAD=(function(){ try{ var tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''; return !!tz&&!/^Europe\/(London|Jersey|Guernsey|Isle_of_Man)$/.test(tz); }catch(e){ return false; } })();
  var DEV=[OS,BR,cores+' processor thread'+(cores===1?'':'s'),(navigator.deviceMemory?navigator.deviceMemory+' GB or more memory':null),gpuNice()].filter(Boolean);
  $('#bm-device').innerHTML='<b>What we can see:</b> '+DEV.map(esc).join(', ')+'.';
  function worker(src,msg,tmo,onP){ return new Promise(function(res,rej){ try{ var u=URL.createObjectURL(new Blob([src],{type:'application/javascript'})); var w=new Worker(u); var t=setTimeout(function(){ try{w.terminate();}catch(e){} rej(new Error('timeout')); },tmo||20000);
    w.onmessage=function(e){ var d=e.data; if(d&&d.t===1){ clearTimeout(t); try{w.terminate();}catch(x){} URL.revokeObjectURL(u); res(d.v); } else if(d&&d.t===0){ if(onP)onP(d.v); } };
    w.onerror=function(){ clearTimeout(t); try{w.terminate();}catch(x){} rej(new Error('worker')); };
    w.postMessage(msg); }catch(e){ rej(e); } }); }
  function cryptoTest(onP){ if(!(window.crypto&&crypto.subtle&&crypto.subtle.digest)) return Promise.resolve(null);
    var buf=new Uint8Array(8*1048576); for(var i=0;i<buf.length;i+=512)buf[i]=(i*13)&255;
    var t0=performance.now(), mb=0;
    function step(){ return crypto.subtle.digest('SHA-256',buf).then(function(){ mb+=8; var el=performance.now()-t0; var rate=mb/(el/1000); if(onP)onP(rate); return el<1200?step():rate; }); }
    return step().catch(function(){ return null; }); }
  /* Graphics: shade N full-screen passes of a deliberately heavy fragment shader, make the GPU finish
     (readPixels is a hard sync point), time it, and grow N until each batch is GPU-bound. The result is
     pixels shaded per second - it does not care whether the screen is 60 Hz or 240 Hz, whether the tab is
     in front, or how the browser paces frames. The old version counted frames per second and could score a
     workstation like an office PC whenever the first second included shader compilation. */
  function gpuTest(onP){ return new Promise(function(res){ var gl;
    try{ gl=canvas.getContext('webgl',{powerPreference:'high-performance'})||canvas.getContext('experimental-webgl'); }catch(e){}
    if(!gl){ res(null); return; }
    function sh(t,s){ var o=gl.createShader(t); gl.shaderSource(o,s); gl.compileShader(o); return gl.getShaderParameter(o,gl.COMPILE_STATUS)?o:null; }
    var vs=sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}');
    var fs=sh(gl.FRAGMENT_SHADER,'precision mediump float;uniform float u;void main(){vec2 q=gl_FragCoord.xy*0.02;float v=0.0;for(int k=1;k<=24;k++){v+=sin(q.x*float(k)*0.37+u)*cos(q.y*0.61-u*float(k));}gl_FragColor=vec4(0.1+0.5*abs(sin(u+v)),0.25+0.45*abs(v*0.05),0.55+0.35*abs(cos(u-v)),0.35);}');
    if(!vs||!fs){ res(null); return; }
    var pr=gl.createProgram(); gl.attachShader(pr,vs); gl.attachShader(pr,fs); gl.linkProgram(pr);
    if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){ res(null); return; }
    gl.useProgram(pr);
    var buf=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,buf);
    gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
    var loc=gl.getAttribLocation(pr,'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
    var uu=gl.getUniformLocation(pr,'u');
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
    var px=canvas.width*canvas.height, n=4, t0=performance.now(), lastP=t0, samples=[], pix=new Uint8Array(4);
    function median(){ if(!samples.length) return 0; var c=samples.slice().sort(function(a,b){return a-b;}); return c[c.length>>1]; }
    function batch(){
      var a=performance.now();
      gl.clearColor(0.03,0.05,0.13,1); gl.clear(gl.COLOR_BUFFER_BIT);
      for(var i=0;i<n;i++){ gl.uniform1f(uu,(a/1000)*1.7+i*0.37); gl.drawArrays(gl.TRIANGLES,0,3); }
      gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pix);
      var now=performance.now(), dt=now-a, el=now-t0;
      if(el>500) samples.push(n*px/(dt/1000));                 /* the first half second is warm-up and shader compilation */
      if(dt<40) n=Math.ceil(n*1.6); else if(dt>120) n=Math.max(2,Math.floor(n*0.6));
      if(onP&&now-lastP>300){ onP(median()); lastP=now; }
      if(el>=3200||samples.length>=60){ res({gpix:median()}); return; }
      setTimeout(batch,0);                                       /* lets the live readout paint between batches */
    }
    batch(); }); }
  function fmtG(v){ return v>=1e9?((v/1e9).toFixed(1)+' Gpix/s'):(Math.round(v/1e6)+' Mpix/s'); }
  function storeTest(){ if(!('caches' in window)) return Promise.resolve(null);
    var data=new Uint8Array(4*1048576); for(var i=0;i<data.length;i+=1024)data[i]=(i*7)&255;
    var blob=new Blob([data]), c;
    return caches.open('tt-bench').then(function(cc){ c=cc; var t0=performance.now(), p=Promise.resolve();
      [0,1,2].forEach(function(k){ p=p.then(function(){ return c.put('/tt-bench-'+k,new Response(blob.slice(0))); }); });
      return p.then(function(){ var w=12/((performance.now()-t0)/1000); var r0=performance.now(), q=Promise.resolve();
        [0,1,2].forEach(function(k){ q=q.then(function(){ return c.match('/tt-bench-'+k).then(function(x){ return x.arrayBuffer(); }); }); });
        return q.then(function(){ var r=12/((performance.now()-r0)/1000); caches.delete('tt-bench'); return {w:w,r:r}; }); }); })
    .catch(function(){ try{ caches.delete('tt-bench'); }catch(e){} return null; }); }
  var GPU_REF=4.57e+10;   /* pixels shaded per second that scores 100 (a high-end desktop card); 8 points off per halving */
  function logScore(v,ref,base,mult){ if(v==null||!(v>0)) return null; var s=Math.round(base+mult*(Math.log(v/ref)/Math.log(2))); return Math.max(5,Math.min(100,s)); }
  function band(s){ return s>=60?'g':(s>=40?'a':'p'); }

  /* the scoring, unchanged since 12 Sep 2026: the value that scores 70 and how many points each doubling is worth */
  var TESTS=[
    {k:'single', w:0.22, say:'Test 1 of 6: one job at a time',       score:function(v){return logScore(v,300e6,70,30);},  unit:function(v){return Math.round(v/1e6)+' M ops/s';}},
    {k:'multi',  w:0.22, say:'Test 2 of 6: lots of jobs at once',    score:function(v){return logScore(v,1800e6,70,12);}, unit:function(v){return Math.round(v/1e6)+' M ops/s';}},
    {k:'crypto', w:0.08, say:'Test 3 of 6: secure websites',         score:function(v){return logScore(v,900,70,20);},    unit:function(v){return Math.round(v)+' MB/s';}},
    {k:'mem',    w:0.13, say:'Test 4 of 6: memory',                  score:function(v){return logScore(v,11000,70,25);},  unit:function(v){return (Math.round(v/100)/10)+' GB/s';}},
    {k:'gpu',    w:0.20, say:'Test 5 of 6: pictures and games',      score:function(v){return logScore(v,GPU_REF,100,8);},unit:function(v){return v>=1e9?((v/1e9).toFixed(1)+' Gpix/s'):(Math.round(v/1e6)+' Mpix/s');}},
    {k:'store',  w:0.15, say:'Test 6 of 6: opening and saving',      score:function(v){return logScore(v,350,70,20);},    unit:function(v,r){return Math.round(r?r.w:v)+' MB/s';}}
  ];
  var BY={}; TESTS.forEach(function(t){ BY[t.k]=t; t.el=root.querySelector('[data-k="'+t.k+'"]'); });
  var NAME={single:'one job at a time',multi:'lots at once',crypto:'secure websites',mem:'memory',gpu:'pictures and games',store:'opening and saving'};
  /* what each reading means day to day: good, middling, poor */
  var WHY={
    single:['Programs respond quickly.','Programs can be a touch slow to respond.','Programs are slow to respond. That is the processor’s age showing.'],
    multi:['Copes well with lots open at once.','Slows down with a lot open at once.','Struggles when more than one thing is running.'],
    crypto:['Handles secure websites with ease.','Fine for banking and shopping.','Secure websites make it work hard.'],
    mem:['Switching between things is quick.','Switching between things is a little slow.','Switching between things is slow.'],
    gpu:['Smooth for video and photos.','Fine for video. Games will be basic.','Fine for email and the web. Games will struggle.'],
    store:['Opens and saves things quickly.','Opening things takes a little longer.','Starting up and opening things will feel slow.'] };
  var WEAK={
    single:'That is the processor itself. A repair won’t change it much, so it’s worth asking what is worth doing.',
    multi:'It slows down when several things are open. Trimming what starts up with Windows often helps.',
    crypto:'You are unlikely to notice this one day to day.',
    mem:'Adding memory is one of the cheaper ways to speed a computer up, if yours has room for it.',
    gpu:'This only matters for games and heavy photo or video work.',
    store:'If it still has an old-style hard drive, changing it for an SSD is usually the best upgrade you can make.' };
  function bandInfo(n){
    if(n>=90) return {g:'Workstation class',m:'This is a seriously fast '+THING+'. Nothing here needs speeding up.'};
    if(n>=80) return {g:'Blazing fast',m:'Everything should feel instant. If it doesn’t, something running on it is slowing it down, and that can be fixed.'};
    if(n>=60) return {g:'Running well',m:'A healthy '+THING+' for everyday work. If it still feels slow, the cause is usually what starts up with it, not the parts inside.'};
    if(n>=40) return {g:'Room for improvement',m:'It does the job, but you’re waiting on it more than you should be. A tidy-up, and sometimes one new part, makes a real difference.'};
    return {g:'Struggling',m:'This '+THING+' is holding you back every day. Don’t replace it yet: a new drive or more memory often puts it right for much less.'}; }

  function dial(v){ v=Math.max(0,Math.min(100,v||0)); ring.style.strokeDasharray=v.toFixed(1)+' 200'; needle.style.transform='rotate('+(-135+2.7*v).toFixed(1)+'deg)'; }
  function phase(t){ phaseEl.textContent=t; }
  var lastPaint=0;
  function show(t,v,final,rawObj){            /* one reading, on the dial and on its own line. Live ones at most every 90 ms */
    var now=performance.now(); if(!final&&now-lastPaint<90) return; lastPaint=now;
    var s=t.score(v); if(s==null) return;
    dial(s); numEl.textContent=s; labEl.textContent=t.unit(v,rawObj);
    t.el.querySelector('.bmx__bar i').style.transform='scaleX('+(s/100)+')';
    t.el.querySelector('.bmx__v').textContent=s; }
  function begin(k){ var t=BY[k]; panel.setAttribute('data-phase',k); TESTS.forEach(function(x){ x.el.classList.toggle('is-on',x===t); });
    phase(t.say); numEl.textContent='0'; labEl.textContent='warming up'; dial(0); lastPaint=0;
    return new Promise(function(r){ setTimeout(r,60); }); }                                  /* let the change reach the screen first */
  function end(k,v,rawObj){ var t=BY[k]; if(v!=null) show(t,v,true,rawObj); t.el.classList.remove('is-on'); return new Promise(function(r){ setTimeout(r,140); }); }

  function run(){
    if(busy) return;
    if(!window.Worker||!window.Blob){ phase('This browser can’t run the test. Please try Edge or Chrome.'); return; }
    busy=true; CARD=null; results.hidden=true; verdict.hidden=true; startBtn.hidden=true; read.hidden=false; read.setAttribute('aria-hidden','true');
    panel.removeAttribute('data-b'); panel.setAttribute('data-state','run');
    TESTS.forEach(function(t){ t.el.removeAttribute('data-b'); t.el.querySelector('.bmx__v').textContent=''; t.el.querySelector('.bmx__why').textContent=''; t.el.querySelector('.bmx__bar i').style.transform='scaleX(0)'; });
    var R={single:null,multi:null,crypto:null,mem:null,gpu:null,store:null};
    begin('single').then(function(){ return worker(CPUW,1500,0,function(v){ show(BY.single,v); }); }).then(function(v){ R.single=v; return end('single',v); })
    .then(function(){ return begin('multi'); }).then(function(){
      var n=Math.min(cores,64), rates=[], jobs=[];
      function sum(){ var s=0; for(var i=0;i<n;i++) s+=rates[i]||0; return s; }
      for(var i=0;i<n;i++){ (function(i){ jobs.push(worker(CPUW,1500,0,function(v){ rates[i]=v; if(performance.now()-lastPaint>=90) show(BY.multi,sum()); }).catch(function(){return 0;})); })(i); }
      return Promise.all(jobs); }).then(function(arr){ R.multi=arr.reduce(function(a,b){return a+b;},0)||null; return end('multi',R.multi); })
    .then(function(){ return begin('crypto'); }).then(function(){ return cryptoTest(function(v){ show(BY.crypto,v); }); }).then(function(v){ R.crypto=v; return end('crypto',v); })
    .then(function(){ return begin('mem'); }).then(function(){ return worker(MEMW,0,20000,function(v){ show(BY.mem,v); }).catch(function(){return null;}); }).then(function(v){ R.mem=v; return end('mem',v); })
    .then(function(){ return begin('gpu'); }).then(function(){ return gpuTest(function(v){ if(v) show(BY.gpu,v); }); }).then(function(g){ R.gpu=g; return end('gpu',g&&g.gpix); })
    .then(function(){ return begin('store'); }).then(storeTest).then(function(st){ R.store=st; return end('store',st?0.6*st.w+0.4*st.r:null,st); })
    .then(function(){ render(R); }).catch(function(){ render(R); }); }
  startBtn.addEventListener('click',run);

  /* ---- community chart: opt-in, anonymous, one result per device, nothing shown below the floor ---- */
  function devNonce(){ try{ var d=localStorage.getItem('tt_bench_dev'); if(d&&/^[A-Za-z0-9_-]{8,40}$/.test(d)) return d; var a=new Uint8Array(12); window.crypto.getRandomValues(a); d=''; for(var i=0;i<a.length;i++) d+='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'[a[i]%62]; localStorage.setItem('tt_bench_dev',d); return d; }catch(e){ return 'anon'+Math.floor(Math.random()*1e9); } }
  function drawChart(overall){
    var box=$('#bm-chart'), line=$('#bm-chart-line'), hist=$('#bm-hist'), axis=$('#bm-hist-axis'), than=$('#bm-than');
    if(!box||!CHART||!CHART.ok) return;
    if(!CHART.enough){ hist.hidden=true; axis.hidden=true; PCT=null; box.hidden=true; return; }
    var mx=Math.max.apply(null,CHART.hist)||1, me=Math.min(19,Math.floor(overall/5)), h='';
    for(var i=0;i<20;i++){ h+='<i class="'+(i===me?'me':'')+'" style="height:'+Math.max(2,Math.round(100*CHART.hist[i]/mx))+'%" title="'+(i*5)+'-'+(i*5+4)+': '+CHART.hist[i]+'"></i>'; }
    hist.innerHTML=h; hist.hidden=false; axis.hidden=false;
    var below=Math.round(100*(CHART.cdf[Math.max(0,overall-1)]||0)); PCT=below;
    line.innerHTML='Faster than '+below+'% of the '+CHART.count.toLocaleString()+' computers people have added here.<small>In the last 12 months. The middle score is '+CHART.median+'. Each computer counts once.</small>';
    if(below<10) line.innerHTML=CHART.count.toLocaleString()+' computers have been added here so far.<small>In the last 12 months. The middle score is '+CHART.median+'. Each computer counts once.</small>';
    if(than&&below>=10){ than.textContent='Faster than '+below+'% of the computers people have added here.'; than.hidden=false; }
    box.hidden=false; CARD=null; prepCard(); }
  function loadChart(overall){ if(!window.fetch) return; fetch('/api/bench-stats.php?m='+Math.floor(Date.now()/60000)).then(function(r){return r.ok?r.json():null;}).then(function(d){ CHART=d; drawChart(overall); }).catch(function(){}); }

  function countTo(n){ if(STILL){ numEl.textContent=n; return; } var t0=performance.now();
    (function f(){ var p=Math.min(1,(performance.now()-t0)/1100), e=1-Math.pow(1-p,3); numEl.textContent=Math.round(n*e); if(p<1&&LAST.overall===n&&!busy) requestAnimationFrame(f); else if(!busy) numEl.textContent=n; })(); }
  function shut(t){ phase(t); panel.setAttribute('data-state','ready'); panel.removeAttribute('data-phase'); read.hidden=true; startBtn.hidden=false; }

  function render(R){
    busy=false; panel.removeAttribute('data-phase'); TESTS.forEach(function(t){ t.el.classList.remove('is-on'); });
    var S={ single:BY.single.score(R.single), multi:BY.multi.score(R.multi), crypto:BY.crypto.score(R.crypto), mem:BY.mem.score(R.mem),
            gpu:(R.gpu?BY.gpu.score(R.gpu.gpix):null), store:(R.store?BY.store.score(0.6*R.store.w+0.4*R.store.r):null) };
    var got=TESTS.filter(function(t){ return S[t.k]!=null; });
    if(!got.length){ shut('The test couldn’t run in this browser. Please try Edge or Chrome, or ring us on 01202 775566.'); return; }
    var tw=0, sum=0; got.forEach(function(t){ tw+=t.w; sum+=S[t.k]*t.w; });
    var overall=Math.round(sum/tw), info=bandInfo(overall);
    var low=got.slice().sort(function(a,b){ return S[a.k]-S[b.k]; })[0];
    LAST={scores:S, overall:overall, raw:R, band:info.g, low:low.k};
    TESTS.forEach(function(t){ var s=S[t.k], v=t.el.querySelector('.bmx__v'), y=t.el.querySelector('.bmx__why'), raw=t.k==='gpu'?(R.gpu&&R.gpu.gpix):(t.k==='store'?(R.store&&R.store.w):R[t.k]);
      if(s==null){ v.innerHTML='<small>not available</small>'; y.textContent=t.k==='gpu'?'Your browser kept the graphics test switched off, so it isn’t counted.':'Your browser doesn’t allow this one, so it isn’t counted.'; return; }
      var b=band(s); t.el.setAttribute('data-b',b); v.innerHTML=s+'<small>'+t.unit(raw,R.store)+'</small>'; y.textContent=WHY[t.k][b==='g'?0:(b==='a'?1:2)]; });
    /* what changed since last time */
    var hist=''; try{ var H=JSON.parse(localStorage.getItem('tt_bench_hist')||'[]');
      if(H.length){ var prev=H[H.length-1], d=overall-prev.s, when=new Date(prev.d).toLocaleDateString('en-GB',{day:'numeric',month:'long'});
        hist='Last time ('+when+') it scored '+prev.s+(d>0?', so that’s '+d+' point'+(d===1?'':'s')+' better.':(d<0?', so that’s '+(-d)+' point'+(d===-1?'':'s')+' lower.':', the same as now.')); }
      H.push({d:Date.now(), s:overall}); localStorage.setItem('tt_bench_hist',JSON.stringify(H.slice(-6))); }catch(e){}
    var canAsk=WIN&&!ABROAD&&!!ask;
    var slow=S[low.k]>=60?'<b>No weak spots.</b> The slowest of the six is '+NAME[low.k]+', at '+S[low.k]+', and that’s still good.'
                         :'<b>The slowest part is '+NAME[low.k]+', at '+S[low.k]+'.</b> '+WEAK[low.k];
    verdict.innerHTML='<p class="bmx__band">'+info.g+'</p><p>'+info.m+'</p><p>'+slow+'</p>'+(hist?'<p>'+hist+'</p>':'')+'<p class="bmx__than" id="bm-than" hidden></p>'+
      '<div class="tp__acts">'+(canAsk?'<a class="tp__btn tp__btn--w" id="bm-asklink" href="#bm-ask">Ask a techie about it</a>':'<a class="tp__btn tp__btn--w" href="#bm-app">See inside it, free</a>')+
      '<button type="button" class="tp__btn" id="bm-share">Share my score</button><button type="button" class="tp__btn" id="bm-again">Run it again</button></div>';
    verdict.hidden=false; panel.setAttribute('data-b',band(overall)); panel.setAttribute('data-state','done');
    labEl.textContent='out of 100'; read.removeAttribute('aria-hidden'); dial(0); requestAnimationFrame(function(){ requestAnimationFrame(function(){ dial(overall); }); }); countTo(overall);
    phase('Finished. '+overall+' out of 100: '+info.g+'.');

    /* the enquiry box already knows the result; it is shown to the person before they send it */
    if(ask){ ask.hidden=!canAsk;
      var bits=got.map(function(t){ return NAME[t.k]+' '+S[t.k]; }).join(', ');
      if(window.ttAskResult) ttAskResult('bm-ask','PC Benchmark '+overall+' out of 100, '+info.g.toLowerCase()+'. '+bits.charAt(0).toUpperCase()+bits.slice(1)+'. '+DEV.join(', ')+'.','your score ('+overall+'), the six readings and the computer details listed above.'); }

    var fix=$('#bm-fix');
    if(!WIN) fix.innerHTML='<h3>Now try your Windows PC</h3><p>That score is for this '+THING+'. Open this page on your computer to test that as well: <b>365techies.co.uk/pc-benchmark</b></p><div class="bm-fix-cta"><button type="button" class="button primary" data-ttshare data-share-title="Free PC Benchmark" data-share-text="Test how fast this computer is, free:">Send myself the link</button></div>';
    else if(overall>=60) fix.innerHTML='<h3>Keep it this way</h3><p>Computers slow down through missed updates, a filling drive and things that start up with Windows. On a 365 support plan we service yours every six weeks, so that doesn’t happen.</p><ul><li>Windows, your programs and drivers kept up to date</li><li>Security and backup checked, with a written report each time</li><li>Remote help whenever you’re stuck</li></ul><p><b>&pound;18.25 a month for a home computer</b>, business from &pound;24.38. Rolling monthly.</p><div class="bm-fix-cta"><a class="button bm-ghost" href="/monthly-it-support/">See plans and prices &#8594;</a></div>';
    else fix.innerHTML='<h3>What we’d do about it</h3><ul><li><b>If it’s clutter or settings:</b> we fix it remotely while you watch. Usually &pound;60, agreed before we start.</li><li><b>If it’s the drive or memory:</b> we collect it free across Dorset, fit the new part and bring it back. You get a price first.</li><li><b>If it’s had its day:</b> a refurbished business Dell from &pound;510, with your files moved across.</li></ul><p>No fix, no fee.</p><div class="bm-fix-cta"><a class="button bm-ghost" href="/slow-computer-repair/">Slow computer repair &#8594;</a><a class="button bm-ghost" href="/dell-hardware/">Refurbished Dells &#8594;</a></div>';
    fix.hidden=ABROAD&&WIN;

    var notes=[];
    if(navigator.deviceMemory&&navigator.deviceMemory<=4) notes.push('<b>Low on memory.</b> It reports about '+navigator.deviceMemory+' GB. More memory is one of the cheapest ways to speed a computer up.');
    if(cores<=2) notes.push('<b>An ageing processor.</b> It has only '+cores+' threads, and Windows and web browsers want more now. See <a href="/repair-or-replace-advisor/">repair or replace?</a>');
    var notesEl=$('#bm-notes'); notesEl.innerHTML=notes.map(function(n){ return '<p class="bm-note">'+n+'</p>'; }).join('');
    if(navigator.getBattery){ try{ navigator.getBattery().then(function(b){ if(b&&b.charging===false){ var d=document.createElement('p'); d.className='bm-note'; d.innerHTML='<b>It’s running on battery.</b> Laptops are usually faster plugged in. Connect the charger and run it again for a fair score.'; notesEl.appendChild(d); } }).catch(function(){}); }catch(e){} }

    PCT=null; loadChart(overall);
    $('#bm-scale-me').style.left=Math.max(2,Math.min(98,overall))+'%';
    var add=$('#bm-add'); if(add){ add.disabled=false; add.textContent='Add my score to the chart'; $('#bm-submit').classList.remove('done'); }

    /* 18 Oct 2026: the free app's own download under the result, worded for the score. Off Windows, interior.js turns its
       button into "Send it to my computer". */
    var app=$('#bm-app');
    if(app){ var H3=app.querySelector('.bm-app__h'), AP=app.querySelector('.bm-app__p');
      if(!WIN){ H3.textContent='Our free Windows app looks inside your PC'; AP.innerHTML='On a Windows computer, <b>365 PC Manager</b> checks drive health and free space, the memory, the programs that start with Windows and any missed updates. Send yourself the link and install it there.'; }
      else if(overall<60){ H3.textContent='Find out what’s slowing it down, free'; AP.innerHTML='A browser can only time your computer. Our free Windows app, <b>365 PC Manager</b>, looks inside it: the programs that start with Windows, how full and healthy the drive is, the memory and any missed updates. It’s all in plain English, and nothing changes unless you say so.'; }
      else { H3.textContent='See inside it, free'; AP.innerHTML='A browser can only time your computer. Our free Windows app, <b>365 PC Manager</b>, checks the rest: drive health and free space, whether antivirus is on and a backup actually exists, battery wear and any missed Windows updates.'; }
      app.classList.toggle('tp-wide',ABROAD&&WIN); app.hidden=false; }
    results.hidden=false; prepCard();
    window.ttToolDone&&window.ttToolDone('pc-benchmark');
    try{ verdict.focus({preventScroll:true}); var y=panel.getBoundingClientRect().top; if(y<0||y>innerHeight*0.45) panel.scrollIntoView({behavior:STILL?'auto':'smooth',block:'start'}); }catch(e){}
  }

  /* ---- the score card: the same dial, as a picture to keep or share ---- */
  var COL={g:'#46e08a',a:'#ffc54d',p:'#ff8372'};
  function drawCard(){
    var S=LAST.scores, W=1200, H=675, cv=document.createElement('canvas'); cv.width=W; cv.height=H; var x=cv.getContext('2d'); if(!x) return null;
    var D='"Clash Display",Archivo,"Segoe UI",sans-serif', B='Archivo,"Segoe UI",Arial,sans-serif', c=COL[band(LAST.overall)], g;
    x.fillStyle='#081631'; x.fillRect(0,0,W,H);
    g=x.createRadialGradient(280,300,20,280,300,560); g.addColorStop(0,'rgba(29,90,174,.85)'); g.addColorStop(1,'rgba(29,90,174,0)'); x.fillStyle=g; x.fillRect(0,0,W,H);
    g=x.createRadialGradient(W,H,10,W,H,520); g.addColorStop(0,'rgba(14,122,92,.6)'); g.addColorStop(1,'rgba(14,122,92,0)'); x.fillStyle=g; x.fillRect(0,0,W,H);
    var cx=290, cy=318, r=196, a0=Math.PI*0.75, sw=Math.PI*1.5;
    x.lineCap='round'; x.lineWidth=22; x.strokeStyle='rgba(150,195,255,.15)'; x.beginPath(); x.arc(cx,cy,r,a0,a0+sw); x.stroke();
    x.strokeStyle=c; x.shadowColor=c; x.shadowBlur=26; x.beginPath(); x.arc(cx,cy,r,a0,a0+sw*LAST.overall/100); x.stroke(); x.shadowBlur=0;
    for(var i=0;i<=20;i++){ var an=a0+sw*i/20, big=i%2===0; x.lineWidth=big?3:2; x.strokeStyle=big?'rgba(222,236,255,.8)':'rgba(190,215,250,.35)'; x.beginPath(); x.moveTo(cx+Math.cos(an)*(big?158:164),cy+Math.sin(an)*(big?158:164)); x.lineTo(cx+Math.cos(an)*173,cy+Math.sin(an)*173); x.stroke(); }
    x.textAlign='center'; x.fillStyle='#fff'; x.font='600 150px '+D; x.fillText(String(LAST.overall),cx,cy+46);
    x.fillStyle='#cfe0f7'; x.font='500 26px '+B; x.fillText('out of 100',cx,cy+92);
    x.fillStyle=c; x.font='600 42px '+D; x.fillText(LAST.band,cx,574);
    x.textAlign='left'; x.fillStyle='#fff'; x.font='600 40px '+D; x.fillText('My PC Benchmark',600,92);
    x.fillStyle='#b9cbe6'; x.font='500 21px '+B; x.fillText(DEV.slice(0,2).concat(DEV[4]?[DEV[4]]:[]).join(', ').slice(0,52),600,126);
    var y=182; TESTS.forEach(function(t){ var s=S[t.k], nm=t.el.querySelector('b').textContent;
      x.fillStyle='#fff'; x.font='600 24px '+B; x.fillText(nm,600,y); x.textAlign='right'; x.fillStyle=s==null?'#b9cbe6':COL[band(s)]; x.font='700 26px '+B; x.fillText(s==null?'n/a':String(s),1140,y); x.textAlign='left';
      x.lineWidth=9; x.strokeStyle='rgba(150,195,255,.16)'; x.beginPath(); x.moveTo(604,y+20); x.lineTo(1136,y+20); x.stroke();
      if(s!=null){ x.strokeStyle=COL[band(s)]; x.beginPath(); x.moveTo(604,y+20); x.lineTo(604+532*s/100,y+20); x.stroke(); } y+=64; });
    x.fillStyle='#fff'; x.font='600 27px '+D; x.fillText('How fast is yours? Free, about 20 seconds',600,596);
    x.fillStyle='#8fd0ff'; x.font='600 27px '+B; x.fillText('365techies.co.uk/pc-benchmark',600,632);
    if(PCT!=null&&PCT>=10){ x.textAlign='center'; x.fillStyle='#dce8f9'; x.font='500 22px '+B; x.fillText('Faster than '+PCT+'% of the computers added there',cx,618); x.textAlign='left'; }
    return cv; }
  function prepCard(){ if(!LAST.scores) return; var go=function(){ try{ var cv=drawCard(); if(cv&&cv.toBlob) cv.toBlob(function(b){ CARD=b; },'image/png'); }catch(e){} };
    if(document.fonts&&document.fonts.ready) document.fonts.ready.then(go); else go(); }
  function words(){ var S=LAST.scores; return 'My PC scored '+LAST.overall+' out of 100 ('+LAST.band+')'+(PCT!=null&&PCT>=10?', faster than '+PCT+'% of the computers added there':'')+'. '+
      TESTS.filter(function(t){return S[t.k]!=null;}).map(function(t){ return t.el.querySelector('b').textContent+' '+S[t.k]; }).join(', ')+'. Test yours free:'; }
  var URL_='https://365techies.co.uk/pc-benchmark/';
  function copy(txt,btn,back){ function ok(){ btn.textContent='Copied, now paste it anywhere'; btn.classList.add('done'); setTimeout(function(){ btn.textContent=back; btn.classList.remove('done'); },2200); }
    if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(ok).catch(function(){}); }
    else{ var ta=document.createElement('textarea'); ta.value=txt; document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); ok(); }catch(e){} document.body.removeChild(ta); } }
  function ev(name,o){ try{ if(window.gtag&&localStorage.getItem('tt_internal')!=='1'){ o.score=LAST.overall||0; o.page=location.pathname; gtag('event',name,o); } }catch(x){} }

  $('#bm-dl').addEventListener('click',function(){ if(!LAST.scores) return; try{ var cv=drawCard(), a=document.createElement('a'); a.download='365-benchmark-score-'+LAST.overall+'.png'; a.href=cv.toDataURL('image/png'); a.click(); }catch(e){} });
  $('#bm-copy').addEventListener('click',function(){ if(LAST.scores) copy(words()+' '+URL_,this,'Copy my results'); });
  root.addEventListener('click',function(e){ var b=e.target.closest&&e.target.closest('#bm-share,#bm-again,#bm-asklink,#bm-fix a,#bm-app a[download]'); if(!b) return;
    if(b.id==='bm-again'){ run(); try{ panel.scrollIntoView({behavior:STILL?'auto':'smooth',block:'start'}); }catch(x){} return; }
    if(b.id==='bm-asklink'){ ev('tool_ask_click',{place:'benchmark'}); setTimeout(function(){ var n=ask&&ask.querySelector('[name=name]'); if(n) n.focus({preventScroll:true}); },700); return; }   /* the link itself scrolls there */
    if(b.id==='bm-share'){ if(!LAST.scores) return; var txt=words();
      if(navigator.share){ var d={title:'My PC Benchmark score: '+LAST.overall+' out of 100',text:txt,url:URL_};       /* with the picture, where the share sheet takes one */
        try{ if(CARD&&window.File&&navigator.canShare){ var f=new File([CARD],'my-pc-benchmark.png',{type:'image/png'}); if(navigator.canShare({files:[f]})) d.files=[f]; } }catch(x){}
        navigator.share(d).catch(function(){}); return; }
      copy(txt+' '+URL_,b,'Share my score'); return; }
    if(b.closest('#bm-fix')) ev('plan_cta',{place:'benchmark',target:b.getAttribute('href')});
    else ev('pcm_download_click',{place:'benchmark'}); });        /* the visitors beacon counts the download too, as /~dl/pcm/<page> */

  var addBtn=$('#bm-add');
  if(addBtn) addBtn.addEventListener('click',function(){
    if(!LAST.scores||!window.fetch) return; var S=LAST.scores, note=$('#bm-add-note');
    function reset(){ addBtn.disabled=false; addBtn.textContent='Add my score to the chart'; }
    addBtn.disabled=true; addBtn.textContent='Adding…';
    var body={v:2,score:LAST.overall,sub:{single:S.single,multi:S.multi,crypto:S.crypto,mem:S.mem,gpu:S.gpu,store:S.store},threads:cores,os:OS||'other',browser:BR||'other',gpu:(gpuName()||'').slice(0,60),dev:devNonce()};
    fetch('/api/bench-submit.php',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
      .then(function(r){ return r.json(); })
      .then(function(j){
        if(j&&j.ok){ addBtn.textContent='Added, thank you'; $('#bm-submit').classList.add('done'); note.textContent='Yours is in. That makes '+j.count+' computer'+(j.count===1?'':'s')+' so far.'; if(j.enough){ setTimeout(function(){ loadChart(LAST.overall); },900); } }
        else if(j&&j.err==='rate'){ reset(); var m=Math.max(1,Math.ceil((j.retry_s||60)/60)); note.textContent='This computer was added a moment ago, and it counts once. Try again in '+m+' minute'+(m===1?'':'s')+'.'; }
        else { reset(); note.textContent='That didn’t go through. You can try again.'; }
      }).catch(function(){ reset(); });
  });
})();
