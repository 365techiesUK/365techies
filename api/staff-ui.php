<?php
// The look shared by the staff consoles (Comms inbox, PC Manager, AI pipeline, Text messages), so they match each
// other and the portal. Light by default; dark for a browser that chose dark on the site (localStorage theme=dark).
// 22 Dec 2026, owner: "including the staff portals ... that needs a refresh as well". Colours live here ONLY:
// a console uses var(--name), never a hex.

function staff_ui_css() {
    return '<script>try{if(localStorage.getItem("theme")==="dark")document.documentElement.setAttribute("data-theme","dark")}catch(e){}</script>'
    . '<style>'
    . '@font-face{font-family:"Clash Display";font-weight:600;font-display:swap;src:url(/fonts/clash-display-600.woff2) format("woff2")}'
    . '@font-face{font-family:Archivo;font-weight:400;font-display:swap;src:url(/fonts/archivo-latin-400-normal.woff2) format("woff2")}'
    . '@font-face{font-family:Archivo;font-weight:600;font-display:swap;src:url(/fonts/archivo-latin-600-normal.woff2) format("woff2")}'
    . '@font-face{font-family:Archivo;font-weight:700;font-display:swap;src:url(/fonts/archivo-latin-700-normal.woff2) format("woff2")}'
    . '@font-face{font-family:"IBM Plex Mono";font-weight:400;font-display:swap;src:url(/fonts/ibm-plex-mono-latin-400-normal.woff2) format("woff2")}'
    . ':root{color-scheme:light;--bg:#f5f8fc;--panel:#fff;--field:#fff;--line:#dbe4f0;--line2:#94a6c6;--ink:#0e1d2f;--mut:#47607f;--link:#0a64a0;--btn:#0b6ba8;--btn2:#e4edf8;'
    . '--good:#0a7a22;--goodbg:#e7f6ea;--goodln:#8fcf9f;--go:#127a38;--warn:#855800;--warnln:#c99a2e;--bad:#b3261e;--badbg:#fdeceb;--badln:#e5a9a4;--badbtn:#b3261e;'
    . '--barbg:rgba(255,255,255,.95);--shadow:0 1px 2px rgba(20,45,85,.05),0 6px 18px rgba(20,45,85,.06)}'
    . 'html[data-theme="dark"]{color-scheme:dark;--bg:#070d22;--panel:#0d1631;--field:#0a1128;--line:#1f2c4a;--line2:#3a4d78;--ink:#eaf4ff;--mut:#9fb5d3;--link:#5cb8f0;--btn:#1272b3;--btn2:#22304f;'
    . '--good:#39d353;--goodbg:#0e2a17;--goodln:#1e7a3a;--go:#1f7a49;--warn:#e0b341;--warnln:#a8862a;--bad:#ff9b93;--badbg:#2a0f18;--badln:#7a2740;--badbtn:#a83246;'
    . '--barbg:rgba(7,13,34,.94);--shadow:none}'
    . 'body{font-family:Archivo,system-ui,"Segoe UI",sans-serif;background:var(--bg);color:var(--ink);margin:0;font-size:16px;line-height:1.45}'
    . 'a{color:var(--link)}input,select,button,textarea{font:inherit}'
    . '.bar{position:sticky;top:0;z-index:20;background:var(--barbg);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}'
    . '.bar__in{max-width:1240px;margin:0 auto;padding:.5rem 1.25rem;min-height:52px;display:flex;align-items:center;gap:.6rem .8rem;flex-wrap:wrap}'
    . '.logo{width:34px;height:34px;border-radius:8px;background:var(--btn);color:#fff;display:grid;place-items:center;font-family:"Clash Display",Archivo,sans-serif;font-weight:700;font-size:15px}'
    . '.bname{font-family:"Clash Display",Archivo,sans-serif;font-weight:600;font-size:1.1rem}.where{color:var(--mut)}.sp{flex:1}'
    . '.barlinks{display:flex;gap:.4rem;flex-wrap:wrap}'
    . '.barlinks a{display:inline-flex;align-items:center;min-height:40px;padding:0 .9rem;border-radius:999px;border:1px solid var(--line2);background:var(--panel);color:var(--ink);text-decoration:none;font-weight:600;font-size:.92rem}'
    . '.barlinks a:hover{border-color:var(--link);color:var(--link)}.barlinks a[aria-current]{background:var(--btn);border-color:var(--btn);color:#fff}'
    . '.wrap{max-width:1240px;margin:0 auto;padding:1.4rem 1.25rem 2.5rem;box-sizing:border-box}'
    . 'h1{font-family:"Clash Display",Archivo,sans-serif;font-weight:600;font-size:1.7rem;margin:0}'
    . 'input,select,textarea{background:var(--field);color:var(--ink);border:1px solid var(--line2);border-radius:9px;padding:.55rem .65rem;box-sizing:border-box}'
    . 'button{background:var(--btn);color:#fff;border:0;border-radius:9px;padding:.5rem .95rem;cursor:pointer;font-weight:600;min-height:40px}'
    . 'button:hover{filter:brightness(1.08)}input:focus,select:focus,textarea:focus,button:focus-visible,a:focus-visible{outline:2px solid var(--link);outline-offset:2px}'
    . '.card{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:1.1rem 1.25rem;margin:0 0 1.1rem;box-shadow:var(--shadow);overflow-x:auto}'
    . '.tag{display:inline-block;padding:.1rem .55rem;border-radius:999px;border:1px solid var(--line2);font-size:.82rem;font-weight:600;color:var(--mut)}'
    . '.tag--new{border-color:var(--warnln);color:var(--warn)}.tag--match{border-color:var(--goodln);color:var(--good)}'
    . '.ok{color:var(--good)}.bad{color:var(--bad)}.mono{font-family:"IBM Plex Mono",ui-monospace,monospace}'
    . '.top{display:flex;align-items:center;gap:.7rem;flex-wrap:wrap;margin:0 0 1.1rem}.top form{margin:0}'
    . '@media(max-width:820px){.where,.bar .sp{display:none}.wrap{padding-top:1rem}.barlinks{width:100%}}'
    . '</style>';
}

// The bar on top of every console. $here: comms | pcm | ai | text. The links go through the portal, which signs staff in.
function staff_ui_bar($here, $where) {
    $links = array('comms' => array('/portal/?console=comms', 'Comms inbox'), 'pcm' => array('/portal/?console=pcm', 'PC Manager'),
        'ai' => array('/portal/?console=ai', 'AI pipeline'));
    $out = '<header class=bar><div class=bar__in><span class=logo>365</span><span class=bname>365 Techies</span><span class=where>' . $where . '</span><span class=sp></span>'
         . '<nav class=barlinks aria-label="Staff consoles"><a href="/portal/">Staff area</a>';
    foreach ($links as $k => $l) $out .= $k === $here ? '<a href="?" aria-current=page>' . $l[1] . '</a>' : '<a href="' . $l[0] . '">' . $l[1] . '</a>';
    return $out . ($here === 'text' ? '' : '<a href="?logout=1">Sign out</a>') . '</nav></div></header>';
}
