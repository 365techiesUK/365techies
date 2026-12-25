/* PC hardware checker (/computer-spec-checker/). Was inline in build_extra.py until 14 Sep 2026; the panel it fills is
   spec_panel.py (24 Dec 2026). Source of truth: this file. Minified into spec-panel.min.js; the page links it with a
   content-hash ?v=. Every grade comes from a reading on this page, and "hidden" is said as hidden: nothing is estimated. */
(function(){
  var root=document.getElementById('spc'); if(!root) return;
  function $(s){return root.querySelector(s);}
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  var D={rows:[]}; /* flat row list reused for copy-text and the PNG sheet */
  var panel=$('#spc-panel');
  var CARDS=[['os','Operating system and browser'],['ram','Memory'],['cpu','Processor'],['gpu','Graphics'],['disp','Screen'],['store','Storage'],['batt','Battery and power'],['net','Network'],['av','Camera, mic and sound'],['loc','Language and time']];
  var grid=$('#spc-grid');
  CARDS.forEach(function(c){ grid.insertAdjacentHTML('beforeend','<section data-c="'+c[0]+'"><h4>'+c[1]+'</h4><div class="spc-rows"></div></section>'); });
  function card(id){return grid.querySelector('[data-c="'+id+'"] .spc-rows');}
  function put(cid,label,val,approx){
    if(val==null||val==='')return;
    card(cid).insertAdjacentHTML('beforeend','<div class="spc-row"><b>'+label+'</b><span>'+esc(val)+(approx?'<span class="spc-approx">'+esc(approx)+'</span>':'')+'</span></div>');
    D.rows.push([label,String(val)+(approx?' ('+approx+')':'')]);
  }
  function putRaw(cid,html){card(cid).insertAdjacentHTML('beforeend',html);}

  /* ---------- the laptop's screen: real text laid into the photograph ----------
     data-lcd holds the four corners of its screen as percentages of the picture. The screen is a 640 x 400 box; this
     works out the one transform that carries its corners onto those four points, and redoes it when the picture resizes. */
  var pic=$('#spc-pic'), lcd=$('#spc-lcd'), Q=pic?pic.getAttribute('data-lcd').split(',').map(Number):null;
  function fit(){
    if(!pic||!pic.offsetWidth) return;
    var w=pic.offsetWidth/100, h=pic.offsetHeight/100, W=640, H=400;
    var x0=Q[0]*w,y0=Q[1]*h,x1=Q[2]*w,y1=Q[3]*h,x2=Q[4]*w,y2=Q[5]*h,x3=Q[6]*w,y3=Q[7]*h;
    var dx1=x1-x2,dx2=x3-x2,sx=x0-x1+x2-x3,dy1=y1-y2,dy2=y3-y2,sy=y0-y1+y2-y3,d=dx1*dy2-dx2*dy1;
    var g=(sx*dy2-dx2*sy)/d, k=(dx1*sy-sx*dy1)/d;
    var a=x1-x0+g*x1, b=x3-x0+k*x3, e=y1-y0+g*y1, f=y3-y0+k*y3;
    lcd.style.transform='matrix3d('+[a/W,e/W,0,g/W, b/H,f/H,0,k/H, 0,0,1,0, x0,y0,0,1].map(function(v){return v.toFixed(8);}).join(',')+')';
    lcd.classList.add('on');
  }
  fit(); if(window.ResizeObserver&&pic) new ResizeObserver(fit).observe(pic); else window.addEventListener('resize',fit);
  var LI=lcd?lcd.querySelectorAll('li'):[], FOOT=$('#spc-lcdfoot');
  function lcdSet(lines,foot,s){
    for(var i=0;i<LI.length;i++){ LI[i].textContent=lines[i]?lines[i][0]:''; LI[i].style.visibility=lines[i]?'':'hidden'; LI[i].setAttribute('data-s',lines[i]?lines[i][1]:''); LI[i].classList.toggle('on',!!lines[i]); }
    if(FOOT){ FOOT.textContent=foot; FOOT.setAttribute('data-s',s||''); }
  }

  /* ---------- gatherers (every one guarded — missing APIs degrade to honest text) ---------- */
  function parseUA(){
    var ua=navigator.userAgent||'', o={os:'',browser:'',amb:false};
    if(/Windows NT 10\.0/.test(ua)){o.os='Windows 10 or 11';o.amb=true;}
    else if(/Windows NT 6\.3/.test(ua))o.os='Windows 8.1';
    else if(/Windows NT 6\.1/.test(ua))o.os='Windows 7';
    else if(/iPhone|iPad/.test(ua))o.os='iOS / iPadOS';
    else if(/Android (\d+)/.test(ua))o.os='Android '+ua.match(/Android (\d+)/)[1];
    else if(/Mac OS X (\d+[._]\d+)/.test(ua))o.os='macOS '+ua.match(/Mac OS X (\d+[._]\d+)/)[1].replace('_','.');
    else if(/CrOS/.test(ua))o.os='ChromeOS';
    else if(/Linux/.test(ua))o.os='Linux';
    var m;
    if((m=ua.match(/Edg\/([\d.]+)/)))o.browser='Microsoft Edge '+m[1].split('.')[0];
    else if((m=ua.match(/OPR\/([\d.]+)/)))o.browser='Opera '+m[1].split('.')[0];
    else if((m=ua.match(/Firefox\/([\d.]+)/)))o.browser='Firefox '+m[1].split('.')[0];
    else if((m=ua.match(/Chrome\/([\d.]+)/)))o.browser='Chrome '+m[1].split('.')[0];
    else if((m=ua.match(/Version\/([\d.]+).*Safari/)))o.browser='Safari '+m[1].split('.')[0];
    return o;
  }
  function osInfo(cb){
    var base=parseUA();
    var out={os:base.os,browser:base.browser,arch:'',bit:'',model:'',win10:false,win11:false,amb:base.amb};
    try{
      if(navigator.userAgentData&&navigator.userAgentData.getHighEntropyValues){
        navigator.userAgentData.getHighEntropyValues(['platformVersion','architecture','bitness','model']).then(function(d){
          var p=navigator.userAgentData.platform||'';
          if(p==='Windows'){
            var maj=parseInt((d.platformVersion||'0').split('.')[0],10);
            if(maj>=13){out.os='Windows 11';out.win11=true;out.amb=false;}
            else if(maj>0){out.os='Windows 10';out.win10=true;out.amb=false;}
          }else if(p==='macOS'&&d.platformVersion){out.os='macOS '+d.platformVersion;}
          else if(p==='Chrome OS'){out.os='ChromeOS';}
          if(d.architecture){out.arch=d.architecture;out.bit=d.bitness||'';}
          if(d.model)out.model=d.model;
          cb(out);
        },function(){cb(out);});
        return;
      }
    }catch(e){}
    cb(out);
  }
  function gpuInfo(){
    var out={gpu:'',api:'None detected',maxTex:null,soft:false,ok:false};
    try{
      var c2=document.createElement('canvas'), gl=c2.getContext('webgl2'), ver='WebGL 2';
      if(!gl){ var c1=document.createElement('canvas'); gl=c1.getContext('webgl')||c1.getContext('experimental-webgl'); ver='WebGL 1'; }
      if(gl){
        out.ok=true; out.api=ver;
        var r='';
        var ext=gl.getExtension('WEBGL_debug_renderer_info');
        try{ r=ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):(gl.getParameter(gl.RENDERER)||''); }catch(e2){}
        r=String(r||'');
        var m=r.match(/ANGLE \((.+)\)/); if(m)r=m[1];
        r=r.replace(/\(0x[0-9A-Fa-f]+\)/g,'')
           .replace(/Direct3D\d+|D3D\d+|vs_\d+_\d+|ps_\d+_\d+/g,'')
           .replace(/^(NVIDIA|AMD|Intel|Apple|Qualcomm|ARM|Microsoft|Google),\s+/i,'')
           .replace(/,?\s*(Unspecified Version|OpenGL( ES)? [\d.]+.*|Metal)\s*$/i,'')
           .replace(/,\s*(,|$)/g,'$1').replace(/\s{2,}/g,' ').replace(/[,\s]+$/,'').trim();
        out.gpu=r;
        out.soft=/swiftshader|llvmpipe|software|basic render/i.test(r);
        out.maxTex=gl.getParameter(gl.MAX_TEXTURE_SIZE);
      }
    }catch(e){}
    return out;
  }
  function webgpuInfo(cb){
    var done=false, t=setTimeout(function(){ if(!done){done=true;cb(null);} },1500);
    try{
      if(navigator.gpu&&navigator.gpu.requestAdapter){
        navigator.gpu.requestAdapter().then(function(a){
          if(done)return; done=true; clearTimeout(t);
          cb(a?'Yes':'Adapter unavailable');
        },function(){ if(!done){done=true;clearTimeout(t);cb(null);} });
      }else{ done=true; clearTimeout(t); cb('Not supported'); }
    }catch(e){ if(!done){done=true;clearTimeout(t);cb(null);} }
  }
  function refreshRate(cb){
    /* rAF freezes in hidden/background tabs — a done-flag + timeout stops the scan stalling */
    var done=false;
    function fin(v){ if(done)return; done=true; cb(v); }
    var guard=setTimeout(function(){fin(null);},2500);
    try{
      if(document.hidden){ clearTimeout(guard); fin(null); return; }
      var ts=[],n=0;
      function f(t){ if(done)return; ts.push(t); if(++n<50){requestAnimationFrame(f);} else {
        clearTimeout(guard);
        var ds=[]; for(var i=1;i<ts.length;i++){var d=ts[i]-ts[i-1]; if(d>1&&d<100)ds.push(d);}
        if(!ds.length){fin(null);return;}
        ds.sort(function(a,b){return a-b;});
        var hz=1000/ds[Math.floor(ds.length/2)];
        var common=[60,75,90,120,144,165,240], best=Math.round(hz);
        for(var j=0;j<common.length;j++){ if(Math.abs(common[j]-hz)<4){best=common[j];break;} }
        fin(best);
      } }
      requestAnimationFrame(f);
    }catch(e){ clearTimeout(guard); fin(null); }
  }
  /* ---------- the scan ---------- */
  var scanTimer=null,scanGen=0;
  function runScan(){
    scanGen++;
    D={rows:[]};
    Array.prototype.forEach.call(grid.querySelectorAll('.spc-rows'),function(x){x.innerHTML='';});
    panel.setAttribute('data-state','scan'); panel.removeAttribute('data-worst');
    $('#spc-actions').hidden=true;
    $('#spc-verdict').textContent='Reading it now\u2026';
    $('#spc-scanline').textContent='It takes a couple of seconds. Nothing is sent to us, and it all disappears when you leave.';
    if(FOOT){ FOOT.textContent='Reading\u2026'; FOOT.setAttribute('data-s',''); }
    ['Windows','Memory','Processor','Graphics'].forEach(function(n,i){ if(LI[i]){ LI[i].textContent=n; LI[i].style.visibility=''; LI[i].classList.remove('on'); LI[i].removeAttribute('data-s'); } });
    var n=0; if(scanTimer)clearInterval(scanTimer);
    scanTimer=setInterval(function(){ if(LI[n]) LI[n].classList.add('on'); n++; },260);
    var g=scanGen, os=null, hz=null, wgpu=null, done=0, NEED=3, t0=Date.now();
    function maybe(){ if(++done<NEED)return; setTimeout(function(){ finish(g,os,hz,wgpu); },Math.max(0,1150-(Date.now()-t0))); }
    osInfo(function(o){os=o;maybe();});
    refreshRate(function(h){hz=h;maybe();});
    webgpuInfo(function(w){wgpu=w;maybe();});
  }
  function finish(gen,os,hz,wgpu){
    if(gen!==scanGen)return; /* a newer scan superseded this one */
    clearInterval(scanTimer);
    var g=gpuInfo();
    /* OS card */
    put('os','System',os.os||'Unknown',os.amb?'this browser hides which Windows':null);
    if(os.model)put('os','Device model',os.model);
    put('os','Browser',os.browser||'Unknown');
    if(os.arch)putRaw('os','<div class="spc-row"><b>Architecture</b><span>'+esc(os.arch)+(os.bit?' &middot; '+esc(os.bit)+'-bit':'')+'</span></div>');
    if(os.arch)D.rows.push(['Architecture',os.arch+(os.bit?' · '+os.bit+'-bit':'')]);
    put('os','Cookies enabled',navigator.cookieEnabled?'Yes':'No');
    /* CPU */
    var cores=navigator.hardwareConcurrency||null;
    put('cpu','Processor threads',cores?cores+' logical cores':'Hidden by this browser');
    put('cpu','Exact model','Hidden from websites','our speed test measures how fast it really is');
    /* GPU */
    put('gpu','Graphics card',g.gpu||(g.ok?'Name hidden by this browser':'No 3D support detected'));
    put('gpu','3D API',g.api+(wgpu==='Yes'?' + WebGPU':''));
    if(g.maxTex)put('gpu','Max texture size',g.maxTex+' px');
    if(g.soft)put('gpu','Hardware acceleration','OFF — running in software');
    /* RAM */
    var dm=navigator.deviceMemory;
    if(dm!=null){ put('ram','Memory',(dm>=32?'32 GB or more':'about '+dm+' GB'),'rounded by the browser, which stops at 32 GB'); }
    else put('ram','Memory','Hidden by this browser','Chrome and Edge reveal an approximate figure');
    /* Display */
    var w=screen.width||0,h=screen.height||0,dpr=window.devicePixelRatio||1,dispNote=dpr!==1?('scaled '+Math.round(dpr*100)+'% — drawn at '+w+' × '+h):null;
    if(!w||!h){ w=window.innerWidth; h=window.innerHeight; dispNote='browser window size — the screen kept its size private'; }
    put('disp','Resolution',Math.round(w*dpr)+' × '+Math.round(h*dpr)+' px',dispNote);
    if(hz)put('disp','Refresh rate','~'+hz+' Hz','measured live just now');
    put('disp','Colour depth',(screen.colorDepth||24)+'-bit');
    var gamut='sRGB'; try{ if(matchMedia('(color-gamut: rec2020)').matches)gamut='Rec.2020 (very wide)'; else if(matchMedia('(color-gamut: p3)').matches)gamut='Display-P3 (wide)'; }catch(e){}
    put('disp','Colour gamut',gamut);
    try{ put('disp','HDR',matchMedia('(dynamic-range: high)').matches?'Supported':'Standard'); }catch(e){}
    put('disp','Touchscreen',(navigator.maxTouchPoints>0)?('Yes, '+navigator.maxTouchPoints+(navigator.maxTouchPoints===1?' touch point':' touch points')):'No');
    /* Storage */
    try{
      if(navigator.storage&&navigator.storage.estimate){
        navigator.storage.estimate().then(function(est){
          if(gen!==scanGen)return;
          if(est&&est.quota){ var gb=est.quota/1073741824; put('store','Space this browser can use',(gb>=1?gb.toFixed(0)+' GB':(gb*1024).toFixed(0)+' MB'),'a rough hint of free disk space — not an exact reading'); }
          else put('store','Storage','No estimate available');
        },function(){if(gen===scanGen)put('store','Storage','No estimate available');});
      } else put('store','Storage','Hidden by this browser');
    }catch(e){put('store','Storage','Hidden by this browser');}
    /* Battery */
    try{
      if(navigator.getBattery){
        navigator.getBattery().then(function(b){
          if(gen!==scanGen)return;
          var pct=Math.round(b.level*100);
          var mains=(b.charging&&pct>=100); /* Chromium reports 100%+charging on battery-less desktops too */
          putRaw('batt','<div class="spc-row"><b>Charge</b><span>'+(mains?'On mains — battery full, or none fitted':pct+'% '+(b.charging?'⚡ charging':'on battery'))+'</span></div>');
          if(!mains) putRaw('batt','<div class="spc-batt"><div class="spc-battfill" style="background:'+(pct>50?'#2ecc71':(pct>20?'#f1c40f':'#e74c3c'))+'"></div></div>');
          D.rows.push(['Power',mains?'On mains — battery full, or none fitted':pct+'% '+(b.charging?'(charging)':'(on battery)')]);
          setTimeout(function(){ var f=root.querySelector('.spc-battfill'); if(f)f.style.width=pct+'%'; },120);
          if(!b.charging&&b.dischargingTime&&isFinite(b.dischargingTime)&&b.dischargingTime>0&&b.dischargingTime<86400)put('batt','Time remaining','~'+Math.round(b.dischargingTime/60)+' min','browser estimate');
        },function(){if(gen===scanGen)put('batt','Battery','Not readable here');});
      } else put('batt','Battery','Hidden by this browser','desktops have none; Firefox & Safari hide it for privacy');
    }catch(e){put('batt','Battery','Not readable here');}
    /* Network */
    put('net','Status',navigator.onLine?'Online':'Offline');
    try{
      var c=navigator.connection;
      if(c){ if(c.effectiveType)put('net','Connection class',String(c.effectiveType).toUpperCase(),'as judged by the browser');
        if(c.downlink)put('net','Estimated speed','~'+c.downlink+' Mbps','rough browser estimate — run our speed test for the real figure');
        if(c.rtt)put('net','Latency estimate','~'+c.rtt+' ms'); }
      else put('net','Details','Hidden by this browser');
    }catch(e){}
    /* AV devices */
    try{
      if(navigator.mediaDevices&&navigator.mediaDevices.enumerateDevices){
        navigator.mediaDevices.enumerateDevices().then(function(ds){
          if(gen!==scanGen)return;
          var n={videoinput:0,audioinput:0,audiooutput:0};
          ds.forEach(function(d){ if(n[d.kind]!=null)n[d.kind]++; });
          put('av','Cameras',n.videoinput||'None detected');
          put('av','Microphones',n.audioinput||'None detected');
          if(n.audiooutput)put('av','Speakers / outputs',n.audiooutput);
          putRaw('av','<div class="spc-row"><b>Names</b><span>Hidden until you grant permission<span class="spc-approx">counts only — test them on our <a href="/webcam-mic-test/">webcam &amp; mic tester</a></span></span></div>');
        },function(){if(gen===scanGen)put('av','Devices','Not readable here');});
      } else put('av','Devices','Hidden by this browser');
    }catch(e){}
    try{ var AC=window.AudioContext||window.webkitAudioContext; if(AC){ var ac=new AC(); put('av','Audio sample rate',(ac.sampleRate/1000)+' kHz'); ac.close(); } }catch(e){}
    /* Locale */
    put('loc','Language',(navigator.languages&&navigator.languages[0])||navigator.language||'');
    try{ put('loc','Time zone',Intl.DateTimeFormat().resolvedOptions().timeZone||''); }catch(e){}
    window.ttToolDone&&window.ttToolDone("computer-spec-checker");
    report(os,g,cores,dm,Math.round(w*dpr),Math.round(h*dpr),hz);
    /* tell the Windows 11 block further down what the scan found */
    window.__spcOS={os:os.os||'',win10:!!os.win10,win11:!!os.win11,amb:!!os.amb,gpu:(g.gpu||'')};
    try{ document.dispatchEvent(new CustomEvent('spc:done',{detail:window.__spcOS})); }catch(e){}
  }
  /* ---------- what it means ----------
     The readings are raw numbers; this turns the few a browser can honestly judge into plain grades, says out loud what
     no website can see, and ends on the next step that fits: the free app on Windows, a person in the UK, a way to open
     the page on a computer for phone visitors. */
  var TAG={bad:'Act now',warn:'Worth a look',ok:'Fine',good:'Good',info:'',hid:''};
  function ukTime(){ try{ var tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''; return !tz||/^Europe\/(London|Jersey|Guernsey|Isle_of_Man)$/.test(tz); }catch(e){ return true; } }
  var lastWorst='', shown=false;
  function report(os,g,cores,dm,pw,ph,hz){
    var o=os.os||'', mac=/macOS/.test(o), kind=/Windows/.test(o)?'win':((/iOS|Android/.test(o)||(mac&&navigator.maxTouchPoints>1))?'mobile':(mac?'mac':'other'));
    var T={}, uk=ukTime();
    function tile(k,s,v,p,short,label){ T[k]={s:s,v:v,p:p,short:short,label:label}; }
    /* Windows: the one reading that can decide whether a machine is safe to use online */
    if(os.win11) tile('os','good','Windows 11','Supported, and still getting security fixes. Check they&rsquo;re installing: Settings, then Windows Update.');
    else if(os.win10) tile('os','bad','Windows 10','Free security updates ended on 14 October 2025, unless it&rsquo;s enrolled in Microsoft&rsquo;s extended updates (until 12 October 2027). <a href="#windows-11">See your three routes</a>.','Windows 10 has stopped getting free security updates.');
    else if(os.amb) tile('os','warn','Windows 10 or 11','This browser won&rsquo;t say which. Look in Settings, System, About. Windows 10 has stopped getting free security updates: <a href="#windows-11">see your routes</a>.','Check whether it&rsquo;s Windows 10 or 11.');
    else if(/Windows [78]/.test(o)) tile('os','bad',esc(o),'No security updates for years, so it isn&rsquo;t safe for email, banking or shopping. <a href="/windows-10-end-of-life/">What to do instead</a>.',esc(o)+' hasn&rsquo;t had security updates for years.');
    else if(kind==='mobile') tile('os','info',esc(o),'This checker is made for computers. While you have your phone out, <a href="/mobile-signal-check/?from=spec">test the mobile signal where you are</a>.',null,'Phone or tablet');
    else if(kind==='mac') tile('os','info','macOS','Keep it current: Apple menu, System Settings, General, Software Update.',null,'System');
    else tile('os','info',esc(o||'Not shared'),'Keep it updated in its own settings: a security fix only helps once it&rsquo;s installed.',null,'System');
    if(dm==null) tile('ram','hid','Kept private','This browser won&rsquo;t say. Chrome and Edge give a rounded figure.');
    /* Chrome and Edge report 2, 4, 8, 16 or 32 (they stopped at 8 until 2026), rounded to the nearest step */
    else if(kind==='mobile') tile('ram','info',dm>=32?'32 GB or more':'About '+dm+' GB','A rounded figure, as this browser reports it.');
    else if(dm>=32) tile('ram','good','32 GB or more','The most a browser will report, so there may be more.');
    else if(dm>=16) tile('ram','good','About 16 GB','Plenty for everyday use, photo editing and most games.');
    else if(dm>=8) tile('ram','good','About 8 GB','Enough for everyday use. Older browsers stop at 8, so there may be more.');
    else if(dm>=4) tile('ram','warn','About 4 GB','It runs out quickly with a browser and a video call open. More memory, or a solid-state drive, is often the cheapest speed-up.','About 4 GB of memory runs out quickly.');
    else tile('ram','bad','Under 4 GB','Too little for today&rsquo;s Windows and browsers, so it will feel slow whatever you do. <a href="/repair-or-replace-advisor/">Upgrade or replace?</a>','It&rsquo;s short of memory, so it will feel slow.');
    if(!cores) tile('cpu','hid','Kept private','This browser won&rsquo;t say how many threads it has.');
    else if(kind==='mobile') tile('cpu','info',cores+' threads','How many jobs it can work on at once.');
    else if(cores>=8) tile('cpu','good',cores+' threads','Plenty for everyday work, video calls and a browser full of tabs. <a href="#benchtool">See how fast they really are</a>.');
    else if(cores>=4) tile('cpu','ok',cores+' threads','Fine for email, browsing and the odd video call. Lots at once will slow it. <a href="#benchtool">Test its speed</a>.');
    else tile('cpu','warn',cores+' threads','Slow by today&rsquo;s standards. Expect to wait whenever more than one thing is open.','Its processor is slow by today&rsquo;s standards.');
    if(kind==='mobile') tile('gpu','info',esc(g.gpu||'Kept private'),'The chip that draws the screen.');
    else if(g.soft) tile('gpu','bad','Not being used','The real graphics chip is asleep, so the processor draws everything the slow way and video stutters. Usually a driver fault, and usually fixable remotely.','Its graphics chip isn&rsquo;t being used.');
    else if(g.ok) tile('gpu','good',esc(g.gpu||'Working'),'Working properly, with hardware acceleration on.');
    else tile('gpu','warn','No 3D graphics found','Hardware acceleration is off in the browser, or the driver is missing. Either makes a computer feel slow.','No 3D graphics were found.');
    tile('disp','info',pw+' \u00d7 '+ph,hz?(hz>=100?'About '+hz+' times a second, so movement looks smooth.':'Redraws about '+hz+' times a second'+(hz<=62&&hz>=50?', the usual speed.':'.')):'Measured live just now.');
    if(kind==='win') tile('hid','hid','The parts that matter most','Antivirus, missed updates, backup, drive health and battery wear. <a href="#spc-app">See them all, free</a>.');
    else tile('hid','hid','The parts that matter most',kind==='mobile'?'Backup, missed updates and battery wear. No website can see them.':'Backup, missed updates, drive health and battery wear. No website can see them.');
    Object.keys(T).forEach(function(k){ var li=$('.spx__t[data-t="'+k+'"]'), r=T[k]; if(!li) return; li.setAttribute('data-s',r.s); li.querySelector('.spx__tag').textContent=TAG[r.s]; li.querySelector('.spx__v').innerHTML=r.v; li.querySelector('.spx__p').innerHTML=r.p; if(k==='os') li.querySelector('.spx__l').textContent=r.label||'Windows'; });
    if(kind!=='win') $('.spx__t[data-t="os"] .spx__ico').innerHTML=$('.spx__t[data-t="disp"] .spx__ico').innerHTML;   /* no Windows badge on a Mac or a phone */
    var bad=[],warn=[]; ['os','gpu','ram','cpu'].forEach(function(k){ if(T[k].s==='bad')bad.push(T[k]); if(T[k].s==='warn')warn.push(T[k]); });
    var worst=bad.length?'bad':(warn.length?'warn':'good'); lastWorst=worst;
    var big=kind==='win'?(os.amb?'Windows computer':esc(o)+' computer'):kind==='mac'?'Mac':kind==='mobile'?'You&rsquo;re on a phone or tablet':/ChromeOS/.test(o)?'Chromebook':esc(o||'Your')+' computer';
    var more=function(n){ return n===1?' One more thing is worth a look.':n>1?' '+n+' more things are worth a look.':''; };
    var sum=kind==='mobile'?'This checker is made for computers. Send the page to yourself, then open it on the PC or laptop you want to check.'
      :bad.length===1?'<b>One thing needs attention.</b> '+bad[0].short+more(warn.length)
      :bad.length?'<b>'+bad.length+' things need attention.</b> '+bad[0].short+more(warn.length)
      :warn.length===1?'<b>Nothing urgent.</b> One thing is worth a look: '+warn[0].short.charAt(0).toLowerCase()+warn[0].short.slice(1)
      :warn.length?'<b>Nothing urgent.</b> '+warn.length+' things are worth a look, marked below.'
      :'<b>Everything a browser can see looks healthy.</b>'+(kind==='win'?' The parts that slow a computer down are the ones it can&rsquo;t see.':'');
    if(kind==='mobile') $('#spc-eye').textContent='Free computer check';
    $('#spc-verdict').innerHTML=big; $('#spc-scanline').innerHTML=sum;
    panel.setAttribute('data-worst',kind==='mobile'?'':worst); panel.setAttribute('data-state','done');
    var gshort=(g.gpu||'').replace(/^(NVIDIA )?GeForce /,'').replace(/^Intel\(R\) /,'Intel ').replace(/\((R|TM)\)/g,'');
    if(kind==='mobile') lcdSet([['Your computer\u2019s memory','good'],['Its Windows version','good'],['Its graphics card','good'],['What needs doing','good']],'Open this page on it');
    else lcdSet([[kind==='win'?(os.amb?'Windows 10 or 11':o):(mac?'macOS':o||'Your computer'),T.os.s],[dm!=null?(dm>=32?'32 GB or more':(dm<4?'Under 4 GB':'About '+dm+' GB')):'Memory kept private',T.ram.s],[cores?cores+' threads':'Processor kept private',T.cpu.s],[g.soft?'Graphics not in use':(gshort||'Graphics'),T.gpu.s]],worst==='good'?'Looks healthy':worst==='warn'?'Worth a look':'Needs attention',worst);
    /* the next step */
    var fixFirst=bad.length>0, askL=$('#spc-asklink'), bench=$('#spc-bench'), dl=$('#spc-dl'), send=$('#spc-send'), rep=$('#spc-report');
    var white=function(el,on){ el.classList.toggle('tp__btn--w',on); };
    send.hidden=kind!=='mobile'; bench.hidden=kind==='mobile'||!document.getElementById('benchtool'); dl.hidden=kind==='mobile';
    askL.hidden=!uk; white(askL,fixFirst&&uk); white(bench,!(fixFirst&&uk)); 
    var acts=$('#spc-actions'); if(!(fixFirst&&uk)&&kind!=='mobile') acts.insertBefore(bench,askL); else acts.insertBefore(askL,bench);
    acts.classList.toggle('spx-one',kind==='mobile'); acts.hidden=false;
    $('#spc-app').hidden=kind!=='win'; $('#spc-plan').hidden=!uk||kind==='mobile';
    var ask=$('#spc-ask'); if(ask){ ask.hidden=!uk; if(kind==='mobile'){ ask.querySelector('h3').textContent='Computer playing up? Ask a techie'; ask.querySelector('.ask__l').textContent='Tell us what it\u2019s doing. We\u2019ll say, in plain English, what\u2019s likely to be wrong and whether it\u2019s worth fixing. We help people anywhere in the UK.'; } ask.classList.toggle('tp-wide',kind!=='win'); }
    $('#spc-app').classList.toggle('tp-wide',!uk);
    rep.setAttribute('data-first',fixFirst||kind==='mobile'?'ask':'app'); rep.hidden=false;
    var facts=[o||'System not shared',dm!=null?(dm>=32?'32 GB or more':'about '+dm+' GB')+' memory':'',cores?cores+' threads':'',g.soft?'graphics running in software':(g.gpu||''),pw+' x '+ph+(hz?' at '+hz+' Hz':'')].filter(Boolean).join(', ');
    if(window.ttAskResult) window.ttAskResult('spc-ask',kind==='mobile'?'Asked from a phone ('+facts+').':facts+'.'+(bad.length||warn.length?' Flagged: '+bad.concat(warn).map(function(x){return x.short;}).join(' ').replace(/&rsquo;/g,'\u2019'):' Nothing flagged.'),kind==='mobile'?'that you asked from a phone.':'what this page found: '+facts+'.');
    var lv=$('#spc-live'); if(lv) lv.textContent='Finished. '+$('#spc-verdict').textContent+'. '+$('#spc-scanline').textContent;   /* the result is announced (a11y audit) */
    if(!shown){ shown=true; try{ if(typeof gtag==='function'&&localStorage.getItem('tt_internal')!=='1') gtag('event','spec_result',{os_kind:kind,windows:os.win11?'11':(os.win10?'10':(os.amb?'10or11':'')),worst:worst}); }catch(e){} }
  }
  /* measurement: which next step people take from the result, and from the app band further down */
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('#spc [data-cta], #beyond-browser a[href], #windows-11 a[data-dl]'); if(!a) return;
    try{
      if(typeof gtag==='function'&&localStorage.getItem('tt_internal')!=='1'){
        gtag('event','plan_cta',{place:a.closest('#spc')?'spec_result':(a.closest('#windows-11')?'spec_w11':'spec_app_band'),target:a.getAttribute('data-cta')||a.getAttribute('href'),worst:lastWorst,page:location.pathname});
        /* the same event the Virgin pages send, so app downloads from every page count together (29 Sep 2026) */
        if(a.hasAttribute('data-dl')) gtag('event','pcm_download_click',{page:location.pathname,place:a.getAttribute('data-dl')});
      }
    }catch(x){}
  },true);
  /* the jump to the enquiry box lands in its first field */
  $('#spc-asklink').addEventListener('click',function(e){ var b=$('#spc-ask'); if(!b||b.hidden) return; e.preventDefault(); b.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'}); var f=b.querySelector('[name=name]'); if(f) f.focus({preventScroll:true}); });
  /* ---------- export ---------- */
  function sheetText(){
    var t='MY COMPUTER — SPEC SHEET\nChecked with 365techies.co.uk/computer-spec-checker/\n'+new Date().toLocaleString()+'\n\n';
    D.rows.forEach(function(r){ t+=r[0]+': '+r[1].replace(/<[^>]*>/g,'')+'\n'; });
    t+='\nNote: browsers hide some detail (exact RAM, serials, temperatures) by design.\n365 Techies · 01202 775566 · help@365techies.co.uk';
    return t;
  }
  $('#spc-copy').addEventListener('click',function(){
    var b=this;
    function done(ok){ b.textContent=ok?'Copied ✓':'Copy failed'; setTimeout(function(){b.textContent='Copy as text';},1800); }
    try{ navigator.clipboard.writeText(sheetText()).then(function(){done(true);},function(){done(false);}); }catch(e){ done(false); }
  });
  function sheet(){
    try{
      var rows=D.rows, W=1200, rowH=52, top=250, H=top+rows.length*rowH+150, F='"Instrument Sans",Arial,sans-serif';
      var cv=document.createElement('canvas'); cv.width=W; cv.height=H;
      var x=cv.getContext('2d');
      x.fillStyle='#081631'; x.fillRect(0,0,W,H);
      var gl=x.createRadialGradient(180,120,20,180,120,720); gl.addColorStop(0,'rgba(34,104,196,.75)'); gl.addColorStop(1,'rgba(34,104,196,0)'); x.fillStyle=gl; x.fillRect(0,0,W,H);
      x.fillStyle='#ffffff'; x.font='600 56px '+F; x.fillText('My computer',60,112);
      x.fillStyle='#b9cbe6'; x.font='400 26px '+F; x.fillText('Read live in the browser, '+new Date().toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'}),60,158);
      rows.forEach(function(r,i){
        var y=top+i*rowH;
        x.fillStyle='rgba(150,195,255,.16)'; x.fillRect(60,y+17,W-120,1);
        x.fillStyle='#b9cbe6'; x.font='400 25px '+F; x.fillText(r[0],60,y);
        x.fillStyle='#ffffff'; x.font='600 25px '+F;
        var val=r[1].replace(/<[^>]*>/g,''), cutTo=val; while(cutTo.length>4&&x.measureText(cutTo).width>W-440) cutTo=cutTo.slice(0,-2);
        if(cutTo!==val) cutTo=cutTo.trim()+'\u2026';
        x.textAlign='right'; x.fillText(cutTo,W-60,y); x.textAlign='left';
      });
      var fy=H-66;
      x.fillStyle='#ffffff'; x.font='600 28px '+F; x.fillText('365 Techies',60,fy);
      x.fillStyle='#b9cbe6'; x.font='400 24px '+F; x.fillText('365techies.co.uk/computer-spec-checker  |  01202 775566',60,fy+34);
      var a=document.createElement('a'); a.download='my-computer-specs.png'; a.href=cv.toDataURL('image/png'); a.click();
    }catch(e){ alert('Sorry, the download didn\u2019t work in this browser. Use \u201cCopy as text\u201d instead.'); }
  }
  $('#spc-dl').addEventListener('click',sheet); $('#spc-dl2').addEventListener('click',sheet);
  $('#spc-again').addEventListener('click',function(){ panel.scrollIntoView({behavior:'smooth',block:'start'}); runScan(); });
  /* the benchmark lives further down the page, so wire it once the whole document exists */
  function wireBench(){
    var b=$('#spc-bench'), bench=document.getElementById('benchtool'), bmStart=document.getElementById('bm-start'), bmRes=document.getElementById('bm-results');
    if(!b) return; if(!bench||!bmStart){ b.hidden=true; return; }
    b.addEventListener('click',function(){ (document.getElementById('bm-panel')||bench).scrollIntoView({behavior:'smooth',block:'start'}); if(!bmRes||bmRes.hidden){ setTimeout(function(){ bmStart.click(); },650); } });
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',wireBench); else wireBench();
  runScan();
})();
