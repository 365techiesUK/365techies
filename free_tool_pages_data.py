# -*- coding: utf-8 -*-
"""Free in-browser test tools, each a page built by build_extra.build_new_page (tool first, then the fixes).

Owner, 12 Oct 2026: "go ahead with the keyboard test page", after the Bing keyword research
(D:/claude/seo-research/pages-to-build-2026-10-12.md): "keyboard test" 318,200 Bing searches in 3 months (UK 4,200),
"mouse test" 26,800 (UK 332). A tool that leads to repairs: "some keys don't work" becomes a laptop keyboard job.

The keyboard test reads KeyboardEvent.code (the physical key, whatever the layout) on a UK (ISO) keyboard picture. It keeps
nothing you type: only which keys have worked, in memory, until the page closes. What browsers can't see is said on the page:
Fn never reaches the computer; Windows opens Start on the Windows key and (Windows 11) the Snipping Tool on Print Screen, so
those may only light on release; laptop F keys often send volume/brightness instead (shown under "Other keys"); Alt Gr arrives
as Ctrl + Alt; Ctrl + W / Alt + F4 are taken by the browser or Windows before any page sees them.
The mouse box: buttons 0-4 (left, wheel, right, back, forward), wheel up/down, a double-click target, and a "bounce" note when
one button registers two presses under 70 ms apart (a worn switch's double-click).
"""

_CALL = ('<p>Still not right? Ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5. With your '
         'permission we connect to your Windows PC and sort software problems while you watch: usually the same day, remote help '
         'usually &pound;60, and no fix, no fee. If it&rsquo;s the keyboard itself, we collect the laptop free across Bournemouth, '
         'Christchurch, Poole and Dorset, tell you the price before any work, repair it and bring it back.</p>')

# ---------------------------------------------------------------- the tool itself: mini_tools.keyboard()
import mini_tools as _mt

KEYBOARD = {
    'slug': 'keyboard-test',
    'title': 'Keyboard Test: Check Which Keys Work, Free Online',
    'metaDesc': 'Free keyboard test: press each key and watch it light up on a UK keyboard, so you can see which keys don\'t work. Mouse buttons too. Nothing is sent.',
    'ogTitle': 'Free keyboard test: which of your keys work?',
    'crumbName': 'Keyboard Test',
    'eyebrow': '// FREE KEYBOARD AND MOUSE TEST',
    'h1': 'Free <em class="grad grad--cyan">keyboard test</em>: which keys work?',
    'lede': 'Press each key on your keyboard and watch it light up below, so the ones that don&rsquo;t work stand out straight away. There&rsquo;s a mouse test too. Nothing you type is kept or sent anywhere.',
    'chips': ['Free, nothing to install', 'UK keyboard layout', 'Mouse test included'],
    'primaryCta': ['Start the test', '#s1'], 'secondaryCta': ['Call 01202 775566', 'tel:+441202775566'],
    'ctaHead': 'A key still not working?',
    'ctaSub': 'We sort software problems remotely while you watch, and replace faulty laptop keyboards, with the price agreed first. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'webApp': '365 Techies Keyboard Test',
    'atAGlance': [
        ('How to use it', 'Press any key to start, then press them all. Keys that work turn green.'),
        ('A key turns orange', 'It&rsquo;s being held down. If you aren&rsquo;t pressing it, it may be stuck.'),
        ('Fn never lights up', 'Normal: the Fn key doesn&rsquo;t send anything to the computer.'),
        ('Private', 'Nothing you type is kept or sent anywhere.'),
        ('Mouse', 'Left, right and wheel clicks, the wheel and side buttons, and it spots a mouse that double-clicks by itself.'),
        ('Laptop keys dead, USB keyboard fine', 'Then the laptop&rsquo;s own keyboard is faulty. We can replace it.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE TEST', 'h2': 'Test your keyboard: press every key', 'kind': 'tool', 'tool': _mt.keyboard(),
         'html': '<p><strong>How it works:</strong> press any letter, or click the keyboard picture, and it starts listening. Then press every key in turn. Keys go green once they&rsquo;ve worked, so any key still white at the end didn&rsquo;t reach the computer. Press <strong>I&rsquo;ve pressed every key</strong> and it lists the ones that didn&rsquo;t. No number pad on yours? Untick the box. On a phone or tablet it tests a keyboard that&rsquo;s plugged in or connected by Bluetooth, not the one on the screen.</p>'},
        {'eyebrow': '/02 &mdash; KEYS THAT WON&rsquo;T LIGHT UP', 'h2': 'Some keys won&rsquo;t light up, and that&rsquo;s normal',
         'html': '<ul>'
                 '<li><strong>Fn:</strong> the keyboard handles it itself and never tells the computer, so it never lights up on any test.</li>'
                 '<li><strong>The Windows key:</strong> Windows opens the Start menu. It should light up first; click the keyboard picture again afterwards.</li>'
                 '<li><strong>Print Screen:</strong> Windows 11 opens the Snipping Tool instead, so the key may only light up as you let go.</li>'
                 '<li><strong>F1 to F12 on a laptop:</strong> many laptops make them change the volume or brightness first. Those show under <strong>Other keys</strong>. Hold <em>Fn</em> and press the F key to test the F key itself.</li>'
                 '<li><strong>Alt Gr:</strong> Windows reports it as Ctrl and Alt together, so the left Ctrl lights up too.</li>'
                 '<li><strong>Ctrl + W and Alt + F4:</strong> the browser or Windows act on these before any web page sees them, and they close the page. Test Ctrl, W, Alt and F4 one at a time.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; A KEY DOESN&rsquo;T WORK', 'h2': 'A key doesn&rsquo;t work: what to try',
         'html': '<ol>'
                 '<li><strong>Restart the computer.</strong> Use Restart, not Shut down, so Windows starts afresh.</li>'
                 '<li><strong>Check Sticky Keys and Filter Keys.</strong> If keys need holding down, or Shift seems stuck, a setting has switched on by accident: see <a href="/how-to-turn-off-sticky-keys/">how to turn off Sticky Keys</a>.</li>'
                 '<li><strong>Keys type the wrong symbols?</strong> If @ and &ldquo; are swapped, the keyboard is set to US English, not the keyboard. The <a href="/how-to-turn-off-sticky-keys/#s6">same page</a> shows how to put it back to United Kingdom.</li>'
                 '<li><strong>Wireless keyboard:</strong> new batteries first, then plug its receiver into another USB port, or remove and pair it again in Bluetooth settings.</li>'
                 '<li><strong>Wired keyboard:</strong> try another USB port, and another keyboard if you have one.</li>'
                 '<li><strong>Crumbs and dust:</strong> switch off, turn the keyboard upside down and tap it gently, or use a can of compressed air between the keys.</li>'
                 '<li><strong>Something spilled on it:</strong> switch off and unplug straight away, turn it upside down to drain, and don&rsquo;t dry it with heat. On a laptop, leave it off and get it checked: sticky drinks keep doing damage.</li>'
                 '<li><strong>Laptop keys not working?</strong> Plug in a USB keyboard. If that works, the laptop&rsquo;s own keyboard is faulty and needs replacing.</li>'
                 '<li><strong>Reinstall the keyboard driver:</strong> right-click Start, choose Device Manager, open <strong>Keyboards</strong>, right-click your keyboard, choose <strong>Uninstall device</strong>, then restart. Windows puts it back by itself.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; THE MOUSE', 'h2': 'Mouse double-clicking, or not clicking?',
         'html': '<ul>'
                 '<li><strong>It double-clicks when you click once:</strong> the switch inside is wearing out. The mouse test above spots it. A new mouse is the cure; they&rsquo;re cheap.</li>'
                 '<li><strong>Double-clicks don&rsquo;t register:</strong> the double-click speed may be set too fast. On Windows 11: Settings, Bluetooth &amp; devices, Mouse, <strong>Additional mouse settings</strong>, then the double-click speed slider on the Buttons tab.</li>'
                 '<li><strong>The pointer jumps or stops:</strong> new batteries, the receiver in a USB port near the mouse, and a plain non-shiny surface or a mouse mat.</li>'
                 '<li><strong>A laptop touchpad stopped working:</strong> it may have been switched off with a key (look for a touchpad picture on one of the F keys), or in Settings, Bluetooth &amp; devices, Touchpad.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; LAPTOP KEYBOARD REPAIR', 'h2': 'Laptop keyboard faulty? We can replace it',
         'html': '<p>If a USB keyboard works but the laptop&rsquo;s own keys don&rsquo;t, the laptop keyboard needs replacing. We collect laptops free across Bournemouth, Christchurch, Poole and Dorset, tell you the price before any work, fit the new keyboard and bring it back. Older laptop? Our <a href="/repair-or-replace-advisor/">repair or replace advisor</a> helps you decide whether it&rsquo;s worth it.</p>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL},
    ],
    'howToName': 'How to test your keyboard online',
    'howToSteps': [
        {'name': 'Open the keyboard test', 'text': 'Open the free keyboard test on this page in your web browser.'},
        {'name': 'Press any key to start', 'text': 'Press a letter, or click the keyboard picture. It has a green outline while it is listening.'},
        {'name': 'Press every key', 'text': 'Press each key on your keyboard in turn. Keys that work turn green.'},
        {'name': 'See what is left', 'text': 'Press the button that says you have pressed every key. It lists any that did not reach the computer. Fn never lights up, which is normal.'},
        {'name': 'Test the mouse', 'text': 'Click, right-click, roll the wheel and press the side buttons in the mouse box.'},
    ],
    'faqs': [
        {'q': 'Does the keyboard test record what I type?', 'a': '<p>No. It only notes which keys have worked, and only until you close the page. Nothing is kept or sent anywhere.</p>'},
        {'q': 'Why doesn&rsquo;t the Fn key light up?', 'a': '<p>The keyboard handles Fn itself and never tells the computer, so no keyboard test can see it. That&rsquo;s normal.</p>'},
        {'q': 'Why did the page close when I pressed some keys?', 'a': '<p>Ctrl + W and Alt + F4 are taken by the browser or Windows before any web page sees them, and they close the page. Test those keys one at a time.</p>'},
        {'q': 'How do I test a laptop keyboard?', 'a': '<p>The same way: click the keyboard picture and press each key. Untick Number pad if your laptop doesn&rsquo;t have one. If some keys don&rsquo;t work, plug in a USB keyboard: if that works, the laptop&rsquo;s own keyboard is faulty.</p>'},
        {'q': 'Why do some keys type the wrong symbol?', 'a': '<p>Usually the keyboard is set to US English instead of United Kingdom, which swaps @ and &ldquo; among others. See <a href="/how-to-turn-off-sticky-keys/#s6">how to put the keyboard back to United Kingdom</a>.</p>'},
        {'q': 'Why does my mouse double-click when I click once?', 'a': '<p>The switch under the button is wearing out. The mouse test on this page spots it. A new mouse is the cure.</p>'},
        {'q': 'Can you fix a laptop keyboard?', 'a': '<p>Yes. We collect the laptop free across Bournemouth, Christchurch, Poole and Dorset, tell you the price before any work, replace the keyboard and bring it back.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/laptop-touchpad-not-working/">laptop touchpad not working</a>, <a href="/how-to-turn-off-sticky-keys/">how to turn off Sticky Keys</a>, <a href="/webcam-mic-test/">webcam, mic and speaker test</a>, <a href="/computer-spec-checker/">check your PC&rsquo;s specs</a>, <a href="/computer-fault-checker/">the computer fault checker</a> and <a href="/free-tools/">all our free tools</a>.</p>',
}

# ================================================================ 2. Speaker and headphone test (12 Oct 2026, "do everything")
# Bing: "speaker test" 60,000 a quarter (UK 2,000), "headphone test" 10,200 (UK 899), "left right audio test" 1,300 (UK 171).
# Web Audio tones only (no recordings): a three-note chime panned hard left, hard right or centre; 12 notes stepping left to
# right; a low (100 Hz) and a high (4 kHz, quieter) tone. A loudness slider scales everything; nothing is recorded or sent.
# The tool: mini_tools.speaker() (24 Dec 2026: a guided test that asks where each sound came from, then says what's wrong).

SPEAKER = {
    'slug': 'speaker-and-headphone-test',
    'title': 'Speaker &amp; Headphone Test: Left, Right &amp; Bass (Free)',
    'metaDesc': 'Free speaker and headphone test: play a sound on the left, then the right, then both, plus a bass check. Find out which side isn\'t working, and why.',
    'ogTitle': 'Free speaker and headphone test: left, right and bass',
    'crumbName': 'Speaker and Headphone Test',
    'eyebrow': '// FREE SPEAKER AND HEADPHONE TEST',
    'h1': 'Free <em class="grad grad--cyan">speaker and headphone</em> test',
    'lede': 'Three sounds, three quick questions, and you&rsquo;ll know whether a side has stopped working, the headphones are the wrong way round, or a setting is to blame. Nothing to install, nothing recorded.',
    'chips': ['Left, right and both', 'Bass and treble check', 'Nothing to install'],
    'primaryCta': ['Start the test', '#s1'], 'secondaryCta': ['Call 01202 775566', 'tel:+441202775566'],
    'ctaHead': 'Sound still not right?',
    'ctaSub': 'With your permission we connect to your Windows PC and sort the sound while you watch, usually the same day. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'webApp': '365 Techies Speaker and Headphone Test',
    'atAGlance': [
        ('How to use it', 'Press Start the test and say where you heard each sound. It tells you what&rsquo;s wrong, if anything.'),
        ('Sound in both ears on the left test', 'Mono audio may be on, or the speakers are a single box. Both are fine.'),
        ('One side silent', 'Push the plug fully in, check Windows&rsquo; left and right balance, then try another device.'),
        ('No bass on a laptop', 'Normal: small speakers can barely play deep sounds.'),
        ('Can&rsquo;t hear the high sound', 'Try a little louder. Many people hear very high sounds less well with age.'),
        ('Private', 'The sounds are made in your browser. Nothing is recorded or sent.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE TEST', 'h2': 'Test your speakers or headphones', 'kind': 'tool', 'tool': _mt.speaker(),
         'html': '<p><strong>How it works:</strong> press <strong>Start the test</strong>. It plays three sounds and asks where you heard each one, then tells you whether both sides work, whether they&rsquo;re the right way round, and what to do if not. Prefer to do it yourself? Play one sound at a time with the buttons underneath.</p>'},
        {'eyebrow': '/02 &mdash; WHAT YOU SHOULD HEAR', 'h2': 'What you should hear',
         'html': '<ul>'
                 '<li><strong>Play left:</strong> three notes, twice, only in your left ear or from the left speaker. <strong>Play right</strong> is the same on the right.</li>'
                 '<li><strong>Play both:</strong> the same notes from both sides at once, so they seem to come from the middle.</li>'
                 '<li><strong>Left to right:</strong> twelve notes that move from your left ear to your right. If they all sound in the same place, Mono audio is on or the sound is coming from one box.</li>'
                 '<li><strong>Low sound:</strong> a deep hum. Laptop, tablet and phone speakers can barely play it, so near-silence there is normal; headphones and proper speakers should play it.</li>'
                 '<li><strong>High sound:</strong> a high whistle. If you can&rsquo;t hear it, try a little louder. Many people hear very high sounds less well as they get older, which is natural and not a fault with the speakers.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; ONLY ONE SIDE WORKS', 'h2': 'Only one side works',
         'html': '<ol>'
                 '<li><strong>Push the plug fully in.</strong> A headphone plug that&rsquo;s only half in plays one side. Try it in the other socket, or clean any fluff out of the socket.</li>'
                 '<li><strong>Check Windows&rsquo; balance.</strong> On Windows 11: Settings, System, Sound, click your speakers or headphones, and make sure the <strong>Left channel</strong> and <strong>Right channel</strong> sliders match.</li>'
                 '<li><strong>Check Mono audio.</strong> It sends the same sound to both ears, which helps if you hear better in one ear. If you want proper left and right, switch it off: Settings, Accessibility, Audio, Mono audio.</li>'
                 '<li><strong>Try the headphones on another device,</strong> such as a phone. If one side is still silent there, the headphones or their cable are faulty.</li>'
                 '<li><strong>Bluetooth headphones sound muffled or tinny?</strong> They may be stuck in phone-call mode: see <a href="/bluetooth-headphones-sound-muffled-on-pc/">Bluetooth headphones sound muffled on a PC</a>.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; NO SOUND AT ALL', 'h2': 'No sound at all',
         'html': '<ol>'
                 '<li><strong>Volume and mute:</strong> press <em>Windows</em> + <em>A</em> and check the volume slider isn&rsquo;t at zero or muted.</li>'
                 '<li><strong>The right speakers chosen:</strong> in the same panel, click the arrow beside the volume slider and pick the speakers or headphones you&rsquo;re using. Windows often switches to a TV or monitor that has no speakers.</li>'
                 '<li><strong>One program muted:</strong> Settings, System, Sound, <strong>Volume mixer</strong> shows each program&rsquo;s own volume.</li>'
                 '<li><strong>Restart the computer.</strong> Use Restart, not Shut down.</li>'
                 '<li><strong>Run the audio troubleshooter:</strong> Settings, System, Troubleshoot, Other troubleshooters, Audio.</li>'
                 '<li><strong>Reinstall the sound driver:</strong> right-click Start, Device Manager, open <strong>Sound, video and game controllers</strong>, right-click your sound device, <strong>Uninstall device</strong>, then restart. Windows puts it back by itself.</li>'
                 '</ol>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app check the sound',
         'html': '__APP_BOX_SOUND__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.replace('If it&rsquo;s the keyboard itself, we collect', 'If the speakers or headphone socket are faulty, we collect')},
    ],
    'howToName': 'How to test your speakers or headphones',
    'howToSteps': [
        {'name': 'Turn the volume down a little', 'text': 'Start quiet, especially with headphones on, and put them on the right way round.'},
        {'name': 'Press Start the test', 'text': 'Three notes play twice. Say whether you heard them on the left, the right, both sides or not at all.'},
        {'name': 'Do the same for the second sound', 'text': 'It should come from the other side. If both sound the same, Mono audio is on or there is only one speaker.'},
        {'name': 'Listen for the deep hum', 'text': 'Small laptop speakers barely play it, which is normal.'},
        {'name': 'Fix a silent side', 'text': 'Push the plug fully in, match the left and right channel sliders in Windows, and try the headphones on another device.'},
    ],
    'faqs': [
        {'q': 'Why do I only hear sound in one ear?', 'a': '<p>Usually the plug isn&rsquo;t fully in, Windows&rsquo; left and right balance is uneven, or one side of the headphones has failed. Try them on a phone: if one side is still silent, the headphones are faulty.</p>'},
        {'q': 'Why does the left test play in both ears?', 'a': '<p>Mono audio is on (Settings, Accessibility, Audio), or the sound is coming from a single speaker such as a laptop, TV or soundbar.</p>'},
        {'q': 'Why can&rsquo;t I hear the low sound on my laptop?', 'a': '<p>Small laptop and tablet speakers can barely play deep sounds. That&rsquo;s normal. Headphones or proper speakers should play it.</p>'},
        {'q': 'How loud should I set it?', 'a': '<p>Start low, especially with headphones on, and turn up until the notes are comfortable. You don&rsquo;t need it loud to tell left from right.</p>'},
        {'q': 'Can it test my microphone too?', 'a': '<p>This page tests what you hear. Our <a href="/webcam-mic-test/">webcam and mic test</a> checks your microphone and camera.</p>'},
        {'q': 'Can you fix my laptop speakers?', 'a': '<p>Yes. We check the settings and driver remotely first. If the speakers or headphone socket are faulty, we collect the laptop locally, tell you the price before any work, and repair it.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/no-sound-on-computer/">no sound on your computer</a>, <a href="/bluetooth-headphones-sound-muffled-on-pc/">Bluetooth headphones sound muffled</a>, <a href="/webcam-mic-test/">webcam and mic test</a>, <a href="/keyboard-test/">keyboard test</a>, <a href="/windows-accessibility-features-guide/">Windows accessibility features</a> and <a href="/free-tools/">all our free tools</a>.</p>',
}

# ================================================================ 3. Visual timer (12 Oct 2026, "do everything")
# Bing: "visual timer" 7,800 a quarter (UK 692), "visual timers" 800, "visual timer online" 725; "focus timer" 5,500 (UK 433).
# A disc that shrinks as time runs out (conic-gradient), minutes:seconds, presets, start / pause / reset, full screen with the
# screen kept on, a gentle chime at the end (Web Audio), no flashing. Timing comes from the clock (an end time), not from
# counting ticks, so a background tab still ends on time. Choices in localStorage 'vt1'.
# The tool: mini_tools.timer().

TIMER = {
    'slug': 'visual-timer',
    'title': 'Visual Timer: Free Full-Screen Countdown You Can See',
    'metaDesc': 'A free visual timer: a coloured circle that shrinks as time runs out, full screen on any computer or tablet. For homework, focus, cooking and ADHD.',
    'ogTitle': 'A free visual timer you can see across the room',
    'crumbName': 'Visual Timer',
    'eyebrow': '// A FREE VISUAL TIMER',
    'h1': 'A free <em class="grad grad--cyan">visual timer</em>',
    'lede': 'A coloured circle that shrinks as the time runs out, so you can see at a glance how long is left without reading numbers. Pick a time, press Start, and open it full screen on any computer, laptop or tablet. Free, no sign-up, no adverts.',
    'chips': ['See time passing', 'Full screen', 'Gentle sound at the end'],
    'primaryCta': ['Start a timer', '#s1'], 'secondaryCta': ['Call 01202 775566', 'tel:+441202775566'],
    'ctaHead': 'Want a spare laptop set up as a timer or clock?',
    'ctaSub': 'We can set up an old Windows laptop as a visual timer or a day and date clock for home or a classroom. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'webApp': '365 Techies Visual Timer',
    'atAGlance': [
        ('How it works', 'The coloured part of the circle shrinks as time passes. When it&rsquo;s gone, time&rsquo;s up.'),
        ('Times', '1 minute to 4 hours: tap a preset or type the minutes.'),
        ('At the end', 'A gentle three-note chime, if you leave the sound on. No flashing.'),
        ('Full screen', 'Fills the screen and asks the device to keep it on while the timer runs.'),
        ('Colours', 'Red, blue, green or purple, with or without the minutes and seconds.'),
        ('Private', 'Nothing is sent anywhere. Your choices are remembered on this device only.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE TIMER', 'h2': 'Set the timer', 'kind': 'tool', 'tool': _mt.timer(),
         'html': '<p><strong>How it works:</strong> tap a time, or type the minutes, then press <strong>Start</strong>. <strong>Full screen</strong> makes the circle as big as the screen; tap it to show the Pause and Close buttons, or press the space bar to pause.</p>'},
        {'eyebrow': '/02 &mdash; WAYS TO USE IT', 'h2': 'Ways people use a visual timer',
         'html': '<ul>'
                 '<li><strong>Homework and revision:</strong> 20 or 25 minutes of work, then a 5-minute break.</li>'
                 '<li><strong>Focus sessions:</strong> work until the colour has gone, rest, repeat. Seeing the time shrink makes it easier to keep going, and to stop.</li>'
                 '<li><strong>Screen time:</strong> &ldquo;when the red has gone, the tablet goes off&rdquo; is easier to accept than an argument.</li>'
                 '<li><strong>Taking turns and getting ready:</strong> children can see how long until their turn, or until it&rsquo;s time to leave.</li>'
                 '<li><strong>Cooking, exercise and meetings:</strong> anything where you want to see the time left from across the room.</li>'
                 '</ul>'
                 '<p>Teachers use visual timers in classrooms, and many people with ADHD or autism find a timer they can see easier to use than one they have to read. For someone living with dementia, our <a href="/dementia-clock/">day and date clock</a> may help more.</p>'},
        {'eyebrow': '/03 &mdash; ON A SPARE SCREEN', 'h2': 'Use an old laptop or tablet as a timer',
         'html': '<ol>'
                 '<li><strong>Plug it in,</strong> so it doesn&rsquo;t go flat halfway through.</li>'
                 '<li><strong>Bookmark this page,</strong> or add it to the home screen on a tablet. Your colour, sound and last time are remembered.</li>'
                 '<li><strong>Press Full screen.</strong> In Chrome and Edge the timer asks the device to keep the screen on while it runs.</li>'
                 '<li><strong>Turn the sound up a little,</strong> so the chime is heard from across the room.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; WANT A HAND?', 'h2': 'We can set it up for you',
         'html': '<p>We can turn an old Windows laptop into a timer or a clock for home or a classroom. Ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5. With your permission we connect remotely and set it up while you watch.</p>'},
    ],
    'howToName': 'How to use the visual timer',
    'howToSteps': [
        {'name': 'Choose a time', 'text': 'Tap a preset, from 1 to 60 minutes, or type the minutes you want.'},
        {'name': 'Press Start', 'text': 'The coloured part of the circle starts to shrink.'},
        {'name': 'Go full screen', 'text': 'Press Full screen so it can be seen from across the room.'},
        {'name': 'Pause or reset', 'text': 'Tap the screen for Pause and Close, or press the space bar to pause.'},
        {'name': 'Listen for the end', 'text': 'A gentle chime plays when the colour has gone, if the sound is on.'},
    ],
    'faqs': [
        {'q': 'What is a visual timer?', 'a': '<p>A timer that shows time passing as a shrinking coloured shape, so you can see how long is left at a glance, without reading numbers.</p>'},
        {'q': 'Is it free?', 'a': '<p>Yes. No sign-up, no adverts, and nothing is sent anywhere.</p>'},
        {'q': 'Does it keep going if I switch to another tab?', 'a': '<p>Yes. It works out the time from the clock, so it ends on time even if the tab is in the background. The chime plays when it ends, as long as the page is still open.</p>'},
        {'q': 'Can I use it for longer than an hour?', 'a': '<p>Yes. Type up to 240 minutes in the minutes box.</p>'},
        {'q': 'Does it flash at the end?', 'a': '<p>No. It plays a gentle chime, if the sound is on, and shows &ldquo;Time&rsquo;s up&rdquo;. Nothing flashes.</p>'},
        {'q': 'Does it help with ADHD?', 'a': '<p>Many people with ADHD find a timer they can see easier to use than one they have to read, but everyone is different: try it for a week and see.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/dementia-clock/">day and date clock</a>, <a href="/windows-accessibility-features-guide/">Windows accessibility features</a>, <a href="/how-to-set-an-alarm-on-your-computer/">set an alarm on your computer</a> and <a href="/free-tools/">all our free tools</a>.</p>',
}

# ================================================================ 4. Dead pixel / screen test (12 Oct 2026, "do everything")
# Bing: "dead pixel test" 116,200 a quarter (UK 1,100). Solid colours full screen, tap or arrow for the next; a black-to-white
# gradient for banding. Deliberately NO flashing "pixel fixer": fast flashing can trigger seizures in photosensitive epilepsy.
# The tool: mini_tools.dead_pixel() (24 Dec 2026: afterwards it asks what you saw and says what it means).

DEADPIXEL = {
    'slug': 'dead-pixel-test',
    'title': 'Dead Pixel Test: Check Your Screen Full Screen, Free',
    'metaDesc': 'Free dead pixel test: fill your screen with black, white, red, green and blue to spot dead or stuck pixels, light bleed and banding. Nothing flashes.',
    'ogTitle': 'Free dead pixel test for any screen',
    'crumbName': 'Dead Pixel Test',
    'eyebrow': '// FREE SCREEN TEST',
    'h1': 'Free <em class="grad grad--cyan">dead pixel</em> test',
    'lede': 'Fill your screen with one colour at a time to spot dead or stuck pixels, light leaking in at the edges, and patchy or stripy areas. Ideal for a new laptop or monitor while you can still send it back. Nothing to install, and nothing flashes.',
    'chips': ['One colour at a time', 'Laptops, monitors and TVs', 'No flashing'],
    'primaryCta': ['Start the test', '#s1'], 'secondaryCta': ['Call 01202 775566', 'tel:+441202775566'],
    'ctaHead': 'Found a fault on your screen?',
    'ctaSub': 'We can check whether it&rsquo;s the screen or a setting, and replace laptop screens, with the price agreed first. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'webApp': '365 Techies Dead Pixel Test',
    'atAGlance': [
        ('How to use it', 'Clean the screen, press Start, tap for each colour, then pick what you saw.'),
        ('Dead pixel', 'A dot that stays black on every colour. It usually can&rsquo;t be fixed.'),
        ('Stuck pixel', 'A dot that stays one bright colour. It sometimes clears by itself.'),
        ('Light at the edges', 'On the black screen, in a dark room: backlight bleed. A little is normal on many screens.'),
        ('Stripes in the fade', 'Banding: often a colour setting or cable, sometimes the screen.'),
        ('New screen?', 'Test it straight away. Within 30 days you can reject faulty goods under the Consumer Rights Act.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE TEST', 'h2': 'Test your screen for dead pixels', 'kind': 'tool', 'tool': _mt.dead_pixel(),
         'html': '<p><strong>How it works:</strong> clean the screen, turn the brightness up, then start the test and look closely at each colour, corner to corner. At the end, pick what you saw and it tells you what it means and what to do.</p>'},
        {'eyebrow': '/02 &mdash; WHAT YOU&rsquo;RE LOOKING FOR', 'h2': 'What each fault looks like',
         'html': '<ul>'
                 '<li><strong>Dead pixel:</strong> a tiny dot that stays black on every colour, easiest to see on white.</li>'
                 '<li><strong>Stuck pixel:</strong> a dot that stays red, green or blue whatever the colour, easiest to see on black.</li>'
                 '<li><strong>Bright (hot) pixel:</strong> a white dot on the black screen.</li>'
                 '<li><strong>Backlight bleed:</strong> pale patches of light at the edges or corners of the black screen, best seen in a dark room. A little is normal on many screens; large bright patches are not.</li>'
                 '<li><strong>Patchy areas:</strong> parts of the grey screen lighter or darker than the rest.</li>'
                 '<li><strong>Banding:</strong> stripes in the black-to-white fade instead of a smooth change. Often a colour setting or the cable; sometimes the screen.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; WHAT TO DO', 'h2': 'Found one? What to do',
         'html': '<ol>'
                 '<li><strong>Make sure it&rsquo;s not dust.</strong> Wipe gently and test again.</li>'
                 '<li><strong>Give a stuck pixel a few days.</strong> Stuck pixels sometimes clear by themselves with normal use. Dead pixels usually don&rsquo;t.</li>'
                 '<li><strong>Don&rsquo;t press on the screen</strong> or use a &ldquo;pixel fixer&rdquo; that flashes colours quickly. Pressing can damage the screen, and fast flashing can trigger seizures in people with photosensitive epilepsy, which is why this test never flashes.</li>'
                 '<li><strong>Bought it in the last 30 days?</strong> Under the Consumer Rights Act you can reject faulty goods for a refund within 30 days. Whether a single pixel counts as a fault is often decided by the maker&rsquo;s pixel policy, so ask the retailer straight away.</li>'
                 '<li><strong>Check the cable and settings for banding.</strong> Try another cable or port, and make sure the screen runs at its own best resolution and refresh rate: see <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a>.</li>'
                 '<li><strong>A laptop screen with lines, patches or many dead pixels</strong> usually needs a new screen. We can fit one, with the price agreed first.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; THE QUICK WAY', 'h2': 'Check your screen&rsquo;s settings with our free app',
         'html': '__APP_BOX_SCREEN__'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.replace('If it&rsquo;s the keyboard itself, we collect', 'If it&rsquo;s the laptop screen itself, we collect')},
    ],
    'howToName': 'How to test a screen for dead pixels',
    'howToSteps': [
        {'name': 'Clean the screen', 'text': 'Wipe it with a soft, dry cloth: dust looks like a dead pixel.'},
        {'name': 'Turn the brightness up', 'text': 'Faults are easier to see at full brightness.'},
        {'name': 'Start the full-screen test', 'text': 'The screen fills with one colour at a time.'},
        {'name': 'Look closely at each colour', 'text': 'Black dots on white are dead pixels; coloured dots on black are stuck pixels; light at the edges on black is backlight bleed.'},
        {'name': 'Check the fade', 'text': 'Stripes in the black-to-white fade are banding.'},
    ],
    'faqs': [
        {'q': 'How do I check my screen for dead pixels?', 'a': '<p>Clean the screen, turn the brightness up, and start the full-screen test on this page. Look for dots that stay black on white, or stay coloured on black.</p>'},
        {'q': 'What&rsquo;s the difference between a dead and a stuck pixel?', 'a': '<p>A dead pixel stays black on every colour. A stuck pixel stays one colour, such as red or green. Stuck pixels sometimes clear by themselves; dead pixels usually don&rsquo;t.</p>'},
        {'q': 'Can a dead pixel be fixed?', 'a': '<p>Usually not. A stuck pixel may clear with normal use over a few days. Don&rsquo;t press on the screen or use flashing &ldquo;fixers&rdquo;: pressing can damage it, and fast flashing can trigger seizures in people with photosensitive epilepsy.</p>'},
        {'q': 'Is a dead pixel covered by the warranty?', 'a': '<p>It depends on the maker&rsquo;s pixel policy. Within 30 days of buying, the Consumer Rights Act lets you reject faulty goods, so test a new screen straight away and tell the retailer.</p>'},
        {'q': 'Why is there light at the edges of the black screen?', 'a': '<p>That&rsquo;s backlight bleed. A little is normal on many LCD screens and is easiest to see in a dark room. Large, bright patches can be a fault.</p>'},
        {'q': 'Can I test a TV with it?', 'a': '<p>Yes: open this page in the TV&rsquo;s web browser, or connect a laptop to the TV and test full screen.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a>, <a href="/keyboard-test/">keyboard test</a>, <a href="/speaker-and-headphone-test/">speaker and headphone test</a>, <a href="/computer-spec-checker/">check your PC&rsquo;s specs</a> and <a href="/free-tools/">all our free tools</a>.</p>',
}


# ================================================================ 5. Refresh rate test (12 Oct 2026, round 2)
# Bing: "refresh rate test" 3,700 a quarter (UK 193); "ufo test" 25,800 is another site's name, so it's never used here.
# The browser draws once per screen refresh (requestAnimationFrame), so the median gap between frames over ~2.5 s gives the Hz
# of the screen the window is on. Steadiness = share of gaps within 15% of the median; unsteady -> say so. Two lanes: a block
# moving every frame and one moving every other frame (what half the Hz looks like). Reduced motion: lanes still, test runs.
# The tool: mini_tools.refresh().

REFRESH = {
    'slug': 'refresh-rate-test',
    'title': 'Refresh Rate Test: What Hz Is Your Screen Really Running?',
    'metaDesc': 'Free refresh rate test: see how many hertz your screen is really running at, and how to switch it to its full 120, 144 or 165 Hz in Windows.',
    'ogTitle': 'Free refresh rate test: what Hz is your screen running?',
    'crumbName': 'Refresh Rate Test',
    'eyebrow': '// FREE REFRESH RATE TEST',
    'h1': 'Free <em class="grad grad--cyan">refresh rate</em> test',
    'lede': 'See how many times a second your screen is really refreshing, in hertz (Hz), and compare smooth and half-speed motion side by side. Bought a 144 Hz monitor or a gaming laptop? Check it isn&rsquo;t stuck at 60. Nothing to install.',
    'chips': ['Measures in seconds', 'Any screen, any browser', 'How to fix a 60 Hz screen'],
    'primaryCta': ['Test my screen', '#s1'], 'secondaryCta': ['Gaming PC tune-up', '/gaming-pc-tune-up/'],
    'ctaHead': 'Screen still stuck at 60 Hz?',
    'ctaSub': 'With your permission we connect to your Windows PC and get the screen running at its full speed while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'webApp': '365 Techies Refresh Rate Test',
    'atAGlance': [
        ('What it measures', 'How many times a second the screen this window is on redraws: its refresh rate, in hertz.'),
        ('Most screens', '60 Hz. Gaming monitors and laptops are often 120, 144, 165 Hz or more.'),
        ('Says 60 on a 144 Hz monitor?', 'Windows, the cable or the port is holding it back. The fix is usually one setting.'),
        ('The setting', 'Settings, System, Display, Advanced display, Choose a refresh rate.'),
        ('Laptop on battery', 'Some laptops drop to 60 Hz on battery or in battery saver to save power. That&rsquo;s normal.'),
        ('Unsteady result', 'Close other tabs and busy programs, then measure again.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE TEST', 'h2': 'Test your screen&rsquo;s refresh rate', 'kind': 'tool', 'tool': _mt.refresh(),
         'html': '<p><strong>How it works:</strong> it starts by itself and takes about three seconds. Keep this window on the screen you want to test, and don&rsquo;t scroll while it measures. Two screens? Drag the window to the other one and press <strong>Measure again</strong>.</p>'},
        {'eyebrow': '/02 &mdash; WHAT IT MEANS', 'h2': 'What the number means',
         'html': '<ul>'
                 '<li><strong>60 Hz</strong> is normal for most office monitors, TVs and everyday laptops.</li>'
                 '<li><strong>120 to 165 Hz</strong> is common on gaming monitors and gaming laptops: scrolling and games look noticeably smoother.</li>'
                 '<li><strong>240 Hz and above</strong> is for fast competitive games.</li>'
                 '<li><strong>The two moving cars</strong> show the difference: the top one moves on every refresh, the bottom one on every other, which is what half your screen&rsquo;s speed looks like.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; STUCK AT 60 HZ?', 'h2': 'Get it running at its full speed',
         'html': '<ol>'
                 '<li><strong>Choose the higher rate in Windows:</strong> Settings, System, Display, <strong>Advanced display</strong>, then <strong>Choose a refresh rate</strong>. Pick the highest number offered. Windows puts the old setting back by itself if the screen goes blank.</li>'
                 '<li><strong>Use the right cable and socket:</strong> DisplayPort, or the HDMI cable that came with the monitor. An old HDMI cable, an adapter, or the motherboard&rsquo;s socket instead of the graphics card&rsquo;s can cap it at 60 Hz.</li>'
                 '<li><strong>Laptops:</strong> plug the charger in and switch off battery saver; some laptops run at 60 Hz on battery to save power.</li>'
                 '<li><strong>Update the graphics driver</strong> from NVIDIA, AMD or Intel, or the laptop maker.</li>'
                 '</ol>'
                 '<p>Every step, in detail: <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a>.</p>'},
        {'eyebrow': '/04 &mdash; THE QUICK WAY', 'h2': 'Let our free app check your screens', 'html': '__APP_BOX_SCREEN__'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.replace(' If it&rsquo;s the keyboard itself, we collect the laptop free across Bournemouth, Christchurch, Poole and Dorset, tell you the price before any work, repair it and bring it back.', ' Gaming PC? Our <a href="/gaming-pc-tune-up/">gaming PC tune-up</a> sets the screen, drivers and power settings up properly.')},
    ],
    'howToName': 'How to check and fix your screen’s refresh rate',
    'howToSteps': [
        {'name': 'Run the test', 'text': 'Keep this window on the screen you want to test; the result shows in a few seconds.'},
        {'name': 'Compare with the monitor’s rating', 'text': 'Check the refresh rate your monitor or laptop is sold as, such as 144 Hz.'},
        {'name': 'Choose the higher rate in Windows', 'text': 'Settings, System, Display, Advanced display, Choose a refresh rate.'},
        {'name': 'Check the cable and socket', 'text': 'Use DisplayPort or the monitor’s own HDMI cable, plugged into the graphics card.'},
        {'name': 'Measure again', 'text': 'Run the test again to see the new rate.'},
    ],
    'faqs': [
        {'q': 'How do I check my monitor&rsquo;s refresh rate?', 'a': '<p>Run the test on this page, or look in Settings, System, Display, Advanced display, where Windows shows the refresh rate it&rsquo;s using.</p>'},
        {'q': 'Why is my 144 Hz monitor running at 60 Hz?', 'a': '<p>Usually the refresh rate hasn&rsquo;t been chosen in Windows, or the cable or socket can&rsquo;t carry more than 60 Hz. See <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a>.</p>'},
        {'q': 'Is the test accurate?', 'a': '<p>It measures how often your browser draws the page, which follows the screen&rsquo;s refresh rate. If other programs are busy the result can wobble; close them and measure again.</p>'},
        {'q': 'Why does my laptop show 60 Hz on battery?', 'a': '<p>Many laptops lower the refresh rate on battery or in battery saver to save power. Plug the charger in and measure again.</p>'},
        {'q': 'Does a higher refresh rate matter for everyday use?', 'a': '<p>It makes scrolling and moving windows look smoother, and matters most for games. For email and browsing, 60 Hz is fine.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a>, <a href="/dead-pixel-test/">dead pixel test</a>, <a href="/gaming-pc-tune-up/">gaming PC tune-up</a>, <a href="/pc-benchmark/">free PC benchmark</a> and <a href="/free-tools/">all our free tools</a>.</p>',
}


def tool_pages(setup_url):
    """The tool pages, with the 365 PC Manager boxes filled in (pcm_feature_pages_data._app_box: the same box and wording
    as the feature pages, so every claim stays pinned to what the released app does)."""
    import pcm_feature_pages_data as pfp
    boxes = {
        '__APP_BOX_SOUND__': pfp._app_box('sound', 'Sound check: what Windows is really doing with your sound',
            '<p style="margin:0">It shows where your sound is going &mdash; laptop speakers, headphones, a TV &mdash; whether it&rsquo;s muted, the volume and a live level bar, with a test sound and a microphone test. '
            'If Bluetooth headphones are stuck in phone-call mode, it says so by name. It never changes anything itself: it opens Windows&rsquo; Sound settings so you choose.</p>', setup_url),
        '__APP_BOX_SCREEN__': pfp._app_box('screen', 'Screen check: is your screen at its sharpest and smoothest?',
            '<p style="margin:0">For every screen it shows the name and year it was made, the size and refresh rate it&rsquo;s running at, its own best size, and a better setting when Windows offers one. '
            'It never changes the setting itself &mdash; it opens Display settings, and Windows puts the old setting back if the screen goes blank.</p>', setup_url),
    }
    out = []
    for d in (KEYBOARD, SPEAKER, TIMER, DEADPIXEL, REFRESH):
        d = dict(d, sections=[dict(x) for x in d['sections']])
        for x in d['sections']:
            for k, v in boxes.items():
                x['html'] = x['html'].replace(k, v)
        out.append(d)
    return out


TOOL_FLOWS = {
    KEYBOARD['slug']: {'h2': 'Get a dead key working, step by step', 'ask': 'Does the key work now?',
                       'tip': 'Run the keyboard test above again to check every key.',
                       'h3s': 'Still dead after every step? That is a hardware job.',
                       'list_section': 2},   # the "A key doesn't work" list, not the how-to-use steps
    SPEAKER['slug']: {'h2': 'Get both sides working, step by step', 'ask': 'Do both sides work now?',
                      'tip': 'Play left and right again to be sure.',
                      'h3s': 'Still one side silent after every step? That is a remote job, or new headphones.',
                      'list_section': 2},   # "Only one side works"
}
