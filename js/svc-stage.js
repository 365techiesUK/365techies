/* ==========================================================================
   365 TECHIES — the six-week service, taken apart as you scroll (24 Dec 2026)
   Markup, words and styles: svc_stage.py. The pictures are our own 3D model, drawn in Blender
   (D:/claude/site-revamp-3d: laptop.py, shoot.py, pack.py). pack.py also writes the data line below.

   The section works without any of this: the page carries seven still pictures with their words. A small
   check in the markup adds .svc--live when the visitor has not asked for less movement or less data; then
   the stills cross-fade as they scroll, and once the first file of frames has arrived this script draws
   the frames instead. Five files (coarse frames first), fetched only when the section is near.
   ========================================================================== */
(() => {
  const S = document.querySelector("[data-svc]");
  if (!S || !S.classList.contains("svc--live")) return;
  const D = /*svc-data*/{"d":{"n":141,"w":1600,"h":900,"packs":[[[0,26452],[11,27671],[19,27415],[28,28090],[39,24873],[47,40921],[59,35534],[67,25976],[79,27907],[87,41797],[98,35549],[107,28720],[118,26743],[126,33765],[134,23971],[140,24099]],[[7,27021],[15,28203],[23,27658],[35,28002],[43,27177],[52,37471],[63,37160],[72,26890],[83,41157],[91,36730],[103,33902],[112,26165],[122,27149],[130,25824]],[[4,26775],[9,27178],[13,27549],[17,27898],[21,27838],[25,27634],[32,27582],[37,28865],[41,19670],[45,39466],[49,38055],[56,35698],[61,37381],[65,24874],[69,26607],[76,27612],[81,32596],[85,42275],[89,38961],[94,35933],[101,35299],[105,30869],[109,26177],[116,26788],[120,28030],[124,23455],[128,27367],[132,24376],[138,24265]],[[2,26503],[8,27141],[12,27656],[16,28104],[20,27785],[24,27571],[30,27849],[36,29263],[40,20265],[44,33477],[48,39038],[54,37012],[60,36067],[64,32740],[68,26574],[74,27011],[80,29616],[84,42598],[88,40479],[92,36357],[100,35474],[104,32420],[108,26682],[114,26553],[119,27612],[123,25331],[127,31444],[131,24949],[136,24218]],[[6,27010],[10,27506],[14,27414],[18,27850],[22,27461],[26,27761],[34,27579],[38,26893],[42,22646],[46,41256],[50,37796],[58,35323],[62,38574],[66,25617],[70,26576],[78,27575],[82,37025],[86,41399],[90,38081],[96,35898],[102,34916],[106,28816],[110,26274],[117,26858],[121,28150],[125,23728],[129,26189],[133,24105]]],"tags":[{"t":"Fan and processor","x":-128,"y":-30,"from":24,"at":[530,611,530,611,530,612,531,613,531,614,531,616,531,617,531,618,532,619,532,621,532,622,532,622,531,622,528,623]},{"t":"Your files","x":150,"y":-26,"from":24,"at":[711,559,711,559,710,558,710,557,709,556,708,555,708,554,707,553,706,552,705,551,705,550,705,550,705,550,704,548]},{"t":"Battery","x":178,"y":46,"from":24,"at":[645,782,645,782,645,782,646,782,647,783,648,783,649,783,650,783,650,783,651,783,652,784,652,783,651,781,648,779]},{"t":"Your files live here","x":34,"y":-118,"from":47,"at":[696,445,694,425,693,416,693,416,692,417,691,418,690,419,688,420,687,421,686,422,685,423,684,424,684,432,683,454]},{"t":"The Wi-Fi card","x":-70,"y":-112,"from":68,"at":[698,444,688,450,684,451,684,452,684,452,685,453,685,454,686,454,686,455,686,456,686,456,694,458,722,467,776,484]},{"t":"Processor","x":64,"y":-120,"from":90,"at":[796,527,810,527,814,527,815,524,817,520,818,516,820,511,821,507,823,503,824,498,824,496,819,486,804,460,779,423]},{"t":"Cooling fan","x":-30,"y":150,"from":90,"at":[457,406,474,408,479,408,478,408,477,409,476,410,475,411,474,412,473,413,472,414,472,415,471,410,470,400,466,385]},{"t":"Battery","x":90,"y":118,"from":108,"at":[590,516,583,500,580,495,580,495,581,494,582,494,583,494,584,493,584,493,585,493,586,496,586,510,588,537,592,572]}]},"m":{"n":71,"w":760,"h":950,"packs":[[[0,11786],[10,18362],[20,17712],[30,16193],[39,13556],[48,17895],[58,11557],[66,11794],[70,11783]],[[6,13310],[16,19601],[24,16622],[34,13124],[43,18440],[53,13593],[62,11835]],[[4,11939],[8,15881],[12,19380],[18,21336],[22,17958],[28,16094],[32,14738],[36,13181],[41,16524],[45,18227],[51,17749],[55,11360],[60,12014],[64,13844]],[[2,11984],[7,14742],[11,19187],[17,19412],[21,16073],[26,16085],[31,16314],[35,13000],[40,14194],[44,17981],[50,17786],[54,11839],[59,11620],[63,18217],[68,11673]],[[5,12391],[9,17019],[14,19681],[19,21077],[23,17711],[29,15973],[33,12819],[38,13480],[42,18577],[46,18299],[52,16009],[56,11544],[61,11381],[65,11912]]],"tags":[{"t":"Your files","x":70,"y":-34,"from":12,"at":[633,526,632,526,629,524,627,522,624,521,622,520,622,519]},{"t":"Battery","x":96,"y":58,"from":12,"at":[517,706,518,706,522,707,525,708,528,708,530,708,528,707]},{"t":"Your files live here","x":10,"y":-92,"from":23,"at":[591,460,576,437,572,433,570,434,567,435,564,436,561,437,560,454]},{"t":"The Wi-Fi card","x":-50,"y":-96,"from":34,"at":[578,449,562,453,562,453,563,454,564,455,564,455,609,462,767,484]},{"t":"Processor","x":28,"y":-98,"from":45,"at":[701,495,724,495,727,491,731,486,734,482,736,478,709,458]},{"t":"Battery","x":40,"y":104,"from":54,"at":[448,488,438,477,439,477,440,477,442,476,444,478,447,499]}]}}/*end*/;
  const VER = "1";
  const root = document.documentElement;
  const stage = S.querySelector(".svc__stage"), box = S.querySelector(".svc__box"), cv = S.querySelector("canvas");
  const steps = [...S.querySelectorAll(".svc-step")], ticks = [...S.querySelectorAll(".svc-tick")], tagBox = S.querySelector(".svc__tags");
  const ctx = cv.getContext("2d");
  const narrow = matchMedia("(max-width: 899px)");
  // where each step rests on the timeline, and where the words change over (while the camera is moving)
  const REST = [0.012, 0.21, 0.385, 0.53, 0.685, 0.812, 0.99];
  const TURN = [0.115, 0.3, 0.457, 0.607, 0.75, 0.893];

  let key = "", set = null, have = new Map(), idx = [], bmp = new Map(), asked = new Set(), busy = 0, failed = false;
  let target = 0, cur = 0, dir = 1, last = 0, raf = 0, near = false, step = -1, W = 0, H = 0, dirty = true, tags = [];

  /* ---- fetching: five files, coarse frames first ---- */
  async function load(k) {
    const mine = have;
    for (let i = 0; i < D[k].packs.length; i++) {
      let buf;
      try {
        const r = await fetch("/images/svc/" + k + i + ".bin?v=" + VER);
        if (!r.ok) return;
        buf = await r.arrayBuffer();
      } catch (e) { return; }
      if (k !== key || failed) return;                       // failed: it cannot open the frames, so fetch no more
      let at = 0;
      for (const [f, len] of D[k].packs[i]) { mine.set(f, new Blob([buf.slice(at, at + len)], { type: "image/avif" })); at += len; }
      idx = [...mine.keys()].sort((a, b) => a - b);
      dirty = true; kick();
    }
  }
  function choose() {
    const k = narrow.matches ? "m" : "d";
    if (k === key) return;
    key = k; set = D[k];
    bmp.forEach((b) => b.close()); bmp.clear(); asked.clear(); have = new Map(); idx = [];
    S.classList.remove("svc--cv");
    makeTags();
    if (near) load(k);
  }

  /* ---- decoding: only the frames around the one on screen are kept ---- */
  function around(f) {               // position in idx of the last frame we hold at or before f
    let lo = 0, hi = idx.length - 1;
    while (lo < hi) { const m = (lo + hi + 1) >> 1; if (idx[m] <= f) lo = m; else hi = m - 1; }
    return lo;
  }
  function decode(c) {
    if (failed) return;
    const list = [c, c + 1];
    for (let d = 1; d <= 7; d++) { list.push(c + (dir > 0 ? d + 1 : -d)); if (d <= 3) list.push(c + (dir > 0 ? -d : d + 1)); }
    for (const p of list) {
      if (busy >= 4) return;
      const f = idx[p];
      if (f === undefined || bmp.has(f) || asked.has(f)) continue;
      asked.add(f); busy++;
      const k = key;
      createImageBitmap(have.get(f)).then((b) => {
        busy--; asked.delete(f);
        if (k !== key) { b.close(); return; }
        bmp.set(f, b); dirty = true; kick();
      }, () => { busy--; failed = true; S.classList.remove("svc--cv"); });   // a browser without AVIF keeps the stills
    }
    const lo = idx[Math.max(0, c - 9)], hi = idx[Math.min(idx.length - 1, c + 10)];
    bmp.forEach((b, f) => { if (f < lo || f > hi) { b.close(); bmp.delete(f); } });
  }

  /* ---- drawing ---- */
  function put(b, a) { ctx.globalAlpha = a; ctx.drawImage(b, 0, 0, cv.width, cv.height); }
  function draw(speed) {
    if (!idx.length) return;
    const f = cur * (set.n - 1), c = around(f);
    decode(c);
    const a = idx[c], b = idx[Math.min(c + 1, idx.length - 1)];
    let A = bmp.get(a), B = bmp.get(b);
    if (!A && !B) {                                        // neither is ready: the nearest one that is
      let best = 1e9;
      bmp.forEach((v, g) => { const d = Math.abs(g - f); if (d < best) { best = d; A = v; } });
      if (!A) return;
      B = null;
    }
    let m = b > a ? (f - a) / (b - a) : 0;
    if (!A) { A = B; B = null; }
    if (b - a > 3 || !B) m = m < 0.5 || !B ? 0 : 1;        // coarse frames only so far: no double picture
    else {                                                 // moving: blend. Still: settle on the sharper of the two
      const calm = Math.max(0, 1 - speed * 9);
      const e = m < 0.5 ? 0 : 1;
      m += (e - m) * calm;
    }
    ctx.globalCompositeOperation = "copy"; put(m < 1 ? A : B, 1);
    if (m > 0.01 && m < 0.99) {
      put(A, 1 - m);
      ctx.globalCompositeOperation = "lighter"; put(B, m);
    }
    ctx.globalAlpha = 1;
    if (!S.classList.contains("svc--cv")) S.classList.add("svc--cv");
  }

  /* ---- the little name tags that follow the parts ---- */
  function makeTags() {
    tagBox.textContent = "";
    tags = set.tags.map((g) => {
      const el = document.createElement("span");
      el.className = "svc-tag" + (g.x < 0 ? " svc-tag--l" : "") + (g.y > 0 ? " svc-tag--d" : "");
      el.innerHTML = "<i></i><b></b><em></em>";
      el.lastChild.textContent = g.t;
      tagBox.appendChild(el);
      return Object.assign({ el, on: null }, g);
    });
  }
  function placeTags() {
    const f = cur * (set.n - 1), sc = Math.min(1, W / (key === "m" ? 390 : 1180));
    for (const g of tags) {
      const i = Math.round(f) - g.from, on = i >= 0 && i < g.at.length / 2;
      if (on !== g.on) { g.el.classList.toggle("is-on", on); g.on = on; }
      if (!on) continue;
      const lo = Math.max(0, Math.min(g.at.length / 2 - 1, Math.floor(f) - g.from)), hi = Math.min(g.at.length / 2 - 1, lo + 1), m = Math.max(0, Math.min(1, f - g.from - lo));
      const x = (g.at[lo * 2] * (1 - m) + g.at[hi * 2] * m) / 1000 * W, y = (g.at[lo * 2 + 1] * (1 - m) + g.at[hi * 2 + 1] * m) / 1000 * H;
      g.el.style.transform = "translate3d(" + x.toFixed(1) + "px," + y.toFixed(1) + "px,0)";
      const dx = g.x * sc, dy = g.y * sc;
      // a label never touches the edge of the window (phones)
      if (!g.w) g.w = g.el.lastChild.offsetWidth;
      const l = boxL + x + dx + (g.x < 0 ? 14 - g.w : -14), sx = Math.min(0, vw - 12 - l - g.w) || Math.max(0, 12 - l);
      g.el.style.setProperty("--sx", sx.toFixed(0) + "px");
      g.el.style.setProperty("--dx", dx.toFixed(0) + "px"); g.el.style.setProperty("--dy", dy.toFixed(0) + "px");
      g.el.style.setProperty("--len", Math.hypot(dx, dy).toFixed(0) + "px"); g.el.style.setProperty("--ang", (Math.atan2(dy, dx) * 180 / Math.PI).toFixed(1) + "deg");
    }
  }

  /* ---- words and ticks ---- */
  function setStep(n) {
    if (n === step) return;
    step = n;
    steps.forEach((s, i) => { s.classList.toggle("is-on", i === n); });
    ticks.forEach((t, i) => {
      t.classList.toggle("is-done", i < n || n === steps.length - 1);
      t.classList.toggle("is-now", i + 1 === n);
      if (i + 1 === n) t.setAttribute("aria-current", "step"); else t.removeAttribute("aria-current");
    });
    stage.setAttribute("data-step", String(n));
  }

  /* ---- scrolling ---- */
  let top = 0, range = 1, vh = 1, vw = 0, boxL = 0;
  function measure() {
    const r = S.getBoundingClientRect();
    vh = stage.offsetHeight || innerHeight;
    top = r.top + scrollY; range = Math.max(1, r.height - vh);
    W = box.clientWidth; H = box.clientHeight; boxL = box.getBoundingClientRect().left; vw = document.documentElement.clientWidth; tags.forEach((g) => { g.w = 0; });
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const w = Math.min(set.w, Math.round(W * dpr)), h = Math.round(w * set.h / set.w);
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    dirty = true;
  }
  let clip = "", under = false, live = true;
  function read() {
    const y = scrollY - top, p = Math.max(0, Math.min(1, y / range));
    if (Math.abs(p - target) > 1e-5) { dir = p > target ? 1 : -1; target = p; }
    // the stage rolls in as a rounded card and fills the window, then the same on the way out
    const a = y < 0 ? Math.min(1, -y / vh) : 0, b = y > range ? Math.min(1, (y - range) / vh) : 0;
    const c = a || b ? "inset(0 " + ((a || b) * 3.2).toFixed(2) + "vw round " + ((a || b) * 44).toFixed(1) + "px)" : "none";
    if (c !== clip) { clip = c; stage.style.clipPath = c; }
    const u = y > -110 && y < range + vh;                  // the header sits over the stage: give it a solid back
    if (u !== under) { under = u; root.classList.toggle("svc-under", u); }
  }
  function tick(now) {
    raf = 0;
    if (!live) return;
    const dt = Math.min(0.05, (now - last) / 1000 || 0.016); last = now;
    read();
    const gap = target - cur;
    const move = Math.abs(gap) < 0.0002 ? gap : gap * (1 - Math.exp(-dt * 8.5));
    cur += move;
    const speed = Math.abs(move) / dt;
    let n = 0; while (n < TURN.length && cur > TURN[n]) n++;
    setStep(n);
    if (Math.abs(move) > 1e-6 || dirty) {
      dirty = false;
      draw(speed); placeTags();
      stage.style.setProperty("--fade", (Math.min(1, Math.max(0, (cur - 0.29) / 0.035)) * Math.min(1, Math.max(0, (0.775 - cur) / 0.03))).toFixed(3));
      kick();
    }
  }
  function kick() { if (!raf && near && live) raf = requestAnimationFrame(tick); }

  function start() {
    choose(); measure(); read(); cur = target; setStep(0); kick();
  }
  new IntersectionObserver((es) => {
    const on = es[es.length - 1].isIntersecting;
    if (on === near) return;
    near = on;
    if (on) { choose(); if (!have.size && key) load(key); measure(); last = performance.now(); kick(); }
  }, { rootMargin: "130% 0px" }).observe(S);
  start();

  addEventListener("scroll", kick, { passive: true });
  let rz = 0;
  const resized = () => { clearTimeout(rz); rz = setTimeout(() => { mode(); if (live) { choose(); measure(); kick(); } }, 120); };
  addEventListener("resize", resized, { passive: true });
  addEventListener("load", resized);
  if (window.ResizeObserver) new ResizeObserver(resized).observe(document.body);   // pictures above finish loading, the section moves

  /* the animated background behind the page rests while the stage covers it */
  let covered = false;
  new IntersectionObserver((es) => {
    const on = es[es.length - 1].intersectionRatio > 0.985;
    if (on !== covered) { covered = on; dispatchEvent(new CustomEvent("tt:cover", { detail: on })); }
  }, { threshold: [0, 0.985, 1] }).observe(stage);

  const calm = () => matchMedia("(prefers-reduced-motion: reduce)").matches || root.classList.contains("a11y-reduce");
  function go(n) { scrollTo({ top: Math.round(top + REST[n] * range), behavior: calm() ? "auto" : "smooth" }); }
  ticks.forEach((t, i) => t.addEventListener("click", () => go(i + 1)));
  S.addEventListener("focusin", (e) => { const li = e.target.closest(".svc-step"); const n = li ? steps.indexOf(li) : -1; if (n >= 0 && n !== step) go(n); });

  /* "Stop animations" in the Text size panel: back to the still version, and live again if it is switched off.
     The two largest text sizes on a phone get the still version too: the words need the whole screen. */
  function mode() {
    const want = !root.classList.contains("a11y-reduce") && !(narrow.matches && /a11y-text-[23]/.test(root.className));
    if (want === live) return;
    live = want; S.classList.toggle("svc--live", live);
    if (live) { choose(); measure(); kick(); return; }
    stage.style.clipPath = ""; clip = ""; under = false; root.classList.remove("svc-under");
  }
  new MutationObserver(mode).observe(root, { attributes: true, attributeFilter: ["class"] });
  mode();
})();
