# -*- coding: utf-8 -*-
"""Three clear choices under the headline of /virgin-media-email-moving-to-junara/ (24 Dec 2026).

The page has the most visitors after the tools (1,801 in 30 days) and 9 of them got in touch. On 16 Nov the owner chose to
put the FACTS table first, for the ranking, with one underlined line above it that jumps to the offer. That order stays.
This turns the line into three choices a thumb can hit: keep it, move it free, have it done.

NOT LIVE: the owner has to see it first. SHOW = True puts it on the page. To look at it before then:
  JUNARA_PREVIEW=1 python one_page.py D:/claude/site-revamp-3d/next virgin-media-email-moving-to-junara
"""
import os

SHOW = False
ON = SHOW or os.environ.get("JUNARA_PREVIEW") == "1"

_I = {
    "keep": '<path d="M4 6h16v12H4z"/><path d="M4 7l8 6 8-6"/>',
    "self": '<path d="M12 4v11"/><path d="M7 10.5l5 5 5-5"/><path d="M4 20h16"/>',
    "done": '<path d="M21 11.5a8.4 8.4 0 0 1-12.2 7.5L4 20.5l1.6-4.6A8.4 8.4 0 1 1 21 11.5z"/><path d="M9 11.6l2.2 2.2 4-4.2"/>',
}

_CSS = """
.jp{padding:1rem var(--pad-x) .5rem}
.jp ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.9rem;max-width:1180px;margin:0 auto}
.jp li{display:grid;margin:0}
.jp a{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:.15rem .9rem;min-height:78px;padding:.8rem 1.05rem;border:1.5px solid var(--line);border-radius:22px;background:var(--glass);color:var(--ink);text-decoration:none;box-shadow:var(--shadow-1);transition:border-color .15s ease,transform .15s ease}
:root[data-theme="light"] .jp a{background:#fff}
.jp a:hover{border-color:var(--cyan);transform:translateY(-2px)}
.jp a:focus-visible{outline:3px solid var(--cyan);outline-offset:3px}
.jp svg{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.jp__i{width:46px;height:46px;padding:10px;border-radius:15px;background:color-mix(in srgb,var(--cyan) 14%,transparent);color:var(--cyan-soft)}
.jp__a{width:20px;height:20px;color:var(--cyan-soft)}
.jp b{display:block;font-size:1.1rem;line-height:1.25}
.jp small{display:block;margin-top:.1rem;color:var(--muted);font-size:.97rem;line-height:1.35}
.jp .is-us{border-color:transparent;background:linear-gradient(120deg,#0a5f9c,#0b7a3b);color:#fff}
:root[data-theme="light"] .jp .is-us{background:linear-gradient(120deg,#0a5f9c,#0b7a3b)}
.jp .is-us small{color:#e3f1ff}.jp .is-us .jp__i{background:rgba(255,255,255,.18);color:#fff}.jp .is-us .jp__a{color:#fff}
@media(max-width:900px){.jp{padding-top:.7rem}.jp ul{grid-template-columns:minmax(0,1fr);gap:.55rem;max-width:560px;margin:0 auto}.jp a{min-height:70px;padding:.6rem .9rem}}
@media(prefers-reduced-motion:reduce){.jp a{transition:none}.jp a:hover{transform:none}}
"""


def _min(css):
    import re
    return re.sub(r"\s*\n\s*", "", css).strip()


def strip():
    rows = [("#s3", "keep", "Keep my address", "Free for 12 months if you still have Virgin, then paid", ""),
            ("#do-it-free", "self", "Move it free, myself", "Our own Windows app copies it all into Gmail", ""),
            ("#move-for-me", "done", "Have it done for me", "&pound;60 per address, on any device, agreed first", " class=\"is-us\"")]
    li = "".join(f'<li><a href="{h}"{c}><svg class="jp__i" viewBox="0 0 24 24" aria-hidden="true">{_I[i]}</svg><span><b>{t}</b><small>{d}</small></span>'
                 f'<svg class="jp__a" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v13"/><path d="M6.5 13l5.5 5.5 5.5-5.5"/></svg></a></li>' for h, i, t, d, c in rows)
    return f'''    <nav class="jp" aria-label="Your three choices">
      <style data-no-theme>{_min(_CSS)}</style>
      <ul>{li}</ul>
    </nav>'''
