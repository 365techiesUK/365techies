# -*- coding: utf-8 -*-
"""tool_ask.py - "Ask a techie about my result": one enquiry box for the free tools (24 Dec 2026).

Why: in the 30 days to 24 Dec 2026 the PC Benchmark had 1,362 visitors and not one enquiry. People got a number, then two
adverts, and nowhere to ask "so is that bad?". This box sits under a result, already knows the result, and asks for a name
and one way to reply. It is an ordinary contact-form, so js/forms.js sends it the same way as every other enquiry.

A tool's script fills the hidden box named "result": window.ttAskResult(id, text, what we tell the person we'll see). The result never goes in a web
address. The visible "phone or email" box has no name of its own: a line of script puts what was typed into the form's
real phone or email field, so nobody has to fill in two boxes.
"""

CSS = ('<style data-no-theme>'
       '.ask{container-type:inline-size;scroll-margin-top:calc(var(--header-h) + var(--ticker-h) + 1rem);border:1px solid var(--line);border-radius:26px;background:var(--glass);box-shadow:var(--shadow-1);padding:clamp(1.3rem,3.2vw,2.2rem);text-align:left}'
       '.ask h3{margin:0 0 .45rem;font:600 clamp(1.35rem,2.4vw,1.75rem)/1.18 var(--font-display);color:var(--ink);letter-spacing:-.01em}'
       '.ask__l{margin:0 0 1.2rem;color:var(--muted);font-size:1.05rem;line-height:1.55;max-width:38em}'
       '.ask .ask__f{margin:0;padding:0;border:0;background:none;box-shadow:none;display:grid;gap:.9rem 1rem;grid-template-columns:minmax(0,1fr)}'
       '.ask__f .field{margin:0}.ask__f .field>span{color:var(--ink);font-weight:600;font-size:1rem}'
       '.ask__f .field input,.ask__f .field textarea{min-height:52px;font-size:1.05rem}.ask__f .field textarea{min-height:84px}'
       ':root[data-theme="light"] .ask__f .field input,:root[data-theme="light"] .ask__f .field textarea{background:#fff;border-color:#9fb1ca}'
       '.ask__got{margin:0;padding:.7rem 1rem;border-radius:14px;background:color-mix(in srgb,var(--cyan) 10%,transparent);color:var(--ink);font-size:1rem;line-height:1.45}'
       '.ask__got b{font-weight:700}.ask__got:empty{display:none}'
       '.ask__go{display:flex;flex-wrap:wrap;align-items:center;gap:.8rem 1.4rem}'
       '.ask__go .button{min-height:54px;padding-inline:1.7rem;font-size:1.05rem}'
       '.ask__or{margin:0;color:var(--muted);font-size:1rem;line-height:1.5}.ask__or a{color:var(--cyan-soft);font-weight:600;white-space:nowrap;display:inline-block;padding:.35rem 0}'
       '.ask__txt{display:none}@media (hover:none) and (pointer:coarse){.ask__txt{display:inline}}'
       '.ask__fine{margin:0;color:var(--muted);font-size:.92rem;line-height:1.5}'
       '.ask .form-status{margin:0;min-height:0;font-size:1.02rem;font-weight:600}.ask .form-status:empty{display:none}'
       '.ask__next{display:none;list-style:none;margin:1.5rem 0 0;padding:1.2rem 0 0;border-top:1px solid var(--line);counter-reset:n;gap:.7rem 1.2rem;grid-template-columns:repeat(3,minmax(0,1fr));color:var(--muted);font-size:.98rem;line-height:1.45}'
       '.ask__next li{margin:0;counter-increment:n}.ask__next li::before{content:counter(n);display:grid;place-items:center;width:1.9rem;height:1.9rem;margin-bottom:.45rem;border-radius:50%;background:color-mix(in srgb,var(--cyan) 14%,transparent);color:var(--cyan-soft);font-weight:700}.ask__next b{color:var(--ink)}'
       '@container (min-width:480px){.ask__next{display:grid}.ask .ask__f{grid-template-columns:1fr 1fr}.ask__wide{grid-column:1/-1}}'
       '</style>')

# the page's own script calls this with the result; the form shows it back, so people see exactly what we will get
JS = ('<script>(function(){if(window.ttAskResult)return;'
      'window.ttAskResult=function(id,t,sees){var a=document.getElementById(id);if(!a)return;var h=a.querySelector("[name=result]"),g=a.querySelector(".ask__got"),s=a.querySelector(".ask__txt a");'
      'if(h)h.value=t;if(g){g.textContent="";var b=document.createElement("b");b.textContent="We\\u2019ll see: ";g.appendChild(b);g.appendChild(document.createTextNode(sees||t))}'
      'if(s)s.href=s.href.split("?")[0]+"?&body="+encodeURIComponent("Hello, can you tell me about this? "+t)};'
      'document.addEventListener("input",function(e){var x=e.target;if(!x.hasAttribute||!x.hasAttribute("data-either"))return;var f=x.form,v=x.value.trim(),m=/@/.test(v);'
      'f.querySelector("[name=email]").value=m?v:"";f.querySelector("[name=phone]").value=m?"":v})})();</script>')


def box(id_, topic, h, lede, ask="What&rsquo;s it doing that annoys you?", button="Send it to a techie", css=True, hidden=False, event="tool_ask"):
    """id_: the box's id. topic: what our side sees. h / lede: the box's heading and line. ask: the optional question."""
    return ((CSS + JS if css else '')
            + f'<div class="ask" id="{id_}"' + (' hidden' if hidden else '') + '>'
            f'<h3>{h}</h3><p class="ask__l">{lede}</p>'
            f'<form class="contact-form ask__f" method="post" action="/api/form-relay.php" data-ga-event="{event}" '
            'data-success="&#10003; Sent. A techie will look at it and get back to you within one working day.">'
            f'<input type="hidden" name="topic" value="{topic}"><input type="hidden" name="result" value="">'
            '<input type="text" name="company_website" tabindex="-1" autocomplete="one-time-code" style="position:absolute;left:-5000px" aria-hidden="true">'
            '<label class="field"><span>Your name</span><input type="text" name="name" autocomplete="name" required></label>'
            '<label class="field"><span>Phone number or email</span><input type="text" data-either required autocapitalize="none" spellcheck="false">'
            '<input type="hidden" name="email" value=""><input type="hidden" name="phone" value=""></label>'
            f'<label class="field ask__wide"><span>{ask} (optional)</span><textarea name="message" rows="2"></textarea></label>'
            '<p class="ask__got ask__wide"></p>'
            f'<div class="ask__go ask__wide"><button type="submit" class="button primary">{button}</button>'
            '<p class="ask__or">Rather talk? <a href="tel:+441202775566">01202 775566</a>, Monday to Friday, 9 to 5.<span class="ask__txt"> Or <a href="sms:+447520615332">text it to us</a>.</span></p></div>'
            '<p class="form-status ask__wide" role="status"></p>'
            '<p class="ask__fine ask__wide">It&rsquo;s free to ask, and we&rsquo;ll tell you if nothing needs doing. We only use your details to answer you.</p>'
            '</form><ol class="ask__next" aria-label="What happens next"><li><b>We read it.</b> A person, not a robot.</li><li><b>We get back to you</b> within one working day.</li><li><b>You decide.</b> There&rsquo;s no pressure either way.</li></ol></div>')
