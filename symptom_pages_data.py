# -*- coding: utf-8 -*-
"""Everyday PC symptom pages (12 Oct 2026; owner: "go ahead with printer offline, touchpad and rotate screen").

Round-2 research (D:/claude/seo-research/pages-to-build-round2-2026-10-12.md), Bing, 3 months: "printer offline" 8,400
(UK 458), "printer says offline" 727; "touchpad not working" 9,000 (UK 824), "mouse pointer disappeared" 356; "how to rotate
screen" 6,100 (UK 637). None of the three had a page (checked against the sitemap first).

Steps checked against Microsoft Support on 12 Oct 2026:
  - Troubleshooting offline printer problems in Windows: the Get Help printer troubleshooter; Settings > Bluetooth & devices >
    Printers & scanners > the printer > Open print queue > Printer menu: untick Use Printer Offline and Pause Printing, Cancel
    all; restart the Print Spooler service.
  - Fix touchpad problems in Windows: Settings > Bluetooth & devices > Touchpad (on / off); update or reinstall the driver
    (Windows Update incl. optional updates; Device Manager > Human Interface Devices / Mice and other pointing devices).
  - Change your screen resolution and layout: Settings > System > Display > Display orientation (Orientation on Windows 10);
    Windows + O locks the orientation on devices that rotate.
Said with care, because they vary by maker: the touchpad key (Fn + an F key with a touchpad picture), HP's double-tap corner,
and Ctrl + Alt + arrow (an Intel graphics shortcut, switched off on many newer PCs).
"""

_CALL = ('<p>Still not right? Ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5. With your '
         'permission we connect to your Windows PC and sort it while you watch: usually the same day, remote help, usually &pound;60, '
         'and no fix, no fee.{extra}</p>')

# ============================================================ 1. Printer offline
PRINTER = {
    'slug': 'printer-offline',
    'title': 'Printer Offline? How to Get It Printing Again (Windows)',
    'metaDesc': 'Printer says offline on your Windows PC? Restart it, clear Use Printer Offline and stuck documents, restart the print service, then fix the Wi-Fi.',
    'ogTitle': 'Printer offline? How to get it printing again',
    'crumbName': 'Printer Offline',
    'eyebrow': '// PRINTER SAYS OFFLINE?',
    'h1': 'Printer <em class="grad grad--cyan">offline</em>? Get it printing again',
    'lede': 'The printer is switched on, but Windows says it&rsquo;s offline and nothing prints. Usually it has lost touch with the PC over Wi-Fi, a setting has switched it to offline, or a stuck document is blocking the queue. Here&rsquo;s how to get it printing again, quickest fixes first.',
    'chips': ['Quickest fixes first', 'Windows 11 and 10', 'Any make of printer'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the quick fixes', '#s1'],
    'ctaHead': 'Still offline?',
    'ctaSub': 'With your permission we connect to your Windows PC, get the printer back online and print a test page while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('First', 'Switch the printer off and on, and restart the computer (Restart, not Shut down).'),
        ('The offline switch', 'In the print queue&rsquo;s Printer menu, untick Use Printer Offline and Pause Printing.'),
        ('Stuck documents', 'Cancel everything in the queue; one stuck job can hold up the rest.'),
        ('The print service', 'Restart the Print Spooler in Services.'),
        ('Wi-Fi printers', 'Check the printer is on your Wi-Fi; if the router changed, set the printer up again.'),
        ('Still offline', 'Remove the printer in Settings and add it again.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; QUICK FIXES', 'h2': 'Try these first',
         'html': '<ol>'
                 '<li><strong>Switch the printer off and on again,</strong> wait until it&rsquo;s fully ready, then try printing.</li>'
                 '<li><strong>Restart the computer.</strong> Use Restart, not Shut down, so Windows starts afresh.</li>'
                 '<li><strong>Run Windows&rsquo; printer troubleshooter:</strong> Settings, System, Troubleshoot, Other troubleshooters, Printer. It checks the usual causes and fixes many by itself.</li>'
                 '<li><strong>Check the cable or Wi-Fi:</strong> a USB printer needs its cable firmly in at both ends; a Wi-Fi printer usually shows a Wi-Fi light or a symbol on its screen when it&rsquo;s connected.</li>'
                 '</ol>'},
        {'eyebrow': '/02 &mdash; WINDOWS&rsquo; OFFLINE SETTING', 'h2': 'Switch off &ldquo;Use Printer Offline&rdquo; and clear the queue',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>Bluetooth &amp; devices</strong>, then <strong>Printers &amp; scanners</strong>, and click your printer.</li>'
                 '<li>Choose <strong>Open print queue</strong>.</li>'
                 '<li>In the queue window&rsquo;s <strong>Printer</strong> menu, untick <strong>Use Printer Offline</strong> and <strong>Pause Printing</strong> if either is ticked.</li>'
                 '<li><strong>Cancel any documents waiting</strong> (the &hellip; menu, then Cancel all). One stuck document can block everything behind it; <a href="/documents-stuck-in-print-queue/">documents stuck in the print queue</a> has more.</li>'
                 '<li><strong>Make it the default printer</strong> in the same menu, so Windows doesn&rsquo;t send your printing to the wrong one.</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; THE PRINT SERVICE', 'h2': 'Restart Windows&rsquo; printing service',
         'html': '<p>Windows prints through a background service called the <strong>Print Spooler</strong>. If it has stopped or jammed, every printer shows as offline.</p>'
                 '<ol>'
                 '<li>Click Start, type <strong>services</strong> and open <strong>Services</strong>.</li>'
                 '<li>Find <strong>Print Spooler</strong> in the list, right-click it and choose <strong>Restart</strong> (or <strong>Start</strong> if it isn&rsquo;t running).</li>'
                 '<li>Try printing again.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; WI-FI PRINTERS', 'h2': 'Wi-Fi printer offline? Check it&rsquo;s on your network',
         'html': '<ul>'
                 '<li><strong>Print the printer&rsquo;s own network report</strong> (usually from its settings menu or a button combination in its manual): it shows the Wi-Fi name it&rsquo;s connected to. If it&rsquo;s not your network, or says not connected, run the printer&rsquo;s wireless set-up again.</li>'
                 '<li><strong>New router, new broadband or a changed Wi-Fi password?</strong> The printer is still looking for the old one: see <a href="/printer-wont-connect-after-changing-broadband/">printer won&rsquo;t connect after changing broadband</a> and <a href="/printer-stopped-working-after-changing-wifi-password/">printer stopped after changing the Wi-Fi password</a>. Don&rsquo;t know the Wi-Fi password? <a href="/how-to-find-your-wifi-password/">Your PC can show it</a>.</li>'
                 '<li><strong>It drops off every few days?</strong> The router may be giving it a new address. See <a href="/why-does-my-printer-keep-disconnecting/">why does my printer keep disconnecting</a>.</li>'
                 '<li><strong>Printer asleep?</strong> Some printers go so deeply to sleep that Windows can&rsquo;t see them. Press a button on the printer to wake it, then try again.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; START AFRESH', 'h2': 'Still offline? Remove it and add it again',
         'html': '<ol>'
                 '<li>Settings, Bluetooth &amp; devices, Printers &amp; scanners: click the printer and choose <strong>Remove</strong>.</li>'
                 '<li>Restart the computer.</li>'
                 '<li>Back in Printers &amp; scanners, choose <strong>Add device</strong> and pick the printer when it appears. If it doesn&rsquo;t, use the printer maker&rsquo;s own set-up software from their website.</li>'
                 '<li>Print a test page from the printer&rsquo;s settings in Windows.</li>'
                 '</ol>'
                 '<p>Printer vanished from the list after a Windows update? See <a href="/printer-disappeared-after-windows-update/">printer disappeared after a Windows update</a>.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check the printers', 'html': '__APP_BOX_PRINTER__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We can also come out locally, priced before we come, if the printer itself needs setting up again.')},
    ],
    'howToName': 'How to fix a printer that says offline in Windows',
    'howToSteps': [
        {'name': 'Restart the printer and the PC', 'text': 'Switch the printer off and on, then restart the computer (Restart, not Shut down).'},
        {'name': 'Run the printer troubleshooter', 'text': 'Settings, System, Troubleshoot, Other troubleshooters, Printer.'},
        {'name': 'Untick Use Printer Offline', 'text': 'Settings, Bluetooth & devices, Printers & scanners, the printer, Open print queue: in the Printer menu untick Use Printer Offline and Pause Printing, and cancel stuck documents.'},
        {'name': 'Restart the Print Spooler', 'text': 'Open Services, right-click Print Spooler and choose Restart.'},
        {'name': 'Check the Wi-Fi', 'text': 'Print the printer\u2019s network report and make sure it is on your Wi-Fi; run its wireless set-up again if not.'},
        {'name': 'Remove and add it again', 'text': 'Remove the printer in Printers & scanners, restart, then Add device.'},
    ],
    'faqs': [
        {'q': 'Why does my printer say offline when it&rsquo;s switched on?', 'a': '<p>Usually Windows has lost touch with it over Wi-Fi, Use Printer Offline has been ticked in the print queue, a stuck document is blocking the queue, or Windows&rsquo; Print Spooler service has stopped.</p>'},
        {'q': 'How do I change my printer from offline to online?', 'a': '<p>Open the print queue (Settings, Bluetooth &amp; devices, Printers &amp; scanners, your printer, Open print queue) and untick Use Printer Offline in the Printer menu. If it still says offline, restart the printer and the PC.</p>'},
        {'q': 'Why does my Wi-Fi printer keep going offline?', 'a': '<p>Often the router gives it a new address, or it sleeps too deeply. Setting a fixed address for the printer in the router usually stops it. See <a href="/why-does-my-printer-keep-disconnecting/">why does my printer keep disconnecting</a>.</p>'},
        {'q': 'Will reinstalling the printer lose anything?', 'a': '<p>No. Removing and adding the printer again only resets Windows&rsquo; link to it. Your documents are untouched.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Usually, yes: with your permission we connect to your Windows PC and get the printer back online while you watch. If the printer itself needs setting up again, we can come out locally, priced before we come.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/documents-stuck-in-print-queue/">documents stuck in the print queue</a>, <a href="/why-does-my-printer-keep-disconnecting/">printer keeps disconnecting</a>, <a href="/printer-disappeared-after-windows-update/">printer disappeared after an update</a> and <a href="/printer-support/">printer help</a>.</p>',
}

# ============================================================ 2. Laptop touchpad not working
TOUCHPAD = {
    'slug': 'laptop-touchpad-not-working',
    'title': 'Laptop Touchpad Not Working? How to Fix It in Windows',
    'metaDesc': 'Laptop touchpad stopped working, or the pointer has vanished? It may just be switched off. The quick checks, the settings and the driver fixes, in order.',
    'ogTitle': 'Laptop touchpad not working? How to fix it',
    'crumbName': 'Laptop Touchpad Not Working',
    'eyebrow': '// TOUCHPAD STOPPED WORKING?',
    'h1': 'Laptop <em class="grad grad--cyan">touchpad</em> not working?',
    'lede': 'The pointer won&rsquo;t move, has disappeared, or the touchpad ignores taps. Most often it has simply been switched off, by a key, a setting or a mouse being plugged in. Here&rsquo;s how to get it back, quickest checks first, with a mouse or the keyboard if the touchpad is dead.',
    'chips': ['Often just switched off', 'Windows 11 and 10', 'No mouse needed'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the quick checks', '#s1'],
    'ctaHead': 'Touchpad still not working?',
    'ctaSub': 'We sort settings and drivers remotely while you watch, and replace faulty touchpads, with the price agreed first. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Switched off by a key', 'Look for a key with a touchpad picture (often with Fn) and press it once.'),
        ('Switched off in Settings', 'Settings, Bluetooth &amp; devices, Touchpad: turn it on.'),
        ('A mouse plugged in', 'Some laptops turn the touchpad off when a mouse is connected; there&rsquo;s a setting to keep it on.'),
        ('Pointer vanished', 'Press Ctrl to find it, or plug in any USB mouse.'),
        ('Driver', 'Reinstall it from Device Manager, or install optional updates in Windows Update.'),
        ('Raised or bulging touchpad', 'Stop using the laptop and unplug it: a swollen battery can push the touchpad up.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; QUICK CHECKS', 'h2': 'Check it isn&rsquo;t just switched off',
         'html': '<ol>'
                 '<li><strong>The touchpad key:</strong> many laptops have a key with a touchpad picture, often one of the F keys used with <em>Fn</em>. Press it once and try the touchpad.</li>'
                 '<li><strong>A light in the corner:</strong> on some laptops, double-tapping the top-left corner of the touchpad switches it on and off, and a tiny light shows when it&rsquo;s off.</li>'
                 '<li><strong>Restart the laptop.</strong> Use Restart, not Shut down. A touchpad that stopped after the laptop woke from sleep often comes back.</li>'
                 '<li><strong>Clean, dry fingers and a clean touchpad.</strong> Damp fingers, hand cream or a dirty pad can make it jump or ignore you.</li>'
                 '</ol>'},
        {'eyebrow': '/02 &mdash; NO POINTER?', 'h2': 'No pointer? Get around without one',
         'html': '<ul>'
                 '<li><strong>Plug in any USB mouse</strong> while you try the fixes: almost every mouse works straight away.</li>'
                 '<li><strong>Or use the keyboard:</strong> press <em>Windows</em> + <em>I</em> to open Settings, type <strong>touchpad</strong> in its search box and press <em>Enter</em>. <em>Tab</em> moves between options and <em>Space</em> switches them on or off.</li>'
                 '<li><strong>Pointer there but you can&rsquo;t see it?</strong> Make it bigger (Settings, Accessibility, Mouse pointer and touch), or switch on <strong>Show location of pointer when I press the CTRL key</strong> in Settings, Bluetooth &amp; devices, Mouse, Additional mouse settings, Pointer Options.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; THE SETTINGS', 'h2': 'Turn the touchpad on in Settings',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>Bluetooth &amp; devices</strong>, then <strong>Touchpad</strong>.</li>'
                 '<li>Make sure the <strong>Touchpad</strong> switch is on.</li>'
                 '<li>Open the Touchpad options and tick <strong>Leave touchpad on when a mouse is connected</strong>, if you want both to work.</li>'
                 '<li>Check <strong>Taps</strong>: if tapping does nothing but clicking works, &ldquo;Tap with a single finger to single-click&rdquo; may be switched off.</li>'
                 '</ol>'
                 '<p>On Windows 10 it&rsquo;s Settings, Devices, Touchpad. Some laptops also have the maker&rsquo;s own touchpad settings, which can override Windows&rsquo;.</p>'},
        {'eyebrow': '/04 &mdash; THE DRIVER', 'h2': 'Update or reinstall the touchpad driver',
         'html': '<ol>'
                 '<li><strong>Install updates:</strong> Settings, Windows Update, Check for updates, then Advanced options, <strong>Optional updates</strong>, and install any touchpad or &ldquo;HID&rdquo; driver offered.</li>'
                 '<li><strong>Reinstall it:</strong> right-click Start, choose Device Manager, open <strong>Human Interface Devices</strong> or <strong>Mice and other pointing devices</strong>, right-click the touchpad (often called I2C HID Device, Precision Touchpad, Synaptics or ELAN), choose <strong>Uninstall device</strong>, then restart. Windows puts it back by itself.</li>'
                 '<li><strong>The laptop maker&rsquo;s driver:</strong> Dell, HP, Lenovo and the others have driver downloads for each model on their support websites.</li>'
                 '</ol>'},
        {'eyebrow': '/05 &mdash; WHEN IT&rsquo;S THE HARDWARE', 'h2': 'When it&rsquo;s the touchpad itself',
         'html': '<ul>'
                 '<li><strong>The touchpad is raised, won&rsquo;t click, or the case bulges:</strong> stop using the laptop and unplug it. A swollen battery can push the touchpad up from underneath, and it needs replacing safely: see <a href="/dell-xps-swollen-battery/">swollen laptop battery</a>.</li>'
                 '<li><strong>Something was spilled on it,</strong> or it works only in one area: the touchpad or its cable may be damaged.</li>'
                 '<li><strong>A USB mouse works but the touchpad never does,</strong> even after the driver fixes: the touchpad needs repairing. We can replace it, with the price agreed first.</li>'
                 '</ul>'
                 '<p>Want to check the mouse buttons and keys too? Our free <a href="/keyboard-test/">keyboard and mouse test</a> lights up every key and button that works.</p>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' If the touchpad itself is faulty, we collect the laptop free across Bournemouth, Christchurch, Poole and Dorset, tell you the price before any work, repair it and bring it back.')},
    ],
    'howToName': 'How to fix a laptop touchpad that is not working',
    'howToSteps': [
        {'name': 'Press the touchpad key', 'text': 'Look for a key with a touchpad picture, often with Fn, and press it once.'},
        {'name': 'Restart the laptop', 'text': 'Use Restart, not Shut down.'},
        {'name': 'Turn it on in Settings', 'text': 'Settings, Bluetooth & devices, Touchpad: switch it on, and tick Leave touchpad on when a mouse is connected.'},
        {'name': 'Install optional updates', 'text': 'Settings, Windows Update, Advanced options, Optional updates: install any touchpad driver offered.'},
        {'name': 'Reinstall the driver', 'text': 'Device Manager, Human Interface Devices or Mice and other pointing devices: uninstall the touchpad and restart.'},
        {'name': 'Check for hardware faults', 'text': 'A raised touchpad or bulging case can mean a swollen battery: stop using the laptop and get it checked.'},
    ],
    'faqs': [
        {'q': 'Why has my laptop touchpad stopped working?', 'a': '<p>Usually it has been switched off with a key, in Settings, or by plugging in a mouse. A restart or a driver reinstall fixes most of the rest. If none of that works, the touchpad may be faulty.</p>'},
        {'q': 'How do I turn the touchpad back on without a mouse?', 'a': '<p>Press the touchpad key if your laptop has one. Or press Windows and I together, type touchpad, press Enter, then use Tab to reach the switch and Space to turn it on.</p>'},
        {'q': 'Why does the touchpad stop when I plug in a mouse?', 'a': '<p>Some laptops switch it off automatically. Tick Leave touchpad on when a mouse is connected in Settings, Bluetooth &amp; devices, Touchpad.</p>'},
        {'q': 'My mouse pointer has disappeared. What do I do?', 'a': '<p>Press the touchpad key or plug in a USB mouse to see if the pointer comes back. If it&rsquo;s there but hard to see, make it bigger in Settings, Accessibility, Mouse pointer and touch.</p>'},
        {'q': 'Is a raised touchpad dangerous?', 'a': '<p>It can be: a swollen battery can push the touchpad up. Stop using the laptop, unplug it, and have the battery replaced safely.</p>'},
        {'q': 'Can you fix a touchpad?', 'a': '<p>Yes. We sort settings and drivers remotely, and if the touchpad is faulty we collect the laptop locally, tell you the price before any work, and repair it.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/keyboard-test/">keyboard and mouse test</a>, <a href="/how-to-turn-off-sticky-keys/">how to turn off Sticky Keys</a>, <a href="/dell-xps-swollen-battery/">swollen laptop battery</a> and <a href="/laptop-repair/">laptop repair</a>.</p>',
}

# ============================================================ 3. Screen upside down or sideways
ROTATE = {
    'slug': 'screen-upside-down-or-sideways',
    'title': 'How to Turn Your Screen Upside Down, and Back, in Windows',
    'metaDesc': 'Turn a Windows screen upside down or sideways on purpose, or put it back the right way up: Display orientation, the Ctrl + Alt + arrow shortcut, and more.',
    'ogTitle': 'How to turn your screen upside down, and back, in Windows',
    'crumbName': 'Screen Upside Down or Sideways',
    'eyebrow': '// SCREEN GONE THE WRONG WAY ROUND?',
    'h1': 'Screen <em class="grad grad--cyan">upside down</em> or sideways?',
    'lede': 'Everything on the screen has turned upside down or on its side, and the mouse goes the wrong way. It&rsquo;s almost always a shortcut pressed by accident or a setting, and it takes seconds to put back. Here&rsquo;s how, on Windows 11 and 10.',
    'chips': ['Takes seconds', 'Windows 11 and 10', 'Nothing is broken'],
    'primaryCta': ['Rotate it back', '#s1'], 'secondaryCta': ['Call 01202 775566', 'tel:+441202775566'],
    'ctaHead': 'Still the wrong way round?',
    'ctaSub': 'With your permission we connect to your Windows PC and put the screen right while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('The setting', 'Settings, System, Display, Display orientation: choose Landscape.'),
        ('The quick shortcut', 'On some PCs, Ctrl + Alt + the Up arrow puts the screen back.'),
        ('Keep it', 'Windows asks if you want to keep the change: choose Keep changes, or it goes back after a few seconds.'),
        ('Two screens?', 'Click the screen that&rsquo;s wrong in Display settings before changing it.'),
        ('Tablet or 2-in-1', 'It may be turning itself: Windows + O, or Rotation lock in Quick Settings, stops that.'),
        ('Nothing is broken', 'It&rsquo;s only a setting. Your files and programs are fine.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; PUT IT BACK', 'h2': 'Rotate the screen back',
         'html': '<ol>'
                 '<li><strong>The quick try:</strong> hold <em>Ctrl</em> and <em>Alt</em> and press the <em>Up arrow</em>. On some PCs (with Intel graphics) this rotates the screen straight back. If nothing happens, your PC doesn&rsquo;t use that shortcut; use the next step.</li>'
                 '<li><strong>The setting:</strong> right-click an empty part of the desktop and choose <strong>Display settings</strong> (or Start, Settings, System, Display).</li>'
                 '<li>Under <strong>Scale &amp; layout</strong>, set <strong>Display orientation</strong> to <strong>Landscape</strong>. On Windows 10 it&rsquo;s called <strong>Orientation</strong>.</li>'
                 '<li>Windows asks whether to keep the change: choose <strong>Keep changes</strong>. If you do nothing, it goes back after a few seconds, which is a handy safety net.</li>'
                 '</ol>'
                 '<p><strong>The mouse goes the wrong way</strong> while the screen is upside down, which makes clicking awkward. Move it slowly, or use the keyboard: press <em>Windows</em> + <em>I</em> for Settings, type <strong>orientation</strong> in the search box and press <em>Enter</em>.</p>'},
        {'eyebrow': '/02 &mdash; ON PURPOSE', 'h2': 'Turn the screen upside down or sideways on purpose',
         'html': '<p>The same setting turns it the other way, for a monitor mounted upside down or on its side, or a screen you want to read in portrait.</p>'
                 '<ol>'
                 '<li>Right-click an empty part of the desktop and choose <strong>Display settings</strong>.</li>'
                 '<li>Under <strong>Scale &amp; layout</strong>, open <strong>Display orientation</strong> and choose <strong>Landscape (flipped)</strong> for upside down, or <strong>Portrait</strong> or <strong>Portrait (flipped)</strong> for sideways.</li>'
                 '<li>Choose <strong>Keep changes</strong>. To put it back, choose <strong>Landscape</strong> the same way.</li>'
                 '</ol>'
                 '<p><strong>The shortcut:</strong> on PCs whose Intel graphics have it, <em>Ctrl</em> + <em>Alt</em> + the <em>Down arrow</em> turns the screen upside down, the <em>Left</em> or <em>Right arrow</em> turns it sideways, and the <em>Up arrow</em> puts it back.</p>'},
        {'eyebrow': '/03 &mdash; MORE THAN ONE SCREEN', 'h2': 'Two screens? Pick the right one',
         'html': '<p>In Display settings, each screen is shown as a numbered box. Click <strong>Identify</strong> to see which number is which, click the screen that&rsquo;s the wrong way round, then change its Display orientation. If you turned a monitor on its side on purpose, choose <strong>Portrait</strong> for that one instead.</p>'},
        {'eyebrow': '/04 &mdash; STOP IT HAPPENING AGAIN', 'h2': 'Stop it happening again',
         'html': '<ul>'
                 '<li><strong>Tablets and 2-in-1 laptops</strong> turn the screen when you turn the device. Press <em>Windows</em> + <em>O</em>, or open Quick Settings (<em>Windows</em> + <em>A</em>) and switch on <strong>Rotation lock</strong>, to stop that.</li>'
                 '<li><strong>The Ctrl + Alt + arrow shortcut</strong> is easy to press by accident on PCs that have it. You can switch it off in the graphics settings program from Intel (Intel Graphics Command Center), if your PC has one.</li>'
                 '<li><strong>Keeps happening by itself?</strong> Update the graphics driver: Settings, Windows Update, Check for updates, then Optional updates, or from the PC maker&rsquo;s support website.</li>'
                 '</ul>'
                 '<p>Other things that switch on by accident, from zoomed-in screens to Sticky Keys, are on <a href="/how-to-turn-off-sticky-keys/">how to turn off Sticky Keys</a> and in our <a href="/windows-accessibility-features-guide/">accessibility guide</a>.</p>'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra='')},
    ],
    'howToName': 'How to rotate a Windows screen back the right way up',
    'howToSteps': [
        {'name': 'Try the shortcut', 'text': 'Hold Ctrl and Alt and press the Up arrow. It works on some PCs with Intel graphics.'},
        {'name': 'Open Display settings', 'text': 'Right-click the desktop and choose Display settings, or Start, Settings, System, Display.'},
        {'name': 'Choose Landscape', 'text': 'Under Scale & layout, set Display orientation to Landscape (Orientation on Windows 10).'},
        {'name': 'Keep the change', 'text': 'Choose Keep changes when Windows asks.'},
        {'name': 'Lock the rotation', 'text': 'On a tablet or 2-in-1, press Windows and O, or switch on Rotation lock in Quick Settings.'},
    ],
    'faqs': [
        {'q': 'Why did my screen turn upside down?', 'a': '<p>Usually a keyboard shortcut pressed by accident (Ctrl, Alt and an arrow key on PCs that have it), a change in Display settings, or a tablet or 2-in-1 rotating itself.</p>'},
        {'q': 'How do I rotate my screen back to normal?', 'a': '<p>Open Display settings (right-click the desktop), and set Display orientation to Landscape. On some PCs, Ctrl, Alt and the Up arrow does it in one go.</p>'},
        {'q': 'How do I turn my screen upside down on purpose?', 'a': '<p>Display settings, Display orientation, then Landscape (flipped). Portrait turns it sideways. On some PCs with Intel graphics, Ctrl, Alt and the Down arrow does it in one go.</p>'},
        {'q': 'Why doesn&rsquo;t Ctrl + Alt + arrow work on my PC?', 'a': '<p>It&rsquo;s a shortcut from Intel&rsquo;s graphics software, and many newer PCs have it switched off or don&rsquo;t have it. Use Display orientation in Display settings instead.</p>'},
        {'q': 'How do I stop my laptop screen rotating by itself?', 'a': '<p>On a tablet or 2-in-1, press Windows and O, or switch on Rotation lock in Quick Settings (Windows and A).</p>'},
        {'q': 'Has anything been damaged?', 'a': '<p>No. It&rsquo;s only a display setting. Your files, programs and screen are fine.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-turn-off-sticky-keys/">how to turn off Sticky Keys</a>, <a href="/windows-accessibility-features-guide/">Windows accessibility features</a>, <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a> and <a href="/dead-pixel-test/">dead pixel test</a>.</p>',
}


# ============================================================ 4. Laptop plugged in but not charging (12 Oct 2026, round 2)
# Bing: "laptop not charging" 1,100 a quarter, UK 229 (about a fifth). Microsoft Support, read 12 Oct 2026: "Use Smart charging
# in Windows" (a heart on the battery icon, "Fully Smart charged": charging paused below 100% on purpose; some makers switch it
# on; the steps to change it vary by maker) and "PC is charging slowly or discharging while it's plugged in" (the maker's own
# charger, the charging port, a cable / charger with enough power - "USB-C can support up to 5V, 3A, 15W" is not enough for a
# laptop that needs more; power-hungry accessories; charge while asleep or off). Reinstalling the battery driver from Device
# Manager is Microsoft's documented fix on Surface; on other laptops it is a common fix, said as such.
CHARGING = {
    'slug': 'laptop-plugged-in-not-charging',
    'title': 'Laptop Plugged In But Not Charging? What to Check',
    'metaDesc': 'Laptop says plugged in, not charging? It may be protecting the battery on purpose. The settings, charger and battery checks, and when to replace it.',
    'ogTitle': 'Laptop plugged in but not charging? What to check',
    'crumbName': 'Laptop Plugged In But Not Charging',
    'eyebrow': '// PLUGGED IN, NOT CHARGING?',
    'h1': 'Laptop plugged in but <em class="grad grad--cyan">not charging</em>?',
    'lede': 'The charger is in, but the battery says &ldquo;plugged in, not charging&rdquo;, charges slowly, or won&rsquo;t go past a certain percentage. Often the laptop is protecting the battery on purpose. Here&rsquo;s how to tell, and what to check next, before you buy a new battery or charger.',
    'chips': ['Often on purpose', 'Windows 11 and 10', 'Battery replacements, price first'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Is it on purpose?', '#s1'],
    'ctaHead': 'Still not charging?',
    'ctaSub': 'We check the settings remotely, and replace worn batteries and charging sockets with the price agreed first. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('A heart on the battery icon', 'Windows&rsquo; Smart charging is holding the battery below 100% on purpose, to make it last longer.'),
        ('Stops at 50 to 80%', 'A battery-care setting from the laptop maker is probably switched on.'),
        ('&ldquo;Charging slowly&rdquo;', 'The charger or cable isn&rsquo;t powerful enough, or isn&rsquo;t the laptop&rsquo;s own.'),
        ('Nothing at all', 'Try another wall socket, check the cable, and look for a loose or damaged plug.'),
        ('Worn-out battery', 'Windows&rsquo; battery report shows how much charge it still holds.'),
        ('Bulging case or raised touchpad', 'Stop using it and unplug it: a swollen battery needs replacing safely.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; IS IT ON PURPOSE?', 'h2': 'Check it isn&rsquo;t protecting the battery on purpose',
         'html': '<ul>'
                 '<li><strong>A heart on the battery icon:</strong> hover over the battery in the taskbar. If it shows a heart and says <strong>Fully Smart charged</strong>, Windows&rsquo; Smart charging has paused charging below 100% on purpose, to slow battery wear (<a href="https://support.microsoft.com/en-us/windows/experience/power-battery/use-smart-charging-in-windows" rel="noopener" target="_blank">Microsoft</a>). Nothing is wrong.</li>'
                 '<li><strong>It always stops at the same level,</strong> such as 50, 60 or 80%: most laptop makers have a battery-care setting that does this, in their own app or in the laptop&rsquo;s setup screen. Dell, HP, Lenovo and ASUS all have one.</li>'
                 '</ul>'
                 '<p>If the laptop mostly stays plugged in, leave it on: the battery will last longer. Switch it off in the maker&rsquo;s app before a trip, when you want a full charge.</p>'},
        {'eyebrow': '/02 &mdash; THE CHARGER', 'h2': 'Check the charger, cable and socket',
         'html': '<ol>'
                 '<li><strong>Use the laptop&rsquo;s own charger.</strong> If Windows says the PC is charging slowly, the charger or cable can&rsquo;t supply enough power: a phone charger, even a USB-C one, usually can&rsquo;t charge a laptop.</li>'
                 '<li><strong>The right socket:</strong> on laptops with several USB-C sockets, only some charge. Look for a charging symbol beside it.</li>'
                 '<li><strong>Look at the charger&rsquo;s light</strong> (if it has one), try another wall socket, and check the cable for kinks, splits or a scorched plug. Stop using a damaged charger.</li>'
                 '<li><strong>A loose plug:</strong> if it only charges when you hold the plug at an angle, the laptop&rsquo;s charging socket may be worn. That&rsquo;s a repair.</li>'
                 '<li><strong>Unplug power-hungry extras</strong> such as external drives, and let it charge while it&rsquo;s asleep or switched off.</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; RESET THE BATTERY READING', 'h2': 'Make Windows read the battery afresh',
         'html': '<ol>'
                 '<li><strong>Restart</strong> (Restart, not Shut down).</li>'
                 '<li><strong>A full power-off:</strong> shut down, unplug the charger, hold the power button for 15 seconds, then plug back in and start it.</li>'
                 '<li><strong>Reinstall the battery driver:</strong> with the charger plugged in, right-click Start, choose Device Manager, open <strong>Batteries</strong>, right-click <strong>Microsoft ACPI-Compliant Control Method Battery</strong>, choose <strong>Uninstall device</strong>, then restart. Windows puts it back by itself. Microsoft documents this fix for its own Surface laptops, and it often helps others.</li>'
                 '<li><strong>Update the laptop&rsquo;s firmware (BIOS)</strong> from the maker&rsquo;s support website or update app: charging is managed partly by the firmware.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; IS THE BATTERY WORN OUT?', 'h2': 'Is the battery worn out?',
         'html': '<p>Batteries hold less charge as they age. Windows can tell you how much:</p>'
                 '<ol>'
                 '<li>Right-click Start and choose <strong>Terminal</strong> (Windows PowerShell on Windows 10).</li>'
                 '<li>Type <strong>powercfg /batteryreport</strong> and press <em>Enter</em>. It saves a report called <strong>battery-report.html</strong> in your user folder.</li>'
                 '<li>Open it and compare <strong>Design capacity</strong> with <strong>Full charge capacity</strong>. If the full charge is far below the design figure, the battery is worn and a new one will last much longer.</li>'
                 '</ol>'
                 '<p><strong>Bulging case, raised touchpad or a battery warning?</strong> Stop using the laptop and unplug it: see <a href="/dell-xps-swollen-battery/">swollen laptop battery</a>. Also see <a href="/laptop-shuts-down-at-30-percent-battery/">laptop shuts down at 30%</a> and <a href="/laptop-turns-off-when-unplugged/">laptop turns off when unplugged</a>.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app check the battery', 'html': '__APP_BOX_KEEP__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' If the battery or charging socket is worn, we collect the laptop free across Bournemouth, Christchurch, Poole and Dorset, tell you the price before any work, replace it and bring it back. Dell laptop? See <a href="/dell-laptop-battery-replacement-dorset/">Dell battery replacement</a>.')},
    ],
    'howToName': 'How to fix a laptop that is plugged in but not charging',
    'howToSteps': [
        {'name': 'Check it is not on purpose', 'text': 'A heart on the battery icon (Fully Smart charged) or a fixed stopping point means a battery-care setting is on.'},
        {'name': 'Use the laptop’s own charger', 'text': 'Plug it into the charging socket, try another wall socket, and check the cable for damage.'},
        {'name': 'Do a full power-off', 'text': 'Shut down, unplug the charger, hold the power button for 15 seconds, then plug in and start.'},
        {'name': 'Reinstall the battery driver', 'text': 'Device Manager, Batteries, Microsoft ACPI-Compliant Control Method Battery: uninstall it and restart.'},
        {'name': 'Check the battery’s health', 'text': 'Run powercfg /batteryreport and compare Design capacity with Full charge capacity.'},
    ],
    'faqs': [
        {'q': 'Why does my laptop say plugged in, not charging?', 'a': '<p>Often it&rsquo;s on purpose: Windows&rsquo; Smart charging or the maker&rsquo;s battery-care setting stops charging early to make the battery last. Otherwise it&rsquo;s usually the charger, the socket or a worn battery.</p>'},
        {'q': 'Why does my laptop stop charging at 80%?', 'a': '<p>A battery-care setting is switched on, in the maker&rsquo;s app or the laptop&rsquo;s setup screen. Leave it on if the laptop mostly stays plugged in; switch it off when you need a full charge.</p>'},
        {'q': 'Can I charge my laptop with a phone charger?', 'a': '<p>Usually not: most phone chargers can&rsquo;t supply enough power, and Windows may say the PC is charging slowly. Use the laptop&rsquo;s own charger.</p>'},
        {'q': 'How do I check my laptop battery&rsquo;s health?', 'a': '<p>Run powercfg /batteryreport in Terminal and compare Design capacity with Full charge capacity in the report. Our free 365 PC Manager app shows the battery&rsquo;s wear on its This PC page.</p>'},
        {'q': 'Is it bad to leave a laptop plugged in all the time?', 'a': '<p>Laptops stop charging when the battery is full, and battery-care settings that stop at around 80% help it last longer if it&rsquo;s always plugged in.</p>'},
        {'q': 'Can you replace my laptop battery?', 'a': '<p>Yes. We collect the laptop locally, tell you the price before any work, fit the new battery and bring it back.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-make-your-laptop-battery-last-longer/">make your laptop battery last longer</a>, <a href="/laptop-shuts-down-at-30-percent-battery/">laptop shuts down at 30%</a>, <a href="/laptop-turns-off-when-unplugged/">laptop turns off when unplugged</a> and <a href="/dell-laptop-battery-replacement-dorset/">Dell battery replacement</a>.</p>',
}

# ============================================================ 5. Windows Update stuck (12 Oct 2026, round 2)
# Bing: "windows update stuck" 923 a quarter (UK 95). Microsoft Support, read 12 Oct 2026: "Fix issues by reinstalling the current
# version of Windows" - Settings > System > Recovery > Fix problems using Windows Update > Reinstall now; keeps apps, files and
# settings; needs Windows 11 with the February 2024 optional update or later; may be missing on work PCs; keep it plugged in and
# online; back up first. The Windows Update troubleshooter (Settings > System > Troubleshoot > Other troubleshooters).
# The app box: UpdateHealth (Program.cs) reads Windows' own update history - when the monthly update last installed, an update
# failing over and over, one waiting for a restart; it never installs, removes or changes anything.
UPDATES = {
    'slug': 'windows-update-stuck',
    'title': 'Windows Update Stuck? How to Get It Going Again',
    'metaDesc': 'Windows Update stuck, or failing with error 0x800f081f? How long to wait, the safe fixes in order, and the Windows 11 reinstall that keeps your files.',
    'ogTitle': 'Windows Update stuck? How to get it going again',
    'crumbName': 'Windows Update Stuck',
    'eyebrow': '// WINDOWS UPDATE STUCK?',
    'h1': 'Windows Update <em class="grad grad--cyan">stuck</em>?',
    'lede': 'It has sat at the same percentage for ages, keeps failing, or the PC is stuck on &ldquo;Working on updates&rdquo;. Updates are usually slow rather than broken. Here&rsquo;s how long to give it, what&rsquo;s safe to try, and the repair Windows 11 has built in.',
    'chips': ['How long to wait', 'Safe fixes first', 'Keeps your files'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['How long to wait', '#s1'],
    'ctaHead': 'Updates still stuck?',
    'ctaSub': 'With your permission we connect to your Windows PC, get the updates through and check nothing was lost. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('&ldquo;Working on updates, don&rsquo;t turn off&rdquo;', 'Leave it plugged in, and give it at least an hour or two before doing anything.'),
        ('Stuck downloading', 'Restart, check the internet and free space, pause and resume, and run the troubleshooter.'),
        ('Fails again and again', 'Note the error code in Update history, then try Fix problems using Windows Update.'),
        ('Repair Windows&rsquo; own files', 'In Terminal (Admin): DISM /Online /Cleanup-Image /RestoreHealth, then sfc /scannow.'),
        ('Fix problems using Windows Update', 'Settings, System, Recovery: reinstalls Windows 11 and keeps your files, apps and settings.'),
        ('Error 0x800f081f (December 2026)', 'Restart and check for updates again first. If it still fails, Reinstall now keeps your files, apps and settings.'),
        ('Back up first', 'Before any repair, copy your important files somewhere safe.'),
        ('Don&rsquo;t force it', 'Switching off mid-update is the last resort, not the first.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; HOW LONG TO WAIT', 'h2': 'How long to give it',
         'html': '<p>The monthly updates usually take minutes. The big yearly ones can take an hour or more, and the percentage can sit still for a long time while Windows works in the background.</p>'
                 '<ul>'
                 '<li><strong>On the blue &ldquo;Working on updates&rdquo; screen:</strong> don&rsquo;t switch off. Plug a laptop in, and give it at least an hour or two.</li>'
                 '<li><strong>In Settings, stuck at a percentage:</strong> you can keep using the PC. Give it an hour, then try the fixes below.</li>'
                 '</ul>'},
        {'eyebrow': '/02 &mdash; STUCK IN SETTINGS', 'h2': 'Stuck downloading or installing',
         'html': '<ol>'
                 '<li><strong>Restart the computer</strong> (Restart, not Shut down), then Check for updates again.</li>'
                 '<li><strong>Check the internet</strong> is working, and that you&rsquo;re not on a phone hotspot with a data limit.</li>'
                 '<li><strong>Free up space:</strong> big updates need several gigabytes. Settings, System, Storage, <strong>Cleanup recommendations</strong>.</li>'
                 '<li><strong>Pause and resume:</strong> in Settings, Windows Update, choose <strong>Pause for 1 week</strong>, then <strong>Resume updates</strong>. It often restarts a stuck download cleanly.</li>'
                 '<li><strong>Run the Windows Update troubleshooter:</strong> Settings, System, Troubleshoot, Other troubleshooters, Windows Update.</li>'
                 '<li><strong>Unplug extras</strong> such as USB drives and docks, which can block an update.</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; FAILS AGAIN AND AGAIN', 'h2': 'An update fails again and again',
         'html': '<ol>'
                 '<li><strong>Find the error code:</strong> Settings, Windows Update, <strong>Update history</strong> shows each failed update with a code such as 0x800f0922. What the common ones mean: <a href="/windows-update-error-codes/">Windows update error codes</a>.</li>'
                 '<li><strong>Back up your important files</strong> to a USB drive or OneDrive first.</li>'
                 '<li><strong>Repair Windows&rsquo; own files:</strong> right-click Start, choose <strong>Terminal (Admin)</strong> and say Yes. Run <strong>DISM /Online /Cleanup-Image /RestoreHealth</strong>, which fetches good copies of damaged Windows files from Windows Update (stay online), then <strong>sfc /scannow</strong>, which checks every Windows file and puts back any that are damaged. Each can take a while, often 10 to 30 minutes; let them finish. Microsoft suggests this order (<a href="https://support.microsoft.com/en-us/topic/use-the-system-file-checker-tool-to-repair-missing-or-corrupted-system-files-79aa86cb-ca52-166a-92a3-966e85d4094e" rel="noopener" target="_blank">Microsoft</a>). If SFC still says it &ldquo;found corrupt files but was unable to fix some of them&rdquo;, go on to the next step.</li>'
                 '<li><strong>Use Windows 11&rsquo;s own repair:</strong> Settings, System, Recovery, <strong>Fix problems using Windows Update</strong>, then <strong>Reinstall now</strong>. It reinstalls the version of Windows you already have, repairs Windows&rsquo; own files, and keeps your files, apps and settings (<a href="https://support.microsoft.com/en-us/windows/deployment/install-upgrade/fix-issues-by-reinstalling-the-current-version-of-windows" rel="noopener" target="_blank">Microsoft</a>). Keep the PC plugged in and online until it finishes. It may not appear on PCs managed by a work or school.</li>'
                 '</ol>'
                 '<p><strong>The big yearly update keeps undoing itself?</strong> If it restarts, says &ldquo;Undoing changes made to your computer&rdquo; and goes back to the desktop, or Microsoft&rsquo;s installer says &ldquo;We couldn&rsquo;t update the system reserved partition&rdquo;, the usual cause is a full start-up partition, not a broken PC. We fixed exactly that on a customer&rsquo;s Dell in October 2026 (5 KB free, 15 MB needed): <a href="/we-couldnt-update-the-system-reserved-partition/">how to check it and free the space safely</a>.</p>'
                 '<p>365 PC Manager&rsquo;s full service runs the system file check itself: SFC first, DISM when SFC finds damage it can&rsquo;t fix, then SFC again, and it says in plain words when Windows needs the repair above (<a href="/free-pc-health-check/">the app</a>). Windows&rsquo; own record of every failed update, day by day, is in <a href="/reliability-monitor/">Reliability Monitor</a>.</p>'
                 '<p>Why updates sometimes cause trouble in the first place: <a href="/why-windows-updates-break-things/">why Windows updates break things</a>.</p>'},
        # 19 Dec 2026. Source: Microsoft's Windows 11 release health page (status-windows-11-25h2, entry "December 2026 security
        # update might fail with error 0x800f081f", opened 11 Dec, "Mitigated", last updated 18 Dec 2026): KB5135566 downloads then
        # fails, sometimes at 99%; 24H2/25H2/26H2; devices that had the October preview KB5127936; now repaired automatically through
        # Windows Update; if not, Settings > System > Recovery > Fix problems using Windows Update > Reinstall now (keeps apps, files,
        # settings); permanent fix "in a future Windows update", no date. Microsoft gives NO count and NO edition split: don't add one.
        # Re-read that page before changing this section; drop "December 2026" from the H2 only once the code stops being news.
        {'eyebrow': '/04 &mdash; DECEMBER 2026: ERROR 0x800f081f', 'h2': 'Error 0x800f081f: do you really have to reinstall Windows?',
         'html': '<p>In December 2026 the news reported that Microsoft recommends reinstalling Windows 11 to fix update error <strong>0x800f081f</strong>. It sounds drastic. It isn&rsquo;t a wipe: the reinstall Microsoft means keeps your files, programs and settings, and many PCs won&rsquo;t need it at all.</p>'
                 '<p><strong>What&rsquo;s going on:</strong> on some Windows 11 PCs (versions 24H2, 25H2 and 26H2) the December 2026 security update, <strong>KB5135566</strong>, downloads and then fails with 0x800f081f, sometimes after reaching 99%. Microsoft says it happens on PCs that had the October 2026 preview update (KB5127936) installed, and that it will fix the cause in a future update, with no date given yet (<a href="https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-25h2" rel="noopener" target="_blank">Microsoft, read 19 December 2026</a>).</p>'
                 '<p><strong>In short:</strong> restart and Check for updates again first, because Microsoft now repairs affected PCs automatically. If it still fails after a day, back up, then use <strong>Reinstall now</strong> as in the section above. Don&rsquo;t use &ldquo;Reset this PC&rdquo; instead: that one removes your programs. The full steps, what to expect and what not to press are on <a href="/windows-update-error-0x800f081f/">install error 0x800f081f</a>.</p>'
                 '<p><strong>A different code?</strong> 0x80070643, 0x80070002, 0x800f0831, 0x80073712, 0x800f0922 and 0xC1900101 each mean something different: <a href="/windows-update-error-codes/">Windows update error codes, and the fix for each</a>.</p>'
                 '<p><strong>Rather not press it yourself?</strong> Reinstalling Windows is something we do every week. We make sure everything is backed up, do the repair remotely wherever you are in the UK, and check the updates go on afterwards, for a fixed &pound;60: <a href="/windows-reinstall/">Windows reinstall service</a>.</p>'},
        {'eyebrow': '/05 &mdash; STUCK ON THE BLUE SCREEN', 'h2': 'Stuck on &ldquo;Working on updates&rdquo; for hours',
         'html': '<p>Only if nothing has changed for several hours: hold the power button for about 10 seconds until the PC switches off, wait a moment, then switch it on again. Windows usually carries on, or says it couldn&rsquo;t complete the updates and undoes them, which is safe.</p>'
                 '<p>If it then won&rsquo;t start properly, see <a href="/laptop-stuck-on-logo-wont-boot/">laptop stuck on the logo and won&rsquo;t boot</a>, or ring us before trying anything else.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check the updates', 'html': '__APP_BOX_UPDATES__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra='')},
    ],
    'howToName': 'How to fix Windows Update when it is stuck',
    'howToSteps': [
        {'name': 'Give it time', 'text': 'Big updates can take an hour or more. Leave a laptop plugged in.'},
        {'name': 'Restart and check again', 'text': 'Restart the PC (Restart, not Shut down), then Check for updates.'},
        {'name': 'Free space and pause', 'text': 'Free up space in Settings, System, Storage, then pause updates for a week and resume them.'},
        {'name': 'Run the troubleshooter', 'text': 'Settings, System, Troubleshoot, Other troubleshooters, Windows Update.'},
        {'name': 'Repair system files', 'text': 'In Terminal (Admin), run DISM /Online /Cleanup-Image /RestoreHealth, then sfc /scannow, and let each finish.'},
        {'name': 'Repair Windows', 'text': 'Back up first, then Settings, System, Recovery, Fix problems using Windows Update, Reinstall now.'},
    ],
    'faqs': [
        {'q': 'How long should a Windows update take?', 'a': '<p>Monthly updates usually take minutes. The big yearly updates can take an hour or more, and the percentage can stay still for a long time.</p>'},
        {'q': 'Is it safe to switch off during an update?', 'a': '<p>Avoid it. On the &ldquo;Working on updates&rdquo; screen, wait at least an hour or two. Only if nothing changes for several hours, hold the power button to switch off; Windows usually carries on or undoes the update.</p>'},
        {'q': 'Why does Windows Update keep failing?', 'a': '<p>Common causes are too little free space, a damaged update download or Windows file, or a device or driver the update doesn&rsquo;t like. Update history shows the error code. If it&rsquo;s the big yearly update that keeps undoing itself, check the hidden start-up partition: <a href="/we-couldnt-update-the-system-reserved-partition/">we couldn&rsquo;t update the system reserved partition</a>.</p>'},
        {'q': 'What does Fix problems using Windows Update do?', 'a': '<p>It reinstalls the version of Windows 11 you already have, repairing Windows&rsquo; own files, and keeps your files, apps and settings. Back up first anyway.</p>'},
        {'q': 'Do I have to reinstall Windows to fix error 0x800f081f?', 'a': '<p>Often not. For the December 2026 update (KB5135566), Microsoft now repairs affected PCs automatically through Windows Update, so restart and check for updates again first. If it still fails, Microsoft&rsquo;s fix is Reinstall now, under Fix problems using Windows Update in Settings, System, Recovery. That reinstalls the Windows you already have and keeps your files, programs and settings. It is not a wipe.</p>'},
        {'q': 'What does error 0x800f081f mean?', 'a': '<p>Windows can&rsquo;t find files it needs to finish installing an update or a feature. In December 2026 it stops the monthly security update on some Windows 11 PCs; at other times it points to damaged Windows files, which DISM and SFC usually repair.</p>'},
        {'q': 'Can you reinstall Windows for me?', 'a': '<p>Yes. We make sure everything is backed up, reinstall Windows remotely wherever you are in the UK, and check the updates go on afterwards, for a fixed &pound;60. See our <a href="/windows-reinstall/">Windows reinstall service</a>.</p>'},
        {'q': 'What does sfc /scannow do?', 'a': '<p>System File Checker checks every Windows file against a good copy and puts back any that are damaged or missing. Run it in Terminal (Admin), after DISM /Online /Cleanup-Image /RestoreHealth. It doesn&rsquo;t touch your own files or programs.</p>'},
        {'q': 'SFC found corrupt files but was unable to fix some of them. What now?', 'a': '<p>Run <strong>DISM /Online /Cleanup-Image /RestoreHealth</strong> with the PC online, which fetches good copies from Windows Update, then <strong>sfc /scannow</strong> again. If it still can&rsquo;t fix them, Fix problems using Windows Update (Settings, System, Recovery) reinstalls Windows and keeps your files, apps and settings.</p>'},
        {'q': 'Will I lose my files?', 'a': '<p>Not from the steps on this page. Back up before any repair, just in case.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Usually, yes: with your permission we connect to your Windows PC and get the updates through while you watch.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/we-couldnt-update-the-system-reserved-partition/">the yearly update undoing itself (system reserved partition)</a>, <a href="/why-windows-updates-break-things/">why Windows updates break things</a>, <a href="/is-my-windows-still-supported/">is my Windows still supported?</a>, <a href="/secure-boot-certificates-expired/">Secure Boot certificates expired</a>, <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a>, <a href="/reliability-monitor/">Reliability Monitor</a> and <a href="/windows-11-support/">Windows 11 help</a>.</p>',
}

# ============================================================ 6. Forgot Windows password or PIN (12 Oct 2026, round 2)
# Bing: "forgot windows password" 822 a quarter (UK 49), "forgot pin windows 11" 212. Microsoft's own routes only (Microsoft
# Support, read 12 Oct 2026): "I forgot my PIN" (Microsoft accounts only; a local account signs in with its password, then
# resets the PIN in Settings); Microsoft account: "I forgot my password" or the reset page in any browser; local account: after a
# wrong password, OK > Reset password > security questions, or a password reset disk made earlier, or another administrator
# sets a new one; otherwise reset the device. Microsoft can't retrieve or get round a lost local password. No bypass tricks.
PASSWORD = {
    'slug': 'forgot-windows-password-or-pin',
    'title': 'Forgot Your Windows Password or PIN? How to Get Back In',
    'metaDesc': 'Locked out of your Windows PC? Reset a forgotten PIN or password the official way, for a Microsoft account or a local account, and avoid the scams.',
    'ogTitle': 'Forgot your Windows password or PIN? How to get back in',
    'crumbName': 'Forgot Windows Password or PIN',
    'eyebrow': '// LOCKED OUT OF WINDOWS?',
    'h1': 'Forgot your Windows <em class="grad grad--cyan">password or PIN</em>?',
    'lede': 'You&rsquo;ve forgotten the PIN or password for your Windows computer. Don&rsquo;t panic, and don&rsquo;t download anything that promises to &ldquo;crack&rdquo; it. These are Microsoft&rsquo;s own ways back in, and which one works depends on how you sign in.',
    'chips': ['Microsoft&rsquo;s own routes', 'Windows 11 and 10', 'No risky downloads'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Which account do I have?', '#s1'],
    'ctaHead': 'Still locked out?',
    'ctaSub': 'We can talk you through it on the phone, or collect the PC locally and help you back in without losing your files where that&rsquo;s possible. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Which account?', 'An email address on the sign-in screen means a Microsoft account; just a name usually means a local account.'),
        ('Forgot the PIN', 'Choose I forgot my PIN on the sign-in screen (Microsoft accounts).'),
        ('Microsoft account password', 'Choose I forgot my password, or reset it from another device on Microsoft&rsquo;s reset page.'),
        ('Local account password', 'After a wrong password, choose Reset password and answer your security questions.'),
        ('Still locked out', 'Another administrator on the PC, a password reset disk, or, last of all, resetting the PC.'),
        ('Avoid', '&ldquo;Password cracking&rdquo; downloads and cold callers offering to help: both are common scams.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHICH ACCOUNT?', 'h2': 'First, which kind of account do you have?',
         'html': '<ul>'
                 '<li><strong>A Microsoft account:</strong> the sign-in screen shows an email address under your name (often Outlook, Hotmail or Live). Most Windows 11 home PCs use one. The password is reset online.</li>'
                 '<li><strong>A local account:</strong> just a name, no email address. It only exists on this PC, so it&rsquo;s reset on the PC itself.</li>'
                 '<li><strong>A work or school PC:</strong> ask your IT department, who can reset it for you.</li>'
                 '</ul>'},
        {'eyebrow': '/02 &mdash; FORGOT THE PIN', 'h2': 'Forgot your PIN',
         'html': '<ul>'
                 '<li><strong>Microsoft account:</strong> on the sign-in screen, choose <strong>I forgot my PIN</strong>, confirm it&rsquo;s you with your Microsoft account (usually a code sent to your phone or email), then set a new PIN.</li>'
                 '<li><strong>Local account:</strong> choose <strong>Sign-in options</strong> and sign in with your password instead. Then set a new PIN in Settings, Accounts, Sign-in options.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; MICROSOFT ACCOUNT', 'h2': 'Forgot a Microsoft account password',
         'html': '<ol>'
                 '<li>On the sign-in screen, choose <strong>I forgot my password</strong>, or on another device, go to <strong>account.live.com/password/reset</strong>.</li>'
                 '<li>Confirm it&rsquo;s you with the code Microsoft sends to the phone number or email address on the account.</li>'
                 '<li>Choose a new password, then sign in to the PC with it. The PC needs to be connected to the internet the first time.</li>'
                 '</ol>'
                 '<p>No longer have that phone or email? Microsoft&rsquo;s reset page offers a recovery form that asks questions only you would know.</p>'},
        {'eyebrow': '/04 &mdash; LOCAL ACCOUNT', 'h2': 'Forgot a local account password',
         'html': '<ol>'
                 '<li><strong>Security questions:</strong> type a wrong password, choose <strong>OK</strong>, then <strong>Reset password</strong>, and answer the security questions you set up when the account was made.</li>'
                 '<li><strong>A password reset disk:</strong> if you made one on a USB stick, choose <strong>Use a password reset disk</strong> instead.</li>'
                 '<li><strong>Another administrator:</strong> if someone else has an administrator account on the PC, they can sign in and set a new password for you: Control Panel, User Accounts, Manage another account, choose your account, Change the password.</li>'
                 '</ol>'
                 '<p>Microsoft can&rsquo;t look up or get round a lost local password. If none of these work, see the next section before doing anything drastic.</p>'},
        {'eyebrow': '/05 &mdash; STILL LOCKED OUT', 'h2': 'Still locked out? The last resort',
         'html': '<p>Resetting the PC gets you back in, but it can remove your programs and, depending on the choice, your files. If the drive is encrypted, it may also ask for the BitLocker recovery key: see <a href="/computer-asking-for-bitlocker-recovery-key/">computer asking for a BitLocker recovery key</a>. Talk to us first if there are photos or documents on the PC you can&rsquo;t lose.</p>'},
        {'eyebrow': '/06 &mdash; AVOID THE SCAMS', 'h2': 'Avoid the scams',
         'html': '<ul>'
                 '<li><strong>Don&rsquo;t download &ldquo;password removal&rdquo; or &ldquo;cracking&rdquo; programs</strong> from adverts or search results: many carry malware.</li>'
                 '<li><strong>Microsoft never rings out of the blue</strong> offering to fix your PC. Hang up, and never let a caller connect to your computer: see <a href="/gave-a-scammer-remote-access/">gave a scammer remote access?</a></li>'
                 '</ul>'},
        {'eyebrow': '/07 &mdash; NEXT TIME', 'h2': 'Make it easier next time',
         'html': '<ul>'
                 '<li><strong>Microsoft account:</strong> keep your phone number and a backup email up to date in your account&rsquo;s security settings.</li>'
                 '<li><strong>Local account:</strong> make a password reset disk (Control Panel, User Accounts, Create a password reset disk) and keep the USB stick somewhere safe.</li>'
                 '<li><strong>A password manager</strong> remembers your passwords behind one you know: see <a href="/password-manager-setup/">password manager set-up</a>.</li>'
                 '</ul>'},
        {'eyebrow': '/08 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': '<p>We can&rsquo;t connect remotely to a PC nobody can sign in to, but we can talk you through these steps on the phone, or collect the PC locally and help you back in, keeping your files where that&rsquo;s possible. Ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5. For a business PC after someone has left, see <a href="/employee-left-dont-know-computer-password/">employee left and nobody knows the password</a>.</p>'},
    ],
    'howToName': 'How to get back into Windows after forgetting your password or PIN',
    'howToSteps': [
        {'name': 'Work out which account you have', 'text': 'An email address on the sign-in screen means a Microsoft account; just a name means a local account.'},
        {'name': 'Reset a forgotten PIN', 'text': 'Choose I forgot my PIN (Microsoft account), or sign in with your password and set a new PIN in Settings.'},
        {'name': 'Reset a Microsoft account password', 'text': 'Choose I forgot my password, or use account.live.com/password/reset on another device.'},
        {'name': 'Reset a local account password', 'text': 'After a wrong password, choose OK, then Reset password, and answer your security questions.'},
        {'name': 'Ask another administrator', 'text': 'Someone with an administrator account on the PC can set a new password in Control Panel, User Accounts.'},
    ],
    'faqs': [
        {'q': 'How do I get into my laptop if I forgot the password?', 'a': '<p>If it uses a Microsoft account, reset the password online and sign in with the new one. If it&rsquo;s a local account, answer your security questions after a wrong password, use a password reset disk, or ask another administrator on the PC to set a new password.</p>'},
        {'q': 'What do I do if I forgot my PIN?', 'a': '<p>Choose I forgot my PIN on the sign-in screen if you use a Microsoft account. With a local account, sign in with your password instead and set a new PIN in Settings.</p>'},
        {'q': 'Can Microsoft unlock my computer?', 'a': '<p>Microsoft can help you reset a Microsoft account password online, but it can&rsquo;t look up or get round a forgotten local account password.</p>'},
        {'q': 'Will resetting my PC delete everything?', 'a': '<p>It can remove your programs and, depending on the choice, your files. Use it as the last resort, and talk to us first if there&rsquo;s anything you can&rsquo;t lose.</p>'},
        {'q': 'Is password removal software safe?', 'a': '<p>Usually not: programs advertised to remove or crack Windows passwords often carry malware. Stick to Microsoft&rsquo;s own routes.</p>'},
        {'q': 'Can you help remotely?', 'a': '<p>Not while nobody can sign in, but we can talk you through it on the phone, or collect the PC locally and help you back in.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/password-manager-setup/">password manager set-up</a>, <a href="/computer-asking-for-bitlocker-recovery-key/">BitLocker recovery key</a>, <a href="/how-to-find-your-wifi-password/">find your Wi-Fi password</a>, <a href="/gave-a-scammer-remote-access/">gave a scammer remote access?</a> and <a href="/employee-left-dont-know-computer-password/">employee left, password unknown</a>.</p>',
}


# ============================================================ 7. We couldn't update the system reserved partition (15 Oct 2026)
# Owner, 15 Oct 2026: "do it all ... make it awesome", after we fixed this remotely on a customer's Dell Latitude 3520 the
# same day (26H2 failed with 0x80242016 and undid itself; EFI partition 96 MB with 5 KB free; removing the non-English boot
# fonts from BOTH font folders freed 25.1 MB; Windows Update then installed 26H2). Bing, 15 Jul - 12 Oct 2026: "we couldn't
# update system reserved partition" 885 (UK 71), "system reserved partition" 354, 0x800f0922 2.4K. Top 10 = Microsoft Q&A and
# partition-tool sellers pushing "extend the partition". Facts from our own runs (Judith Kent's PC, Aug 2026, and the Dell):
# Setup wants about 15 MB free there; the CJK fonts are 3-4 MB each; Dell keeps a second font set under EFI\Dell\SOS (its
# SupportAssist OS Recovery) and two BIOS recovery images of ~15 MB each. Commands are ONE LINE each with full paths and no
# variables carried between lines (15 Oct lesson: a two-line paste glued onto an unrun line deleted the English fonts too).
# Deliberately NOT told to the public: deleting the Dell BIOS images, bcdboot, resizing. Never Microsoft's `del *.*` recipe.
_PRE = ('<pre style="white-space:pre-wrap;overflow-wrap:anywhere;overflow-x:auto;padding:.9rem 1rem;border-radius:10px;background:rgba(0,0,0,.35);'
        'border:1px solid rgba(125,170,220,.22)"><code>')
RESERVED = {
    'slug': 'we-couldnt-update-the-system-reserved-partition',
    'title': 'We Couldn\'t Update the System Reserved Partition? Fix It',
    'metaDesc': '"This PC doesn\'t currently meet Windows 11 system requirements: we couldn\'t update the system reserved partition." What it really means, and the safe fix.',
    'ogTitle': 'We couldn\'t update the system reserved partition: the safe fix',
    'crumbName': 'System Reserved Partition Error',
    'eyebrow': '// WINDOWS UPDATE ERROR',
    'h1': 'We couldn&rsquo;t update the <em class="grad grad--cyan">system reserved partition</em>',
    'lede': 'The big yearly Windows update refuses to start, saying your PC &ldquo;doesn&rsquo;t currently meet Windows 11 system requirements&rdquo;, or it restarts, says it&rsquo;s undoing changes and gives up. Your PC is almost always fine. A tiny hidden partition Windows uses to start up has run out of room. Here&rsquo;s how to check, the safe way to free it, and the &ldquo;fixes&rdquo; to avoid.',
    'chips': ['Your files are safe', 'About 15 minutes', 'Fixed remotely'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Check it first', '#s3'],
    'ctaHead': 'Rather we did it?',
    'ctaSub': 'With your permission we connect to your Windows PC, free the space safely and get the update installed while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it means', 'Windows&rsquo; small start-up partition (the EFI partition) is nearly full. The update needs about 15 MB free there.'),
        ('The error codes', 'Often 0x800F0922 in Update history, or 0xC1900104 from Windows Setup.'),
        ('Is my PC too old?', 'No. On a PC that already runs Windows 11 this is the only &ldquo;requirement&rdquo; it is failing.'),
        ('What fills it', 'Start-up screen fonts in a dozen languages, and on Dell laptops a second set of fonts and two BIOS backup files.'),
        ('The safe fix', 'Remove the Chinese, Japanese and Korean start-up fonts, keep the four English ones, then run Windows Update again.'),
        ('Avoid', 'The old <code>del *.*</code> instructions, and partition tools that promise to enlarge it.'),
        ('Your files', 'Not touched. The fix only removes font files from the hidden partition.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT MEANS', 'h2': 'What the message really means',
         'html': '<p>You see it in one of two ways:</p>'
                 '<ul>'
                 '<li><strong>Windows 11 Setup or the Installation Assistant</strong> stops with &ldquo;This PC doesn&rsquo;t currently meet Windows 11 system requirements. Here&rsquo;s why: <strong>We couldn&rsquo;t update the system reserved partition.</strong>&rdquo;</li>'
                 '<li><strong>Windows Update</strong> downloads the yearly update, restarts, shows &ldquo;Undoing changes made to your computer&rdquo; and goes back to the desktop. Settings, Windows Update, Update history then lists it as <em>Failed to install</em> with an error code.</li>'
                 '</ul>'
                 '<p>Despite the wording, your PC isn&rsquo;t too old. On a modern PC the &ldquo;system reserved partition&rdquo; is the <strong>EFI system partition</strong>: a small hidden part of the drive, often only about 100 MB, that holds the files Windows needs to start. A version upgrade has to write new start-up files there and wants roughly <strong>15 MB free</strong>. When it hasn&rsquo;t got that, the upgrade either refuses to start or undoes itself after the restart.</p>'
                 '<p>Older PCs that were upgraded from Windows 10, and many laptops that came with a 100 MB partition from the factory, hit it most, and they hit it again at each yearly update.</p>'
                 '<p><strong>The error codes you may see:</strong> <strong>0x800F0922</strong> in Update history, which Microsoft says means either the PC couldn&rsquo;t reach Windows Update (a VPN can block it) or there isn&rsquo;t enough free space in the System Reserved partition (<a href="https://support.microsoft.com/en-us/windows/get-help-with-windows-upgrade-and-installation-errors-ea144c24-513d-a60e-40df-31ff78b3158a" rel="noopener" target="_blank">Microsoft</a>), and <strong>0xC1900104</strong> from Windows Setup. A yearly update that undoes itself can show a more general code too: on the Dell below it was 0x80242016. Whichever you have, the check in step 3 settles it in a minute.</p>'},
        {'eyebrow': '/02 &mdash; A REAL ONE', 'h2': 'What it looked like on a customer&rsquo;s Dell',
         'html': '<p>In October 2026 a customer&rsquo;s Dell Latitude 3520 kept failing the Windows 11 26H2 update: it restarted, undid the changes and went back to the desktop (Update history showed error 0x80242016). Running Microsoft&rsquo;s installer by hand then gave the &ldquo;couldn&rsquo;t update the system reserved partition&rdquo; message.</p>'
                 '<p>Its EFI partition was <strong>96 MB with 5 KB free</strong>. Inside: two Dell BIOS recovery files of about 15 MB each, Dell&rsquo;s own recovery tool with a full second set of start-up fonts, and Windows&rsquo; start-up fonts in a dozen languages, the Chinese, Japanese and Korean ones 3 to 4 MB each. Removing those foreign-language fonts from both font folders, and keeping the four English ones, left <strong>25 MB free</strong>. Windows Update then installed 26H2 at the next attempt, with every file and program still there. It took about fifteen minutes, done remotely.</p>'},
        {'eyebrow': '/03 &mdash; CHECK IT FIRST', 'h2': 'Check how full it is (changes nothing)',
         'html': '<p>Right-click <strong>Start</strong> and choose <strong>Terminal (Admin)</strong> (on Windows 10, <strong>Windows PowerShell (Admin)</strong>), say Yes, then paste these lines one at a time, pressing Enter after each:</p>'
                 + _PRE + 'mountvol Y: /s\nfsutil volume diskfree Y:\nGet-ChildItem Y:\\ -Recurse -Force -File | Sort-Object Length -Descending | Select-Object -First 12 FullName, Length</code></pre>'
                 '<p>The first line gives the hidden partition the letter Y: for now (if Y: is already in use, use another spare letter such as S: in every line). The second shows its size and free space: under about 15 MB free is your problem. The third lists the biggest files on it, so you can see what&rsquo;s filling it.</p>'
                 '<p>If <code>mountvol</code> gives an error instead, the PC may start the old (BIOS) way, where the partition is a visible &ldquo;System Reserved&rdquo; one instead; that&rsquo;s a job for us rather than a paste.</p>'},
        {'eyebrow': '/04 &mdash; THE SAFE FIX', 'h2': 'Free the space safely',
         'html': '<p>In the same window, paste this as <strong>one line</strong>. It removes only the foreign-language start-up fonts, from Windows&rsquo; font folder and, on a Dell, the recovery tool&rsquo;s font folder too, and keeps the four English fonts the start-up screens use:</p>'
                 + _PRE + 'Get-ChildItem \'Y:\\EFI\\Microsoft\\Boot\\Fonts\\*.ttf\',\'Y:\\EFI\\Dell\\SOS\\Fonts\\*.ttf\' -Force -ErrorAction SilentlyContinue | Where-Object { \'wgl4_boot.ttf\',\'segoe_slboot.ttf\',\'segoen_slboot.ttf\',\'segmono_boot.ttf\' -notcontains $_.Name } | Remove-Item -Force -Verbose</code></pre>'
                 '<p>Then check the space again and remove the letter:</p>'
                 + _PRE + 'fsutil volume diskfree Y:\nmountvol Y: /d</code></pre>'
                 '<ul>'
                 '<li><strong>Paste one line at a time.</strong> If a line sits unrun at the prompt when you paste the next, they join together and do something you didn&rsquo;t intend. Press Esc first to clear anything half-typed.</li>'
                 '<li><strong>Nothing else on that partition should be deleted.</strong> The fonts are only the lettering for the start-up and recovery screens; Windows keeps its own copies in C:\\Windows\\Boot\\Fonts.</li>'
                 '<li><strong>Restart, then run Windows Update again</strong> (Settings, Windows Update, Check for updates), or run the installer again. On a PC already on Windows 11 25H2, the 26H2 update is a small one that arrives through Windows Update, so you don&rsquo;t need to download Windows at all.</li>'
                 '</ul>'
                 '<p>Still under 15 MB free afterwards? Don&rsquo;t start deleting other files: on a Dell the big ones are the BIOS recovery images, and on any PC the rest are the files it needs to start. That&rsquo;s the point to ring us.</p>'},
        {'eyebrow': '/05 &mdash; WHAT NOT TO DO', 'h2': 'The &ldquo;fixes&rdquo; to avoid',
         'html': '<ul>'
                 '<li><strong>The old <code>del *.*</code> instructions.</strong> Many websites repeat an old Microsoft recipe: type <code>Y:</code>, then <code>cd EFI\\Microsoft\\Boot\\Fonts</code>, then <code>del *.*</code>. If the <code>cd</code> fails, or the window remembers a different folder on Y:, <code>del *.*</code> runs in the wrong place, and in the folder above the fonts that deletes the files your PC needs to start. It also skips hidden files, so it can free nothing while looking as though it worked. Use the full-path line above instead.</li>'
                 '<li><strong>Enlarging the partition with a partition tool.</strong> The top search results sell software that promises to make it bigger. To do it, the tool has to move your whole C: drive in a special start-up mode; if that is interrupted or goes wrong, the PC won&rsquo;t start, and nothing remote can reach it. Only ever with a full backup image first, ideally on a workbench. We do this in our workshop when a partition is genuinely too small to ever be enough.</li>'
                 '<li><strong>A clean install to &ldquo;get past it&rdquo;.</strong> It wipes your programs and settings for a problem that 15 minutes of tidying fixes.</li>'
                 '</ul>'
                 '<p>BitLocker: removing font files doesn&rsquo;t need BitLocker turning off, but before any work on the start-up side of a PC it&rsquo;s worth knowing where your recovery key is: see <a href="/computer-asking-for-bitlocker-recovery-key/">computer asking for a BitLocker recovery key</a>.</p>'},
        {'eyebrow': '/06 &mdash; WILL IT COME BACK?', 'h2': 'Will it happen again?',
         'html': '<p>It can. Yearly updates may copy the full set of fonts back, and a 100 MB partition is always tight. Check the free space again after the update has finished, and before next year&rsquo;s. Some makers&rsquo; update tools also write to this partition: on a Dell, put off installing <em>SupportAssist OS Recovery</em> updates until the Windows update is done, because that recovery tool keeps its files on the same partition.</p>'
                 '<p>If the upgrade gets past this but then only offers to keep <em>Nothing</em>, stop and don&rsquo;t continue: see <a href="/will-i-lose-files-upgrading-to-windows-11/">will I lose my files upgrading?</a> for why, and the safe way round it.</p>'},
        {'eyebrow': '/07 &mdash; THE QUICK WAY', 'h2': 'Let our app check it, and tidy it',
         'html': '<p>Version 36.4 of our free 365 PC Manager app checks this partition on its <strong>Windows Update</strong> page and says plainly when it&rsquo;s too full for the next update. Its <strong>full service</strong> now tidies it safely, taking out the start-up fonts for languages the PC doesn&rsquo;t use, and repairs damaged system files with Windows&rsquo; own tool. The Windows Update page itself only reads; the tidy happens when you run the full service.</p>__APP_BOX_UPDATES__'},
        {'eyebrow': '/08 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra=' If the partition is simply too small to ever be enough, we can collect the PC and enlarge it safely on the bench, with a full backup first.')},
    ],
    'howToName': 'How to fix "We couldn\'t update the system reserved partition"',
    'howToSteps': [
        {'name': 'Open an admin terminal', 'text': 'Right-click Start and choose Terminal (Admin), or Windows PowerShell (Admin) on Windows 10.'},
        {'name': 'Check the free space', 'text': 'Run mountvol Y: /s, then fsutil volume diskfree Y:. Under about 15 MB free is the problem.'},
        {'name': 'Remove the foreign-language start-up fonts', 'text': 'Paste the one-line command that removes every .ttf in Y:\\EFI\\Microsoft\\Boot\\Fonts (and Y:\\EFI\\Dell\\SOS\\Fonts on a Dell) except wgl4_boot, segoe_slboot, segoen_slboot and segmono_boot.'},
        {'name': 'Check again and remove the letter', 'text': 'Run fsutil volume diskfree Y: to confirm 15 MB or more is free, then mountvol Y: /d.'},
        {'name': 'Restart and update', 'text': 'Restart, then Settings, Windows Update, Check for updates, or run the installer again.'},
    ],
    'faqs': [
        {'q': 'What is the system reserved partition?', 'a': '<p>A small hidden part of the drive that holds the files Windows needs to start. On older PCs it&rsquo;s labelled &ldquo;System Reserved&rdquo;; on modern ones it&rsquo;s the EFI system partition. The error message still uses the old name.</p>'},
        {'q': 'What do 0x800F0922 and 0xC1900104 mean?', 'a': '<p>Both can mean the system reserved (EFI) partition hasn&rsquo;t enough free space for the update. 0x800F0922 can also mean the PC couldn&rsquo;t reach Windows Update, for example because a VPN is on, so switch any VPN off and check the partition&rsquo;s free space as in step 3.</p>'},
        {'q': 'Why does it say my PC doesn&rsquo;t meet the requirements?', 'a': '<p>Windows Setup lists this space check on its requirements screen. If your PC already runs Windows 11, free space on that partition is the only requirement it is failing.</p>'},
        {'q': 'Is it safe to delete the boot fonts?', 'a': '<p>The foreign-language ones, yes: they only draw the start-up and recovery screens in Chinese, Japanese and Korean, and Windows keeps its own copies on C:. Keep the four English ones so those screens still show their text.</p>'},
        {'q': 'Will I lose my files?', 'a': '<p>No. The fix only removes font files from the hidden partition, and the yearly update itself keeps your files, apps and settings.</p>'},
        {'q': 'Can I just make the partition bigger?', 'a': '<p>It can be done, but it means moving the whole C: drive in a special start-up mode, and if that fails the PC won&rsquo;t start. Only with a full backup first, ideally on a workbench.</p>'},
        {'q': 'Will it come back next year?', 'a': '<p>It can, because yearly updates may restore the fonts and a 100 MB partition is always tight. Check the free space after each big update.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Usually, yes: with your permission we connect to your Windows PC, free the space safely and get the update installed while you watch. Enlarging a partition that is simply too small is a workshop job, and we can collect.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/windows-update-stuck/">Windows Update stuck or failing</a>, <a href="/will-i-lose-files-upgrading-to-windows-11/">will I lose my files upgrading?</a>, <a href="/computer-asking-for-bitlocker-recovery-key/">computer asking for a BitLocker recovery key</a>, <a href="/secure-boot-certificates-expired/">Secure Boot certificates expired</a>, <a href="/is-my-windows-still-supported/">is my Windows still supported?</a> and <a href="/windows-11-support/">Windows 11 help</a>.</p>',
}


# ============================================================ 8-10. From the YouTube channel study (27 Oct 2026)
# Owner, 26 Oct 2026, after the channel + competitor study (memory youtube-competitor-study-2026-10-26): "build the first
# three". Each was checked against the live sitemap (790 URLs) and the nearest pages' H2s first: none had a page.
#   - Wi-Fi password: the biggest topic in the niche on YouTube (two Shorts at ~4M views each); Bing "how to find wifi
#     password" 11,327 UK / 59,648 world, 3 months to 21 Oct (seo-research/howto-batch-2026-10-21). Our own Short
#     (yt_watch.WIFI_SHORT) is filmed on the office Latitude. Steps = Microsoft Support "Find your Wi-Fi network password
#     in Windows" (KB 4023501, Windows 11 and 10 tabs), checked 27 Oct 2026; netsh is Windows' own command.
#   - Clipboard history: Bing "clipboard history" 6,696 UK / 66,594 world; the only 21 Oct how-to film with no page.
#     Facts = Microsoft Support "Clipboard in Windows" (checked 27 Oct 2026): Windows + V, Turn on, 25 items, 4 MB each,
#     text/HTML/bitmap, cleared on restart except pinned, Settings > System > Clipboard, sync tied to the account.
#   - Secure Boot certificates: new to us from the study (Zack Shutt's Short 561K in a day). Microsoft KB 5079373 (when the
#     certificates expire), KB 5068008 (FAQ), KB 5087130 (the status in Windows Security), KB 5068202 (the registry value
#     365 PC Manager's "Start-up certificates" row reads since v31), checked 27 Oct 2026: PCs keep starting and keep getting
#     normal updates; without the 2023 certificates they get no new start-up (early boot) protections; most personal PCs
#     get them automatically; some need maker firmware, perhaps only within the support period; never turn Secure Boot off;
#     only supported Windows versions get them (Windows 10 = ESU only). The last 2011 certificate (Windows Production PCA
#     2011) ran out on 19 Oct 2026, so the page speaks in the past tense.
WIFI = {
    'slug': 'how-to-find-your-wifi-password',
    'title': 'How to Find Your Wi-Fi Password on Windows 11 and 10',
    'metaDesc': 'Forgot your Wi-Fi password? If your Windows PC has joined the network before, it can show you. The steps for Windows 11 and 10, and where else to look.',
    'ogTitle': 'Forgot your Wi-Fi password? Your PC already knows it',
    'crumbName': 'Find Your Wi-Fi Password',
    'eyebrow': '// FORGOTTEN YOUR WI-FI PASSWORD?',
    'h1': 'Find your <em class="grad grad--cyan">Wi-Fi password</em> on your PC',
    'lede': 'A visitor wants your Wi-Fi, a new printer is asking for the password, and nobody can remember it. If your Windows PC has joined that network before, it already knows the password and can show you in under a minute. Nothing to download, nothing to install.',
    'chips': ['Under a minute', 'Windows 11 and 10', 'Nothing to install'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Show me the steps', '#s1'],
    'ctaHead': 'Still can&rsquo;t find it?',
    'ctaSub': 'We can find it with you remotely, connect the printer or tablet that needs it, or set a new password and reconnect everything. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Windows 11', 'Settings, Network &amp; internet, Wi-Fi, Manage known networks, your network, then Show next to Wi-Fi network password.'),
        ('Windows 10', 'Network and Sharing Center, your Wi-Fi, Wireless Properties, the Security tab, then tick Show characters.'),
        ('It works if', 'This PC has joined that network before: it remembers the password.'),
        ('No PC on it?', 'The original password is on the sticker or pull-out card on your broadband hub.'),
        ('Changed it and forgot?', 'Your broadband provider&rsquo;s app or the hub&rsquo;s own settings page can show it or set a new one.'),
        ('Keep it private', 'Anyone with the password can use your broadband, so share it with people you trust.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WINDOWS 11', 'h2': 'Windows 11: Settings shows it',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>Network &amp; internet</strong>, then <strong>Wi-Fi</strong>.</li>'
                 '<li>Choose <strong>Manage known networks</strong> and click your network&rsquo;s name. (Connected to it now? <strong>Network &amp; internet</strong>, then <strong>Properties</strong> at the top, gets you to the same place.)</li>'
                 '<li>Next to <strong>Wi-Fi network password</strong>, choose <strong>Show</strong>. There&rsquo;s the password, and a QR code a phone can scan to join without typing anything.</li>'
                 '</ol>'
                 '<p>It works for any network this PC has joined before, even one it isn&rsquo;t connected to now. No <strong>Show</strong> button? Your copy of Windows 11 is an older version: the Windows 10 steps below work on it too.</p>'
                 '<p style="margin:.2rem 0 0">__YT_WIFI__</p>'},
        {'eyebrow': '/02 &mdash; WINDOWS 10', 'h2': 'Windows 10: the Wireless Properties box',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>Network &amp; Internet</strong>, then <strong>Status</strong>, and choose <strong>Network and Sharing Center</strong>. (On Windows 11, open <strong>Control Panel</strong> from the Start menu, then <strong>Network and Internet</strong>, then <strong>Network and Sharing Center</strong>.)</li>'
                 '<li>Next to <strong>Connections</strong>, click your Wi-Fi network&rsquo;s name.</li>'
                 '<li>In the Wi-Fi Status box, choose <strong>Wireless Properties</strong>.</li>'
                 '<li>On the <strong>Security</strong> tab, tick <strong>Show characters</strong>. The password appears in the <strong>Network security key</strong> box.</li>'
                 '</ol>'
                 '<p>This way shows the network you&rsquo;re connected to now. If Windows asks for an administrator&rsquo;s password, sign in as the PC&rsquo;s main user, or ask whoever set the PC up.</p>'},
        {'eyebrow': '/03 &mdash; NO PC ON IT?', 'h2': 'No computer on that network? Look on the hub',
         'html': '<ul>'
                 '<li><strong>The sticker or card on your broadband hub.</strong> BT, Sky, Virgin Media, EE, TalkTalk and most other providers print the Wi-Fi name and password on a sticker on the back or underneath, or on a card that pulls out. It&rsquo;s the password the hub came with.</li>'
                 '<li><strong>A phone that&rsquo;s already connected.</strong> On most Android phones, open the Wi-Fi settings, tap the network you&rsquo;re on and choose <strong>Share</strong>: it shows a QR code another phone can scan, and many show the password underneath.</li>'
                 '<li><strong>Your broadband provider&rsquo;s app,</strong> or the hub&rsquo;s own settings page, can usually show the password or let you set a new one.</li>'
                 '</ul>'
                 '<p>Changed the password since, so the sticker no longer works? Any PC that has joined since the change has the new one: use the steps above on that PC.</p>'},
        {'eyebrow': '/04 &mdash; SHARE IT SAFELY', 'h2': 'Sharing it with visitors, safely',
         'html': '<ul>'
                 '<li><strong>Use the QR code.</strong> The one Windows 11 shows beside the password lets a visitor&rsquo;s phone join by pointing its camera at your screen, so you don&rsquo;t have to read the password out.</li>'
                 '<li><strong>Print a card</strong> for the spare room or the fridge: our free <a href="/wifi-qr-code-generator/">Wi-Fi QR code maker</a> makes one in your browser.</li>'
                 '<li><strong>Keep it to people you trust.</strong> Anyone with the password can use your broadband. Don&rsquo;t post it, or a photo of the sticker, online.</li>'
                 '<li><strong>Given it to someone you&rsquo;d rather hadn&rsquo;t got it?</strong> Set a new one in your provider&rsquo;s app or the hub&rsquo;s settings. Every device then needs the new one, printers included: see <a href="/printer-stopped-working-after-changing-wifi-password/">printer stopped working after changing the Wi-Fi password</a>.</li>'
                 '</ul>'
                 '__APP_BOX_WIFICARD__'},
        {'eyebrow': '/05 &mdash; STILL WON&rsquo;T CONNECT?', 'h2': 'Right password, but it still won&rsquo;t connect?',
         'html': '<ul>'
                 '<li><strong>A printer says the password is wrong</strong> when it isn&rsquo;t: usually the hub&rsquo;s newer security setting. See <a href="/printer-says-wifi-password-incorrect/">printer says the Wi-Fi password is incorrect</a>, and on an EE hub <a href="/printer-wont-connect-to-ee-smart-hub/">the Compatible Wi-Fi fix</a>.</li>'
                 '<li><strong>Capital letters count,</strong> and 0 and O, or 1 and l, are easy to mix up on a sticker. The QR code avoids that.</li>'
                 '<li><strong>It connects, then keeps dropping:</strong> see <a href="/wifi-keeps-dropping/">Wi-Fi keeps dropping</a>.</li>'
                 '<li><strong>A work laptop</strong> may hide the password, or sign in a different way: ask your IT department.</li>'
                 '</ul>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We can find the password with you, connect the printer, tablet or smart TV that needs it, or set a new password and reconnect everything. For Wi-Fi that doesn&rsquo;t reach every room, see <a href="/wifi-support/">Wi-Fi help</a>.')},
    ],
    'howToName': 'How to find your Wi-Fi password on a Windows PC',
    'howToSteps': [
        {'name': 'Windows 11: show it in Settings', 'text': 'Open Settings, Network &amp; internet, Wi-Fi, Manage known networks, click your network, then choose Show next to Wi-Fi network password.'},
        {'name': 'Windows 10, or no Show button', 'text': 'Open Network and Sharing Center, click your Wi-Fi, choose Wireless Properties, then on the Security tab tick Show characters.'},
        {'name': 'Look on the broadband hub', 'text': 'The original password is printed on the sticker or pull-out card on the back or underneath.'},
        {'name': 'Ask a connected phone or the provider&rsquo;s app', 'text': 'An Android phone on the network can share it as a QR code; your provider&rsquo;s app can usually show it or set a new one.'},
    ],
    'faqs': [
        {'q': 'How do I find my Wi-Fi password on my laptop?', 'a': '<p>On Windows 11, open Settings, Network &amp; internet, Wi-Fi, Manage known networks, click the network and choose Show next to Wi-Fi network password. On Windows 10, use Network and Sharing Center, Wireless Properties, Security, Show characters.</p>'},
        {'q': 'Can I see the password for a network I&rsquo;m not connected to?', 'a': '<p>Yes, if the PC has joined it before. On Windows 11, Manage known networks lists every saved network. On Windows 10, open Command Prompt and type <code>netsh wlan show profile name="Your network name" key=clear</code>: the password is next to Key Content. <code>netsh wlan show profiles</code> lists the saved names.</p>'},
        {'q': 'Where is the Wi-Fi password on my router?', 'a': '<p>On most UK broadband hubs it&rsquo;s on a sticker on the back or underneath, or a card that pulls out, often labelled Wireless key, Wi-Fi password or Network key. That&rsquo;s the original one: if it has been changed since, the PC that has joined since knows the new one.</p>'},
        {'q': 'Is it safe to show my Wi-Fi password?', 'a': '<p>On your own screen, yes. Just don&rsquo;t post it online or leave the QR code where strangers can scan it: anyone with the password can use your broadband.</p>'},
        {'q': 'Why can&rsquo;t I see a Show button?', 'a': '<p>Older versions of Windows 11 don&rsquo;t have it in Settings. Use the Network and Sharing Center route instead: it works on Windows 11 too, from Control Panel.</p>'},
        {'q': 'Can you help remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC, find the password with you and connect whatever needs it. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/wifi-qr-code-generator/">Wi-Fi QR code maker</a>, <a href="/printer-says-wifi-password-incorrect/">printer says the Wi-Fi password is incorrect</a>, <a href="/printer-stopped-working-after-changing-wifi-password/">printer stopped after changing the Wi-Fi password</a>, <a href="/wifi-signal-test/">Wi-Fi signal test</a> and <a href="/wifi-troubleshooting/">Wi-Fi troubleshooting</a>.</p>',
}

CLIPBOARD = {
    'slug': 'clipboard-history-windows',
    'title': 'Clipboard History in Windows 11 and 10 (Windows + V)',
    'metaDesc': 'Copied something, then lost it? Windows can remember the last 25 things you copy. Turn on clipboard history with Windows + V, paste from it, pin and clear.',
    'ogTitle': 'Clipboard history: Windows can remember everything you copy',
    'crumbName': 'Clipboard History',
    'eyebrow': '// COPIED SOMETHING, THEN LOST IT?',
    'h1': 'Windows can remember <em class="grad grad--cyan">everything you copy</em>',
    'lede': 'You copied a phone number, then copied something else, and the number&rsquo;s gone. Normally the clipboard holds one thing at a time, but Windows has a clipboard history that keeps the last 25. It&rsquo;s built in and free: you just switch it on once.',
    'chips': ['Built into Windows', 'Windows 11 and 10', 'Two keys: Windows + V'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Turn it on', '#s1'],
    'ctaHead': 'Want a hand with it?',
    'ctaSub': 'We can set it up with you remotely, along with the other shortcuts that save time every day. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Open it', 'Press the Windows key and V together.'),
        ('First time', 'Choose Turn on. It remembers what you copy from then on.'),
        ('Paste from it', 'Windows + V instead of Ctrl + V, then click the one you want.'),
        ('How much', 'The last 25 things you copied: text, pictures and bits of web pages, up to 4 MB each.'),
        ('Keep something', 'Pin it. Pinned items stay after a restart; the rest clear.'),
        ('Clear it', 'Clear all at the top of the list, or Settings, System, Clipboard, Clear.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; TURN IT ON', 'h2': 'Turn clipboard history on',
         'html': '<ol>'
                 '<li>Press the <strong>Windows key</strong> and <strong>V</strong> together.</li>'
                 '<li>The first time, it says clipboard history is off: choose <strong>Turn on</strong>.</li>'
                 '</ol>'
                 '<p>That&rsquo;s it. From now on Windows remembers what you copy, though it can&rsquo;t bring back anything copied before you switched it on. The same switch is in <strong>Settings</strong>, <strong>System</strong>, <strong>Clipboard</strong>, as <strong>Clipboard history</strong>.</p>'},
        {'eyebrow': '/02 &mdash; USE IT', 'h2': 'Paste anything you copied earlier',
         'html': '<ol>'
                 '<li>Copy things as normal, with <strong>Ctrl + C</strong>, or right-click and <strong>Copy</strong>.</li>'
                 '<li>When you want to paste, press <strong>Windows + V</strong> instead of Ctrl + V.</li>'
                 '<li>Everything you&rsquo;ve copied is listed, newest at the top. Click the one you want and it goes in where your cursor is.</li>'
                 '</ol>'
                 '<p>It works in almost every program: emails, letters, web forms, even the search box. Ctrl + V still pastes the last thing you copied, as it always has.</p>'},
        {'eyebrow': '/03 &mdash; PIN AND CLEAR', 'h2': 'Pin what you use often, clear the rest',
         'html': '<ul>'
                 '<li><strong>Pin it.</strong> Press Windows + V, point at an item and choose the <strong>pin</strong> (on some versions it&rsquo;s under the <strong>&hellip;</strong> button). Pinned items stay even after you restart, so your address or a reference number is always two keys away.</li>'
                 '<li><strong>Delete one item:</strong> choose the <strong>&hellip;</strong> button next to it, then <strong>Delete</strong>.</li>'
                 '<li><strong>Clear the lot:</strong> choose <strong>Clear all</strong> at the top of the list. Your pinned items stay.</li>'
                 '<li><strong>A restart clears it too,</strong> apart from pinned items. It holds the last 25 things; older ones drop off as you copy more.</li>'
                 '</ul>'},
        {'eyebrow': '/04 &mdash; PRIVACY', 'h2': 'Passwords, bank details and shared PCs',
         'html': '<ul>'
                 '<li><strong>Everything you copy goes in the list,</strong> including a password or card number, until you restart, clear it or it drops off the end. On a PC other people use, press Windows + V afterwards and delete it.</li>'
                 '<li><strong>Many password managers</strong> keep the passwords they copy out of the history, and our free <a href="/free-pc-health-check/">365 PC Manager</a> app does the same with the passwords it makes.</li>'
                 '<li><strong>Syncing to your other PCs is off unless you turn it on.</strong> <strong>Clipboard history across your devices</strong> in Settings, System, Clipboard sends what you copy to your other Windows PCs signed in to the same Microsoft account. Leave it off unless you need it.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; NOT WORKING?', 'h2': 'Windows + V does nothing?',
         'html': '<ul>'
                 '<li><strong>Check it&rsquo;s switched on:</strong> Settings, System, Clipboard, Clipboard history.</li>'
                 '<li><strong>A work or school PC</strong> may have it switched off by the IT department, with the setting greyed out. Ask them.</li>'
                 '<li><strong>The Windows key does nothing at all?</strong> Some keyboards, gaming ones especially, have a switch that turns it off. Check the keyboard for a lock key.</li>'
                 '<li><strong>The item isn&rsquo;t in the list:</strong> things copied before you turned it on, items over 4 MB and files copied in File Explorer don&rsquo;t appear.</li>'
                 '</ul>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We can switch on clipboard history and the other time-savers, such as <a href="/how-to-take-a-screenshot/">screenshots</a> and <a href="/how-to-set-up-a-second-monitor/">two windows side by side</a>, and show you how they work.')},
    ],
    'howToName': 'How to use clipboard history in Windows',
    'howToSteps': [
        {'name': 'Open clipboard history', 'text': 'Press the Windows key and V together.'},
        {'name': 'Turn it on', 'text': 'The first time, choose Turn on. Windows remembers what you copy from then on.'},
        {'name': 'Copy as normal', 'text': 'Copy things with Ctrl + C, or right-click and Copy.'},
        {'name': 'Paste from the list', 'text': 'Press Windows + V instead of Ctrl + V, and click the item you want.'},
        {'name': 'Pin or clear', 'text': 'Pin things you use often; choose Clear all to wipe the rest.'},
    ],
    'faqs': [
        {'q': 'How do I see my clipboard history?', 'a': '<p>Press the Windows key and V together. If it says clipboard history is off, choose Turn on: it lists what you copy from then on.</p>'},
        {'q': 'Can I get back something I copied yesterday?', 'a': '<p>Only if clipboard history was already on and the PC hasn&rsquo;t restarted since, or you pinned it. A restart clears everything except pinned items.</p>'},
        {'q': 'How many things does clipboard history keep?', 'a': '<p>The last 25 things you copied, each up to 4 MB: text, pictures and bits of web pages. Older ones drop off as you copy more, unless they&rsquo;re pinned.</p>'},
        {'q': 'Does clipboard history work on Windows 10?', 'a': '<p>Yes. Windows + V works the same way on an up-to-date Windows 10 PC.</p>'},
        {'q': 'Is clipboard history safe?', 'a': '<p>It stays on your PC unless you turn on syncing. Anything sensitive you copy sits in the list until you delete it, clear it or restart, so clear it on a shared PC.</p>'},
        {'q': 'Where is the clipboard in Windows 11?', 'a': '<p>There&rsquo;s no folder for it: press Windows + V to see it, and Settings, System, Clipboard for its settings.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-take-a-screenshot/">how to take a screenshot</a>, <a href="/how-to-set-up-a-second-monitor/">two windows side by side</a>, <a href="/keyboard-test/">keyboard test</a>, <a href="/password-manager-setup/">password manager set-up</a> and <a href="/windows-11-course-for-beginners/">Windows 11 for beginners</a>.</p>',
}

SECBOOT = {
    'slug': 'secure-boot-certificates-expired',
    'title': 'Secure Boot Certificates Expired? What It Means for Your PC',
    'metaDesc': 'Microsoft replaced the 2011 Secure Boot certificates in 2026. Your PC still starts, but needs the new ones for future protection. Check yours in a minute.',
    'ogTitle': 'Secure Boot certificates expired: is my PC still safe?',
    'crumbName': 'Secure Boot Certificates Expired',
    'eyebrow': '// SECURE BOOT CERTIFICATES',
    'h1': 'Secure Boot certificates <em class="grad grad--cyan">expired</em>: is my PC still safe?',
    'lede': 'You&rsquo;ve seen a headline, a message in Windows Security, or a caller telling you your PC&rsquo;s security certificates have expired. Here&rsquo;s the calm version: your PC still starts and still gets Windows updates. What it needs is Microsoft&rsquo;s new certificates, and most PCs get them by themselves. You can check yours in a minute.',
    'chips': ['Your PC still starts', 'Check in a minute', 'Windows 11 and 10'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Check my PC', '#s2'],
    'ctaHead': 'Want us to check it?',
    'ctaSub': 'With your permission we connect to your Windows PC, check Secure Boot and the certificates, install what Windows has waiting, and tell you plainly if it needs a BIOS update from the maker. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What expired', 'Microsoft&rsquo;s 2011 Secure Boot certificates: the first in June 2026, the last in October 2026.'),
        ('Does my PC still start?', 'Yes. It keeps starting, and keeps getting its normal Windows updates.'),
        ('What a PC without the new ones misses', 'Future security fixes for the start-up process, the part that stops hidden malware loading before Windows.'),
        ('How to check', 'Windows Security, Device security, Secure Boot. Fully updated is what you want.'),
        ('Most PCs', 'Get the new 2023 certificates by themselves through Windows Update. Some also need a BIOS update from the maker.'),
        ('Never', 'Turn Secure Boot off to get round it, or let a caller &ldquo;fix&rdquo; it for you.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT HAPPENED', 'h2': 'What actually expired, in plain English',
         'html': '<p>When a Windows PC switches on, <strong>Secure Boot</strong> checks that the first programs to load, before Windows itself, are genuine and haven&rsquo;t been tampered with. It does that with digital certificates from Microsoft, kept in the PC&rsquo;s own start-up software (the UEFI firmware).</p>'
                 '<p>The certificates in most PCs date from 2011, and they ran out during 2026: the first in June, and the one that checks Windows&rsquo; own start-up files in October. Microsoft made new 2023 certificates to replace them, and has been sending them out through Windows Update since 2025.</p>'
                 '<p><strong>A PC without the new ones still starts and still gets its normal Windows updates.</strong> What it can&rsquo;t get any more is new security fixes for the start-up process itself, so over time it&rsquo;s less protected against the rare kind of malware that hides there.</p>'},
        {'eyebrow': '/02 &mdash; CHECK YOURS', 'h2': 'Check yours in a minute',
         'html': '<ol>'
                 '<li>Click Start, type <strong>Windows Security</strong> and open it.</li>'
                 '<li>Choose <strong>Device security</strong>, then <strong>Secure Boot</strong>.</li>'
                 '<li>Read what it says:'
                 '<ul>'
                 '<li><strong>Fully updated</strong>, with a green tick: nothing to do.</li>'
                 '<li><strong>Not yet updated:</strong> the update should arrive by itself. Keep the PC online, install the latest Windows updates and restart when asked: see <a href="#s3">below</a>.</li>'
                 '<li><strong>A yellow warning:</strong> something on the PC, often its firmware, is holding the update up: see <a href="#s4">when the PC maker needs to help</a>.</li>'
                 '<li><strong>Requires action</strong>, in red: as it stands, the PC can no longer get start-up security updates. Microsoft&rsquo;s guidance is at aka.ms/getsecureboot, or ring us.</li>'
                 '</ul></li>'
                 '</ol>'
                 '<p>The free <a href="/free-pc-health-check/">365 PC Manager</a> app shows the same thing in plain words on its <strong>This PC</strong> page, as <strong>Start-up certificates</strong>. No Secure Boot section at all, or it says Secure Boot is off? See <a href="#s5">Windows 10, and PCs with Secure Boot off</a>.</p>'},
        {'eyebrow': '/03 &mdash; NOT YET UPDATED', 'h2': '&ldquo;Not yet updated&rdquo;? Let Windows Update finish',
         'html': '<ul>'
                 '<li><strong>Install every update:</strong> Settings, Windows Update, Check for updates. Install what&rsquo;s offered, including anything waiting for a restart.</li>'
                 '<li><strong>Restart, then check again.</strong> Part of the change happens during a restart, so it can take more than one.</li>'
                 '<li><strong>Give it time.</strong> Microsoft is sending the certificates out in stages, so a fully up-to-date PC may say Not yet updated for a while.</li>'
                 '<li><strong>Leave Secure Boot on.</strong> Microsoft is clear that switching it off to get round this weakens the PC&rsquo;s protection.</li>'
                 '</ul>'
                 '<p>Updates failing or stuck? See <a href="/windows-update-stuck/">Windows Update stuck or failing</a>.</p>'},
        {'eyebrow': '/04 &mdash; THE PC MAKER', 'h2': 'When the PC maker needs to help',
         'html': '<p>On some PCs the new certificates also need an update to the PC&rsquo;s own start-up software (the BIOS or UEFI firmware) from its maker. Dell, HP, Lenovo, ASUS and the other big makers have published pages listing which models need one.</p>'
                 '<ul>'
                 '<li><strong>Use the maker&rsquo;s own update app</strong>, such as Dell SupportAssist, HP Support Assistant or Lenovo Vantage, or its support website with your model or service tag.</li>'
                 '<li><strong>Have your BitLocker recovery key to hand</strong> before a BIOS update: some PCs ask for it on the next start. See <a href="/computer-asking-for-bitlocker-recovery-key/">computer asking for a BitLocker recovery key</a>.</li>'
                 '<li><strong>Plug a laptop in</strong> first, and don&rsquo;t switch off while a BIOS update runs.</li>'
                 '<li><strong>Older PCs:</strong> Microsoft notes that makers may only offer firmware updates for models still in their support period. If yours isn&rsquo;t offered one, it keeps working; it just won&rsquo;t get new start-up protections. That&rsquo;s worth weighing up next time you think about <a href="/worth-repairing-old-laptop/">repairing or replacing it</a>.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; WINDOWS 10 AND SECURE BOOT OFF', 'h2': 'Windows 10, and PCs with Secure Boot off',
         'html': '<ul>'
                 '<li><strong>Windows 10:</strong> Microsoft only sends the new certificates to versions of Windows it still supports, so a Windows 10 PC gets them while it&rsquo;s enrolled in Extended Security Updates: see <a href="/windows-10-esu-free-enrolment-help/">Windows 10 ESU help</a>. Not enrolled? It won&rsquo;t get them, and it&rsquo;s missing far more important security fixes as well: see <a href="/is-my-windows-still-supported/">is my Windows still supported?</a> or ask about <a href="/windows-11-upgrade-service/">moving it to Windows 11</a>.</li>'
                 '<li><strong>Secure Boot off, or an older PC without it:</strong> the certificates don&rsquo;t come into it, and nothing changed for that PC in 2026. Secure Boot is worth having on, and Windows 11 expects it. Switching it on is a setting in the PC&rsquo;s start-up software that&rsquo;s best done with care: we can check whether yours can.</li>'
                 '</ul>'},
        {'eyebrow': '/06 &mdash; AVOID THE SCAMS', 'h2': 'Calls and pop-ups about &ldquo;expired certificates&rdquo;',
         'html': '<p>Scammers love a news story. Microsoft, your broadband provider and your bank will never ring you, or put up a pop-up with a phone number, to say your PC&rsquo;s certificates have expired. The real update comes through Windows Update, free, and nobody needs to connect to your computer for it.</p>'
                 '<ul>'
                 '<li><strong>Someone rings about it?</strong> Hang up. If you&rsquo;ve already let them connect, see <a href="/gave-a-scammer-remote-access/">gave a scammer remote access?</a></li>'
                 '<li><strong>A pop-up with a number to call</strong> is a scam: close the browser and don&rsquo;t ring it. See <a href="/scam-pop-up-help-poole/">scam pop-up help</a>.</li>'
                 '</ul>'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' Not sure what yours says, stuck on Not yet updated, or showing a warning? We check Secure Boot and the certificates, install what Windows has waiting, and tell you plainly whether the PC needs a BIOS update from its maker.')},
    ],
    'howToName': 'How to check your PC has Microsoft&rsquo;s new Secure Boot certificates',
    'howToSteps': [
        {'name': 'Open Windows Security', 'text': 'Click Start, type Windows Security and open it.'},
        {'name': 'Check the Secure Boot status', 'text': 'Choose Device security, then Secure Boot. Fully updated means it already has the new certificates.'},
        {'name': 'Install updates and restart', 'text': 'Settings, Windows Update, Check for updates: install everything, and restart when asked.'},
        {'name': 'Check for a BIOS update', 'text': 'Use the PC maker&rsquo;s update app or support website. Have your BitLocker recovery key to hand first.'},
        {'name': 'On Windows 10', 'text': 'Enrol in Extended Security Updates, or move the PC to Windows 11: unsupported Windows doesn&rsquo;t get the certificates.'},
    ],
    'faqs': [
        {'q': 'Will my PC stop working because the Secure Boot certificates expired?', 'a': '<p>No. Microsoft says a PC without the new certificates still starts and runs normally, and standard Windows updates keep installing. It just can&rsquo;t receive new security fixes for the start-up process.</p>'},
        {'q': 'How do I know if my PC has the new certificates?', 'a': '<p>Open Windows Security, then Device security, then Secure Boot. Fully updated means it has them. The free 365 PC Manager app shows the same on its This PC page.</p>'},
        {'q': 'Do I need to do anything?', 'a': '<p>Usually not: most home PCs get the new certificates automatically through Windows Update. Install your updates and restart when asked. If Windows Security shows a warning, the PC may need a BIOS update from its maker.</p>'},
        {'q': 'Should I turn Secure Boot off?', 'a': '<p>No. Microsoft advises against switching Secure Boot off to get round the change: it weakens protection against malware that loads before Windows.</p>'},
        {'q': 'Does this affect Windows 10?', 'a': '<p>Windows 10 PCs get the new certificates only while they&rsquo;re enrolled in Extended Security Updates, because Microsoft only sends them to supported versions of Windows.</p>'},
        {'q': 'Someone rang to say my certificates have expired. Is it real?', 'a': '<p>No, it&rsquo;s a scam. The real update comes through Windows Update and nobody needs to connect to your PC. Hang up, and never let a cold caller connect to your computer.</p>'},
        {'q': 'What are the new certificates called?', 'a': '<p>They&rsquo;re the 2023 certificates, such as Windows UEFI CA 2023, which replaces the Microsoft Windows Production PCA 2011 certificate and the other 2011 ones.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/computer-asking-for-bitlocker-recovery-key/">BitLocker recovery key</a>, <a href="/is-my-windows-still-supported/">is my Windows still supported?</a>, <a href="/windows-10-end-of-life/">Windows 10 end of life</a>, <a href="/windows-update-stuck/">Windows Update stuck</a> and <a href="/computer-spec-checker/">free PC spec checker</a>.</p>',
}


# ============================================================ 11-12. From the Bing read (27 Oct 2026)
# Owner, 27 Oct 2026: "build all of them" (seo-research/site-optimise-2026-10-27/FINDINGS.md, proposals 2 and 5).
#   - Phone Link: Bing UK "phone link" 17,663 in 3 months to 24 Oct (217K world); the biggest Windows how-to in the niche on
#     YouTube (Microsoft Helps' Phone Link video 837K). Nothing on the site mentioned it. ANDROID ONLY (we give no Apple
#     help). Facts = Microsoft Support, checked 27 Oct 2026: "Phone Link requirements and setup" (Windows 10 October 2022
#     update or later, or Windows 11; Android 10 or later; same Wi-Fi; aka.ms/yourpc; same Microsoft account; QR code or
#     Pair manually), "Introducing Microsoft Phone Link and Link to Windows" (Link to Windows preinstalled on select
#     Samsung, HONOR, Surface Duo and OPPO phones; on Samsung it's in Quick Settings), "Manage mobile devices in Windows"
#     (Settings > Bluetooth & devices > Mobile devices > Add device; Show mobile device in File Explorer, Use as a connected
#     camera), "Troubleshooting photos in the Phone Link" (the 2,000 newest from Camera Roll and Screenshots, no videos) and
#     "Import photos and videos from phone to PC" (USB cable + the Photos app's Import).
#   - ntlworld / Blueyonder: Bing UK "ntlworld email login" ~9.7K + "ntlworld.com email login" 1.5K + "ntlworld email sign
#     in" 1.1K + "blueyonder email" 2,234, nearly all UK; Copilot cites us for "ntlworld email not working" (~82). The
#     Junara page covers the DECISION (owner, 27 Oct: leave that page alone); this one is the log-in / not-working page and
#     links to it. Facts = memory virgin-media-app-password (Virgin's manage-email-settings + email-service-change pages,
#     read 25-26 Sep 2026; Virgin Media O2 newsroom 9 Sep 2026): the four domains share Virgin Media Mail; webmail at
#     mail.virginmedia.com with the normal password; Outlook / phones need the app password from My Virgin Media (a new one
#     stops the old); IMAP imap.virginmedia.com 993 SSL, SMTP smtp.virginmedia.com 465 SSL, full address as user name; the
#     Junara date at least 45 days after Virgin's first email, then suspended (old mail still viewable), 120 days to
#     reactivate, then deleted; former customers go straight onto a paid plan; Virgin's emails have no sign-up link.
PHONELINK = {
    'slug': 'phone-link-android',
    'title': 'Phone Link: Connect Your Android Phone to Windows',
    'metaDesc': "Set up Phone Link to get your Android phone's photos, texts, calls and notifications on your Windows PC. Free, built into Windows, step by step.",
    'ogTitle': 'Phone Link: your Android phone on your Windows PC',
    'crumbName': 'Phone Link for Android',
    'eyebrow': '// YOUR PHONE, ON YOUR PC',
    'h1': 'Connect your Android phone with <em class="grad grad--cyan">Phone Link</em>',
    'lede': 'Your photos are on your phone, the texts keep pinging, and you&rsquo;re sat at the computer. Phone Link is Microsoft&rsquo;s free app, already on your Windows PC, that puts your Android phone&rsquo;s photos, texts, calls and notifications on the PC screen. Here&rsquo;s how to set it up and get your photos across.',
    'chips': ['Free, built into Windows', 'Android phones', 'About 5 minutes'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Set it up', '#s2'],
    'ctaHead': 'Rather we set it up with you?',
    'ctaSub': 'We do the PC side remotely while you hold the phone, and show you where your photos land. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'Microsoft&rsquo;s free app for linking an Android phone to a Windows PC: photos, texts, calls and notifications on the PC.'),
        ('You need', 'Windows 11, or Windows 10 with the October 2022 update or later; Android 10 or later; both on the same Wi-Fi.'),
        ('On the PC', 'Phone Link is already there: type <strong>Phone Link</strong> in the Start menu.'),
        ('On the phone', 'The <strong>Link to Windows</strong> app: already on many Samsung phones, otherwise free from Google Play.'),
        ('Photos', 'The newest 2,000 photos and screenshots. Videos and older photos go across with a USB cable.'),
        ('Changed your mind?', 'Remove the phone in Phone Link&rsquo;s settings and the link stops.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT DOES', 'h2': 'What Phone Link does',
         'html': '<ul>'
                 '<li><strong>Photos:</strong> the newest photos and screenshots from your phone, on the PC, ready to drag into a folder, an email or a document. No cable.</li>'
                 '<li><strong>Messages:</strong> read and reply to your phone&rsquo;s text messages with the PC&rsquo;s keyboard.</li>'
                 '<li><strong>Calls:</strong> make and answer phone calls through the PC&rsquo;s speakers and microphone (the PC needs Bluetooth).</li>'
                 '<li><strong>Notifications:</strong> your phone&rsquo;s alerts pop up on the PC, so the phone can stay in your bag.</li>'
                 '</ul>'
                 '<p>Some Samsung, HONOR and OPPO phones get extras, such as opening the phone&rsquo;s apps on the PC. The phone does the calling and texting, on your own phone plan, as it always does: the PC just shows it.</p>'},
        {'eyebrow': '/02 &mdash; SET IT UP', 'h2': 'Set up Phone Link, step by step',
         'html': '<p>Have the phone unlocked and on the same Wi-Fi as the PC, and know your Microsoft account password (the one you sign in to Windows or Outlook.com with).</p>'
                 '<ol>'
                 '<li><strong>On the PC:</strong> open the Start menu, type <strong>Phone Link</strong> and open it. Choose <strong>Android</strong> and sign in with your Microsoft account if it asks.</li>'
                 '<li><strong>On the phone:</strong> open the web browser and go to <strong>aka.ms/yourpc</strong>. It opens the <strong>Link to Windows</strong> app, or takes you to Google Play to get it free. On a Samsung phone it&rsquo;s often there already: swipe down from the top of the screen and look for <strong>Link to Windows</strong> in Quick Settings.</li>'
                 '<li>In Link to Windows, sign in with the <strong>same Microsoft account</strong> as the PC.</li>'
                 '<li><strong>On the PC,</strong> choose to pair with a <strong>QR code</strong>. Scan the code on the PC screen with the camera inside the Link to Windows app. (No camera handy? Choose <strong>Pair manually</strong> instead.)</li>'
                 '<li>The phone asks for permissions, such as photos and messages. Allow the ones for what you want on the PC: that&rsquo;s what lets them appear.</li>'
                 '<li>Press <strong>Done</strong> on the phone and go back to the PC. Your phone&rsquo;s name appears at the top of Phone Link.</li>'
                 '</ol>'
                 '<p><strong>Windows 11 shortcut:</strong> Settings, <strong>Bluetooth &amp; devices</strong>, <strong>Mobile devices</strong>, then <strong>Add device</strong> shows the QR code too. That route can also show the phone in File Explorer and use its camera as a webcam, under <strong>Manage devices</strong>.</p>'},
        {'eyebrow': '/03 &mdash; YOUR PHOTOS', 'h2': 'Get your phone&rsquo;s photos onto your PC',
         'html': '<ol>'
                 '<li>In Phone Link, choose <strong>Photos</strong> at the top.</li>'
                 '<li>Drag a photo onto the desktop or into a folder, or right-click it and choose <strong>Save as</strong>. Hold Ctrl to pick several.</li>'
                 '</ol>'
                 '<p>Phone Link shows the <strong>2,000 newest</strong> photos and screenshots from the phone&rsquo;s camera and Screenshots folders. It doesn&rsquo;t bring videos across. For videos, older photos or the whole lot at once, use the cable:</p>'
                 '<ol>'
                 '<li>Plug the phone into the PC with its charging cable (one that carries data, not a charge-only one).</li>'
                 '<li>Unlock the phone, tap the <strong>USB</strong> notification and choose <strong>File transfer</strong> (sometimes <strong>Transfer files</strong>).</li>'
                 '<li>On the PC, open the <strong>Photos</strong> app and choose <strong>Import</strong>, then your phone. Pick the photos and videos and import them.</li>'
                 '</ol>'
                 '<p>Then keep a second copy: a PC that holds the only copy of your photos is one fault away from losing them. See <a href="/how-to-back-up-your-photos/">how to back up your photos</a>.</p>'},
        {'eyebrow': '/04 &mdash; WON&rsquo;T CONNECT?', 'h2': 'Phone Link won&rsquo;t connect, or keeps dropping?',
         'html': '<ul>'
                 '<li><strong>Same Wi-Fi.</strong> Both need to be on the same network. A phone that has slipped onto mobile data, or the guest Wi-Fi, can&rsquo;t see the PC.</li>'
                 '<li><strong>Same Microsoft account</strong> on the phone&rsquo;s Link to Windows app and in Phone Link on the PC.</li>'
                 '<li><strong>Battery saving.</strong> Many phones stop apps in the background to save battery, and Link to Windows then drops off. In the phone&rsquo;s Settings, under Apps, Link to Windows, Battery, let it run in the background (the words vary by phone).</li>'
                 '<li><strong>Permissions.</strong> No photos or texts showing? Check Link to Windows is allowed to see them, in the phone&rsquo;s Settings under Apps.</li>'
                 '<li><strong>Updates.</strong> Update Link to Windows in Google Play and Phone Link in the Microsoft Store, then restart both.</li>'
                 '<li><strong>Calls won&rsquo;t work</strong> but the rest does? Calls go over Bluetooth: the PC needs Bluetooth switched on.</li>'
                 '<li><strong>Calls stopped in December 2026,</strong> with &ldquo;We couldn&rsquo;t connect to your mobile device&rdquo;? That was a fault in Windows 11&rsquo;s December security update (KB5135566), which broke hands-free calling over Bluetooth on some PCs. Microsoft fixed it on 11 December 2026 in update <strong>KB5143899</strong>. Open Settings, Windows Update, press <strong>Check for updates</strong>, install what it offers and restart. If the update itself fails with a code, see <a href="/windows-update-error-codes/">Windows update error codes</a>.</li>'
                 '<li><strong>A work PC</strong> may have Phone Link switched off by the IT department.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; PRIVACY', 'h2': 'Is it safe, and how do I stop it?',
         'html': '<p>Phone Link is Microsoft&rsquo;s own app, and you choose what it can see when the phone asks for permissions. Two things to know:</p>'
                 '<ul>'
                 '<li><strong>Anyone using your PC</strong> can see your texts and photos while the phone is linked. On a shared family PC, think about whether that&rsquo;s what you want, or lock the PC when you walk away (Windows key + L).</li>'
                 '<li><strong>To stop it,</strong> open Phone Link&rsquo;s settings (the cog), find <strong>My devices</strong> and remove the phone. On the phone, open Link to Windows and remove the PC, or uninstall the app.</li>'
                 '</ul>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We do the PC side and talk you through the phone side, and show you where your photos land. This guide is for Android phones: we help with Windows PCs, not iPhones or Macs.')},
    ],
    'howToName': 'How to connect an Android phone to a Windows PC with Phone Link',
    'howToSteps': [
        {'name': 'Open Phone Link on the PC', 'text': 'Open the Start menu, type Phone Link, open it and choose Android. Sign in with your Microsoft account if it asks.'},
        {'name': 'Get Link to Windows on the phone', 'text': 'On the phone go to aka.ms/yourpc in the browser, open or install Link to Windows, and sign in with the same Microsoft account.'},
        {'name': 'Pair with the QR code', 'text': 'Choose to pair with a QR code on the PC and scan it with the camera in the Link to Windows app, or choose Pair manually.'},
        {'name': 'Allow the permissions', 'text': 'Allow the permissions the phone asks for, such as photos and messages, press Done, and go back to the PC.'},
        {'name': 'Open your photos', 'text': 'In Phone Link choose Photos and drag the ones you want into a folder. Use a USB cable and the Photos app for videos and older photos.'},
    ],
    'faqs': [
        {'q': 'Is Phone Link free?', 'a': '<p>Yes. Phone Link comes with Windows 11 and recent Windows 10, and the Link to Windows app is free on Google Play. Calls and texts use your own phone plan, as they always do.</p>'},
        {'q': 'Why can&rsquo;t I see all my photos in Phone Link?', 'a': '<p>It shows the 2,000 newest photos and screenshots from the phone&rsquo;s camera and Screenshots folders. For older photos, other folders or videos, plug the phone in with a USB cable and use Import in the Photos app.</p>'},
        {'q': 'Can I move videos with Phone Link?', 'a': '<p>No, Phone Link doesn&rsquo;t bring videos across. Plug the phone in with a USB cable, choose File transfer on the phone, and import them with the Photos app.</p>'},
        {'q': 'Does the phone need to be on the same Wi-Fi?', 'a': '<p>Yes, Microsoft asks for the phone and the PC to be on the same Wi-Fi network. Most connection problems are a phone that has slipped onto mobile data or a different network.</p>'},
        {'q': 'Why does Phone Link say &ldquo;We couldn&rsquo;t connect to your mobile device&rdquo; when I make a call?', 'a': '<p>If it started in December 2026, it is a known fault in Windows 11&rsquo;s December security update (KB5135566) that broke hands-free calling over Bluetooth. Microsoft fixed it in update KB5143899 on 11 December 2026: open Settings, Windows Update, check for updates, install and restart. Otherwise, check Bluetooth is switched on at both ends and that the phone is paired with the PC.</p>'},
        {'q': 'Does Phone Link work with an iPhone?', 'a': '<p>Microsoft makes an iPhone version with fewer features, but this guide covers Android phones, and our help is for Windows PCs, not iPhones or Macs.</p>'},
        {'q': 'Can you set it up for me remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC and do that side, and talk you through the phone: you scan the code and allow the permissions. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-back-up-your-photos/">back up your photos</a>, <a href="/android-phone-course-for-beginners/">Android phone course for beginners</a>, <a href="/how-to-sign-a-pdf/">sign a PDF without printing it</a>, <a href="/emails-on-computer-but-not-phone/">emails on the computer but not the phone</a> and <a href="/webcam-mic-test/">webcam and microphone test</a>.</p>',
}

NTLWORLD = {
    'slug': 'ntlworld-blueyonder-email-not-working',
    'title': 'ntlworld or Blueyonder Email Not Working? Log In and Fix',
    'metaDesc': 'ntlworld, Blueyonder and virgin.net addresses are Virgin Media email. Where to log in, the app password Outlook and phones need, and the Junara change.',
    'ogTitle': 'ntlworld or Blueyonder email not working? Here is why',
    'crumbName': 'ntlworld &amp; Blueyonder Email',
    'eyebrow': '// NTLWORLD, BLUEYONDER, VIRGIN.NET',
    'h1': 'ntlworld or Blueyonder email <em class="grad grad--cyan">not working</em>?',
    'lede': 'You&rsquo;ve had the same ntlworld or Blueyonder address for twenty years and today it won&rsquo;t open, won&rsquo;t send, or keeps asking for a password. These addresses are Virgin Media email, and two things catch people out: the app password that Outlook and phones need, and the move to Junara. Here&rsquo;s how to log in, find out which it is, and fix it.',
    'chips': ['ntlworld, Blueyonder, virgin.net', 'Windows PCs', 'Quickest checks first'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the checks', '#s2'],
    'ctaHead': 'Still can&rsquo;t get in?',
    'ctaSub': 'We sort it on your Windows PC while you watch, or move the whole mailbox to Gmail for you. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Whose email is it?', 'ntlworld.com, blueyonder.co.uk and virgin.net are all Virgin Media Mail, the same system as virginmedia.com.'),
        ('Log in on the web', 'mail.virginmedia.com, with the full email address and its password.'),
        ('Web fine, Outlook not?', 'Outlook, phones and tablets need a Virgin Media Mail <strong>app password</strong>, not the normal one.'),
        ('Moved to Junara?', 'Then you sign in at junara.com instead.'),
        ('Missed the Junara date?', 'The mailbox is suspended; you have 120 days to sign up before it&rsquo;s deleted for good.'),
        ('Emails about it', 'Virgin&rsquo;s emails have no sign-up link. Type junara.com yourself; never click one.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHOSE EMAIL IS IT?', 'h2': 'ntlworld and Blueyonder are Virgin Media email',
         'html': '<p>ntlworld addresses began with NTL&rsquo;s broadband, and Blueyonder with Telewest&rsquo;s. The two firms joined to become Virgin Media, and their email, with virgin.net, now all runs on <strong>Virgin Media Mail</strong>, the same system as virginmedia.com addresses.</p>'
                 '<p>So whatever the address says, the help, the settings and the log-in are Virgin Media&rsquo;s, and everything below applies to all of them.</p>'
                 '<p style="margin:.2rem 0 0">__YT_NTL__</p>'},
        {'eyebrow': '/02 &mdash; CHECK ONE', 'h2': 'Log in on the web first',
         'html': '<ol>'
                 '<li>Open your web browser, type <strong>mail.virginmedia.com</strong> into the address bar yourself, and press Enter.</li>'
                 '<li>Sign in with the <strong>whole email address</strong> (name@ntlworld.com, say, not just the name) and that mailbox&rsquo;s password.</li>'
                 '<li>Forgotten the password? Use the forgotten-password link on the sign-in page and follow Virgin&rsquo;s steps.</li>'
                 '</ol>'
                 '<p><strong>If it opens and your emails are there,</strong> the mailbox is fine and the problem is in Outlook or the phone: go to check two. <strong>If it says the account is suspended or moved,</strong> go to check three. <strong>If you&rsquo;ve already signed up with Junara</strong> and your mailbox has moved, your mail now lives there: sign in at <strong>webmail.junara.com</strong> instead. Our <a href="/junara-email-login/">Junara email login guide</a> covers that sign-in.</p>'},
        {'eyebrow': '/03 &mdash; CHECK TWO', 'h2': 'Works on the web, but not in Outlook or on the phone?',
         'html': '<p>Outlook, phones and tablets don&rsquo;t use your normal Virgin Media Mail password. They need a <strong>Virgin Media Mail app password</strong>, made in your Virgin Media account:</p>'
                 '<ol>'
                 '<li>Sign in to <strong>My Virgin Media</strong> (the My Virgin Media app on a phone is the surest place).</li>'
                 '<li>Go to <strong>Account settings</strong>, then <strong>Account details</strong>, and under Virgin Media Mail choose <strong>Manage</strong> next to <strong>Manage your Virgin Media Mail app password</strong>.</li>'
                 '<li>Choose <strong>Generate new App password</strong> and type it into Outlook, or the phone, where it asks for the password.</li>'
                 '</ol>'
                 '<p><strong>Careful:</strong> making a new app password stops the old one. Every phone and tablet already reading that mailbox will need the new one too, so list them first.</p>'
                 '<p>The settings, if Outlook asks: incoming <strong>imap.virginmedia.com</strong>, port 993, SSL; outgoing <strong>smtp.virginmedia.com</strong>, port 465, SSL; user name = the whole email address; password = the app password. Step-by-step for Outlook, including the second-mailbox trap: <a href="/virgin-media-email-wont-add-to-new-outlook/">Virgin Media email won&rsquo;t add to Outlook</a>.</p>'},
        {'eyebrow': '/04 &mdash; CHECK THREE', 'h2': 'Stopped suddenly? The move to Junara',
         'html': '<p>In September 2026 Virgin Media O2 announced it is handing all its email, ntlworld, Blueyonder and virgin.net included, to an email company called <strong>Junara</strong>. Virgin is emailing customers in batches, each with a sign-up date at least 45 days later. To keep the address, you sign up with Junara before that date.</p>'
                 '<ul>'
                 '<li><strong>If the date passed,</strong> the mailbox is suspended: Outlook shows send and receive errors, though old emails can still be seen. You then have <strong>120 days</strong> to sign up with Junara before the mailbox is deleted for good.</li>'
                 '<li><strong>Left Virgin Media</strong> but still use the address? It&rsquo;s included, and former customers go straight onto a paid Junara plan.</li>'
                 '<li><strong>Keep it or move it?</strong> That decision, with the costs, the deadlines and the fake-email warning, is on <a href="/virgin-media-email-moving-to-junara/">Virgin Media email moving to Junara</a>.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; RATHER NOT DEPEND ON IT?', 'h2': 'Move it to Gmail, and keep every email',
         'html': '<p>If you&rsquo;ve left Virgin, have several old addresses in the house, or just want an address that doesn&rsquo;t depend on your broadband, you can move to a free Gmail address and take your emails and folders with you, while the old mailbox is still open.</p>'
                 '<p>Our free 365 PC Manager app does the copying on a Windows PC, or <a href="/move-my-virgin-email/">we do the whole move for &pound;60 per email address</a>, from any device, agreed before we start: see <a href="/move-virgin-media-email-to-gmail/">move Virgin Media email to Gmail</a>.</p>'},
        {'eyebrow': '/06 &mdash; WATCH OUT', 'h2': 'Fake &ldquo;your email is closing&rdquo; messages',
         'html': '<p>Scammers know older ntlworld and Blueyonder addresses belong to people who&rsquo;d hate to lose them. Expect emails and texts saying your account closes today unless you click, pay or &ldquo;verify&rdquo;.</p>'
                 '<ul>'
                 '<li>Virgin&rsquo;s own emails about the change have <strong>no sign-up link</strong> in them.</li>'
                 '<li>Never pay, or type your password, through a link in an email or text, or over the phone to someone who rang you.</li>'
                 '<li>Type <strong>mail.virginmedia.com</strong> or <strong>junara.com</strong> into the browser yourself.</li>'
                 '<li>Already clicked and typed your password? Change it straight away and see <a href="/i-think-ive-been-hacked/">I think I&rsquo;ve been hacked</a>.</li>'
                 '</ul>'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We can get Outlook working with the app password, check where you stand with Junara, or move the mailbox to Gmail for you. We work on Windows PCs: we don&rsquo;t support email on Macs, iPads or iPhones.')},
    ],
    'howToName': 'How to fix ntlworld or Blueyonder email that has stopped working',
    'howToSteps': [
        {'name': 'Log in on the web', 'text': 'Type mail.virginmedia.com into your browser and sign in with the whole email address and its password. Signed up with Junara already? Sign in at junara.com.'},
        {'name': 'Fix Outlook or the phone with an app password', 'text': 'If the web works but Outlook or the phone does not, make a Virgin Media Mail app password in My Virgin Media and use it there. A new one stops the old one.'},
        {'name': 'Check your Junara date', 'text': 'Find Virgin&rsquo;s email about the change. If the sign-up date has passed, the mailbox is suspended: sign up with Junara within 120 days, or it is deleted.'},
        {'name': 'Keep it or move it', 'text': 'Sign up with Junara yourself at junara.com to keep the address, or move your emails to a free Gmail address while the mailbox is open.'},
    ],
    'faqs': [
        {'q': 'How do I log in to my ntlworld email?', 'a': '<p>Type mail.virginmedia.com into your browser and sign in with your whole ntlworld address and its password. ntlworld is Virgin Media email, so it&rsquo;s the same sign-in as virginmedia.com. If you&rsquo;ve signed up with Junara, sign in at junara.com instead.</p>'},
        {'q': 'Is Blueyonder email still working?', 'a': '<p>Yes, Blueyonder addresses still run on Virgin Media Mail, but they are part of Virgin&rsquo;s move to Junara. Each customer gets a sign-up date by email; after it, an address that hasn&rsquo;t been signed up is suspended and later deleted.</p>'},
        {'q': 'Why has my ntlworld email stopped working in Outlook?', 'a': '<p>Usually because Outlook needs a Virgin Media Mail app password rather than your normal password, or because the mailbox has been suspended after a missed Junara sign-up date. Log in at mail.virginmedia.com first: if that works, it&rsquo;s the app password.</p>'},
        {'q': 'Where do I get a Virgin Media app password?', 'a': '<p>In My Virgin Media (the app is the surest place): Account settings, Account details, then under Virgin Media Mail, Manage your Virgin Media Mail app password, Generate new App password. Making a new one stops the old one on every other device.</p>'},
        {'q': 'Is ntlworld email closing?', 'a': '<p>Virgin Media is handing all its email, ntlworld included, to Junara. You can keep the address by signing up with Junara before your date, move to another provider such as Gmail, or let it close. See <a href="/virgin-media-email-moving-to-junara/">Virgin Media email moving to Junara</a>.</p>'},
        {'q': 'Can you fix it for me remotely?', 'a': '<p>Yes, on a Windows PC. With your permission we connect while you watch, get Outlook working, or move the mailbox to Gmail for &pound;60 per address, agreed before we start.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/virgin-media-email-moving-to-junara/">Virgin Media email moving to Junara</a>, <a href="/virgin-media-email-wont-add-to-new-outlook/">Virgin Media email won&rsquo;t add to Outlook</a>, <a href="/move-virgin-media-email-to-gmail/">move Virgin Media email to Gmail</a>, <a href="/emails-on-computer-but-not-phone/">emails on the computer but not the phone</a> and <a href="/email-support/">email help</a>.</p>',
}


# ============================================================ 13-14. From the Unknown Tech channel study (27 Oct 2026)
# Owner, 27 Oct 2026: "build 1, 2 and 4 and do the Shorts" (seo-research/channel-ucunk-2026-10-27/FINDINGS.md). A Windows-
# customisation YouTube channel gets millions of views making Windows "look like" something else; the home-user version of
# that wish is what people search on Bing, and the site had no page for any of it:
#   - Spotlight: Bing "learn about this picture" 19.0K in 3 months to 24 Oct (UK 985) + "this pic icon" 4.7K, "learn about
#     this picture remove" 3.1K, "learn more about this picture" 2.3K; "windows spotlight" 15.9K (UK 882). Bing's top 10 is
#     forums and how-to blogs. Facts: Microsoft Learn "What's new in Windows 11, version 25H2" (the icon is part of Windows
#     Spotlight); Microsoft Q&A (switching the background to Picture, Solid colour or Slideshow removes the icon; no
#     supported setting keeps Spotlight and hides it); and the film-studio VM (Windows 11 Pro 26H2, 27 Oct 2026): clicking
#     the icon opens a Bing page about the picture in Edge; right-clicking it opens a panel with the picture's story, four
#     pictures to swap to, thumbs up / down and Learn more; a selected photo in File Explorer has Set as background in the
#     command bar;
#     right-clicking the desktop offers Next background and Explore background; on an unactivated PC the Background page
#     is greyed out ("You need to activate Windows before you can personalise your PC") but right-clicking a photo and
#     choosing Set as desktop background still works.
#   - Windows 11 like Windows 10: Bing "turn off dark mode" 4.9K (UK 488), "pin to taskbar" 6.0K (UK 503), "change mouse
#     pointer" 4.0K (UK 457), "move taskbar to left" 1.0K (UK 225) + "how to move taskbar to left" 1.1K, "taskbar
#     disappeared" 602; YouTube Shorts on moving the taskbar left 269K / 153K views. Facts: Microsoft Support "Customize the
#     Windows Start menu" (Taskbar behaviours > Taskbar alignment); Microsoft's Insider blog 15 May 2026 (Recommended renamed
#     Recent; the taskbar on any edge); the VM (26H2 26300.9711, a normal release, not Insider): Taskbar behaviours holds
#     Taskbar position (Bottom / Top / Left / Right) and Taskbar icon alignment; Start's Recent ticks (Show recently added apps / Show recent and suggested files / Show tips and app
#     recommendations), All with View: Category / Grid / List, Shift + right-click = the full menu. Built-in settings
#     only: customising apps are named, not recommended (we fix the PCs they break after big updates).
SPOTLIGHT = {
    'slug': 'learn-about-this-picture',
    'title': 'Learn About This Picture: What It Is and How to Remove It',
    'metaDesc': 'The Learn about this picture icon on your desktop is Windows Spotlight, from Microsoft, not a virus. What it does, and how to remove it in a minute.',
    'ogTitle': 'What is &ldquo;Learn about this picture&rdquo; on my desktop?',
    'crumbName': 'Learn About This Picture',
    'eyebrow': '// A NEW ICON ON YOUR DESKTOP?',
    'h1': 'What is <em class="grad grad--cyan">&ldquo;Learn about this picture&rdquo;</em> on my desktop?',
    'lede': 'An icon saying <strong>Learn about this picture</strong> has appeared on your desktop, and the picture behind it keeps changing. It isn&rsquo;t a virus, and nothing has been installed behind your back: it&rsquo;s <strong>Windows Spotlight</strong>, Microsoft&rsquo;s picture-of-the-day feature. Here&rsquo;s what it does, and how to get rid of it in under a minute.',
    'chips': ['Part of Windows, not a virus', 'Gone in a minute', 'Windows 11 and 10'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Remove it', '#s2'],
    'ctaHead': 'Rather we sorted it?',
    'ctaSub': 'With your permission we connect to your Windows PC and put your own photo back on the desktop, the lock screen too, while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'Windows Spotlight: Microsoft puts a new photo on your desktop, and the icon tells you about it.'),
        ('Is it safe?', 'Yes. It&rsquo;s part of Windows. Clicking it only opens a web page about the photo, in Microsoft Edge.'),
        ('Quickest way to remove it', 'Right-click one of your own photos and choose <strong>Set as desktop background</strong>. The icon goes with Spotlight.'),
        ('The Settings way', 'Settings, Personalisation, Background: choose <strong>Picture</strong>, <strong>Solid colour</strong> or <strong>Slideshow</strong>.'),
        ('Keep Spotlight, lose the icon?', 'Windows has no setting for that: the icon comes with Spotlight.'),
        ('The lock screen', 'It has its own Spotlight setting: Settings, Personalisation, Lock screen.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT IS', 'h2': 'It&rsquo;s Windows Spotlight, from Microsoft',
         'html': '<p><strong>Windows Spotlight</strong> swaps your desktop picture for a new photograph from Microsoft, usually a landscape somewhere in the world, and puts the <strong>Learn about this picture</strong> icon on the desktop to go with it. It&rsquo;s switched on by default on many new PCs, and some people find it turned on after an update, which is why it can seem to appear from nowhere.</p>'
                 '<ul>'
                 '<li><strong>Click the icon</strong> and Microsoft Edge opens a Bing page about the picture: where it was taken, and more like it. That&rsquo;s all it does: it doesn&rsquo;t change your files or your settings.</li>'
                 '<li><strong>Right-click it</strong> on newer versions of Windows 11 and a small panel opens instead, with the picture&rsquo;s story, a few other pictures to swap to, and a thumbs up or down to see more or fewer like it.</li>'
                 '<li><strong>Right-click the desktop</strong> and you&rsquo;ll also see <strong>Next background</strong> and <strong>Explore background</strong>: they belong to Spotlight too.</li>'
                 '</ul>'
                 '<p>If you like a new picture every day, there&rsquo;s nothing to fix. If you&rsquo;d rather have your own photo back, read on.</p>'},
        {'eyebrow': '/02 &mdash; THE QUICKEST WAY', 'h2': 'Remove it: put one of your own photos on the desktop',
         'html': '<ol>'
                 '<li>Open <strong>File Explorer</strong> (the yellow folder on the taskbar) and go to <strong>Pictures</strong>, or wherever your photos are.</li>'
                 '<li><strong>Right-click</strong> the photo you&rsquo;d like on your desktop.</li>'
                 '<li>Choose <strong>Set as desktop background</strong>. (Or click the photo once and choose <strong>Set as background</strong> along the top of the window.)</li>'
                 '</ol>'
                 '<p>Your photo fills the desktop, Spotlight switches off, and the <strong>Learn about this picture</strong> icon disappears. A grandchild, the dog, a favourite view: it&rsquo;s your desktop. This way works even when the Settings page is greyed out.</p>'
                 '<p style="margin:.2rem 0 0">__YT_SPOT__</p>'},
        {'eyebrow': '/03 &mdash; THE SETTINGS WAY', 'h2': 'Or switch Spotlight off in Settings',
         'html': '<ol>'
                 '<li><strong>Right-click</strong> an empty part of the desktop and choose <strong>Personalise</strong>, then <strong>Background</strong>. (Or Start, Settings, Personalisation, Background.)</li>'
                 '<li>Next to <strong>Personalise your background</strong>, change <strong>Windows spotlight</strong> to one of these:'
                 '<ul>'
                 '<li><strong>Picture:</strong> one photo that stays put. Choose one of Windows&rsquo; own, or <strong>Browse photos</strong> for one of yours.</li>'
                 '<li><strong>Solid colour:</strong> a plain background, the easiest for spotting your icons.</li>'
                 '<li><strong>Slideshow:</strong> your own photos from a folder you pick, changing as often as you like.</li>'
                 '</ul></li>'
                 '</ol>'
                 '<p>The icon goes as soon as you choose. Want Spotlight back one day? Choose <strong>Windows spotlight</strong> in the same list.</p>'
                 '<p><strong>Greyed out, with a message about activating Windows?</strong> Windows won&rsquo;t change these settings until it&rsquo;s activated: use the photo way in <a href="#s2">step two</a>, and see <a href="#s6">why it might not be activated</a>. On a work PC, the IT department may have locked the background.</p>'},
        {'eyebrow': '/04 &mdash; SPOTLIGHT WITHOUT THE ICON?', 'h2': 'Can I keep the pictures and lose the icon?',
         'html': '<p>Not with a setting: Windows treats the icon as part of Spotlight, so it&rsquo;s both or neither. You can drag the icon to a corner where it&rsquo;s out of the way.</p>'
                 '<p>Some websites suggest a registry change to hide it. We don&rsquo;t recommend that on a home PC: a slip in the registry can cause far more trouble than an icon, and an update can undo it anyway. If you like the changing pictures, a <strong>Slideshow</strong> of your own photos (above) gives you a different picture each day, with no icon.</p>'},
        {'eyebrow': '/05 &mdash; THE LOCK SCREEN', 'h2': 'The lock screen picture keeps changing too?',
         'html': '<p>The lock screen (the picture with the clock, before you sign in) has its own Spotlight setting, separate from the desktop:</p>'
                 '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>Personalisation</strong>, then <strong>Lock screen</strong>.</li>'
                 '<li>Next to <strong>Personalise your lock screen</strong>, choose <strong>Picture</strong> or <strong>Slideshow</strong> instead of <strong>Windows spotlight</strong>.</li>'
                 '<li>Don&rsquo;t want the tips and facts written over it? Untick <strong>Get fun facts, tips, tricks and more on your lock screen</strong>.</li>'
                 '</ol>'},
        {'eyebrow': '/06 &mdash; IS IT A VIRUS?', 'h2': 'Is it a virus or a scam?',
         'html': '<p>No. The icon and the changing pictures are Microsoft&rsquo;s own, and clicking them only shows you information about the photo. Two things are worth knowing, though:</p>'
                 '<ul>'
                 '<li><strong>A pop-up that says your PC is infected</strong> and gives a phone number to call is a different thing altogether: that is a scam. Close the browser and never ring the number. See <a href="/scam-pop-up-help-poole/">scam pop-up help</a>.</li>'
                 '<li><strong>&ldquo;You need to activate Windows&rdquo;</strong> on the Background page means Windows thinks it isn&rsquo;t licensed: often after a new motherboard, or when a key bought cheaply online has been blocked. We can check what&rsquo;s going on.</li>'
                 '</ul>'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We put your own photo back on the desktop and the lock screen, tidy away the icons you don&rsquo;t use, and show you how to change it yourself next time.')},
    ],
    'howToName': 'How to remove Learn about this picture from the Windows desktop',
    'howToSteps': [
        {'name': 'Find a photo of your own', 'text': 'Open File Explorer and go to Pictures, or wherever your photos are.'},
        {'name': 'Set it as the background', 'text': 'Right-click the photo and choose Set as desktop background. Spotlight switches off and the icon goes.'},
        {'name': 'Or use Settings', 'text': 'Right-click the desktop, choose Personalise, then Background, and change Windows spotlight to Picture, Solid colour or Slideshow.'},
        {'name': 'Do the lock screen too', 'text': 'Settings, Personalisation, Lock screen: choose Picture or Slideshow instead of Windows spotlight.'},
    ],
    'faqs': [
        {'q': 'What is the Learn about this picture icon on my desktop?', 'a': '<p>It belongs to Windows Spotlight, Microsoft&rsquo;s feature that puts a new photo on your desktop. Clicking it tells you about the picture. It&rsquo;s part of Windows, not a virus.</p>'},
        {'q': 'How do I remove Learn about this picture?', 'a': '<p>Right-click one of your own photos and choose Set as desktop background, or go to Settings, Personalisation, Background and change Windows spotlight to Picture, Solid colour or Slideshow. The icon disappears straight away.</p>'},
        {'q': 'Can I delete the Learn about this picture icon?', 'a': '<p>Not on its own: there&rsquo;s no delete option, and Windows has no setting to keep Spotlight without it. Switching Spotlight off removes it.</p>'},
        {'q': 'Why does my desktop picture change every day?', 'a': '<p>That&rsquo;s Windows Spotlight. Choose Picture instead of Windows spotlight in Settings, Personalisation, Background, and the picture stays put.</p>'},
        {'q': 'Why can&rsquo;t I change my desktop background?', 'a': '<p>If the Background page is greyed out with a message about activating Windows, Windows won&rsquo;t change it until it&rsquo;s activated, but right-clicking a photo and choosing Set as desktop background still works. On a work PC, the IT department may have locked it.</p>'},
        {'q': 'Can you sort it out for me remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC and put your own photo back on the desktop and the lock screen. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/make-windows-11-look-like-windows-10/">make Windows 11 feel like Windows 10</a>, <a href="/how-to-back-up-your-photos/">back up your photos</a>, <a href="/phone-link-android/">get your phone&rsquo;s photos onto your PC</a>, <a href="/windows-accessibility-features-guide/">bigger text and pointer</a> and <a href="/windows-11-course-for-beginners/">Windows 11 for beginners</a>.</p>',
}

W11LIKE10 = {
    'slug': 'make-windows-11-look-like-windows-10',
    'title': 'Make Windows 11 Look Like Windows 10 (Nothing to Install)',
    'metaDesc': 'Windows 11 feels all wrong? Put Start back on the left, turn off dark mode, tidy the Start menu and get the full right-click menu. Nothing to install.',
    'ogTitle': 'Make Windows 11 feel like Windows 10, without installing anything',
    'crumbName': 'Make Windows 11 Look Like Windows 10',
    'eyebrow': '// WINDOWS 11 FEELS ALL WRONG?',
    'h1': 'Make Windows 11 <em class="grad grad--cyan">feel like Windows 10</em>',
    'lede': 'You&rsquo;ve moved to Windows 11, or a new PC came with it, and nothing is where it used to be: the Start button is in the middle, the menu is full of suggestions and right-clicking shows half the options. You don&rsquo;t need extra software to feel at home again. These settings are already in Windows, each takes under a minute, and each can be put back.',
    'chips': ['Nothing to install', 'Each one under a minute', 'All can be undone'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the Start button', '#s1'],
    'ctaHead': 'Rather we set it up the way you like?',
    'ctaSub': 'With your permission we connect to your Windows 11 PC and make these changes while you watch, then show you where everything is. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Start button on the left', 'Settings, Personalisation, Taskbar, Taskbar behaviours, Taskbar (icon) alignment: <strong>Left</strong>.'),
        ('Dark mode off', 'Settings, Personalisation, Colours, Choose your mode: <strong>Light</strong>.'),
        ('Your programs on the taskbar', 'Open the program, right-click its icon on the taskbar, <strong>Pin to taskbar</strong>.'),
        ('A calmer Start menu', 'Settings, Personalisation, Start: switch off the tips and suggestions.'),
        ('The full right-click menu', '<strong>Show more options</strong> at the bottom, or hold <strong>Shift</strong> as you right-click.'),
        ('Bigger pointer and text', 'Settings, Accessibility: Mouse pointer and touch, and Text size.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE START BUTTON', 'h2': 'Put the Start button back on the left',
         'html': '<ol>'
                 '<li><strong>Right-click</strong> an empty part of the taskbar (the bar along the bottom) and choose <strong>Taskbar settings</strong>.</li>'
                 '<li>Scroll down and click <strong>Taskbar behaviours</strong> to open it.</li>'
                 '<li>Next to <strong>Taskbar alignment</strong> (on the newest Windows 11 it&rsquo;s called <strong>Taskbar icon alignment</strong>), change <strong>Centre</strong> to <strong>Left</strong>.</li>'
                 '</ol>'
                 '<p>The Start button and your taskbar icons slide into the bottom-left corner, where they were in Windows 10, and the Start menu opens from there. Changed your mind? Choose <strong>Centre</strong> again.</p>'
                 '<p><strong>Want the whole taskbar at the top, or down one side?</strong> The newest version of Windows 11 (the 2026 update) adds <strong>Taskbar position</strong> to the same section: <strong>Bottom</strong>, <strong>Top</strong>, <strong>Left</strong> or <strong>Right</strong>. If yours doesn&rsquo;t show it, the PC hasn&rsquo;t had that update yet.</p>'
                 '<p style="margin:.2rem 0 0">__YT_W11LEFT__</p>'},
        {'eyebrow': '/02 &mdash; DARK MODE', 'h2': 'Turn dark mode off (or on)',
         'html': '<p>Black windows and menus where everything used to be white? That&rsquo;s dark mode. To change it:</p>'
                 '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>Personalisation</strong>, then <strong>Colours</strong>.</li>'
                 '<li>Next to <strong>Choose your mode</strong>, pick <strong>Light</strong> (or <strong>Dark</strong>, if you prefer it).</li>'
                 '</ol>'
                 '<p><strong>Custom</strong> lets you have Windows one way and your programs the other. Word, Excel and Outlook have their own setting, under <strong>File</strong>, <strong>Account</strong> (in Outlook, <strong>Office Account</strong>), <strong>Office Theme</strong>.</p>'
                 '<p>Not dark mode, but a black screen with bright yellow or white text? That&rsquo;s high contrast, an accessibility setting: press <strong>Left Alt</strong> + <strong>Left Shift</strong> + <strong>Print Screen</strong> to switch it off. More in <a href="/windows-accessibility-features-guide/#accidental">switched one on by accident?</a></p>'},
        {'eyebrow': '/03 &mdash; YOUR PROGRAMS', 'h2': 'Pin your programs to the taskbar, and hide what you don&rsquo;t use',
         'html': '<ul>'
                 '<li><strong>Pin a program:</strong> open it as normal, then right-click its icon on the taskbar and choose <strong>Pin to taskbar</strong>. It stays there after you close it, one click away.</li>'
                 '<li><strong>Remove one:</strong> right-click it and choose <strong>Unpin from taskbar</strong>. The program isn&rsquo;t deleted, only the shortcut.</li>'
                 '<li><strong>A search box like Windows 10&rsquo;s:</strong> Settings, Personalisation, Taskbar, then under <strong>Taskbar items</strong> set <strong>Search</strong> to <strong>Search box</strong>. Or hide it.</li>'
                 '<li><strong>Widgets and Task view</strong> (the weather and news panel, and the button that shows every open window) can be switched off in the same place.</li>'
                 '</ul>'},
        {'eyebrow': '/04 &mdash; THE START MENU', 'h2': 'A calmer Start menu, with a list of everything',
         'html': '<p>Windows 11&rsquo;s Start menu mixes your programs with recent files and Microsoft&rsquo;s suggestions. To keep it to what you use:</p>'
                 '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>Personalisation</strong>, then <strong>Start</strong>.</li>'
                 '<li>Switch off the suggestions. On newer PCs, untick <strong>Show tips and app recommendations</strong> (and <strong>Show recent and suggested files</strong>, if you&rsquo;d rather not see recent files) under <strong>Recent</strong>. On older ones, switch off <strong>Show recommendations for tips, shortcuts, new apps and more</strong>.</li>'
                 '<li>Rather not have the section at all? On newer PCs, switch <strong>Recent</strong> itself off: Start then shows just your pinned programs and the list of everything.</li>'
                 '</ol>'
                 '<p><strong>Missing Windows 10&rsquo;s A to Z list of programs?</strong> On newer PCs, open Start, scroll to <strong>All</strong>, and change <strong>View</strong> to <strong>List</strong>. On older ones, click <strong>All apps</strong> at the top right of the Start menu.</p>'
                 '<p>The section is called <strong>Recommended</strong> on some PCs and <strong>Recent</strong> on newer ones: Microsoft renamed it in 2026. Same thing.</p>'
                 '<p style="margin:.2rem 0 0">__YT_W11LIKE__</p>'},
        {'eyebrow': '/05 &mdash; RIGHT-CLICK', 'h2': 'Get the full right-click menu',
         'html': '<p>Windows 11 shortens the menu you get when you right-click, and moves the rest out of sight. Three ways to get all of it:</p>'
                 '<ul>'
                 '<li>Choose <strong>Show more options</strong> at the bottom of the menu.</li>'
                 '<li>Hold <strong>Shift</strong> while you right-click: the full Windows 10-style menu opens straight away.</li>'
                 '<li>Select a file and press <strong>Shift</strong> + <strong>F10</strong> on the keyboard.</li>'
                 '</ul>'
                 '<p>There&rsquo;s no setting to make the full menu the normal one. Registry changes that claim to do it exist, but we don&rsquo;t recommend them on a home PC.</p>'},
        {'eyebrow': '/06 &mdash; EASIER TO SEE', 'h2': 'A bigger pointer and bigger text',
         'html': '<ul>'
                 '<li><strong>Mouse pointer:</strong> Settings, <strong>Accessibility</strong>, <strong>Mouse pointer and touch</strong>. Drag <strong>Size</strong> to the right, and pick a colour that stands out if it helps.</li>'
                 '<li><strong>Text:</strong> Settings, <strong>Accessibility</strong>, <strong>Text size</strong>. Drag the slider, then press <strong>Apply</strong>.</li>'
                 '<li><strong>The desktop picture changes every day</strong>, with a <strong>Learn about this picture</strong> icon? That&rsquo;s Windows Spotlight: see <a href="/learn-about-this-picture/">how to put your own photo back</a>.</li>'
                 '</ul>'
                 '<p>More in our <a href="/windows-accessibility-features-guide/">Windows accessibility guide</a>.</p>'},
        {'eyebrow': '/07 &mdash; APPS THAT PROMISE THE OLD LOOK', 'h2': 'What about apps that bring back Windows 10?',
         'html': '<p>Programs such as <strong>Open-Shell</strong> (free, the successor to Classic Shell) and <strong>Start11</strong> (paid) go further than the settings above, right down to the old Start menu. They work by changing how Windows itself behaves, so a big Windows update can stop them working, and on the PCs we&rsquo;re asked to fix, that sometimes means a Start menu or taskbar that won&rsquo;t open.</p>'
                 '<p>Try the built-in settings first: for most people they&rsquo;re enough. If you do install one, get it from the maker&rsquo;s own website, never a download site, and keep it updated.</p>'},
        {'eyebrow': '/08 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We make these changes with you on your PC, pin the programs you use, and show you where everything lives now. Upgrading from Windows 10? See our <a href="/windows-11-upgrade-service/">Windows 11 upgrade service</a>: your files come with you.')},
    ],
    'howToName': 'How to make Windows 11 look and feel like Windows 10',
    'howToSteps': [
        {'name': 'Move the Start button to the left', 'text': 'Right-click the taskbar, choose Taskbar settings, open Taskbar behaviours and set Taskbar alignment (Taskbar icon alignment on the newest Windows 11) to Left.'},
        {'name': 'Turn off dark mode', 'text': 'Settings, Personalisation, Colours: set Choose your mode to Light.'},
        {'name': 'Pin your programs', 'text': 'Open each program you use, right-click its taskbar icon and choose Pin to taskbar.'},
        {'name': 'Tidy the Start menu', 'text': 'Settings, Personalisation, Start: switch off the tips and recommendations, or Recent altogether. In Start, set All to View: List for an A to Z list.'},
        {'name': 'Use the full right-click menu', 'text': 'Choose Show more options, or hold Shift while you right-click.'},
    ],
    'faqs': [
        {'q': 'Can I make Windows 11 look exactly like Windows 10?', 'a': '<p>Not exactly with the built-in settings, but they get you most of the way: Start on the left, a plain Start menu, a search box, light mode and the full right-click menu. Third-party apps such as Open-Shell or Start11 go further, at the risk of breaking after big updates.</p>'},
        {'q': 'How do I move the Start button to the left in Windows 11?', 'a': '<p>Right-click the taskbar, choose Taskbar settings, open Taskbar behaviours, and set Taskbar alignment to Left. On the newest Windows 11 the setting is called Taskbar icon alignment.</p>'},
        {'q': 'Can I move the taskbar to the top or the side in Windows 11?', 'a': '<p>Yes, on the newest version of Windows 11 (the 2026 update): Settings, Personalisation, Taskbar, Taskbar behaviours, then Taskbar position: Bottom, Top, Left or Right. Older versions only let it sit along the bottom.</p>'},
        {'q': 'How do I get the old right-click menu in Windows 11?', 'a': '<p>Choose Show more options at the bottom of the menu, or hold Shift while you right-click to open the full menu straight away.</p>'},
        {'q': 'How do I turn off dark mode in Windows 11?', 'a': '<p>Settings, Personalisation, Colours, then set Choose your mode to Light. Word, Excel and Outlook have their own Office Theme under File, Account.</p>'},
        {'q': 'Can I go back to Windows 10?', 'a': '<p>Only in the first 10 days after upgrading, from Settings, System, Recovery, Go back. After that, going back means wiping the PC and starting again, so changing Windows 11&rsquo;s settings is usually the better answer.</p>'},
        {'q': 'Why are the Personalisation settings greyed out?', 'a': '<p>Usually because Windows isn&rsquo;t activated: it won&rsquo;t change the background or colours until it is. On a work PC, the IT department may have locked them.</p>'},
        {'q': 'Can you set it up for me?', 'a': '<p>Yes. With your permission we connect to your Windows 11 PC and make these changes while you watch. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/learn-about-this-picture/">Learn about this picture on the desktop</a>, <a href="/windows-11-course-for-beginners/">Windows 11 for beginners</a>, <a href="/windows-accessibility-features-guide/">Windows accessibility guide</a>, <a href="/will-i-lose-files-upgrading-to-windows-11/">will I lose my files upgrading?</a> and <a href="/stop-programs-starting-with-windows/">stop programs starting with Windows</a>.</p>',
}


# ============================================================ 15-19. PC-problem sweep (28 Oct 2026)
# Owner: "keyword research on Bing ... YouTube API ... see if we can do some more pages", then "yes build all five".
# Research: D:/claude/seo-research/pcm-problems-2026-10-28/FINDINGS.md. Bing Keyword Research, 3 months to 24 Oct 2026, UK:
# "system restore" 12,423, "reset this pc" 10,406, "windows backup app" 2,472, "smart app control" 2,180, "blue screen" 1,562
# + "blue screen of death" 567 + "critical process died" 77, "antimalware service executable" 1,676. None had a page (sitemap
# and H2s checked; /why-does-my-pc-keep-crashing/ covers crashes in general but no stop codes, so the blue screen page is
# about the code on the screen and links there). Each page carries the app box for the check the app really does
# (Ui.cs build 47: Safety > System Restore row; Photos & files > Backup; My PC > What keeps going wrong; Programs check).

# ============================================================ 15. System Restore or Reset this PC
RESTORE = {
    'slug': 'system-restore-vs-reset-this-pc',
    'title': 'System Restore or Reset this PC? Which One, What You Lose',
    'metaDesc': 'System Restore, Reset this PC, or the repair that keeps everything? What each one does to your files and programs, and which to try first.',
    'ogTitle': 'System Restore or Reset this PC: which one, and what you lose',
    'crumbName': 'System Restore or Reset this PC?',
    'eyebrow': '// SOMETHING WENT WRONG IN WINDOWS',
    'h1': 'System Restore or <em class="grad grad--cyan">Reset this PC</em>?',
    'lede': 'Windows has three ways to put itself right, and they are very different. System Restore takes Windows back to an earlier day and leaves your files alone. The Windows Update repair reinstalls Windows and keeps everything. Reset this PC starts Windows again from scratch, and your programs go. Try them in that order, lightest first.',
    'chips': ['Lightest fix first', 'What each one removes', 'Back up before a reset'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Which one to use', '#s1'],
    'ctaHead': 'Not sure which one your PC needs?',
    'ctaSub': 'With your permission we connect to your Windows PC, back up your files first, and use the lightest fix that works. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('System Restore', 'Takes Windows, programs and drivers back to an earlier day. <strong>Your files stay</strong>. It can be undone.'),
        ('Fix problems using Windows Update', 'Windows 11 only. Reinstalls Windows and <strong>keeps your files, programs and settings</strong>.'),
        ('Reset this PC, Keep my files', 'Fresh Windows. <strong>Your files stay; your programs and settings go</strong>.'),
        ('Reset this PC, Remove everything', 'Fresh Windows with <strong>nothing of yours left</strong>. For selling or giving away the PC.'),
        ('Before any of them', 'Copy your photos and documents to a USB drive or OneDrive.'),
        ('No restore points?', 'System Restore is switched off on many PCs. Switch it on now, for next time.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHICH ONE', 'h2': 'Which one to use',
         'html': '<ul>'
                 '<li><strong>It went wrong after an update, a new program or a new driver:</strong> <strong>System Restore</strong>, to a day before it happened.</li>'
                 '<li><strong>Windows itself is misbehaving, and System Restore didn&rsquo;t help or has no restore points:</strong> on Windows 11, <strong>Fix problems using Windows Update</strong>.</li>'
                 '<li><strong>It&rsquo;s been slow and odd for months, or a virus has been in it:</strong> <strong>Reset this PC</strong> and <strong>Keep my files</strong>, after a backup.</li>'
                 '<li><strong>You&rsquo;re selling it, giving it away or recycling it:</strong> <strong>Reset this PC</strong> and <strong>Remove everything</strong>, with the drive cleaned.</li>'
                 '</ul>'
                 '<p>The rule of thumb: start with the fix that changes least. You can always go further; you can&rsquo;t un-reset a PC.</p>'},
        {'eyebrow': '/02 &mdash; SYSTEM RESTORE', 'h2': 'System Restore: back to an earlier day',
         'html': '<p>A <strong>restore point</strong> is a snapshot of Windows&rsquo; own settings, programs and drivers. Windows usually makes one before an update or a new driver, and you can make one yourself. Going back to it undoes the changes made since. Your documents, photos and emails are not touched.</p>'
                 '<ol>'
                 '<li>Click Start, type <strong>restore point</strong> and open <strong>Create a restore point</strong>.</li>'
                 '<li>On the System Protection tab, click <strong>System Restore</strong>, then <strong>Next</strong>.</li>'
                 '<li>Pick a restore point from <strong>before</strong> the problem started. <strong>Scan for affected programs</strong> lists what will be removed (programs installed since) and what may come back.</li>'
                 '<li>Click <strong>Next</strong>, then <strong>Finish</strong>. The PC restarts, and it can take 15 minutes or more. Leave a laptop plugged in.</li>'
                 '</ol>'
                 '<p><strong>Changed your mind?</strong> Open System Restore again and choose <strong>Undo System Restore</strong>. (A restore run from the blue recovery screen can&rsquo;t be undone.)</p>'
                 '<p><strong>Windows won&rsquo;t start?</strong> After two or three failed starts Windows opens its recovery screen by itself. Choose <strong>Troubleshoot</strong>, <strong>Advanced options</strong>, <strong>System Restore</strong>.</p>'},
        {'eyebrow': '/03 &mdash; NO RESTORE POINTS?', 'h2': 'No restore points? Switch System Restore on now',
         'html': '<p>System Restore is <strong>switched off</strong> on many new Windows 11 PCs, so when something goes wrong there&rsquo;s nothing to go back to. Switch it on today, for next time:</p>'
                 '<ol>'
                 '<li>Open <strong>Create a restore point</strong> as above.</li>'
                 '<li>Select the Windows drive (usually <strong>C:</strong>), click <strong>Configure</strong>, choose <strong>Turn on system protection</strong>, and set Max Usage to about 5 to 10 per cent of the drive.</li>'
                 '<li>Click <strong>OK</strong>, then <strong>Create</strong> to make the first restore point now.</li>'
                 '</ol>'
                 '<p>It isn&rsquo;t a backup: restore points live on the same drive and don&rsquo;t include your files. If the drive fails, they go with it.</p>'},
        {'eyebrow': '/04 &mdash; THE REPAIR THAT KEEPS EVERYTHING', 'h2': 'Fix problems using Windows Update (Windows 11)',
         'html': '<p>Windows 11 can reinstall itself without touching your files, programs or settings. It repairs Windows&rsquo; own files, which fixes a lot of strange behaviour, and it&rsquo;s the step to try before a reset.</p>'
                 '<ol>'
                 '<li>Open <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>.</li>'
                 '<li>Next to <strong>Fix problems using Windows Update</strong>, click <strong>Reinstall now</strong>.</li>'
                 '<li>Keep the PC plugged in and online. It downloads Windows, then restarts to install it, which takes an hour or so.</li>'
                 '</ol>'
                 '<p>It may not show on a PC that a work or school manages. More on Windows&rsquo; own repairs in <a href="/windows-update-stuck/">Windows Update stuck</a>.</p>'},
        {'eyebrow': '/05 &mdash; RESET THIS PC', 'h2': 'Reset this PC: what you keep and what goes',
         'html': '<p>Reset reinstalls Windows from scratch. Both choices remove <strong>every program you installed</strong>, including Microsoft Office, printer software and anything you paid for, and put Windows&rsquo; settings back to how they came.</p>'
                 '<ul>'
                 '<li><strong>Keep my files</strong> keeps what&rsquo;s in your own folders, such as Documents, Pictures and the Desktop. Windows leaves a list of the programs it removed on the desktop, so you know what to put back.</li>'
                 '<li><strong>Remove everything</strong> deletes your files too. Choose <strong>Clean data</strong> (or <strong>Clean the drive</strong>) if the PC is leaving you, so files can&rsquo;t be recovered.</li>'
                 '</ul>'
                 '<ol>'
                 '<li><strong>Back up first.</strong> Copy your photos and documents to a USB drive or OneDrive, even with Keep my files. Note your email and other passwords, and find your Microsoft Office details.</li>'
                 '<li>Open <strong>Settings</strong>, <strong>System</strong>, <strong>Recovery</strong>, and click <strong>Reset PC</strong>. (Windows 10: Settings, Update &amp; Security, Recovery, <strong>Get started</strong>.)</li>'
                 '<li>Choose Keep my files or Remove everything.</li>'
                 '<li><strong>Cloud download</strong> fetches a fresh copy of Windows from Microsoft (several gigabytes) and is the better choice if Windows is damaged. <strong>Local reinstall</strong> uses the copy already on the PC.</li>'
                 '<li>Check the summary, then click <strong>Reset</strong>. Allow an hour or two, plugged in.</li>'
                 '</ol>'
                 '<p>If the drive is encrypted, Windows may ask for the BitLocker recovery key part-way through: <a href="/computer-asking-for-bitlocker-recovery-key/">where to find it</a>. Can&rsquo;t get into Windows at all? Hold <strong>Shift</strong> while you click <strong>Restart</strong> on the sign-in screen, then Troubleshoot, Reset this PC.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check before you start', 'html': '__APP_BOX_RESTORE__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' Before any reset we copy your files somewhere safe and note your programs, then put back the ones you use. Want it done properly in one go? See our <a href="/windows-reinstall/">Windows reinstall service</a>.')},
    ],
    'howToName': 'How to choose between System Restore and Reset this PC',
    'howToSteps': [
        {'name': 'Back up your files', 'text': 'Copy your photos and documents to a USB drive or OneDrive before any repair.'},
        {'name': 'Try System Restore', 'text': 'Start, type restore point, open Create a restore point, click System Restore and pick a day before the problem.'},
        {'name': 'Repair Windows and keep everything', 'text': 'On Windows 11: Settings, System, Recovery, Fix problems using Windows Update, Reinstall now.'},
        {'name': 'Reset and keep your files', 'text': 'Settings, System, Recovery, Reset PC, Keep my files, then Cloud download. Your programs will need reinstalling.'},
        {'name': 'Switch System Restore on for next time', 'text': 'In Create a restore point, select C:, click Configure, Turn on system protection, then Create.'},
    ],
    'faqs': [
        {'q': 'Does System Restore delete my files?', 'a': '<p>No. It takes Windows&rsquo; settings, programs and drivers back to an earlier day and leaves your documents, photos and emails alone. Programs installed since the restore point are removed.</p>'},
        {'q': 'Does Reset this PC delete my programs?', 'a': '<p>Yes, with either choice. Keep my files keeps your own files but removes every program you installed, so you&rsquo;ll need to reinstall Office, printer software and the rest. Windows leaves a list of them on the desktop.</p>'},
        {'q': 'What is the difference between System Restore and Reset this PC?', 'a': '<p>System Restore goes back to a snapshot of Windows from an earlier day and keeps your files and most programs. Reset this PC reinstalls Windows from scratch and removes your programs, and can remove your files too.</p>'},
        {'q': 'Why are there no restore points?', 'a': '<p>System Restore is switched off on many PCs. Search for Create a restore point, select C:, click Configure and choose Turn on system protection. Restore points are also deleted when the space set aside for them fills up.</p>'},
        {'q': 'Can I undo System Restore?', 'a': '<p>Yes, if it was run from Windows: open System Restore again and choose Undo System Restore. A restore run from the recovery screen can&rsquo;t be undone.</p>'},
        {'q': 'Should I choose Cloud download or Local reinstall?', 'a': '<p>Cloud download fetches a fresh copy of Windows and is better when Windows itself is damaged. Local reinstall is quicker on a slow connection. Both end in the same place.</p>'},
        {'q': 'How long does Reset this PC take?', 'a': '<p>Usually an hour or two, sometimes longer on an older PC with a hard drive. Keep a laptop plugged in and don&rsquo;t switch it off part-way.</p>'},
        {'q': 'Can you do it for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, back up your files first, and use the lightest fix that works. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/windows-update-stuck/">Windows Update stuck</a>, <a href="/blue-screen-stop-codes/">blue screen stop codes</a>, <a href="/what-windows-backup-backs-up/">what the Windows Backup app backs up</a>, <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a>, <a href="/how-to-speed-up-a-slow-computer/">speeding up a slow computer</a> and <a href="/computer-asking-for-bitlocker-recovery-key/">BitLocker recovery key</a>.</p>',
}

# ============================================================ 16. Blue screen stop codes
# Stop code names and numbers as Windows reports them (Microsoft's bug check code reference): 0xEF CRITICAL_PROCESS_DIED,
# 0xA IRQL_NOT_LESS_OR_EQUAL, 0x133 DPC_WATCHDOG_VIOLATION, 0x1A MEMORY_MANAGEMENT, 0x50 PAGE_FAULT_IN_NONPAGED_AREA,
# 0x3B SYSTEM_SERVICE_EXCEPTION, 0x139 KERNEL_SECURITY_CHECK_FAILURE, 0x116 VIDEO_TDR_FAILURE, 0x124 WHEA_UNCORRECTABLE_ERROR,
# 0x7B INACCESSIBLE_BOOT_DEVICE, 0x154 UNEXPECTED_STORE_EXCEPTION. Causes are said as "usually", never as a diagnosis.
BSOD = {
    'slug': 'blue-screen-stop-codes',
    'title': 'Blue Screen Stop Codes: What Yours Means and What to Do',
    'metaDesc': 'CRITICAL_PROCESS_DIED, IRQL_NOT_LESS_OR_EQUAL, MEMORY_MANAGEMENT? What the stop code on a blue (or black) screen usually means, and the fixes in order.',
    'ogTitle': 'Blue screen stop codes: what yours means and what to do',
    'crumbName': 'Blue Screen Stop Codes',
    'eyebrow': '// BLUE SCREEN, OR BLACK?',
    'h1': 'Blue screen <em class="grad grad--cyan">stop codes</em>: what yours means',
    'lede': 'The PC stopped with &ldquo;Your device ran into a problem and needs to restart&rdquo; and a code in capitals. That code is the most useful clue you&rsquo;ll get. Here&rsquo;s what the common ones usually mean, how to find the code again after the restart, and what to try, in order.',
    'chips': ['The common codes', 'Find it after the restart', 'Fixes in order'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Look up your code', '#s1'],
    'ctaHead': 'Still getting blue screens?',
    'ctaSub': 'With your permission we connect to your Windows PC, read its crash record and dump files, and find what&rsquo;s behind it. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Once, then never again', 'Not worth worrying about. Note the code in case it comes back.'),
        ('Missed the code?', 'Reliability Monitor and Event Viewer keep it after the restart.'),
        ('Driver codes', 'IRQL_NOT_LESS_OR_EQUAL, SYSTEM_SERVICE_EXCEPTION, DPC_WATCHDOG_VIOLATION: update or roll back drivers.'),
        ('Memory codes', 'MEMORY_MANAGEMENT, PAGE_FAULT_IN_NONPAGED_AREA: run Windows Memory Diagnostic.'),
        ('Windows or drive codes', 'CRITICAL_PROCESS_DIED, UNEXPECTED_STORE_EXCEPTION: repair Windows files and check the drive.'),
        ('Back up first', 'Repeated blue screens can mean a drive on its way out. Copy your files today.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE CODES', 'h2': 'What the common stop codes usually mean',
         'html': '<p>Each code says what Windows was doing when it had to stop, not always why. These are the ones we see most, with the number Windows records alongside (you&rsquo;ll need it in step 2):</p>'
                 '<ul>'
                 '<li><strong>CRITICAL_PROCESS_DIED</strong> (0xEF): a part of Windows it can&rsquo;t run without stopped. Usually damaged Windows files, a failing drive, or a driver. Repair Windows&rsquo; files and check the drive.</li>'
                 '<li><strong>IRQL_NOT_LESS_OR_EQUAL</strong> (0xA): a driver tried to use memory it shouldn&rsquo;t. Usually a driver, sometimes faulty memory. Update or roll back recent drivers.</li>'
                 '<li><strong>DPC_WATCHDOG_VIOLATION</strong> (0x133): a driver took too long to answer. Often the drive&rsquo;s own driver or its firmware. Install the maker&rsquo;s storage and chipset updates.</li>'
                 '<li><strong>MEMORY_MANAGEMENT</strong> (0x1A): Windows found its memory in a state it didn&rsquo;t expect. Often faulty memory (RAM). Run Windows Memory Diagnostic.</li>'
                 '<li><strong>PAGE_FAULT_IN_NONPAGED_AREA</strong> (0x50): something asked for memory that wasn&rsquo;t there. Faulty memory, a driver, or security software.</li>'
                 '<li><strong>SYSTEM_SERVICE_EXCEPTION</strong> (0x3B): a driver or a part of Windows went wrong. The file named on the screen (if there is one) points to the driver.</li>'
                 '<li><strong>KERNEL_SECURITY_CHECK_FAILURE</strong> (0x139): Windows found its own data damaged. Drivers, faulty memory or damaged Windows files.</li>'
                 '<li><strong>VIDEO_TDR_FAILURE</strong> (0x116): the graphics card stopped answering. Update the graphics driver from the maker; on a desktop, check the card isn&rsquo;t overheating.</li>'
                 '<li><strong>WHEA_UNCORRECTABLE_ERROR</strong> (0x124): the hardware itself reported an error. Overheating, a failing part, or settings pushed beyond the maker&rsquo;s (overclocking).</li>'
                 '<li><strong>UNEXPECTED_STORE_EXCEPTION</strong> (0x154): usually the drive, sometimes security software. Check the drive&rsquo;s health first.</li>'
                 '<li><strong>INACCESSIBLE_BOOT_DEVICE</strong> (0x7B): Windows couldn&rsquo;t reach its own drive while starting. A failing drive, a changed setting in the BIOS, or an update gone wrong.</li>'
                 '</ul>'
                 '<p><strong>Is the screen black, not blue?</strong> Windows 11 changed it in 2025: up-to-date PCs show the same message and code on a black screen. Everything on this page applies.</p>'},
        {'eyebrow': '/02 &mdash; FIND THE CODE AGAIN', 'h2': 'Missed the code? Windows wrote it down',
         'html': '<ol>'
                 '<li>Click Start, type <strong>reliability</strong> and open <strong>View reliability history</strong>.</li>'
                 '<li>Click the day with a red cross, then the line that says <strong>Windows</strong> and <strong>Shut down unexpectedly</strong> (or <strong>Windows stopped working</strong>), and choose <strong>View technical details</strong>.</li>'
                 '<li>The code is next to <strong>BCCode</strong>, as a number: <strong>ef</strong> is 0xEF (CRITICAL_PROCESS_DIED), <strong>1a</strong> is 0x1A, and so on. Match it to the list above.</li>'
                 '</ol>'
                 '<p>Event Viewer has it too: Windows Logs, <strong>System</strong>, an event from <strong>BugCheck</strong> (ID 1001). More on reading the record in <a href="/reliability-monitor/">Reliability Monitor</a>.</p>'},
        {'eyebrow': '/03 &mdash; WHAT TO TRY, IN ORDER', 'h2': 'What to try, in order',
         'html': '<ol>'
                 '<li><strong>Back up your files</strong> to a USB drive or OneDrive. If the drive is the cause, it may not last.</li>'
                 '<li><strong>Undo what changed.</strong> Started after an update, a new program, a new device or a driver? Uninstall it, or use <a href="/system-restore-vs-reset-this-pc/">System Restore</a> to a day before.</li>'
                 '<li><strong>Get the updates.</strong> Settings, Windows Update, then <strong>Advanced options</strong>, <strong>Optional updates</strong> for drivers. For graphics, storage and chipset drivers, the PC or part maker&rsquo;s own site is usually newer.</li>'
                 '<li><strong>Check the drive:</strong> <a href="/how-to-check-ssd-health/">how to check your drive&rsquo;s health</a>.</li>'
                 '<li><strong>Test the memory:</strong> Start, type <strong>Windows Memory Diagnostic</strong>, choose <strong>Restart now and check for problems</strong>. Any error reported means faulty memory.</li>'
                 '<li><strong>Repair Windows&rsquo; files:</strong> in Terminal (Admin), <strong>DISM /Online /Cleanup-Image /RestoreHealth</strong>, then <strong>sfc /scannow</strong>. Step by step in <a href="/windows-update-stuck/">Windows Update stuck</a>.</li>'
                 '<li><strong>Check it isn&rsquo;t overheating:</strong> a laptop on a bed or a dusty desktop can stop with hardware codes. See <a href="/laptop-overheating/">laptop overheating</a>.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; IT WON&rsquo;T START', 'h2': 'When it blue-screens before Windows starts',
         'html': '<p>After two or three failed starts Windows opens <strong>Automatic Repair</strong>. Choose <strong>Advanced options</strong>, then:</p>'
                 '<ul>'
                 '<li><strong>Troubleshoot</strong>, <strong>Advanced options</strong>, <strong>Uninstall Updates</strong>, if it started after an update.</li>'
                 '<li><strong>System Restore</strong>, if there&rsquo;s a restore point from before.</li>'
                 '<li><strong>Startup Settings</strong>, <strong>Restart</strong>, then <strong>4</strong> for Safe Mode, which starts Windows with only its own drivers. If it&rsquo;s fine there, a driver or a program is the cause.</li>'
                 '</ul>'
                 '<p>Stuck on the maker&rsquo;s logo instead? See <a href="/laptop-stuck-on-logo-wont-boot/">laptop stuck on the logo</a>.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app read the crash record', 'html': '__APP_BOX_BSOD__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We can read the dump files Windows saves at each blue screen, which name the driver involved. If it&rsquo;s hardware, we collect the PC and test it on the bench: see <a href="/computer-repairs/">computer repairs</a>.')},
    ],
    'howToName': 'How to fix a blue screen from its stop code',
    'howToSteps': [
        {'name': 'Find the stop code', 'text': 'Note the code on the screen, or open View reliability history, click the red cross and View technical details: the BCCode is the code.'},
        {'name': 'Back up your files', 'text': 'Copy your photos and documents somewhere safe in case the drive is failing.'},
        {'name': 'Undo what changed', 'text': 'Uninstall a recent program, driver or update, or use System Restore to a day before.'},
        {'name': 'Update drivers', 'text': 'Settings, Windows Update, Advanced options, Optional updates, and the PC maker\u2019s own drivers.'},
        {'name': 'Test the drive and memory', 'text': 'Check the drive\u2019s health, and run Windows Memory Diagnostic.'},
        {'name': 'Repair Windows files', 'text': 'In Terminal (Admin), run DISM /Online /Cleanup-Image /RestoreHealth, then sfc /scannow.'},
    ],
    'faqs': [
        {'q': 'What causes a blue screen?', 'a': '<p>Usually a driver, faulty memory, a failing drive, damaged Windows files or overheating. The stop code narrows it down; the list on this page says what each common one usually means.</p>'},
        {'q': 'Is one blue screen something to worry about?', 'a': '<p>Not usually. A single one after an update or a new device often never comes back. Note the code; if it happens again, work through the steps.</p>'},
        {'q': 'What does CRITICAL_PROCESS_DIED mean?', 'a': '<p>A part of Windows that it can&rsquo;t run without stopped unexpectedly. Damaged Windows files, a failing drive and drivers are the usual causes: repair Windows&rsquo; files with DISM and sfc /scannow, and check the drive&rsquo;s health.</p>'},
        {'q': 'How do I find the stop code after the PC restarted?', 'a': '<p>Open View reliability history, click the day with the red cross, the Shut down unexpectedly line, then View technical details. The BCCode is the stop code as a number.</p>'},
        {'q': 'Why is my blue screen black?', 'a': '<p>Windows 11 changed it in 2025. Up-to-date PCs show the same message and stop code on a black background.</p>'},
        {'q': 'Can a virus cause a blue screen?', 'a': '<p>It can, but it&rsquo;s much less common than drivers and hardware. Two security programs running at once are a more likely cause than a virus.</p>'},
        {'q': 'Will I lose my files?', 'a': '<p>Not from a blue screen itself. But a failing drive can cause them, so back up your files as soon as you can.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Usually we can find the cause remotely by reading the crash record and dump files. If it&rsquo;s a hardware fault, we collect the PC and repair it on the bench.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a>, <a href="/reliability-monitor/">Reliability Monitor</a>, <a href="/system-restore-vs-reset-this-pc/">System Restore or Reset this PC?</a>, <a href="/how-to-check-ssd-health/">checking your drive&rsquo;s health</a>, <a href="/laptop-overheating/">laptop overheating</a> and <a href="/laptop-stuck-on-logo-wont-boot/">stuck on the logo</a>.</p>',
}

# ============================================================ 17. Antimalware Service Executable
# MsMpEng.exe = Microsoft Defender Antivirus's own engine (Microsoft Learn). Set-MpPreference -ScanAvgCPULoadFactor: the most a
# scan should use, default 50 (scheduled and custom scans; not real-time). Tamper protection blocks switching Defender off by
# registry. With another antivirus registered Windows puts Defender in passive mode by itself.
DEFENDER = {
    'slug': 'antimalware-service-executable-high-cpu',
    'title': 'Antimalware Service Executable High CPU or Disk? Fix It',
    'metaDesc': 'Antimalware Service Executable slowing your PC? It\'s Microsoft Defender scanning. When to let it finish, the real causes, and fixes that keep you protected.',
    'ogTitle': 'Antimalware Service Executable using high CPU or disk: what to do',
    'crumbName': 'Antimalware Service Executable',
    'eyebrow': '// SOMETHING IS EATING THE PC',
    'h1': 'Antimalware Service Executable <em class="grad grad--cyan">slowing your PC</em>?',
    'lede': 'Task Manager shows Antimalware Service Executable near the top, the fan is roaring and everything is slow. It&rsquo;s not a virus: it&rsquo;s Microsoft Defender, Windows&rsquo; own antivirus, doing a scan. Usually it settles by itself. When it doesn&rsquo;t, there&rsquo;s a reason, and switching your antivirus off isn&rsquo;t the fix.',
    'chips': ['Not a virus', 'Why it gets busy', 'Fixes that keep you safe'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Why it gets busy', '#s1'],
    'ctaHead': 'Still slow after all that?',
    'ctaSub': 'With your permission we connect to your Windows PC, find what&rsquo;s keeping Defender busy and sort it, without leaving you unprotected. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'MsMpEng.exe: Microsoft Defender, the antivirus built into Windows.'),
        ('Busy for 10 to 30 minutes', 'A scan, often after an update or first thing in the morning. Let it finish.'),
        ('Busy all day, every day', 'Two security programs, a huge folder it keeps rescanning, or a slow hard drive.'),
        ('Lower its share', 'PowerShell (Admin): Set-MpPreference -ScanAvgCPULoadFactor 30.'),
        ('Don&rsquo;t switch it off', 'Registry tricks are blocked by tamper protection and leave the PC unprotected.'),
        ('Old hard drive?', 'Disk at 100 per cent is usually the drive, not Defender. An SSD fixes it for good.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT IS', 'h2': 'What Antimalware Service Executable is, and why it gets busy',
         'html': '<p>It&rsquo;s the engine of <strong>Microsoft Defender Antivirus</strong>; its file is called <strong>MsMpEng.exe</strong>. It checks each file as it&rsquo;s opened, downloaded or copied, and scans the whole PC from time to time. Both use the processor and the drive.</p>'
                 '<p>It gets busy for good reasons: a <strong>scan</strong> (Windows runs them when it thinks you&rsquo;re not using the PC, which on a PC that&rsquo;s only switched on when you need it, means while you are), <strong>after a Windows update</strong> or a new set of virus definitions, and when you <strong>copy or unzip lots of files</strong>.</p>'
                 '<p><strong>Is it really Defender?</strong> In Task Manager, right-click it and choose <strong>Open file location</strong>. The real one is in a folder under <strong>C:\\ProgramData\\Microsoft\\Windows Defender\\Platform</strong> (or <strong>C:\\Program Files\\Windows Defender</strong> on older PCs). Anywhere else: ring us.</p>'},
        {'eyebrow': '/02 &mdash; FIRST', 'h2': 'First: let it finish',
         'html': '<ol>'
                 '<li>Open <strong>Windows Security</strong> (Start, type Windows Security), then <strong>Virus &amp; threat protection</strong>. If a scan is running, it shows here with its progress.</li>'
                 '<li>Leave the PC on and plugged in for 30 minutes. A quick scan takes minutes; a full scan on a big drive can take an hour or more.</li>'
                 '<li>Restart afterwards and check Task Manager again. If it&rsquo;s quiet now, that was all it was.</li>'
                 '</ol>'
                 '<p>Leaving the PC switched on for an hour once a week, plugged in and idle, gives Defender its chance to scan when you don&rsquo;t need the PC.</p>'},
        {'eyebrow': '/03 &mdash; BUSY ALL THE TIME', 'h2': 'Busy all the time? The usual causes',
         'html': '<ul>'
                 '<li><strong>Two security programs.</strong> Norton, McAfee or another antivirus alongside Defender, or an old one that was never removed properly. Normally Windows puts Defender to rest when another is in charge; when that goes wrong, they fight. Keep one: uninstall the other in Settings, Apps, then restart.</li>'
                 '<li><strong>Something it keeps rescanning:</strong> a big folder that changes all the time, such as a game library, a backup drive or a folder of virtual machines. See the next section.</li>'
                 '<li><strong>A slow hard drive.</strong> If Task Manager shows the <strong>disk</strong> at 100 per cent, not the processor, the drive is the bottleneck: an old spinning hard drive struggles with any scan. Replacing it with an SSD fixes it for good: <a href="/hard-drive-upgrade/">hard drive upgrade</a>.</li>'
                 '<li><strong>Something was found.</strong> Check Protection history in Windows Security: a threat it keeps finding and removing can keep it busy.</li>'
                 '<li><strong>Windows itself is behind.</strong> Install every update, including Defender&rsquo;s own, then restart.</li>'
                 '</ul>'},
        {'eyebrow': '/04 &mdash; FIXES THAT KEEP YOU SAFE', 'h2': 'Make it lighter, without switching it off',
         'html': '<ol>'
                 '<li><strong>Lower how much of the processor a scan may use.</strong> Right-click Start, choose <strong>Terminal (Admin)</strong>, say Yes, and type <strong>Set-MpPreference -ScanAvgCPULoadFactor 30</strong>. Scans then aim for about 30 per cent instead of 50, so they take longer but you notice them less. It doesn&rsquo;t change the checking of each file as it&rsquo;s opened.</li>'
                 '<li><strong>Leave a folder out, only if you trust everything in it.</strong> Windows Security, Virus &amp; threat protection, Manage settings, <strong>Exclusions</strong>. A game library from Steam or a folder of your own work files, perhaps; never Downloads, the Desktop or a whole drive. Anything in an excluded folder isn&rsquo;t checked at all.</li>'
                 '</ol>'
                 '<p><strong>What not to do:</strong> switch Defender off with a registry change or a &ldquo;tweak&rdquo; program. Tamper protection blocks most of them, the rest leave your PC with no antivirus at all, and the guides that suggest them are often older than Windows 11.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app check what&rsquo;s protecting the PC', 'html': '__APP_BOX_DEFENDER__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra=' We find what&rsquo;s keeping Defender busy and sort it with one antivirus left on duty. For a slow PC in general, see <a href="/how-to-speed-up-a-slow-computer/">speeding up a slow computer</a>.')},
    ],
    'howToName': 'How to stop Antimalware Service Executable slowing your PC',
    'howToSteps': [
        {'name': 'Let the scan finish', 'text': 'Open Windows Security, Virus & threat protection, and leave the PC on and plugged in until any scan finishes.'},
        {'name': 'Keep one antivirus', 'text': 'If another antivirus is installed alongside Defender, uninstall one of them in Settings, Apps, and restart.'},
        {'name': 'Install updates', 'text': 'Install every Windows and Defender update, then restart.'},
        {'name': 'Lower the scan share', 'text': 'In Terminal (Admin), type Set-MpPreference -ScanAvgCPULoadFactor 30.'},
        {'name': 'Check the drive', 'text': 'If the disk shows 100 per cent in Task Manager, an old hard drive is the bottleneck: an SSD fixes it.'},
    ],
    'faqs': [
        {'q': 'What is Antimalware Service Executable?', 'a': '<p>It&rsquo;s Microsoft Defender Antivirus, the antivirus built into Windows. Its file is MsMpEng.exe. It checks files as they&rsquo;re opened and scans the PC from time to time.</p>'},
        {'q': 'Is Antimalware Service Executable a virus?', 'a': '<p>No, not the real one. Right-click it in Task Manager and choose Open file location: it should be in a Windows Defender folder under ProgramData or Program Files.</p>'},
        {'q': 'Why is it using so much CPU?', 'a': '<p>Usually a scan, often after an update. If it&rsquo;s busy all day, the usual causes are a second security program fighting it, a large folder it keeps rescanning, or a slow hard drive.</p>'},
        {'q': 'Can I disable Antimalware Service Executable?', 'a': '<p>Not safely. It&rsquo;s your antivirus. If you install another antivirus, Windows rests Defender by itself. Lower its scan share instead, as on this page.</p>'},
        {'q': 'Why is my disk at 100 per cent?', 'a': '<p>On a PC with an old spinning hard drive, almost any scan or update fills the disk. Replacing it with an SSD is the fix that lasts.</p>'},
        {'q': 'Does Norton or McAfee replace Defender?', 'a': '<p>Yes, while it&rsquo;s installed and up to date, Windows puts Defender in the background. If its subscription runs out, switch Defender back on or renew: don&rsquo;t keep both running in full.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Usually, yes: with your permission we connect to your Windows PC and find what&rsquo;s keeping it busy while you watch.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-speed-up-a-slow-computer/">speeding up a slow computer</a>, <a href="/why-is-my-computer-slow/">why is my computer slow?</a>, <a href="/how-to-choose-antivirus/">choosing antivirus</a>, <a href="/virus-threat-protection-managed-by-your-organization/">virus &amp; threat protection is managed by your organisation</a>, <a href="/stop-programs-starting-with-windows/">stop programs starting with Windows</a> and <a href="/smart-app-control-blocked-an-app/">Smart App Control blocked an app</a>.</p>',
}

# ============================================================ 18. Smart App Control blocked an app
# Microsoft Support (Smart App Control FAQ): Windows 11 22H2+, on clean installs; Evaluation / On / Off; no per-app exceptions;
# switching it off has been one-way on most PCs (back on only after a reinstall or reset). Different from SmartScreen's
# "Windows protected your PC" (which has Run anyway).
SAC = {
    'slug': 'smart-app-control-blocked-an-app',
    'title': 'Smart App Control Blocked an App? What It Means, What to Do',
    'metaDesc': 'Smart App Control blocked an app that may be unsafe? Why it happens, why there\'s no Allow button, and your safe choices before switching it off.',
    'ogTitle': 'Smart App Control blocked an app: what it means and what to do',
    'crumbName': 'Smart App Control Blocked an App',
    'eyebrow': '// WINDOWS BLOCKED A PROGRAM',
    'h1': 'Smart App Control <em class="grad grad--cyan">blocked an app</em>?',
    'lede': 'You tried to open or install something and Windows 11 said &ldquo;Smart App Control blocked an app that may be unsafe&rdquo;, with no button to run it anyway. That&rsquo;s deliberate, and it doesn&rsquo;t always mean the program is harmful. Here&rsquo;s why it happens, your safe choices, and what switching it off really means.',
    'chips': ['Why there&rsquo;s no Allow button', 'Safe choices first', 'Off can be one-way'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Your choices', '#s2'],
    'ctaHead': 'Not sure whether to trust it?',
    'ctaSub': 'With your permission we connect to your Windows 11 PC, check the program and install it the safe way. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'A Windows 11 protection that only lets programs run that Microsoft knows to be safe, or that are signed by their maker.'),
        ('No Allow button', 'On purpose: it has no exceptions list. It&rsquo;s on, or it&rsquo;s off.'),
        ('Try first', 'The newest version from the maker&rsquo;s own website, or the Microsoft Store version.'),
        ('Switching it off', 'Windows Security, App &amp; browser control, Smart App Control settings, Off.'),
        ('Off can be one-way', 'On most PCs it can only be switched back on by resetting Windows.'),
        ('Not the same as SmartScreen', '&ldquo;Windows protected your PC&rdquo; is SmartScreen, and does have Run anyway.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHY IT BLOCKED IT', 'h2': 'Why Smart App Control blocks programs',
         'html': '<p>Smart App Control is a Windows 11 protection that checks every program before it runs. It lets a program through when Microsoft&rsquo;s cloud service knows it to be safe, or when its maker has <strong>signed</strong> it with a certificate. Anything it can&rsquo;t vouch for is blocked.</p>'
                 '<p>So it blocks plenty of harmless things: small free tools, older programs, things written by one person, and programs whose makers never paid for a signing certificate. It&rsquo;s strict on purpose, because it&rsquo;s aimed at people who mostly use well-known programs.</p>'
                 '<p>It&rsquo;s only switched on for PCs that started with a <strong>fresh copy of Windows 11</strong> (a new PC, or a reset). PCs upgraded from Windows 10 have it off. When it&rsquo;s new it runs in <strong>Evaluation</strong> mode, watching how you use the PC, then switches itself on or off.</p>'
                 '<p><strong>Not the same as &ldquo;Windows protected your PC&rdquo;.</strong> That blue box is SmartScreen, checking downloads, and it has <strong>More info</strong>, <strong>Run anyway</strong>. Smart App Control has no such button.</p>'},
        {'eyebrow': '/02 &mdash; YOUR CHOICES', 'h2': 'Your safe choices, before switching anything off',
         'html': '<ol>'
                 '<li><strong>Get it from the maker&rsquo;s own website</strong>, not a download site, and get the newest version. Many makers sign their newer versions, which Smart App Control lets through.</li>'
                 '<li><strong>Look for it in the Microsoft Store.</strong> Store programs are checked and run without being blocked.</li>'
                 '<li><strong>Look for an alternative</strong> that does the same job and is well known: there usually is one.</li>'
                 '<li><strong>Ask the maker</strong> whether a signed version is coming. Small makers often add it when people ask.</li>'
                 '<li><strong>Not sure where it came from?</strong> Don&rsquo;t run it. Delete it, and check the PC: see <a href="/how-to-know-if-computer-has-virus/">how to tell if your computer has a virus</a>.</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; SWITCHING IT OFF', 'h2': 'Switching Smart App Control off, and what that means',
         'html': '<p>If you trust the program and need it, you can switch Smart App Control off:</p>'
                 '<ol>'
                 '<li>Open <strong>Windows Security</strong> (Start, type Windows Security).</li>'
                 '<li>Choose <strong>App &amp; browser control</strong>, then <strong>Smart App Control settings</strong>.</li>'
                 '<li>Choose <strong>Off</strong>.</li>'
                 '</ol>'
                 '<p><strong>Think before you do.</strong> On most PCs, once it&rsquo;s off, the only way to switch it back on is to <a href="/system-restore-vs-reset-this-pc/">reset Windows</a>. If the settings page still lets you choose On again after switching it off, your Windows is newer and it isn&rsquo;t one-way.</p>'
                 '<p>With it off, the PC is still protected by Microsoft Defender and SmartScreen, as almost every Windows 10 PC always has been. It&rsquo;s one layer less, not none.</p>'},
        {'eyebrow': '/04 &mdash; THE QUICK WAY', 'h2': 'Check Windows&rsquo; other protections are on', 'html': '__APP_BOX_SAC__'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra=' We check the program is what it claims to be, and find a signed version or a safe alternative where there is one.')},
    ],
    'howToName': 'What to do when Smart App Control blocks an app',
    'howToSteps': [
        {'name': 'Get the newest version from the maker', 'text': 'Download it from the maker\u2019s own website, not a download site. Newer versions are often signed.'},
        {'name': 'Try the Microsoft Store', 'text': 'Search the Microsoft Store for the program or a well-known alternative.'},
        {'name': 'Ask the maker', 'text': 'Ask whether a signed version is available or coming.'},
        {'name': 'Switch it off only if you trust it', 'text': 'Windows Security, App & browser control, Smart App Control settings, Off. On most PCs it can only be switched back on by resetting Windows.'},
    ],
    'faqs': [
        {'q': 'Why did Smart App Control block my app?', 'a': '<p>Because Microsoft couldn&rsquo;t vouch for it and it isn&rsquo;t signed by its maker. That happens to plenty of harmless programs, especially small or older ones.</p>'},
        {'q': 'Can I allow just one app?', 'a': '<p>No. Smart App Control has no exceptions list: it&rsquo;s on or off. Try a signed version from the maker&rsquo;s website or the Microsoft Store first.</p>'},
        {'q': 'Can I turn Smart App Control back on?', 'a': '<p>On most PCs, only by resetting Windows. Newer versions of Windows 11 are changing this: if the setting still offers On after you switch it off, yours can.</p>'},
        {'q': 'Is it safe to turn Smart App Control off?', 'a': '<p>Microsoft Defender and SmartScreen still protect the PC, as on almost every Windows 10 PC. It&rsquo;s one layer less, so only do it for a program you trust.</p>'},
        {'q': 'Why is Smart App Control off and greyed out?', 'a': '<p>It&rsquo;s only available on PCs that started with a fresh copy of Windows 11. PCs upgraded from Windows 10, or where it was switched off, show it off.</p>'},
        {'q': 'What is the difference between Smart App Control and SmartScreen?', 'a': '<p>SmartScreen checks downloads and websites, and its &ldquo;Windows protected your PC&rdquo; box has Run anyway. Smart App Control checks every program as it runs and has no way round it.</p>'},
        {'q': 'Can you help?', 'a': '<p>Yes. With your permission we connect to your Windows 11 PC, check the program and install it the safe way. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/old-program-wont-open-on-windows-11/">an old program won&rsquo;t open on Windows 11</a>, <a href="/virus-threat-protection-managed-by-your-organization/">virus &amp; threat protection is managed by your organisation</a>, <a href="/how-to-choose-antivirus/">choosing antivirus</a>, <a href="/antimalware-service-executable-high-cpu/">Antimalware Service Executable slowing the PC</a> and <a href="/link-safety-checker/">is this link safe?</a></p>',
}

# ============================================================ 19. What the Windows Backup app backs up
# Microsoft Support (Back up your Windows PC / Windows Backup): Folders (Desktop, Documents, Pictures, Music, Videos via
# OneDrive folder backup), Apps, Settings, Credentials; needs a Microsoft account; restores when setting up a new PC with
# the same account. Not a system image, no external-drive target. File History (Control Panel) still backs up to a drive.
WINBACKUP = {
    'slug': 'what-windows-backup-backs-up',
    'title': 'What Does the Windows Backup App Actually Back Up?',
    'metaDesc': 'Windows Backup copies some folders to OneDrive, plus app and settings lists. What it leaves out, why it isn\'t a full backup, and how to fill the gaps.',
    'ogTitle': 'What the Windows Backup app actually backs up (and what it doesn\'t)',
    'crumbName': 'What Windows Backup Backs Up',
    'eyebrow': '// IS MY PC BACKED UP?',
    'h1': 'What does <em class="grad grad--cyan">Windows Backup</em> actually back up?',
    'lede': 'Windows 11 has an app called Windows Backup, and it&rsquo;s easy to assume it backs up the whole PC. It doesn&rsquo;t. It copies a few folders to OneDrive and remembers your apps and settings, so a new PC can be set up like the old one. Here&rsquo;s exactly what it covers, what it leaves out, and the simple way to fill the gaps.',
    'chips': ['What it copies', 'What it leaves out', 'A second copy that&rsquo;s yours'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['What it copies', '#s1'],
    'ctaHead': 'Want it set up properly?',
    'ctaSub': 'With your permission we connect to your Windows PC, set up a backup that covers everything that matters, and test that it reads back. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Folders', 'Desktop, Documents, Pictures, Music and Videos, copied to OneDrive.'),
        ('Apps', 'A list of your apps, so a new PC can offer to put them back. Not the programs themselves.'),
        ('Settings and passwords', 'Windows preferences, and saved Wi-Fi and other sign-in details.'),
        ('Left out', 'Downloads, other drives, other folders, and a copy of Windows and your programs.'),
        ('The catch', 'It uses OneDrive: 5 GB free, and a file deleted on the PC is deleted there too.'),
        ('Fill the gap', 'File History to a USB drive: a second copy that&rsquo;s yours, with older versions.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT COPIES', 'h2': 'What Windows Backup copies',
         'html': '<p>Open it from Start (type <strong>Windows Backup</strong>) or <strong>Settings</strong>, <strong>Accounts</strong>, <strong>Windows backup</strong>. It needs a Microsoft account, and it has four parts:</p>'
                 '<ul>'
                 '<li><strong>Folders:</strong> Desktop, Documents, Pictures, Music and Videos. These are copied to <strong>OneDrive</strong> and stay in step with it, which is the same thing as OneDrive folder backup.</li>'
                 '<li><strong>Apps:</strong> a list of the apps on the PC and the ones pinned to Start and the taskbar, so a new PC can offer to put them back. Store apps come back; most other programs, such as Office or printer software, you reinstall yourself.</li>'
                 '<li><strong>Settings:</strong> things like your desktop picture, language, accessibility and other preferences.</li>'
                 '<li><strong>Credentials:</strong> saved Wi-Fi passwords and other sign-in details Windows keeps.</li>'
                 '</ul>'
                 '<p>It shines when you get a <strong>new PC</strong>: sign in with the same Microsoft account during set-up, choose to restore, and your folders, apps and settings come across.</p>'},
        {'eyebrow': '/02 &mdash; WHAT IT LEAVES OUT', 'h2': 'What it leaves out',
         'html': '<ul>'
                 '<li><strong>Downloads</strong>, and any folder that isn&rsquo;t one of the five, such as a folder you made on C: for your accounts.</li>'
                 '<li><strong>Other drives</strong>, such as a D: drive or a USB drive.</li>'
                 '<li><strong>Windows and your programs.</strong> It isn&rsquo;t a copy of the whole PC (a &ldquo;system image&rdquo;): if the drive fails, you start with fresh Windows and reinstall.</li>'
                 '<li><strong>Emails kept on the PC</strong> by older email programs, in files outside those folders. Email that lives online, such as Outlook.com, Gmail or Microsoft 365, is already kept by the provider.</li>'
                 '<li><strong>Anything over your OneDrive space.</strong> The free plan is 5 GB, which photos fill quickly. When it&rsquo;s full, new files stop being copied.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; THE CATCH', 'h2': 'The catch: OneDrive is a mirror, not a separate copy',
         'html': '<p>Because the folders stay in step with OneDrive, <strong>delete a file on the PC and it&rsquo;s deleted in OneDrive too</strong>. A file that gets damaged, or locked by ransomware, is replaced by the damaged copy online. OneDrive&rsquo;s recycle bin and version history can rescue you for a while (30 days for deleted files on a personal account), but it isn&rsquo;t the same as a copy kept apart.</p>'
                 '<p>It also changes where your files live: once it&rsquo;s on, your Desktop and Documents are inside the OneDrive folder. If that surprised you, see <a href="/onedrive-moved-my-desktop-and-documents/">OneDrive moved my Desktop and Documents</a>.</p>'},
        {'eyebrow': '/04 &mdash; FILL THE GAP', 'h2': 'Fill the gap: a second copy on a USB drive',
         'html': '<p>The simple, solid set-up for a home PC is <strong>two copies</strong>: OneDrive for convenience, and a USB drive you own. Windows still has File History built in for that:</p>'
                 '<ol>'
                 '<li>Plug in a USB drive bigger than your files (the app below tells you how big they are).</li>'
                 '<li>Click Start, type <strong>File History</strong> and open it (it&rsquo;s in Control Panel).</li>'
                 '<li>Check it has found the drive and click <strong>Turn on</strong>. Under <strong>Exclude folders</strong> and <strong>Advanced settings</strong> you can choose how often it copies and how long it keeps old versions.</li>'
                 '<li>To get something back, open File History and click <strong>Restore personal files</strong>, or right-click a folder, Properties, <strong>Previous Versions</strong>.</li>'
                 '</ol>'
                 '<p>File History copies your user folders, and keeps <strong>older versions</strong>, so a file deleted or spoiled last week is still there. Plug the drive in regularly, and keep it unplugged in between, so ransomware can&rsquo;t reach it. If it ever says &ldquo;Reconnect your drive&rdquo;, see <a href="/reconnect-your-file-history-drive/">File History says reconnect your drive</a>. For photos in particular, see <a href="/how-to-back-up-your-photos/">how to back up your photos</a>.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app check your backup', 'html': '__APP_BOX_BACKUP__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We set up a backup that covers everything that matters to you, and test that a file reads back. For businesses, see <a href="/backup-support/">backup support</a>.')},
    ],
    'howToName': 'How to make sure your Windows PC is properly backed up',
    'howToSteps': [
        {'name': 'Check Windows Backup', 'text': 'Settings, Accounts, Windows backup: see which folders are copied to OneDrive.'},
        {'name': 'Check your OneDrive space', 'text': 'Make sure OneDrive has room for your folders; the free plan is 5 GB.'},
        {'name': 'Add a USB drive copy', 'text': 'Plug in a USB drive, open File History and click Turn on.'},
        {'name': 'Cover the other folders', 'text': 'Move files from Downloads, other drives or your own folders into Documents or Pictures, so they are copied.'},
        {'name': 'Test it', 'text': 'Restore one file from File History or OneDrive to be sure the copy reads back.'},
    ],
    'faqs': [
        {'q': 'Does Windows Backup back up everything?', 'a': '<p>No. It copies Desktop, Documents, Pictures, Music and Videos to OneDrive, and remembers your apps, settings and saved passwords. Downloads, other drives, other folders, Windows itself and your programs aren&rsquo;t copied.</p>'},
        {'q': 'Does Windows Backup back up to an external drive?', 'a': '<p>No, it only uses OneDrive. For a copy on a USB drive, use File History, which is still in Windows 11 in Control Panel.</p>'},
        {'q': 'Does Windows Backup back up my programs?', 'a': '<p>It saves a list of them so a new PC can offer to put them back. Store apps come back; most other programs need reinstalling.</p>'},
        {'q': 'Is OneDrive a backup?', 'a': '<p>Partly. It keeps a copy online, but it stays in step with the PC: delete or damage a file and the change reaches OneDrive too. Its recycle bin and version history help for a while. A second copy on a USB drive covers what it can&rsquo;t.</p>'},
        {'q': 'Why does Windows Backup say my OneDrive is full?', 'a': '<p>The free OneDrive plan is 5 GB, and your folders are bigger. Either buy more space (Microsoft 365 includes 1 TB), back up fewer folders, or use File History to a USB drive instead.</p>'},
        {'q': 'How do I restore from Windows Backup on a new PC?', 'a': '<p>During the new PC&rsquo;s set-up, sign in with the same Microsoft account and choose to restore from your old PC. Your folders, apps list and settings come across.</p>'},
        {'q': 'Can you set up my backup?', 'a': '<p>Yes. With your permission we connect to your Windows PC, set up a backup that covers your important files, and test that it works. Remote help, usually &pound;60.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-back-up-your-photos/">how to back up your photos</a>, <a href="/onedrive-moved-my-desktop-and-documents/">OneDrive moved my Desktop and Documents</a>, <a href="/stop-using-onedrive-without-losing-files/">stop using OneDrive without losing files</a>, <a href="/onedrive-taking-up-space/">OneDrive taking up space</a>, <a href="/system-restore-vs-reset-this-pc/">System Restore or Reset this PC?</a>, <a href="/restore-windows-7-backup-on-windows-11/">restore an old Windows 7 backup</a>, <a href="/macrium-reflect-free-ended/">Macrium Reflect Free has ended</a> and <a href="/cloud-backup/">cloud backup</a>.</p>',
}

# ============================================================ 20-22. Programs like ours (29 Oct 2026)
# Owner: "research PC service tools like our PC manager ... top five", then "yes build the CCleaner and HP Lenovo pages".
# Research: D:/claude/seo-research/pc-tools-competitors-2026-10-29/FINDINGS.md. Bing Keyword Research, 3 months, UK:
# "ccleaner" 46,833, "hp support assistant" 39,165, "lenovo vantage" 8,400 (the Dell one already has a page:
# dell-supportassist-keeps-popping-up). The app's own verdicts (programs-rules.json, build 47) agree with these pages:
# HP Support Assistant and Lenovo Vantage "ok"; CCleaner "not_needed" (it includes a registry cleaner). Never a ranking of
# programs (no league tables): the CCleaner page compares it with what Windows already does, not with rivals.
# Facts: CCleaner 5.33 (Aug-Sep 2017) was compromised at its maker, fixed in 5.34 (Cisco Talos, widely reported);
# Microsoft Defender has flagged CCleaner installers as a potentially unwanted app (bundled offers, BleepingComputer);
# Microsoft's support policy for registry cleaning utilities (support.microsoft.com KB 2563254). HP and Lenovo steps are
# said with care: menu names change between versions.

CCLEANER = {
    'slug': 'do-i-need-ccleaner',
    'title': 'Do You Still Need CCleaner? What Windows Does for Free',
    'metaDesc': 'Is CCleaner safe, and do you need it? What it does, what Windows 10 and 11 already do for free, the registry cleaner question, and how to remove it.',
    'ogTitle': 'Do you still need CCleaner? What Windows already does for free',
    'crumbName': 'Do I Need CCleaner?',
    'eyebrow': '// CCLEANER',
    'h1': 'Do you still need <em class="grad grad--cyan">CCleaner</em>?',
    'lede': 'For years CCleaner was the first thing many people put on a new PC. It&rsquo;s a legitimate program, but Windows 10 and 11 now do most of its job for free, and its registry cleaner is the part Microsoft says it doesn&rsquo;t support. Here&rsquo;s what it does, what Windows already does, and how to decide.',
    'chips': ['What Windows does free', 'The registry question', 'Keep it or remove it'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['What Windows does free', '#s3'],
    'ctaHead': 'Want a second opinion on what&rsquo;s on your PC?',
    'ctaSub': 'With your permission we connect to your Windows PC, look at what&rsquo;s installed and tidy it safely. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Is it safe?', 'It&rsquo;s a legitimate program. Download it only from ccleaner.com and untick any offers.'),
        ('Do you need it?', 'Usually not: Windows 10 and 11 clear junk files, manage startup and uninstall programs for free.'),
        ('The registry cleaner', 'Microsoft says it doesn&rsquo;t support registry cleaners. Leave that part alone.'),
        ('Junk files', 'Settings, System, Storage: Cleanup recommendations, and switch on Storage Sense.'),
        ('Slow PC?', 'Cleaning rarely fixes it. The usual causes are startup programs, a full or failing drive, or an old hard drive.'),
        ('Removing it', 'Settings, Apps, Installed apps, CCleaner, Uninstall. Cancel any paid plan with CCleaner too.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT DOES', 'h2': 'What CCleaner does',
         'html': '<p>CCleaner clears temporary files, browser history and caches, and offers a <strong>registry cleaner</strong>, a startup manager and an uninstaller. Its &ldquo;Health Check&rdquo; runs several of these in one go. The paid versions, sold as yearly subscriptions, add automatic cleaning, monitoring and driver updates.</p>'
                 '<p>All of that is real. The question in 2026 is whether you need a separate program for it.</p>'},
        {'eyebrow': '/02 &mdash; IS IT SAFE?', 'h2': 'Is CCleaner safe?',
         'html': '<p>CCleaner is a legitimate program from a well-known company. Three things are worth knowing:</p>'
                 '<ul>'
                 '<li><strong>The 2017 incident.</strong> Attackers got into the maker&rsquo;s systems and hid malware inside the official CCleaner 5.33, downloaded by millions between August and September 2017. It was found by Cisco&rsquo;s security team and fixed in 5.34. It was a one-off, but it shows why to download only from the maker&rsquo;s own site and keep programs updated.</li>'
                 '<li><strong>Offers during installation.</strong> Microsoft Defender has flagged CCleaner installers as a &ldquo;potentially unwanted app&rdquo; because they offered other software as they installed. Read each screen and untick anything you didn&rsquo;t ask for.</li>'
                 '<li><strong>The registry cleaner.</strong> Microsoft&rsquo;s own support policy says it doesn&rsquo;t support registry cleaning programs, that problems they cause may not be fixable without reinstalling Windows, and that the registry doesn&rsquo;t need cleaning for a PC to run well (<a href="https://support.microsoft.com/en-us/topic/2563254" rel="noopener" target="_blank">Microsoft</a>).</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; WHAT WINDOWS DOES FREE', 'h2': 'What Windows 10 and 11 already do for free',
         'html': '<div class="tblwrap"><table><thead><tr><th>CCleaner job</th><th>Where Windows does it</th></tr></thead><tbody>'
                 '<tr><td>Clear temporary and junk files</td><td>Settings, System, Storage, <strong>Cleanup recommendations</strong> or <strong>Temporary files</strong>. Switch on <strong>Storage Sense</strong> to do it automatically.</td></tr>'
                 '<tr><td>Clear browser history and cache</td><td>In the browser: Ctrl + Shift + Delete in Edge, Chrome and Firefox.</td></tr>'
                 '<tr><td>Stop programs starting with Windows</td><td>Settings, Apps, <strong>Startup</strong>, or Task Manager&rsquo;s Startup apps tab.</td></tr>'
                 '<tr><td>Uninstall programs</td><td>Settings, Apps, <strong>Installed apps</strong>.</td></tr>'
                 '<tr><td>Update drivers</td><td>Windows Update, including <strong>Optional updates</strong>, and the PC maker&rsquo;s own app.</td></tr>'
                 '<tr><td>Clean the registry</td><td>Not needed, and not supported by Microsoft.</td></tr>'
                 '</tbody></table></div>'
                 '<p>Step by step: <a href="/how-to-free-up-storage-space/">freeing up storage space</a> and <a href="/stop-programs-starting-with-windows/">stopping programs starting with Windows</a>.</p>'},
        {'eyebrow': '/04 &mdash; SLOW PC?', 'h2': 'If you got it because the PC is slow',
         'html': '<p>Deleting junk files frees space, but it rarely makes a PC faster. What usually does:</p>'
                 '<ul>'
                 '<li>Fewer programs starting with Windows.</li>'
                 '<li>Enough free space on the C: drive (aim for at least 15 per cent).</li>'
                 '<li>Replacing an old spinning hard drive with an SSD, the biggest single speed-up for an older PC: <a href="/hard-drive-upgrade/">hard drive upgrade</a>.</li>'
                 '<li>Checking the drive isn&rsquo;t failing: <a href="/how-to-check-ssd-health/">how to check your drive&rsquo;s health</a>.</li>'
                 '</ul>'
                 '<p>More in <a href="/how-to-speed-up-a-slow-computer/">how to speed up a slow computer</a>.</p>'},
        {'eyebrow': '/05 &mdash; KEEP IT OR REMOVE IT', 'h2': 'Keep it or remove it?',
         'html': '<p><strong>Keeping it is fine</strong> if you like it: use the cleaning, leave the registry cleaner alone, keep it updated, and say no to offers when it updates.</p>'
                 '<p><strong>To remove it:</strong> Settings, Apps, Installed apps, find <strong>CCleaner</strong>, then <strong>Uninstall</strong>, and restart. Paying for it? Cancel the subscription with CCleaner as well, or it may renew.</p>'
                 '<p>If you&rsquo;d like one place that tells you what&rsquo;s actually wrong instead of cleaning everything, that&rsquo;s why we made our free app, below.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app say what&rsquo;s worth keeping', 'html': '__APP_BOX_CCLEANER__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra=' We look at what&rsquo;s installed, remove what isn&rsquo;t needed and set up Windows&rsquo; own clean-up, so nothing extra has to run.')},
    ],
    'howToName': 'How to clean up a Windows PC without CCleaner',
    'howToSteps': [
        {'name': 'Clear junk files', 'text': 'Settings, System, Storage: open Cleanup recommendations or Temporary files, and switch on Storage Sense.'},
        {'name': 'Clear browser data', 'text': 'In the browser, press Ctrl + Shift + Delete and choose what to clear.'},
        {'name': 'Cut startup programs', 'text': 'Settings, Apps, Startup: switch off what you do not need at start-up.'},
        {'name': 'Remove unused programs', 'text': 'Settings, Apps, Installed apps: uninstall what you no longer use.'},
        {'name': 'Leave the registry alone', 'text': 'Microsoft does not support registry cleaners, and Windows does not need one.'},
    ],
    'faqs': [
        {'q': 'Is CCleaner safe to use?', 'a': '<p>It&rsquo;s a legitimate program. Download it only from ccleaner.com, untick offers during installation, keep it updated and leave its registry cleaner alone.</p>'},
        {'q': 'Do I need CCleaner on Windows 11?', 'a': '<p>Usually not. Windows 11 clears junk files with Storage Sense and Cleanup recommendations, manages startup apps and uninstalls programs for free.</p>'},
        {'q': 'Should I use the registry cleaner?', 'a': '<p>No. Microsoft says it doesn&rsquo;t support registry cleaning programs and that problems they cause may need Windows reinstalling. The registry doesn&rsquo;t need cleaning.</p>'},
        {'q': 'Was CCleaner hacked?', 'a': '<p>In 2017 attackers hid malware in the official CCleaner 5.33. It was found and fixed in 5.34 within weeks. Current versions aren&rsquo;t affected; it&rsquo;s a reminder to download only from the maker and keep programs updated.</p>'},
        {'q': 'Will CCleaner make my PC faster?', 'a': '<p>Rarely by much. Fewer startup programs, enough free space and an SSD in place of an old hard drive make far more difference.</p>'},
        {'q': 'How do I uninstall CCleaner?', 'a': '<p>Settings, Apps, Installed apps, CCleaner, Uninstall, then restart. Cancel any paid subscription with CCleaner too.</p>'},
        {'q': 'Can you tidy my PC for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, remove what isn&rsquo;t needed and set up Windows&rsquo; own clean-up. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-free-up-storage-space/">freeing up storage space</a>, <a href="/how-to-speed-up-a-slow-computer/">speeding up a slow computer</a>, <a href="/stop-programs-starting-with-windows/">stop programs starting with Windows</a>, <a href="/antimalware-service-executable-high-cpu/">Antimalware Service Executable slowing the PC</a>, <a href="/hp-support-assistant-keeps-popping-up/">HP Support Assistant pop-ups</a> and <a href="/lenovo-vantage-keeps-popping-up/">Lenovo Vantage pop-ups</a>.</p>',
}

HPSA = {
    'slug': 'hp-support-assistant-keeps-popping-up',
    'title': 'HP Support Assistant Keeps Popping Up? Turn It Down or Off',
    'metaDesc': 'HP Support Assistant notifications every day? How to switch them off, what you lose if you uninstall it, and how to remove it properly.',
    'ogTitle': 'HP Support Assistant keeps popping up? Turn it down or off',
    'crumbName': 'HP Support Assistant Pop-ups',
    'eyebrow': '// HP SUPPORT ASSISTANT',
    'h1': 'HP Support Assistant <em class="grad grad--cyan">keeps popping up</em>?',
    'lede': 'HP Support Assistant is HP&rsquo;s own app on most HP laptops and desktops. It offers driver and BIOS updates, checks the battery and hardware, and shows your warranty. Its pop-ups can get repetitive. You can quieten them, or remove the app altogether. Here&rsquo;s what each choice means.',
    'chips': ['Quieten it', 'Keep it or remove it', 'Nothing lost that matters'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Turn the notifications off', '#s2'],
    'ctaHead': 'Not sure what to keep on your HP?',
    'ctaSub': 'With your permission we connect to your Windows PC and sort it with you: what to keep, what to remove, and the updates done. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'HP&rsquo;s own app: driver and BIOS updates, battery and hardware checks, warranty.'),
        ('Quieten it', 'In the app: the settings (gear) icon, then Notifications. Or Windows Settings, System, Notifications.'),
        ('Remove it', 'Settings, Apps, Installed apps: HP Support Assistant, then HP Support Solutions Framework.'),
        ('What you lose', 'An easy way to get HP&rsquo;s BIOS updates. Windows Update still brings most drivers.'),
        ('Want it back?', 'Download it free from HP&rsquo;s own website at any time.'),
        ('A pop-up with a phone number?', 'In the web browser, that&rsquo;s a scam, not HP. Close it and don&rsquo;t ring.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT IS', 'h2': 'What HP Support Assistant does',
         'html': '<p>HP Support Assistant comes on most HP PCs. It checks HP&rsquo;s website for <strong>driver, BIOS and software updates</strong> for your exact model, runs <strong>battery and hardware checks</strong>, shows your <strong>warranty</strong>, and links to HP&rsquo;s support. Newer HP PCs may also have the <strong>myHP</strong> app, which does some of the same jobs.</p>'
                 '<p>It&rsquo;s genuine and useful. The trouble is how often it wants your attention.</p>'},
        {'eyebrow': '/02 &mdash; TURN IT DOWN', 'h2': 'Turn off HP Support Assistant notifications',
         'html': '<ol>'
                 '<li>Open <strong>HP Support Assistant</strong> from the Start menu.</li>'
                 '<li>Click the <strong>settings</strong> icon (a gear), then <strong>Notifications</strong>, and switch off the pop-up and tray alerts you don&rsquo;t want.</li>'
                 '<li>If they still appear, switch them off in Windows too: <strong>Settings</strong>, <strong>System</strong>, <strong>Notifications</strong>, then turn <strong>HP Support Assistant</strong> off. Do the same for any other HP app that nags.</li>'
                 '</ol>'
                 '<p>The menu names differ a little between versions. Windows&rsquo; own switch always works, because it blocks the app&rsquo;s notifications at Windows&rsquo; end.</p>'},
        {'eyebrow': '/03 &mdash; REMOVE IT', 'h2': 'Uninstall HP Support Assistant properly',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong>, <strong>Apps</strong>, <strong>Installed apps</strong>.</li>'
                 '<li>Find <strong>HP Support Assistant</strong>, choose <strong>Uninstall</strong>, and follow the steps.</li>'
                 '<li>Then uninstall <strong>HP Support Solutions Framework</strong>, the background part it leaves behind, if it&rsquo;s listed.</li>'
                 '<li><strong>Restart</strong> the PC.</li>'
                 '</ol>'
                 '<p>Use Windows&rsquo; own uninstall, not a third-party &ldquo;remover&rdquo;. You can download HP Support Assistant again free from HP&rsquo;s website whenever you want it back.</p>'},
        {'eyebrow': '/04 &mdash; KEEP IT OR NOT?', 'h2': 'Should you keep it?',
         'html': '<p><strong>Keep it</strong> if you&rsquo;d like HP to offer BIOS updates and check the battery for you: it&rsquo;s the easiest way to keep an HP&rsquo;s firmware current, and BIOS updates fix real problems.</p>'
                 '<p><strong>Remove it</strong> if the pop-ups bother you more than they help. Windows Update still brings most HP drivers, and HP&rsquo;s website has the BIOS for your model when you need it. Before a BIOS update on a PC with BitLocker, suspend BitLocker first: see <a href="/computer-asking-for-bitlocker-recovery-key/">BitLocker recovery key</a>.</p>'},
        {'eyebrow': '/05 &mdash; IS IT REALLY HP?', 'h2': 'A pop-up asking you to ring &ldquo;HP&rdquo;?',
         'html': '<p>HP Support Assistant runs in its own window from the Start menu. A <strong>web browser</strong> pop-up saying your HP is infected and giving a phone number to ring is a scam, not HP: close the browser and don&rsquo;t ring the number. Already rang and let someone in? See <a href="/gave-a-scammer-remote-access/">gave a scammer remote access</a>.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app say what&rsquo;s worth keeping', 'html': '__APP_BOX_MAKERAPP__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra=' We can quieten or remove the HP apps you don&rsquo;t want and do the BIOS update safely, BitLocker included.')},
    ],
    'howToName': 'How to stop HP Support Assistant notifications',
    'howToSteps': [
        {'name': 'Open HP Support Assistant', 'text': 'Open HP Support Assistant from the Start menu.'},
        {'name': 'Switch off its notifications', 'text': 'Click the settings (gear) icon, then Notifications, and switch off the alerts you do not want.'},
        {'name': 'Block them in Windows', 'text': 'Settings, System, Notifications: turn HP Support Assistant off.'},
        {'name': 'Or uninstall it', 'text': 'Settings, Apps, Installed apps: uninstall HP Support Assistant, then HP Support Solutions Framework, and restart.'},
    ],
    'faqs': [
        {'q': 'How do I stop HP Support Assistant pop-ups?', 'a': '<p>In the app, click the settings (gear) icon, then Notifications, and switch them off. If they continue, Settings, System, Notifications, and turn HP Support Assistant off.</p>'},
        {'q': 'Can I uninstall HP Support Assistant?', 'a': '<p>Yes. Settings, Apps, Installed apps: uninstall HP Support Assistant, then HP Support Solutions Framework, and restart. You can download it again free from HP.</p>'},
        {'q': 'Do I need HP Support Assistant?', 'a': '<p>No, Windows works without it. It&rsquo;s the easiest way to get HP&rsquo;s BIOS updates and battery checks, so keep it if you value those.</p>'},
        {'q': 'Is HP Support Assistant a virus?', 'a': '<p>No, it&rsquo;s HP&rsquo;s own program, installed with the PC. A browser pop-up telling you to ring HP is a scam, though.</p>'},
        {'q': 'What is HP Support Solutions Framework?', 'a': '<p>The background part of HP Support Assistant. If you uninstall the app, uninstall this too.</p>'},
        {'q': 'Can you sort it for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC and sort it while you watch. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/lenovo-vantage-keeps-popping-up/">Lenovo Vantage pop-ups</a>, <a href="/dell-supportassist-keeps-popping-up/">Dell SupportAssist pop-ups</a>, <a href="/do-i-need-ccleaner/">do I need CCleaner?</a>, <a href="/how-to-check-laptop-battery-health/">laptop battery health</a> and <a href="/computer-asking-for-bitlocker-recovery-key/">BitLocker recovery key</a>.</p>',
}

VANTAGE = {
    'slug': 'lenovo-vantage-keeps-popping-up',
    'title': 'Lenovo Vantage Keeps Popping Up? Turn It Down or Off',
    'metaDesc': 'Lenovo Vantage messages and pop-ups? How to switch them off, what to set before you remove it (the battery setting), and how to uninstall it.',
    'ogTitle': 'Lenovo Vantage keeps popping up? Turn it down or off',
    'crumbName': 'Lenovo Vantage Pop-ups',
    'eyebrow': '// LENOVO VANTAGE',
    'h1': 'Lenovo Vantage <em class="grad grad--cyan">keeps popping up</em>?',
    'lede': 'Lenovo Vantage is Lenovo&rsquo;s own app on most Lenovo laptops. It handles updates, the warranty and handy laptop settings, including how the battery charges. Its messages and offers can get repetitive. You can quieten them, or remove it, but set the battery the way you want first.',
    'chips': ['Quieten it', 'The battery setting', 'Keep it or remove it'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Turn the messages off', '#s2'],
    'ctaHead': 'Not sure what to keep on your Lenovo?',
    'ctaSub': 'With your permission we connect to your Windows PC and sort it with you: what to keep, what to remove, and the updates done. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'Lenovo&rsquo;s own app: updates, warranty, battery and other laptop settings.'),
        ('Quieten it', 'In Vantage: its settings or preferences, Messages, switch off app features and marketing.'),
        ('Block it in Windows', 'Settings, System, Notifications: turn Lenovo Vantage off.'),
        ('Before removing it', 'Set the battery charging mode the way you want: changing it later needs Vantage.'),
        ('Remove it', 'Settings, Apps, Installed apps: Lenovo Vantage, then Lenovo Vantage Service.'),
        ('Want it back?', 'It&rsquo;s free in the Microsoft Store.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT IS', 'h2': 'What Lenovo Vantage does',
         'html': '<p>Lenovo Vantage comes on most Lenovo laptops and desktops. It checks for <strong>driver, BIOS and software updates</strong> for your model, shows the <strong>warranty</strong>, and holds settings Windows doesn&rsquo;t have, such as the <strong>battery charging mode</strong> (stopping at around 80 per cent to make the battery last longer), keyboard backlight and camera privacy. Business ThinkPads often have <strong>Lenovo Commercial Vantage</strong> instead, which does the same jobs without the offers.</p>'},
        {'eyebrow': '/02 &mdash; TURN IT DOWN', 'h2': 'Turn off Lenovo Vantage messages',
         'html': '<ol>'
                 '<li>Open <strong>Lenovo Vantage</strong> from the Start menu.</li>'
                 '<li>Open its <strong>settings</strong> or <strong>preferences</strong> (the gear, or the arrow by your name at the top right, depending on the version), find <strong>Messages</strong>, and switch off the app feature and marketing messages.</li>'
                 '<li>If messages still appear, switch them off in Windows: <strong>Settings</strong>, <strong>System</strong>, <strong>Notifications</strong>, then turn <strong>Lenovo Vantage</strong> off.</li>'
                 '<li>Want it not to start with Windows at all? <strong>Settings</strong>, <strong>Apps</strong>, <strong>Startup</strong>, and switch it off there.</li>'
                 '</ol>'
                 '<p>Lenovo moves these menus between versions, so the names may differ slightly on yours.</p>'},
        {'eyebrow': '/03 &mdash; BEFORE YOU REMOVE IT', 'h2': 'First: set the battery the way you want',
         'html': '<p>On many Lenovo laptops, Vantage is where you choose how the battery charges: full to 100 per cent, or a <strong>conservation</strong> or threshold mode that stops earlier so the battery wears more slowly, which is good for a laptop that&rsquo;s plugged in most of the time. Without Vantage you can&rsquo;t change it, so set it first.</p>'
                 '<p>Unsure how worn the battery is already? See <a href="/how-to-check-laptop-battery-health/">how to check laptop battery health</a>.</p>'},
        {'eyebrow': '/04 &mdash; REMOVE IT', 'h2': 'Uninstall Lenovo Vantage properly',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong>, <strong>Apps</strong>, <strong>Installed apps</strong>.</li>'
                 '<li>Find <strong>Lenovo Vantage</strong> and choose <strong>Uninstall</strong>.</li>'
                 '<li>Then uninstall <strong>Lenovo Vantage Service</strong>, the background part, if it&rsquo;s listed.</li>'
                 '<li><strong>Restart</strong> the PC.</li>'
                 '</ol>'
                 '<p>You can get Lenovo Vantage back free from the <strong>Microsoft Store</strong> at any time. Driver and BIOS updates are also on Lenovo&rsquo;s support website, and Windows Update brings most drivers.</p>'},
        {'eyebrow': '/05 &mdash; KEEP IT OR NOT?', 'h2': 'Should you keep it?',
         'html': '<p><strong>Keep it</strong> if you use its battery mode, want Lenovo&rsquo;s BIOS updates offered to you, or like its keyboard and camera settings. Quieten the messages instead.</p>'
                 '<p><strong>Remove it</strong> if you never open it and the messages bother you. Windows runs perfectly well without it.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app say what&rsquo;s worth keeping', 'html': '__APP_BOX_MAKERAPP__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us', 'html': _CALL.format(extra=' We can set the battery mode, quieten or remove the Lenovo apps you don&rsquo;t want, and do the BIOS update safely, BitLocker included.')},
    ],
    'howToName': 'How to stop Lenovo Vantage messages and pop-ups',
    'howToSteps': [
        {'name': 'Open Lenovo Vantage', 'text': 'Open Lenovo Vantage from the Start menu.'},
        {'name': 'Switch off its messages', 'text': 'Open its settings or preferences, find Messages and switch off app feature and marketing messages.'},
        {'name': 'Block it in Windows', 'text': 'Settings, System, Notifications: turn Lenovo Vantage off.'},
        {'name': 'Set the battery first', 'text': 'If you will remove Vantage, choose the battery charging mode you want before you do.'},
        {'name': 'Or uninstall it', 'text': 'Settings, Apps, Installed apps: uninstall Lenovo Vantage, then Lenovo Vantage Service, and restart.'},
    ],
    'faqs': [
        {'q': 'How do I stop Lenovo Vantage pop-ups?', 'a': '<p>In Vantage, open its settings or preferences, find Messages and switch off the app feature and marketing messages. If they continue, Settings, System, Notifications, and turn Lenovo Vantage off.</p>'},
        {'q': 'Can I uninstall Lenovo Vantage?', 'a': '<p>Yes. Settings, Apps, Installed apps: uninstall Lenovo Vantage, then Lenovo Vantage Service, and restart. It&rsquo;s free to reinstall from the Microsoft Store.</p>'},
        {'q': 'Do I need Lenovo Vantage?', 'a': '<p>No, Windows works without it. Keep it if you use its battery charging mode or want Lenovo&rsquo;s BIOS updates offered to you.</p>'},
        {'q': 'What happens to the battery setting if I remove Vantage?', 'a': '<p>Set it the way you want first: Vantage is where you change it, so you&rsquo;d need Vantage back to change it again.</p>'},
        {'q': 'Is Lenovo Vantage safe?', 'a': '<p>Yes, it&rsquo;s Lenovo&rsquo;s own app. Keep it updated, as you would any program.</p>'},
        {'q': 'Can you sort it for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC and sort it while you watch. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/hp-support-assistant-keeps-popping-up/">HP Support Assistant pop-ups</a>, <a href="/dell-supportassist-keeps-popping-up/">Dell SupportAssist pop-ups</a>, <a href="/do-i-need-ccleaner/">do I need CCleaner?</a>, <a href="/how-to-check-laptop-battery-health/">laptop battery health</a> and <a href="/how-to-make-your-laptop-battery-last-longer/">making your laptop battery last longer</a>.</p>',
}

# ============================================================ 25. This PC can't run Windows 11 (any make)
# 30 Oct 2026 (owner: "do 1, 2 and 3"; seo-research/pcm-gaps-2026-10-30): Bing, 3 months, "pc health check" 109K (UK 12.2K),
# "pc health check app" 22.8K (UK 2.0K), "pc health check windows 11" 11K (UK 1.2K). Only the Dell page existed.
# Microsoft's requirements: a supported processor (its own list; roughly Intel 8th generation / AMD Ryzen 2000 on), TPM 2.0,
# UEFI firmware with Secure Boot, 4 GB memory, 64 GB storage. tpm.msc shows the TPM's Specification Version; System Information
# shows BIOS Mode (UEFI / Legacy) and Secure Boot State. ESU and the registry workaround worded as the rest of the site
# (windows-10-end-of-life, will-i-lose-files-upgrading-to-windows-11). The app's This PC page names the TPM, Secure Boot and
# processor results itself (Ui.cs "Windows 11 check", build 47).
W11CHECK = {
    'slug': 'this-pc-cant-run-windows-11',
    'title': 'This PC Can&rsquo;t Run Windows 11? What It Means and What to Do',
    'metaDesc': 'PC Health Check says this PC can&rsquo;t run Windows 11? Find which check failed: TPM 2.0, Secure Boot or the processor. Most are settings; if not, here&rsquo;s what to do.',
    'ogTitle': 'This PC can&rsquo;t run Windows 11? What it means and what to do',
    'crumbName': 'This PC Can&rsquo;t Run Windows 11',
    'eyebrow': '// PC HEALTH CHECK SAID NO?',
    'h1': 'This PC can&rsquo;t run <em class="grad grad--cyan">Windows 11</em>? What to do',
    'lede': 'Microsoft&rsquo;s PC Health Check app, or Windows Update, says this PC doesn&rsquo;t meet the requirements. It often doesn&rsquo;t say which one, and plenty of perfectly good PCs fail only because a setting is switched off. Here&rsquo;s how to find the real reason, switch on what can be switched on, and what to do if the PC really is too old.',
    'chips': ['Any make of PC', 'Find the real reason', 'Settings first'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Find which check failed', '#s2'],
    'ctaHead': 'Not sure what yours is telling you?',
    'ctaSub': 'With your permission we connect to your Windows PC, check every Windows 11 requirement and tell you honestly whether it&rsquo;s a setting, an upgrade or time for a new one. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it checks', 'A supported processor, a TPM 2.0 security chip, Secure Boot (UEFI), 4 GB of memory and 64 GB of storage.'),
        ('Often a setting', 'The TPM and Secure Boot are frequently just switched off in the PC&rsquo;s start-up settings.'),
        ('Find the reason', 'In PC Health Check choose See all results, or look in tpm.msc and System Information.'),
        ('Processor too old', 'That one can&rsquo;t be switched on. Windows 10 with Extended Security Updates gets updates until 12 October 2027.'),
        ('Workarounds', 'There are ways to force Windows 11 on, but Microsoft says those PCs aren&rsquo;t entitled to updates.'),
        ('Back up first', 'Before changing start-up settings or upgrading, copy your files somewhere safe.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT CHECKS', 'h2': 'What Windows 11 needs, and which parts trip people up',
         'html': '<p>Microsoft&rsquo;s check looks at five things. Most PCs from the last few years pass the last two easily:</p>'
                 '<ul>'
                 '<li><strong>A supported processor.</strong> Microsoft publishes the list: roughly Intel Core 8th generation (2017 to 2018) or newer, or AMD Ryzen 2000 or newer. This is the only one that&rsquo;s purely about age.</li>'
                 '<li><strong>TPM 2.0.</strong> A security chip, or the same thing built into the processor (Intel calls it PTT, AMD calls it fTPM). Often present but <strong>switched off</strong>.</li>'
                 '<li><strong>Secure Boot, on a UEFI PC.</strong> The PC must start in modern UEFI mode, not the old Legacy (BIOS) mode, with Secure Boot available. Again, often a setting.</li>'
                 '<li><strong>4 GB of memory</strong> and <strong>64 GB of storage</strong>.</li>'
                 '</ul>'
                 '<p>So &ldquo;this PC can&rsquo;t run Windows 11&rdquo; can mean anything from a five-minute setting to a PC that really is too old. Finding out which comes first.</p>'},
        {'eyebrow': '/02 &mdash; FIND THE REASON', 'h2': 'Find which check failed',
         'html': '<ol>'
                 '<li><strong>In PC Health Check,</strong> click <strong>See all results</strong> under the Windows 11 box. Each requirement gets a tick or a cross.</li>'
                 '<li><strong>The TPM:</strong> click Start, type <strong>tpm.msc</strong> and press Enter. Under TPM Manufacturer Information, <strong>Specification Version</strong> should say <strong>2.0</strong>. &ldquo;Compatible TPM cannot be found&rdquo; usually means it&rsquo;s switched off, not missing.</li>'
                 '<li><strong>Secure Boot and UEFI:</strong> click Start, type <strong>System Information</strong> and open it. Look at <strong>BIOS Mode</strong> (UEFI or Legacy) and <strong>Secure Boot State</strong> (On, Off or Unsupported).</li>'
                 '<li><strong>The processor:</strong> the Processor line in the same window gives the model, such as Intel Core i5-7500 or i5-8250U. In most Intel names the first digit after the dash is the generation: 7 is too old, 8 or more is usually fine.</li>'
                 '</ol>'
                 '<p>Our <a href="/computer-spec-checker/#windows-11">Can this PC run Windows 11?</a> check in your browser gives a quick first answer too.</p>'},
        {'eyebrow': '/03 &mdash; SWITCH THEM ON', 'h2': 'When it&rsquo;s the TPM or Secure Boot: switch them on',
         'html': '<p>Both live in the PC&rsquo;s own start-up settings (the firmware, often still called the BIOS), not in Windows. <strong>Back up your files first</strong>, and if the drive is encrypted with BitLocker, have its <a href="/computer-asking-for-bitlocker-recovery-key/">recovery key</a> to hand: changing these settings can make it ask.</p>'
                 '<ol>'
                 '<li><strong>Open the start-up settings:</strong> in Windows 11, Settings, System, Recovery, then <strong>Restart now</strong> next to Advanced startup (Windows 10: Settings, Update &amp; Security, Recovery). Then Troubleshoot, Advanced options, <strong>UEFI Firmware Settings</strong>, Restart. Or tap the maker&rsquo;s key as the PC starts: usually F2 or Delete, F10 on HP, F1 or Enter on Lenovo.</li>'
                 '<li><strong>The TPM:</strong> usually under Security or Advanced. Switch on <strong>TPM</strong>, <strong>Intel PTT</strong> or <strong>AMD fTPM</strong>.</li>'
                 '<li><strong>Secure Boot:</strong> usually under Boot or Security. Switch it on. If the PC is in <strong>Legacy</strong> mode, Secure Boot can&rsquo;t be switched on yet: see below.</li>'
                 '<li><strong>Save and exit</strong> (often F10), let Windows start, then run PC Health Check again.</li>'
                 '</ol>'
                 '<p><strong>Legacy mode is the awkward one.</strong> Switching to UEFI also needs the drive converted to the newer layout (GPT), which Windows&rsquo; own MBR2GPT tool can do without wiping it. Done in the wrong order the PC won&rsquo;t start, so that&rsquo;s one we&rsquo;d do with you, backed up first. On a Dell, see <a href="/dell-this-pc-cant-run-windows-11/">this Dell can&rsquo;t run Windows 11</a> for the exact menus.</p>'},
        {'eyebrow': '/04 &mdash; TOO OLD?', 'h2': 'When the processor is too old',
         'html': '<p>No setting changes the processor. You still have sensible choices:</p>'
                 '<ul>'
                 '<li><strong>Stay on Windows 10 for now, safely.</strong> Enrolled in Extended Security Updates, Windows 10 keeps getting security updates until <strong>12 October 2027</strong>, free for home users who sync their settings to a Microsoft account. See <a href="/windows-10-esu-free-enrolment-help/">enrolling in Extended Security Updates</a>.</li>'
                 '<li><strong>Plan the replacement</strong> before then rather than in a rush. Is it worth upgrading parts or not? Our <a href="/repair-or-replace-advisor/">repair or replace advisor</a> helps, and a <a href="/refurbished-laptops-dorset/">refurbished business laptop</a> that runs Windows 11 costs far less than new.</li>'
                 '<li><strong>Forcing it on.</strong> There are registry workarounds that install Windows 11 on unsupported PCs, but Microsoft warns those machines aren&rsquo;t entitled to updates and the install can be unstable. We don&rsquo;t recommend it for a PC you rely on.</li>'
                 '</ul>'
                 '<p>Worried about your files either way? <a href="/will-i-lose-files-upgrading-to-windows-11/">Will I lose my files upgrading?</a> answers it.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app say which one failed', 'html': '__APP_BOX_W11__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We&rsquo;ll check every requirement, switch on what can be switched on, and back up before any upgrade. Prefer it all done for you? See our <a href="/windows-11-upgrade-service/">Windows 11 upgrade service</a>.')},
    ],
    'howToName': 'How to find why a PC can’t run Windows 11, and fix it',
    'howToSteps': [
        {'name': 'See which check failed', 'text': 'In PC Health Check, click See all results under the Windows 11 box.'},
        {'name': 'Check the TPM', 'text': 'Run tpm.msc: Specification Version should say 2.0. Compatible TPM cannot be found usually means it is switched off.'},
        {'name': 'Check Secure Boot and UEFI', 'text': 'Open System Information: BIOS Mode should say UEFI and Secure Boot State On.'},
        {'name': 'Switch them on', 'text': 'Back up, then in the PC’s start-up settings switch on TPM (Intel PTT or AMD fTPM) and Secure Boot. Save, restart and check again.'},
        {'name': 'If the processor is too old', 'text': 'Enrol Windows 10 in Extended Security Updates (updates until 12 October 2027) and plan a replacement.'},
    ],
    'faqs': [
        {'q': 'Why does PC Health Check say this PC can&rsquo;t run Windows 11?', 'a': '<p>It failed at least one of Microsoft&rsquo;s requirements: a supported processor, TPM 2.0, Secure Boot on a UEFI PC, 4 GB of memory or 64 GB of storage. Click See all results to see which. The TPM and Secure Boot are often just switched off.</p>'},
        {'q': 'How do I know if my PC has TPM 2.0?', 'a': '<p>Click Start, type tpm.msc and press Enter. Specification Version should say 2.0. If it says Compatible TPM cannot be found, it&rsquo;s usually switched off in the PC&rsquo;s start-up settings, often as Intel PTT or AMD fTPM.</p>'},
        {'q': 'Is it safe to switch on TPM and Secure Boot?', 'a': '<p>Yes, both are normal settings. Back up first, and have your BitLocker recovery key if the drive is encrypted. The one change to leave to someone confident is switching from Legacy to UEFI mode, because the drive has to be converted first.</p>'},
        {'q': 'What if my processor is too old?', 'a': '<p>It can&rsquo;t be fixed with a setting. Windows 10 enrolled in Extended Security Updates keeps getting security updates until 12 October 2027, free for home users who sync their settings to a Microsoft account; plan a replacement before then.</p>'},
        {'q': 'Can I install Windows 11 anyway?', 'a': '<p>There are registry workarounds, but Microsoft warns that PCs below the requirements aren&rsquo;t entitled to updates and can be unstable. For a PC you rely on, we don&rsquo;t recommend it.</p>'},
        {'q': 'Is PC Health Check the same as 365 PC Manager?', 'a': '<p>No. Microsoft&rsquo;s PC Health Check mainly answers whether the PC can run Windows 11. Our free <a href="/free-pc-health-check/">365 PC Manager</a> checks the whole PC, and its This PC page says which Windows 11 requirement fails.</p>'},
        {'q': 'Will upgrading to Windows 11 delete my files?', 'a': '<p>An upgrade through Windows Update keeps your files, programs and settings. We still back up first, just in case.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/is-my-windows-still-supported/">is my Windows still supported?</a>, <a href="/windows-10-end-of-life/">Windows 10 end of life</a>, <a href="/should-you-upgrade-to-windows-11/">should you upgrade to Windows 11?</a>, <a href="/will-i-lose-files-upgrading-to-windows-11/">will I lose my files?</a>, <a href="/dell-this-pc-cant-run-windows-11/">on a Dell</a> and <a href="/windows-11-upgrade-service/">our upgrade service</a>.</p>',
}

# ============================================================ 26. No sound on the computer
# 30 Oct 2026 (seo-research/pcm-gaps-2026-10-30): Bing, 3 months, "sound settings" 162K (UK 5.1K), "audio troubleshooter"
# 22K (UK 1.7K), "no sound on computer" 4.1K, "laptop speakers not working" 713, "sound not working windows 11" 422,
# "headphones not working on pc" 214; YouTube top videos ~260K views (median). No page existed.
# Steps as Microsoft Support (Fix sound or audio problems in Windows): choose the output from the taskbar's sound settings
# (Windows 11: the arrow next to the volume slider), Settings > System > Sound > Volume mixer, the audio troubleshooter (it opens
# in Get Help on newer Windows 11), Services > Windows Audio, Device Manager > Sound, video and game controllers. The app's Sound
# check (Sound.cs, build 47) reads where sound goes, mute, volume and a live level, plays a test sound, tests the microphone and
# names a Bluetooth headset stuck in Hands-Free; it can't change the default device (no documented API) - it opens Sound settings.
NOSOUND = {
    'slug': 'no-sound-on-computer',
    'title': 'No Sound on Your Computer? Fixes for Windows 11 and 10',
    'metaDesc': 'No sound from your PC or laptop? Check where the sound is going, the mute key and the volume mixer, then the troubleshooter, the audio service and the driver.',
    'ogTitle': 'No sound on your computer? Fixes for Windows 11 and 10',
    'crumbName': 'No Sound on Computer',
    'eyebrow': '// CAN&rsquo;T HEAR ANYTHING?',
    'h1': 'No <em class="grad grad--cyan">sound</em> on your computer? Get it back',
    'lede': 'Videos play but there&rsquo;s silence, or one program has gone quiet while everything else is fine. Nine times out of ten the sound is simply going somewhere else: a TV or monitor, headphones you forgot about, or a mute key. Here are the quickest checks first, then the deeper fixes.',
    'chips': ['Quickest checks first', 'Windows 11 and 10', 'PCs and laptops'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the quick checks', '#s1'],
    'ctaHead': 'Still silent?',
    'ctaSub': 'With your permission we connect to your Windows PC, find where the sound has gone and get it playing while you listen. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Most common', 'The sound is going to another device: a TV or monitor over HDMI, or headphones.'),
        ('Quick checks', 'The volume icon, the laptop&rsquo;s mute key, and the speakers&rsquo; own power and volume.'),
        ('One program silent', 'Check the Volume mixer, and that the browser tab isn&rsquo;t muted.'),
        ('Troubleshooter', 'Windows&rsquo; audio troubleshooter fixes many cases by itself.'),
        ('&ldquo;No audio output device&rdquo;', 'The driver: Device Manager, Sound, video and game controllers.'),
        ('Muffled, not silent', 'Bluetooth headphones stuck in call mode: a different fix.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; QUICK CHECKS', 'h2': 'Try these first',
         'html': '<ol>'
                 '<li><strong>Look at the speaker icon</strong> by the clock. A cross or a line through it means muted: click it and turn the volume up.</li>'
                 '<li><strong>Laptops have a mute key,</strong> usually one of the F keys with a speaker symbol, sometimes with a small light. Press it once (with Fn on some laptops).</li>'
                 '<li><strong>Desktop speakers</strong> need their own power and volume knob turned up, and the plug in the green socket (or USB).</li>'
                 '<li><strong>Headphones plugged in?</strong> The sound goes to them, not the speakers. Unplug them, and switch off Bluetooth headphones that might still be connected from the next room.</li>'
                 '<li><strong>Restart the computer</strong> (Restart, not Shut down).</li>'
                 '</ol>'
                 '<p>Want to test the speakers on their own? Our <a href="/speaker-and-headphone-test/">speaker and headphone test</a> plays left, right and both, in your browser.</p>'},
        {'eyebrow': '/02 &mdash; THE USUAL CAUSE', 'h2': 'Make sure the sound is going to the right place',
         'html': '<p>Windows sends sound to one device at a time, and it sometimes picks the wrong one by itself: after a monitor or TV is plugged in, a headset is used for a call, or an update.</p>'
                 '<ol>'
                 '<li><strong>Windows 11:</strong> click the speaker icon by the clock, then the small <strong>&gt;</strong> arrow at the end of the volume slider. Pick your speakers or headphones from the list.</li>'
                 '<li><strong>Windows 10:</strong> click the speaker icon; the device&rsquo;s name is above the slider. Click it and pick the right one.</li>'
                 '<li>Or open <strong>Settings</strong>, <strong>System</strong>, <strong>Sound</strong> and choose under <strong>Output</strong>.</li>'
                 '</ol>'
                 '<p><strong>The usual culprits:</strong> a monitor connected by HDMI or DisplayPort (many have no speakers, or very quiet ones), a TV, Bluetooth headphones and USB headsets.</p>'},
        {'eyebrow': '/03 &mdash; ONE PROGRAM SILENT', 'h2': 'When only one program has no sound',
         'html': '<ul>'
                 '<li><strong>The Volume mixer:</strong> Settings, System, Sound, <strong>Volume mixer</strong>. Each program has its own slider and can be sent to its own device: check yours isn&rsquo;t at zero or going elsewhere.</li>'
                 '<li><strong>A browser tab:</strong> a muted tab shows a crossed-out speaker. Right-click the tab and choose <strong>Unmute site</strong>.</li>'
                 '<li><strong>Teams, Zoom and the like</strong> have their own speaker setting: in the program&rsquo;s settings, under Devices or Audio, pick the same speakers Windows is using.</li>'
                 '</ul>'},
        {'eyebrow': '/04 &mdash; LET WINDOWS LOOK', 'h2': 'Run the troubleshooter and restart the audio service',
         'html': '<ol>'
                 '<li><strong>The audio troubleshooter:</strong> Windows 11, Settings, System, Troubleshoot, Other troubleshooters, <strong>Audio</strong> (on newer versions it opens in the Get Help app). Windows 10, Settings, Update &amp; Security, Troubleshoot, Additional troubleshooters, <strong>Playing Audio</strong>.</li>'
                 '<li><strong>Restart Windows&rsquo; audio service:</strong> click Start, type <strong>Services</strong> and open it, find <strong>Windows Audio</strong>, right-click it and choose <strong>Restart</strong>.</li>'
                 '</ol>'},
        {'eyebrow': '/05 &mdash; THE DRIVER', 'h2': '&ldquo;No audio output device is installed&rdquo;',
         'html': '<p>That message, or a red cross on the speaker icon, means Windows can&rsquo;t see the sound hardware. Usually it&rsquo;s the driver.</p>'
                 '<ol>'
                 '<li>Right-click Start and open <strong>Device Manager</strong>. Open <strong>Sound, video and game controllers</strong>.</li>'
                 '<li><strong>Nothing listed, or a yellow warning sign?</strong> Click the Action menu, <strong>Scan for hardware changes</strong>.</li>'
                 '<li><strong>Started after an update?</strong> Right-click the sound device (often Realtek or Intel), Properties, Driver, <strong>Roll Back Driver</strong> if it&rsquo;s available.</li>'
                 '<li><strong>Otherwise</strong> right-click it, <strong>Uninstall device</strong>, and restart: Windows puts the driver back by itself.</li>'
                 '<li><strong>Still nothing?</strong> Settings, Windows Update, Advanced options, <strong>Optional updates</strong>, or the PC maker&rsquo;s own support site for your model.</li>'
                 '</ol>'
                 '<p>Sound there but <strong>muffled or tinny on Bluetooth headphones</strong>? That&rsquo;s a different problem: see <a href="/bluetooth-headphones-sound-muffled-on-pc/">Bluetooth headphones sound muffled</a>.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check the sound', 'html': '__APP_BOX_SOUND__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' If it&rsquo;s the hardware, a broken headphone socket or laptop speakers, we collect it and repair it on the bench: see <a href="/computer-repairs/">computer repairs</a>.')},
    ],
    'howToName': 'How to fix no sound on a Windows computer',
    'howToSteps': [
        {'name': 'Check mute and volume', 'text': 'Click the speaker icon by the clock, unmute and turn it up. On a laptop press the mute key; on a desktop check the speakers’ own power and volume.'},
        {'name': 'Pick the right output', 'text': 'Windows 11: speaker icon, then the arrow by the volume slider, and choose your speakers or headphones. Windows 10: click the device name above the slider.'},
        {'name': 'Check the Volume mixer', 'text': 'Settings, System, Sound, Volume mixer: make sure the program isn’t at zero or sent to another device.'},
        {'name': 'Run the troubleshooter', 'text': 'Settings, System, Troubleshoot, Other troubleshooters, Audio, then restart the Windows Audio service.'},
        {'name': 'Reinstall the driver', 'text': 'Device Manager, Sound, video and game controllers: roll back or uninstall the sound device and restart.'},
    ],
    'faqs': [
        {'q': 'Why is there suddenly no sound on my computer?', 'a': '<p>Most often Windows has started sending the sound to another device, such as a monitor or TV over HDMI or a pair of headphones. Click the speaker icon by the clock and pick your speakers. Otherwise it&rsquo;s a mute key, the volume mixer or the driver.</p>'},
        {'q': 'What does &ldquo;No audio output device is installed&rdquo; mean?', 'a': '<p>Windows can&rsquo;t see the sound hardware, usually because of the driver. In Device Manager, under Sound, video and game controllers, uninstall the sound device and restart, or roll the driver back if it started after an update.</p>'},
        {'q': 'Why does only one program have no sound?', 'a': '<p>Check its slider in Settings, System, Sound, Volume mixer, and that it isn&rsquo;t sent to another device. In a browser, make sure the tab isn&rsquo;t muted. Teams and Zoom have their own speaker setting too.</p>'},
        {'q': 'My monitor is plugged in by HDMI and there&rsquo;s no sound. Why?', 'a': '<p>Windows may be sending the sound to the monitor, and many monitors have no speakers. Pick your speakers or headphones as the output instead.</p>'},
        {'q': 'Where is the audio troubleshooter in Windows 11?', 'a': '<p>Settings, System, Troubleshoot, Other troubleshooters, Audio. On newer versions of Windows 11 it opens in the Get Help app.</p>'},
        {'q': 'The sound works but my Bluetooth headphones sound muffled. Why?', 'a': '<p>They&rsquo;re usually stuck in their phone-call (Hands-Free) mode, which Windows plays in low quality. See our page on <a href="/bluetooth-headphones-sound-muffled-on-pc/">muffled Bluetooth headphones</a>.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Usually, yes: settings and drivers are a remote job. If the speakers or the headphone socket are faulty, we collect the computer and repair it.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/speaker-and-headphone-test/">speaker and headphone test</a>, <a href="/bluetooth-headphones-sound-muffled-on-pc/">Bluetooth headphones sound muffled</a>, <a href="/webcam-mic-test/">webcam and microphone test</a> and <a href="/how-to-play-a-cd-on-windows-11/">playing a CD on Windows 11</a>.</p>',
}


# ============================================================ 27. Camera or microphone not working
# 30 Oct 2026 (owner: "now do 4, 5 and 6"; seo-research/pcm-gaps-2026-10-30): Bing, 3 months, "laptop camera not working"
# 1.6K (UK 249), "camera not working windows 11" 514, "webcam not working" 400, "camera privacy settings windows 11" 291,
# "microphone not working windows 11" 793, "microphone not working on laptop" 528; YouTube top videos ~230K views (median).
# Steps as Microsoft Support (Camera doesn't work in Windows; Fix microphone problems): Settings > Privacy & security > Camera /
# Microphone (Camera access, Let apps access, Let desktop apps access); Settings > System > Sound > Input; Device Manager >
# Cameras. The app (CamMic.cs + Sound.cs, build 47): no camera found (laptop: the slider or camera key), switched off in Device
# Manager, a device problem code, Windows' privacy switch off for every program, another program using it now; which programs
# used camera/mic and when; the Sound check's microphone test with a live bar.
CAMMIC = {
    'slug': 'camera-or-microphone-not-working',
    'title': 'Camera or Microphone Not Working on Your PC? How to Fix It',
    'metaDesc': 'Laptop camera or microphone not working in Teams, Zoom or anything else? Check Windows&rsquo; privacy switches, the camera slider or key, the right device and the driver.',
    'ogTitle': 'Camera or microphone not working on your PC? How to fix it',
    'crumbName': 'Camera or Microphone Not Working',
    'eyebrow': '// CAN&rsquo;T SEE YOU? CAN&rsquo;T HEAR YOU?',
    'h1': 'Camera or <em class="grad grad--cyan">microphone</em> not working? Fix it',
    'lede': 'The call starts, but the picture is black, says &ldquo;no camera found&rdquo;, or nobody can hear you. Most of the time it&rsquo;s one of three things: Windows&rsquo; own privacy switch, a slider or key on the laptop, or the call program using the wrong device. Here&rsquo;s the order to check them.',
    'chips': ['Teams, Zoom, WhatsApp and more', 'Windows 11 and 10', 'Laptops and webcams'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the quick checks', '#s1'],
    'ctaHead': 'Still can&rsquo;t see or hear you?',
    'ctaSub': 'With your permission we connect to your Windows PC, get the camera and microphone working, and test them on a call with you. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Black picture', 'Look for a slider over the lens, or a key with a camera picture on it.'),
        ('Privacy switch', 'Settings, Privacy &amp; security, Camera (or Microphone): access on, for apps and for desktop apps.'),
        ('One program at a time', 'Many cameras work in one program at a time: close the others.'),
        ('The wrong device', 'In Teams or Zoom, pick the right camera, microphone and speaker in its own settings.'),
        ('&ldquo;No camera found&rdquo;', 'Device Manager: is it switched off, or showing a warning?'),
        ('Test it', 'Our free webcam and microphone test, in your browser.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; QUICK CHECKS', 'h2': 'Try these first',
         'html': '<ol>'
                 '<li><strong>Black picture?</strong> Many laptops have a little <strong>slider over the lens</strong>, or a key with a camera picture on it that switches the camera off. Slide it open or press the key.</li>'
                 '<li><strong>Close other programs that might be using it</strong>: another call program, the Camera app, a browser tab with a video call. Many cameras only work in one program at a time.</li>'
                 '<li><strong>A plug-in webcam or headset?</strong> Unplug it, wait ten seconds and plug it into a different USB socket, straight into the PC rather than a hub.</li>'
                 '<li><strong>Restart the computer</strong> (Restart, not Shut down).</li>'
                 '<li><strong>Test it on its own:</strong> our <a href="/webcam-mic-test/">webcam and microphone test</a> shows the picture and a sound level in your browser. If it works there, the problem is the call program&rsquo;s settings (step 4).</li>'
                 '</ol>'},
        {'eyebrow': '/02 &mdash; WINDOWS&rsquo; PRIVACY SWITCHES', 'h2': 'Check Windows hasn&rsquo;t switched them off',
         'html': '<p>Windows has its own on/off switches for the camera and microphone, and when they&rsquo;re off every program sees nothing at all. They get switched off by accident, by a privacy tool or after an update.</p>'
                 '<ol>'
                 '<li><strong>Windows 11:</strong> Settings, <strong>Privacy &amp; security</strong>, <strong>Camera</strong>. Switch on <strong>Camera access</strong> and <strong>Let apps access your camera</strong>, then further down <strong>Let desktop apps access your camera</strong>: Zoom, the Teams program and most browsers are desktop apps.</li>'
                 '<li>Then the same for <strong>Microphone</strong>, under Privacy &amp; security.</li>'
                 '<li><strong>Windows 10:</strong> Settings, <strong>Privacy</strong>, <strong>Camera</strong> (and <strong>Microphone</strong>): &ldquo;Allow access on this device&rdquo; (press Change), &ldquo;Allow apps to access&rdquo; and &ldquo;Allow desktop apps to access&rdquo;.</li>'
                 '</ol>'
                 '<p><strong>Security software can block it too.</strong> Some antivirus programs have their own webcam protection: if it asks whether a program may use the camera, allow the one you trust.</p>'},
        {'eyebrow': '/03 &mdash; THE MICROPHONE', 'h2': 'When they can&rsquo;t hear you',
         'html': '<ol>'
                 '<li><strong>Muted?</strong> Check the mute button in the call itself, the mute switch on a headset&rsquo;s cable, and any microphone key on the laptop (often with a light).</li>'
                 '<li><strong>The right microphone:</strong> Settings, System, Sound, under <strong>Input</strong>, pick the one you&rsquo;re talking into: a headset, a webcam&rsquo;s microphone or the laptop&rsquo;s own.</li>'
                 '<li><strong>Test it:</strong> on the same Input page, choose the microphone and speak: the bar should move. Turn its <strong>Input volume</strong> up if it barely moves.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; THE CALL PROGRAM', 'h2': 'Pick the right devices in Teams, Zoom or WhatsApp',
         'html': '<p>Call programs choose their own camera, microphone and speaker, and don&rsquo;t always follow Windows:</p>'
                 '<ul>'
                 '<li><strong>Teams:</strong> Settings, <strong>Devices</strong> (or the arrow next to the camera and microphone buttons during a call).</li>'
                 '<li><strong>Zoom:</strong> Settings, <strong>Video</strong> and <strong>Audio</strong>, or the small arrows next to Start Video and Mute.</li>'
                 '<li><strong>WhatsApp and browsers:</strong> when the website asks to use the camera or microphone, choose Allow. Blocked by mistake? Click the padlock or camera icon at the left of the address bar and allow it.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; NO CAMERA FOUND', 'h2': 'When Windows can&rsquo;t find the camera at all',
         'html': '<ol>'
                 '<li>Right-click Start and open <strong>Device Manager</strong>. Open <strong>Cameras</strong> (or <strong>Imaging devices</strong>).</li>'
                 '<li><strong>A down arrow on it</strong> means it&rsquo;s switched off: right-click it, <strong>Enable device</strong>.</li>'
                 '<li><strong>A yellow warning sign:</strong> right-click it, <strong>Uninstall device</strong>, then restart: Windows sets it up again by itself. Still showing? Settings, Windows Update, Advanced options, Optional updates, or the PC maker&rsquo;s support site.</li>'
                 '<li><strong>Not listed at all</strong> on a laptop: check the slider and camera key again, and look in the PC&rsquo;s start-up settings for a camera switch. Still nothing usually means a hardware fault.</li>'
                 '</ol>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check them', 'html': '__APP_BOX_CAMMIC__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' If the camera or microphone has failed, we can fit a replacement or set up a plug-in webcam or headset for you: see <a href="/computer-repairs/">computer repairs</a>.')},
    ],
    'howToName': 'How to fix a camera or microphone that isn’t working on a Windows PC',
    'howToSteps': [
        {'name': 'Check the slider and keys', 'text': 'Open any slider over the lens, press the camera or microphone key if there is one, and close other programs that might be using the camera.'},
        {'name': 'Switch on Windows’ privacy settings', 'text': 'Settings, Privacy & security, Camera and Microphone: switch on access, Let apps access and Let desktop apps access.'},
        {'name': 'Pick the right microphone', 'text': 'Settings, System, Sound, Input: choose the microphone you talk into and check the bar moves.'},
        {'name': 'Pick the devices in the call program', 'text': 'In Teams, Zoom or the browser, choose the same camera, microphone and speaker, and allow access when asked.'},
        {'name': 'Check Device Manager', 'text': 'Under Cameras, enable it if it is switched off, or uninstall it and restart if it shows a warning.'},
    ],
    'faqs': [
        {'q': 'Why is my laptop camera showing a black screen?', 'a': '<p>Usually a slider over the lens or a camera key has switched it off, or another program is using it. Open the slider, press the key, close other call programs and try again.</p>'},
        {'q': 'Why does Teams or Zoom say no camera found?', 'a': '<p>Check Windows&rsquo; privacy settings first: Settings, Privacy &amp; security, Camera, with Let desktop apps access your camera switched on. Then pick the camera in the program&rsquo;s own settings, and look in Device Manager if it&rsquo;s still missing.</p>'},
        {'q': 'Why can&rsquo;t people hear me on calls?', 'a': '<p>Check you aren&rsquo;t muted in the call or on the headset, that the right microphone is chosen in Settings, System, Sound, Input and in the call program, and that the microphone privacy switch is on.</p>'},
        {'q': 'Where are the camera privacy settings in Windows 11?', 'a': '<p>Settings, Privacy &amp; security, Camera. Switch on Camera access, Let apps access your camera and Let desktop apps access your camera. The microphone has the same three, under Microphone.</p>'},
        {'q': 'Can I test my camera and microphone online?', 'a': '<p>Yes: our free <a href="/webcam-mic-test/">webcam and microphone test</a> shows the picture and a sound level in your browser. Nothing is recorded or sent.</p>'},
        {'q': 'Can I see which programs used my camera?', 'a': '<p>Yes. Windows keeps a record: Settings, Privacy &amp; security, Camera, Recent activity. Our free app lists it too, with when each program last used the camera and microphone.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Usually, yes: settings, drivers and call programs are a remote job, and we test it on a call with you. A failed camera or microphone needs a repair or a plug-in replacement.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/webcam-mic-test/">webcam and microphone test</a>, <a href="/no-sound-on-computer/">no sound on your computer</a>, <a href="/bluetooth-headphones-sound-muffled-on-pc/">Bluetooth headphones sound muffled</a> and <a href="/youve-been-hacked-email-bitcoin-scam/">the &ldquo;I recorded you through your webcam&rdquo; email</a>.</p>',
}

# ============================================================ 28. Memory integrity is off
# 30 Oct 2026 (seo-research/pcm-gaps-2026-10-30): Bing, 3 months, "memory integrity" 17.6K (UK 1.9K), "core isolation" 13.5K
# (UK 902), "core isolation memory integrity" 1K, "smartscreen" 7.7K, "user account control" 6.1K, "show file extensions
# windows 11" 1.1K (UK 312). As Microsoft Support (Core isolation / memory integrity): Windows Security > Device security > Core
# isolation details > Memory integrity; a restart; incompatible drivers stop it switching on (Review incompatible drivers); on
# by default on many new PCs; a possible slowdown on older processors. The app (WinSafety.cs / Ui.cs, build 47): memory integrity
# on, or "off (optional)" as advice - never a mark - with a button to Device security; SmartScreen (and a policy switching it off),
# the "allow changes?" prompt, hidden file name endings (one switch the customer presses), antivirus and tamper protection.
MEMINT = {
    'slug': 'memory-integrity-is-off',
    'title': 'Memory Integrity Is Off? What It Means and Whether to Turn It On',
    'metaDesc': 'Windows Security says memory integrity (core isolation) is off? What it protects, how to switch it on, and what to do about incompatible drivers that stop it.',
    'ogTitle': 'Memory integrity is off? What it means and whether to turn it on',
    'crumbName': 'Memory Integrity Is Off',
    'eyebrow': '// A YELLOW WARNING IN WINDOWS SECURITY?',
    'h1': 'Memory integrity is <em class="grad grad--cyan">off</em>: should you turn it on?',
    'lede': 'Windows Security shows a yellow warning: &ldquo;Memory integrity is off. Your device may be vulnerable.&rdquo; It&rsquo;s worth switching on if your PC can take it, it isn&rsquo;t an emergency if it can&rsquo;t, and the usual reason it won&rsquo;t switch on is an old driver. Here&rsquo;s what it does, how to switch it on, and the other Windows safety settings worth a look while you&rsquo;re there.',
    'chips': ['Windows 11 and 10', 'Incompatible drivers', 'Windows&rsquo; other safety switches'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Switch it on', '#s2'],
    'ctaHead': 'Won&rsquo;t switch on?',
    'ctaSub': 'With your permission we connect to your Windows PC, find the driver that&rsquo;s blocking it and sort it safely, backed up first. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'Part of core isolation: a protected area that stops harmful code getting into the heart of Windows.'),
        ('Worth it?', 'Yes, if the PC can take it. Off isn&rsquo;t an emergency: your antivirus still protects you.'),
        ('Switch it on', 'Windows Security, Device security, Core isolation details, Memory integrity, then restart.'),
        ('Won&rsquo;t switch on', 'Usually an incompatible driver, listed under Review incompatible drivers.'),
        ('Slower?', 'Hardly noticeable on modern PCs; possibly a little on older processors and in some games.'),
        ('Also check', 'SmartScreen, the &ldquo;allow changes?&rdquo; prompt and file name endings.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT IS', 'h2': 'What memory integrity does',
         'html': '<p>Memory integrity is part of <strong>core isolation</strong>. It uses the processor&rsquo;s virtualisation features to keep a walled-off area where Windows checks drivers and other low-level code before it runs, so a harmful driver can&rsquo;t slip into the heart of Windows and take it over.</p>'
                 '<p>Many new PCs come with it switched on. It&rsquo;s often off on PCs that were upgraded from older Windows, or where an older driver can&rsquo;t work with it. <strong>Off doesn&rsquo;t mean unprotected</strong>: your antivirus, SmartScreen and Windows&rsquo; other defences still work. It&rsquo;s an extra layer, and worth having when the PC can.</p>'},
        {'eyebrow': '/02 &mdash; SWITCH IT ON', 'h2': 'How to switch memory integrity on',
         'html': '<ol>'
                 '<li>Click Start, type <strong>Windows Security</strong> and open it.</li>'
                 '<li>Choose <strong>Device security</strong>, then <strong>Core isolation details</strong>.</li>'
                 '<li>Switch <strong>Memory integrity</strong> on, and say Yes if Windows asks for permission.</li>'
                 '<li><strong>Restart the PC</strong> when it asks. It only takes effect after the restart.</li>'
                 '</ol>'
                 '<p>If the switch is greyed out, or it says <strong>Incompatible drivers</strong>, go to the next step. If the page says your PC doesn&rsquo;t support it, virtualisation may be switched off in the PC&rsquo;s start-up settings, or the PC is too old for it.</p>'},
        {'eyebrow': '/03 &mdash; INCOMPATIBLE DRIVERS', 'h2': 'When an incompatible driver stops it',
         'html': '<p>Click <strong>Review incompatible drivers</strong> on the same page. Each line names a driver file, such as oem42.inf, and often its maker. They&rsquo;re usually left behind by old hardware or software: a printer, a scanner, a game controller, an old VPN or antivirus.</p>'
                 '<ol>'
                 '<li><strong>Update it:</strong> look for a newer version on the maker&rsquo;s site, or in Settings, Windows Update, Advanced options, Optional updates. A newer driver often works with memory integrity.</li>'
                 '<li><strong>Remove what you no longer use:</strong> uninstall the old program in Settings, Apps, or the device in Device Manager (tick the box to delete its driver if offered), then restart and try again.</li>'
                 '<li><strong>Still listed?</strong> Removing a leftover driver by its file name is possible with Windows&rsquo; own tools, but remove the wrong one and a device stops working. That&rsquo;s one we&rsquo;d do with you, backed up first.</li>'
                 '</ol>'
                 '<p><strong>If the driver is for something you still need</strong> and there&rsquo;s no newer version, leaving memory integrity off is a reasonable choice. Keep everything else up to date.</p>'},
        {'eyebrow': '/04 &mdash; WHILE YOU&rsquo;RE THERE', 'h2': 'Windows&rsquo; other safety switches worth checking',
         'html': '<ul>'
                 '<li><strong>SmartScreen</strong> (Windows Security, App &amp; browser control, <strong>Reputation-based protection</strong>): warns before you open a download or website known to be harmful. Keep its switches on.</li>'
                 '<li><strong>The &ldquo;allow this app to make changes?&rdquo; question</strong> (User Account Control): leave it at the default, <strong>Notify me only when apps try to make changes</strong>. It&rsquo;s the moment to stop and think before something installs. Click Start and type <strong>UAC</strong> to see the setting.</li>'
                 '<li><strong>File name endings:</strong> Windows hides them, so a fake &ldquo;invoice.pdf.exe&rdquo; looks like a PDF. In File Explorer, <strong>View</strong>, <strong>Show</strong>, tick <strong>File name extensions</strong> (Windows 10: the View tab).</li>'
                 '<li><strong>Tamper protection</strong> (Windows Security, Virus &amp; threat protection settings): stops harmful programs switching Microsoft Defender off. Keep it on if Defender is your antivirus.</li>'
                 '</ul>'
                 '<p>Smart App Control is in the same place; see <a href="/smart-app-control-blocked-an-app/">Smart App Control blocked an app</a> before changing it.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app check them all', 'html': '__APP_BOX_MEMINT__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We find the driver that&rsquo;s blocking memory integrity, update or remove it safely, and check Windows&rsquo; other protections while we&rsquo;re there.')},
    ],
    'howToName': 'How to switch on memory integrity in Windows',
    'howToSteps': [
        {'name': 'Open core isolation', 'text': 'Open Windows Security, then Device security, then Core isolation details.'},
        {'name': 'Switch it on', 'text': 'Switch Memory integrity on and restart the PC.'},
        {'name': 'Review incompatible drivers', 'text': 'If it will not switch on, click Review incompatible drivers to see which driver files are blocking it.'},
        {'name': 'Update or remove them', 'text': 'Get a newer driver from the maker or Windows Update, or uninstall the old program or device you no longer use, then restart and try again.'},
    ],
    'faqs': [
        {'q': 'Should I turn memory integrity on?', 'a': '<p>Yes, if your PC can take it: it&rsquo;s an extra layer of protection against harmful drivers. If an incompatible driver you still need stops it, leaving it off is reasonable; your antivirus and Windows&rsquo; other defences still protect you.</p>'},
        {'q': 'Why won&rsquo;t memory integrity turn on?', 'a': '<p>Usually an incompatible driver. Click Review incompatible drivers in Core isolation details to see which. Update it from the maker, or remove the old program or device it belongs to, then restart.</p>'},
        {'q': 'Does memory integrity slow down my PC?', 'a': '<p>On modern PCs the difference is hard to notice. On older processors, and in some games, it can cost a little speed.</p>'},
        {'q': 'What is core isolation?', 'a': '<p>A Windows security feature that uses the processor&rsquo;s virtualisation to keep important parts of Windows in a protected area. Memory integrity is its main switch.</p>'},
        {'q': 'Is it safe to delete an incompatible driver?', 'a': '<p>Only if you know what it belongs to and no longer use it. Removing the driver for something you still need stops that device working. Uninstalling the program or device in Settings or Device Manager is the safer way.</p>'},
        {'q': 'Memory integrity is off: am I hacked?', 'a': '<p>No. It just means an extra protection isn&rsquo;t switched on. It&rsquo;s off on many PCs. If you&rsquo;re worried about being hacked, see <a href="/i-think-ive-been-hacked/">I think I&rsquo;ve been hacked</a>.</p>'},
        {'q': 'Can you sort it remotely?', 'a': '<p>Yes. With your permission we connect, find the blocking driver, update or remove it safely, and switch memory integrity on.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/smart-app-control-blocked-an-app/">Smart App Control blocked an app</a>, <a href="/antimalware-service-executable-high-cpu/">Antimalware Service Executable slowing the PC</a>, <a href="/mcafee-or-norton-expired-do-i-need-to-renew/">McAfee or Norton expired?</a> and <a href="/i-think-ive-been-hacked/">I think I&rsquo;ve been hacked</a>.</p>',
}

# ============================================================ 29. Update all your programs, free
# 30 Oct 2026 (seo-research/pcm-gaps-2026-10-30): Bing, 3 months, "ninite" 590K (UK 25.6K - people looking for Ninite itself),
# "patch my pc" 9.4K (UK 1.6K), "winget upgrade all" 6.3K (UK 568), "ninite alternative" 414, "software updater" 436.
# winget = Windows Package Manager, part of App Installer on Windows 11 and recent Windows 10 (Microsoft Learn): "winget upgrade"
# lists, "winget upgrade --all" updates. Ninite: free for home use, installs/updates a set list of popular programs. Patch My PC
# Home Updater: free for home use. Microsoft Store: Library, Get updates. The app (AppUpdates.cs, build 47): Programs check >
# Updates for your programs - winget from Microsoft's community repository only, lists newer versions, updates one or all on
# the customer's tap; programs that need admin make Windows ask. The Programs check flags programs that no longer get fixes.
UPDATEALL = {
    'slug': 'update-all-your-programs',
    'title': 'How to Update All Your Programs at Once, Free (Windows)',
    'metaDesc': 'Keep every program on your Windows PC up to date for free: Windows&rsquo; own winget, the Microsoft Store, Ninite or Patch My PC, and which programs need replacing.',
    'ogTitle': 'How to update all your programs at once, free',
    'crumbName': 'Update All Your Programs',
    'eyebrow': '// OUT-OF-DATE PROGRAMS?',
    'h1': 'Update <em class="grad grad--cyan">all your programs</em> at once, free',
    'lede': 'Windows Update keeps Windows itself up to date, but not your other programs: the PDF reader, Zoom, 7-Zip, VLC, Firefox. Old versions are how a lot of attacks get in. Here&rsquo;s how to update them all at once for free, with the tool already built into Windows, and the free alternatives.',
    'chips': ['Free', 'Windows 11 and 10', 'No extra software needed'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['The built-in way', '#s2'],
    'ctaHead': 'Rather we kept them up to date?',
    'ctaSub': 'On a support plan every program is brought up to date at each six-weekly service, and we tell you about any that need replacing. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Why bother', 'Out-of-date programs are a common way in for attacks. Windows Update doesn&rsquo;t update them.'),
        ('Built in', 'Windows&rsquo; own winget: winget upgrade --all updates most programs in one go.'),
        ('Store apps', 'Microsoft Store, Library, Get updates.'),
        ('Free tools', 'Ninite and Patch My PC both have free versions for home use.'),
        ('No longer updated?', 'Programs that no longer get security fixes need replacing, not updating.'),
        ('Close programs first', 'An update can&rsquo;t finish while the program is open.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHY IT MATTERS', 'h2': 'Why your other programs need updating too',
         'html': '<p>Windows Update looks after Windows, Microsoft Defender and, if you tick the option, Microsoft Office. It doesn&rsquo;t touch the other programs you&rsquo;ve installed. Browsers like Chrome and Firefox update themselves; many others only update when you open them and say yes, or never.</p>'
                 '<p>Each update fixes problems, and many fix security holes that attackers already know about. An old PDF reader, media player or zip program is a common way in. Keeping everything current is one of the five controls of the UK&rsquo;s <a href="/cyber-essentials/">Cyber Essentials</a> scheme for exactly that reason.</p>'
                 '<h3>Why it matters more now</h3>'
                 '<p>In May 2026 the UK&rsquo;s National Cyber Security Centre (NCSC) warned of a &ldquo;vulnerability patch wave&rdquo;. AI tools are finding old flaws in software far faster than before, so software makers are releasing many more fixes, and attackers can use the same tools to find the PCs that haven&rsquo;t installed them. You can see it in Windows: Microsoft&rsquo;s monthly updates in autumn 2026 were reported as the largest it has ever released.</p>'
                 '<p>The NCSC&rsquo;s advice is written for organisations, but it fits a home PC just as well: &ldquo;update by default&rdquo;, as soon as you can and ideally automatically, and replace anything that no longer gets updates. The rest of this page is how to do that for every program, not just Windows. More on the news: <a href="/cyber-threats/">cyber attacks in the UK</a>.</p>'},
        {'eyebrow': '/02 &mdash; THE BUILT-IN WAY', 'h2': 'Update them all with Windows&rsquo; own winget',
         'html': '<p>Windows 11 and recent Windows 10 include Microsoft&rsquo;s own app installer, <strong>winget</strong>. It can see which of your programs have a newer version and update them.</p>'
                 '<ol>'
                 '<li>Right-click Start and open <strong>Terminal</strong> (Windows 10: type <strong>PowerShell</strong> in the Start menu and open it).</li>'
                 '<li>Type <strong>winget upgrade</strong> and press Enter. The first time, say Y to accept the source agreement. It lists each program with a newer version.</li>'
                 '<li>To update the lot, type <strong>winget upgrade --all</strong> and press Enter. Some programs ask &ldquo;Do you want to allow this app to make changes?&rdquo;: say Yes to the ones you recognise.</li>'
                 '<li>Or update one at a time: <strong>winget upgrade</strong> followed by the program&rsquo;s name in quotes.</li>'
                 '</ol>'
                 '<p><strong>Close the programs first</strong>: an update can&rsquo;t finish while the program is open. And winget only knows programs in Microsoft&rsquo;s community list; a few won&rsquo;t show, so check those from their own Help menu (Help, Check for updates).</p>'},
        {'eyebrow': '/03 &mdash; STORE APPS', 'h2': 'Microsoft Store apps',
         'html': '<p>Apps from the Microsoft Store update themselves by default. To check: open the <strong>Microsoft Store</strong>, click <strong>Library</strong> at the bottom left, then <strong>Get updates</strong>.</p>'},
        {'eyebrow': '/04 &mdash; WINDOWS AND YOUR BROWSER', 'h2': 'Check for updates to Windows, Chrome and Edge',
         'html': '<p>Windows and your web browser are the two things attackers go for first, so check them before anything else. Both update themselves, but only finish after a restart, and that is the step people put off.</p>'
                 '<ul>'
                 '<li><strong>Windows 11:</strong> Settings, <strong>Windows Update</strong>, <strong>Check for updates</strong>. Install what it offers and restart when it asks. (Windows 10: Settings, Update &amp; Security, Windows Update.) Microsoft releases the main security update on the second Tuesday of each month.</li>'
                 '<li><strong>Chrome:</strong> the three dots at the top right, <strong>Help</strong>, <strong>About Google Chrome</strong>. It checks and downloads the update by itself; click <strong>Relaunch</strong> to finish. Your tabs come back.</li>'
                 '<li><strong>Edge:</strong> the three dots, <strong>Help and feedback</strong>, <strong>About Microsoft Edge</strong>, then <strong>Restart</strong>.</li>'
                 '<li><strong>Firefox:</strong> the three lines, <strong>Help</strong>, <strong>About Firefox</strong>, then <strong>Restart to update Firefox</strong>.</li>'
                 '</ul>'
                 '<p>If a browser has been open for weeks, it is very likely waiting for that restart. Worried an update will break something? See <a href="/how-to-update-windows-safely/">how to update Windows safely</a>, and if Windows Update won&rsquo;t finish, <a href="/windows-update-stuck/">Windows Update stuck</a>.</p>'},
        {'eyebrow': '/05 &mdash; FREE TOOLS', 'h2': 'Ninite and Patch My PC',
         'html': '<p>If you&rsquo;d rather click than type, two long-standing tools do the same job, free for home use:</p>'
                 '<ul>'
                 '<li><strong>Ninite</strong> (ninite.com): tick the popular programs you want, download one installer, and running it again later updates them all. It covers its own set list of programs, not everything on your PC.</li>'
                 '<li><strong>Patch My PC Home Updater</strong> (patchmypc.com): scans for a long list of common programs and updates the ones that are out of date.</li>'
                 '</ul>'
                 '<p>Download them only from their own websites. Avoid &ldquo;driver updater&rdquo; and &ldquo;PC booster&rdquo; programs that promise to update everything for a subscription: Windows Update already handles drivers.</p>'},
        {'eyebrow': '/06 &mdash; TOO OLD TO UPDATE', 'h2': 'Programs that no longer get updates',
         'html': '<p>Some programs have simply stopped: their maker no longer releases security fixes. Updating doesn&rsquo;t help; replacing them does. Common ones on older PCs are Adobe Flash Player (it ended in 2020), Office 2016 and Office 2019 (their support ended in October 2025) and programs whose maker&rsquo;s website no longer offers a download. Uninstall them in Settings, Apps, and use a supported alternative.</p>'},
        {'eyebrow': '/07 &mdash; THE QUICK WAY', 'h2': 'Let our free app do it with one button', 'html': '__APP_BOX_APPUPD__'},
        {'eyebrow': '/08 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' On a <a href="/home-it-support-plans/">support plan</a> every program is brought up to date at each six-weekly service, and the written report lists what changed.')},
    ],
    'howToName': 'How to update all your programs at once on Windows',
    'howToSteps': [
        {'name': 'Close your programs', 'text': 'Save your work and close the programs you want to update.'},
        {'name': 'Open Terminal', 'text': 'Right-click Start and open Terminal (or PowerShell on Windows 10).'},
        {'name': 'See what needs updating', 'text': 'Type winget upgrade and press Enter to list programs with a newer version.'},
        {'name': 'Update them all', 'text': 'Type winget upgrade --all and press Enter, and say Yes to the programs you recognise.'},
        {'name': 'Update Store apps', 'text': 'Microsoft Store, Library, Get updates.'},
    ],
    'faqs': [
        {'q': 'How do I update all my programs at once?', 'a': '<p>Open Terminal (right-click Start), type winget upgrade --all and press Enter. Windows&rsquo; own app installer updates every program it knows that has a newer version. For Microsoft Store apps, open the Store, Library, Get updates.</p>'},
        {'q': 'Does Windows Update update my programs?', 'a': '<p>No. It updates Windows, Microsoft Defender and, if you switch on the option, Microsoft Office. Other programs need updating separately.</p>'},
        {'q': 'How do I check for updates on my computer?', 'a': '<p>For Windows: Settings, Windows Update, Check for updates, then restart when it asks. For Chrome: the three dots, Help, About Google Chrome, then Relaunch. For your other programs: open Terminal and type winget upgrade to list the ones with a newer version.</p>'},
        {'q': 'Why are there so many updates lately?', 'a': '<p>AI tools are finding old flaws in software much faster than before, so software makers are releasing more fixes. The UK&rsquo;s National Cyber Security Centre calls it a &ldquo;vulnerability patch wave&rdquo; and advises updating by default, ideally automatically. More updates is the fix working, not a sign that something is wrong with your PC.</p>'},
        {'q': 'Is winget safe?', 'a': '<p>Yes. It&rsquo;s Microsoft&rsquo;s own tool, built into Windows, and it installs the programs&rsquo; official versions. It only updates programs you already have unless you ask it to install something new.</p>'},
        {'q': 'Is Ninite free?', 'a': '<p>Ninite is free for home use and updates the programs on its own list. Patch My PC Home Updater is free for home use too.</p>'},
        {'q': 'What is a good Ninite alternative?', 'a': '<p>Windows&rsquo; own winget (winget upgrade --all), Patch My PC Home Updater, or our free 365 PC Manager, which uses winget behind a button.</p>'},
        {'q': 'Should I use a driver updater program?', 'a': '<p>No. Windows Update looks after drivers, and the PC maker&rsquo;s own site has the rest. Paid driver updaters are one of the programs our app suggests removing.</p>'},
        {'q': 'Can you keep my programs up to date for me?', 'a': '<p>Yes. On a support plan every program is updated at each six-weekly service, and we tell you about any that need replacing.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/windows-update-stuck/">Windows Update stuck</a>, <a href="/do-i-need-ccleaner/">do I need CCleaner?</a>, <a href="/cyber-essentials/">Cyber Essentials</a> and <a href="/old-program-wont-open-on-windows-11/">an old program won&rsquo;t open on Windows 11</a>.</p>',
}


# ============================================================ 30. USB device not recognised
# 30 Oct 2026 (owner: "do the USB and duplicate photos pages too"; seo-research/pcm-gaps-2026-10-30): Bing, 3 months, "usb device
# not recognized" 2.6K (UK 397), "code 43" 639; YouTube top videos ~140K views (median). Steps as Microsoft Support (fix USB
# problems; Device Manager error codes 43, 10, 28, 22): another port and cable, straight into the PC, restart, Device Manager >
# Universal Serial Bus controllers, uninstall + Scan for hardware changes, USB selective suspend and the hub's power management,
# Disk Management for a drive with no letter. The app (DeviceFaults.cs, build 47): This PC > Hardware reads Windows' own verdict
# (ConfigManagerErrorCode); switched off on purpose (22) and not plugged in now (45) ignored; no driver (28) and needs a restart
# (14) as advice; real failures (can't start, stopped responding, driver blocked or damaged) reach Home. Picture: our office PC.
USBNR = {
    'slug': 'usb-device-not-recognised',
    'title': 'USB Device Not Recognised? How to Fix It (Windows 11 and 10)',
    'metaDesc': 'USB device not recognised (or recognized), code 43, or a USB drive that won&rsquo;t show up? Try another port and cable, then Device Manager, power settings and Disk Management.',
    'ogTitle': 'USB device not recognised? How to fix it',
    'crumbName': 'USB Device Not Recognised',
    'eyebrow': '// PLUGGED IN, NOTHING HAPPENS?',
    'h1': 'USB device <em class="grad grad--cyan">not recognised</em>? Fix it',
    'lede': 'You plug in a memory stick, printer, phone or mouse and Windows says &ldquo;USB device not recognised&rdquo; (some versions spell it &ldquo;recognized&rdquo;), or nothing happens at all. Very often it&rsquo;s the cable or the socket, not the device. Here&rsquo;s the order to check, quickest first.',
    'chips': ['Quickest checks first', 'Windows 11 and 10', 'Sticks, drives, printers, phones'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the quick checks', '#s1'],
    'ctaHead': 'Still not recognised?',
    'ctaSub': 'With your permission we connect to your Windows PC, find out whether it&rsquo;s the device, the cable, the socket or Windows, and fix what can be fixed. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('First', 'Another USB socket, straight into the PC, and another cable if the device has one.'),
        ('Charge-only cables', 'Some phone cables only charge: the PC never sees the phone.'),
        ('Restart properly', 'Restart, not Shut down, so Windows starts afresh.'),
        ('Device Manager', 'An unknown device or code 43: uninstall it and scan for hardware changes.'),
        ('Power saving', 'Windows can switch USB sockets off to save power: turn that off.'),
        ('Drive not showing?', 'Disk Management: it may just need a drive letter.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; QUICK CHECKS', 'h2': 'Try these first',
         'html': '<ol>'
                 '<li><strong>Try another USB socket.</strong> On a desktop, use the sockets on the back: they&rsquo;re fixed to the main board and give steadier power than the front ones.</li>'
                 '<li><strong>Plug it straight into the PC,</strong> not through a hub, extension lead, keyboard or monitor.</li>'
                 '<li><strong>Try another cable.</strong> Cables fail more than devices do, and many phone cables only charge: the PC never sees the phone. Use the cable that came with it, or one sold for data.</li>'
                 '<li><strong>Try the device on another computer.</strong> Not recognised there either? It&rsquo;s the device. Works there? It&rsquo;s this PC.</li>'
                 '<li><strong>Restart the computer</strong> (Restart, not Shut down).</li>'
                 '<li><strong>A phone?</strong> Unlock it, and when it asks, choose to allow access or file transfer (on Android, pull down the notification and choose File transfer).</li>'
                 '</ol>'},
        {'eyebrow': '/02 &mdash; DEVICE MANAGER', 'h2': 'What Device Manager says about it',
         'html': '<p>Right-click Start and open <strong>Device Manager</strong>. Plug the device in and watch the list refresh. Look under <strong>Universal Serial Bus controllers</strong>, <strong>Other devices</strong> and the device&rsquo;s own heading (Disk drives, Printers, Portable devices). A yellow warning sign marks the problem one; right-click it, Properties, and the <strong>Device status</strong> box gives a code:</p>'
                 '<ul>'
                 '<li><strong>Code 43</strong> &ldquo;Windows has stopped this device because it has reported problems&rdquo;, often an <strong>Unknown USB Device (Device Descriptor Request Failed)</strong>: the device didn&rsquo;t answer properly. Usually the cable, the socket or the device itself.</li>'
                 '<li><strong>Code 10</strong> &ldquo;This device cannot start&rdquo;: usually the driver.</li>'
                 '<li><strong>Code 28</strong> &ldquo;The drivers for this device are not installed&rdquo;.</li>'
                 '<li><strong>Code 22</strong> &ldquo;This device is disabled&rdquo;: right-click it, <strong>Enable device</strong>.</li>'
                 '</ul>'
                 '<p><strong>To reset it:</strong> unplug the device, right-click the faulty entry, <strong>Uninstall device</strong>, then the Action menu, <strong>Scan for hardware changes</strong>, and plug it back in. For drivers, check Settings, Windows Update, Advanced options, <strong>Optional updates</strong>, or the maker&rsquo;s website.</p>'},
        {'eyebrow': '/03 &mdash; POWER SAVING', 'h2': 'Stop Windows switching the USB sockets off',
         'html': '<p>To save power, Windows can switch USB sockets off, and some devices don&rsquo;t wake up again. Two settings to change, especially on laptops:</p>'
                 '<ol>'
                 '<li><strong>USB selective suspend:</strong> Control Panel, Power Options, <strong>Change plan settings</strong> next to your plan, <strong>Change advanced power settings</strong>, USB settings, <strong>USB selective suspend setting</strong>: Disabled (for both On battery and Plugged in, on a laptop).</li>'
                 '<li><strong>Each USB Root Hub:</strong> in Device Manager under Universal Serial Bus controllers, right-click each <strong>USB Root Hub</strong>, Properties, <strong>Power Management</strong>, and untick <strong>Allow the computer to turn off this device to save power</strong>.</li>'
                 '</ol>'
                 '<p>Then restart. If the problem was a device that worked and then disappeared after a while, this is usually the fix.</p>'},
        {'eyebrow': '/04 &mdash; A DRIVE THAT DOESN&rsquo;T SHOW', 'h2': 'A memory stick or drive that doesn&rsquo;t appear in File Explorer',
         'html': '<ol>'
                 '<li>Right-click Start and open <strong>Disk Management</strong>.</li>'
                 '<li><strong>Listed, but with no letter?</strong> Right-click its box, <strong>Change Drive Letter and Paths</strong>, Add, and pick a letter. It shows in File Explorer at once.</li>'
                 '<li><strong>Says Not Initialized or Unallocated?</strong> Stop there if it has files on it. Initialising or formatting <strong>wipes it</strong>: that&rsquo;s only for a brand-new, empty drive.</li>'
                 '<li><strong>Not listed at all,</strong> clicking, or getting hot? Don&rsquo;t keep plugging it in. If the files matter, see <a href="/data-recovery/">data recovery</a>.</li>'
                 '</ol>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app read Windows&rsquo; verdict', 'html': '__APP_BOX_USB__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' A loose or broken USB socket is a bench repair: we collect it and tell you the price first. See <a href="/computer-repairs/">computer repairs</a>.')},
    ],
    'howToName': 'How to fix a USB device that Windows doesn’t recognise',
    'howToSteps': [
        {'name': 'Change the socket and cable', 'text': 'Plug it straight into another USB socket on the PC (the back ones on a desktop), with another cable if it has one, and restart.'},
        {'name': 'Check Device Manager', 'text': 'Find the entry with a yellow warning, read its code, then Uninstall device and Scan for hardware changes.'},
        {'name': 'Update the driver', 'text': 'Settings, Windows Update, Advanced options, Optional updates, or the maker’s website.'},
        {'name': 'Turn off USB power saving', 'text': 'Disable USB selective suspend in Power Options, and untick Allow the computer to turn off this device on each USB Root Hub.'},
        {'name': 'Give a drive a letter', 'text': 'In Disk Management, use Change Drive Letter and Paths. Never initialise or format a drive that has files on it.'},
    ],
    'faqs': [
        {'q': 'Why does my PC say USB device not recognized?', 'a': '<p>The device didn&rsquo;t answer Windows properly when it was plugged in. Most often it&rsquo;s the cable, the socket, a hub or power saving; sometimes the driver or the device itself. Try another socket and cable first, then Device Manager.</p>'},
        {'q': 'What is code 43 on a USB device?', 'a': '<p>&ldquo;Windows has stopped this device because it has reported problems.&rdquo; Uninstall it in Device Manager, scan for hardware changes, and try another socket and cable. If it fails on other computers too, the device is faulty.</p>'},
        {'q': 'Why is my phone not showing up on my PC?', 'a': '<p>Unlock the phone and allow access when it asks; on Android choose File transfer. Many phone cables only charge, so try the one that came with the phone.</p>'},
        {'q': 'Why doesn&rsquo;t my USB stick show in File Explorer?', 'a': '<p>It may need a drive letter: Disk Management, right-click it, Change Drive Letter and Paths. Don&rsquo;t initialise or format it if it has files on it.</p>'},
        {'q': 'Why do USB devices keep disconnecting?', 'a': '<p>Usually power saving: turn off USB selective suspend in Power Options, and untick Allow the computer to turn off this device on each USB Root Hub. A worn cable or a loose socket does it too.</p>'},
        {'q': 'Is the USB port broken?', 'a': '<p>If nothing works in that socket but everything works in the others, the socket is likely faulty. It&rsquo;s a bench repair; meanwhile use another socket.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Settings, drivers and power management, yes. A broken socket or faulty device needs a repair or replacement.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/printer-offline/">printer offline</a>, <a href="/data-recovery/">data recovery</a>, <a href="/how-to-back-up-your-photos/">how to back up your photos</a> and <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a></p>',
}

# ============================================================ 31. Find and remove duplicate photos
# 30 Oct 2026 (seo-research/pcm-gaps-2026-10-30): Bing, 3 months, "duplicate photo finder" 1K (UK 130), "remove duplicate photos"
# 379, "find duplicate photos" 284, "duplicate file finder windows 11" 460; an older audience with years of phone imports. The app
# (Dupes.cs, build 47): EXACT copies only (size, quick fingerprint, then full SHA-256) in Pictures, Videos, Music, Desktop,
# Documents, Downloads and OneDrive's folder; cloud-only OneDrive files skipped; nothing deleted - "Move the extra copies" into one
# folder, Put them back; iTunes copies only listed. Picture: build 47 with sample files (audit47, banner cropped off).
DUPES = {
    'slug': 'find-and-remove-duplicate-photos',
    'title': 'How to Find and Remove Duplicate Photos on Windows, Safely',
    'metaDesc': 'Thousands of duplicate photos on your PC? Why they appear, how to find exact copies for free, and how to clear them safely without losing the only copy.',
    'ogTitle': 'How to find and remove duplicate photos on Windows, safely',
    'crumbName': 'Find Duplicate Photos',
    'eyebrow': '// THE SAME PHOTO, THREE TIMES?',
    'h1': 'Find and remove <em class="grad grad--cyan">duplicate photos</em>, safely',
    'lede': 'Years of plugging in phones and cameras leave the same photos in two, three or four places, filling the drive and making the good ones hard to find. Clearing them is worthwhile, as long as you never delete the only copy. Here&rsquo;s why they appear, how to find them for free, and the safe way to clear them.',
    'chips': ['Free', 'Windows 11 and 10', 'Nothing lost'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['The safe way', '#s3'],
    'ctaHead': 'Rather we sorted them?',
    'ctaSub': 'We can tidy your photos with you remotely: copies cleared, the rest backed up, nothing lost. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Why they appear', 'Phones imported twice, backups copied back, OneDrive and Pictures holding the same photos, WhatsApp saving copies.'),
        ('Back up first', 'Before deleting anything, make sure your photos are backed up somewhere else.'),
        ('Exact copies only', 'Only delete files that are byte-for-byte the same. Edited or resized versions are different photos.'),
        ('Move, don&rsquo;t delete', 'Move the extra copies to one folder, check it, then delete it.'),
        ('OneDrive', 'Deleting from a OneDrive folder deletes it everywhere that syncs.'),
        ('Free ways', 'File Explorer by hand, a free tool such as dupeGuru, or our free app.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHY THEY APPEAR', 'h2': 'Where duplicate photos come from',
         'html': '<ul>'
                 '<li><strong>Importing the phone more than once.</strong> Each import copies everything again, often into a new dated folder.</li>'
                 '<li><strong>Backups copied back:</strong> an old backup drive or a new PC set up from a copy, with the originals still there.</li>'
                 '<li><strong>OneDrive and Pictures both:</strong> photos in your Pictures folder and the same photos in OneDrive&rsquo;s Camera Roll.</li>'
                 '<li><strong>Downloads and email:</strong> the same photo saved from an email or WhatsApp several times, ending in (1), (2) and so on.</li>'
                 '</ul>'},
        {'eyebrow': '/02 &mdash; BEFORE YOU START', 'h2': 'Before you delete anything',
         'html': '<ol>'
                 '<li><strong>Back up your photos</strong> to a USB drive or the cloud first: <a href="/how-to-back-up-your-photos/">how to back up your photos</a>. If a duplicate finder gets it wrong, you can put things back.</li>'
                 '<li><strong>Exact copies only.</strong> A photo you&rsquo;ve cropped, edited or shrunk to email is a different file. &ldquo;Similar photo&rdquo; finders group bursts and edits together: look at each one yourself before removing any.</li>'
                 '<li><strong>Mind OneDrive.</strong> Deleting a photo from a OneDrive folder deletes it from OneDrive and every device that syncs it. If the only other copy is in OneDrive, keep that one.</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; THE SAFE WAY', 'h2': 'How to find and clear them, free',
         'html': '<p><strong>By hand, for a handful:</strong> in File Explorer, open Pictures and type <strong>(1)</strong> in the search box. Windows adds (1), (2) to a file saved twice in the same folder, so those are usually copies. Open each to be sure it matches the original before deleting it.</p>'
                 '<p><strong>For thousands, use a duplicate finder</strong> that compares the files themselves, not just their names. Free choices include dupeGuru (free and open source) and our own free app (below). Whichever you use:</p>'
                 '<ol>'
                 '<li>Point it at your photo folders, and include Pictures, Desktop, Documents and Downloads.</li>'
                 '<li>Choose which copy stays: usually the one in your tidy dated folder, not the one in Downloads.</li>'
                 '<li><strong>Move the extras into one folder</strong> rather than deleting them straight away.</li>'
                 '<li>Look through that folder, use the PC as normal for a week, then delete the folder and empty the Recycle Bin to get the space back.</li>'
                 '</ol>'
                 '<p><strong>Music too?</strong> If you use iTunes, remove its copies inside iTunes, which keeps its own list of songs; deleting the files behind its back leaves gaps in the library.</p>'},
        {'eyebrow': '/04 &mdash; THE QUICK WAY', 'h2': 'Let our free app find the exact copies', 'html': '__APP_BOX_DUPES__'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We can tidy and back up your photos with you, or move them to a new computer: see <a href="/transfer-photos-to-a-new-computer-bournemouth/">moving photos to a new computer</a>.')},
    ],
    'howToName': 'How to remove duplicate photos on Windows safely',
    'howToSteps': [
        {'name': 'Back up your photos', 'text': 'Copy your photos to a USB drive or the cloud before removing anything.'},
        {'name': 'Find exact copies', 'text': 'Search for (1) in File Explorer for a few, or use a duplicate finder that compares the files themselves for many.'},
        {'name': 'Choose which copy stays', 'text': 'Keep the copy in your tidy dated folder, not the one in Downloads or Desktop.'},
        {'name': 'Move the extras to one folder', 'text': 'Move them rather than delete them, and check the folder.'},
        {'name': 'Delete the folder later', 'text': 'After a week of normal use, delete the folder and empty the Recycle Bin.'},
    ],
    'faqs': [
        {'q': 'How do I find duplicate photos on my computer for free?', 'a': '<p>For a few, search for (1) in File Explorer&rsquo;s Pictures folder. For many, use a free duplicate finder that compares the files themselves, such as dupeGuru or our free 365 PC Manager.</p>'},
        {'q': 'Is it safe to delete duplicate photos?', 'a': '<p>Yes, if they really are exact copies and you have a backup. Move the extras to one folder first, check it, then delete it. Never delete the only copy, and remember that deleting from a OneDrive folder deletes it everywhere.</p>'},
        {'q': 'Why do I have so many duplicate photos?', 'a': '<p>Usually from importing a phone more than once, copying old backups back onto the PC, or having the same photos in both Pictures and OneDrive.</p>'},
        {'q': 'What about photos that are similar but not the same?', 'a': '<p>Edited, cropped or resized versions and bursts are different files. Look at them yourself and keep the best; don&rsquo;t let a program decide.</p>'},
        {'q': 'Can File Explorer find duplicate photos?', 'a': '<p>Not by itself, but it can help you spot copies by hand: search for (1) in your Pictures folder, or sort a folder by size. For thousands of photos, a free duplicate finder is far quicker.</p>'},
        {'q': 'How much space will I get back?', 'a': '<p>It depends how many copies there are; a phone imported twice doubles its photos. Our free app adds up the space the extra copies take before you move anything.</p>'},
        {'q': 'Can you do it for me?', 'a': '<p>Yes, remotely: we clear the copies with you, back up the rest and make sure nothing is lost.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-back-up-your-photos/">how to back up your photos</a>, <a href="/how-to-free-up-storage-space/">how to free up storage space</a>, <a href="/onedrive-taking-up-space/">OneDrive taking up space</a> and <a href="/digital-photos-course/">digital photos course</a>.</p>',
}


# ============================================================ 32. File History says "Reconnect your drive"
# 3 Nov 2026 (owner: "yes build the File History page"; seo-research/backup-programs-2026-11-03): Bing, 3 Aug-31 Oct 2026,
# "reconnect your file history drive now windows" 202K (UK 12.3K), file history 14.3K (UK 976), file history backup 4.6K
# (604), restore your files with file history 2.5K (194), file history recovery 2.2K (152), file history windows 11 837
# (UK top, 196). No page of ours; Bing's top 10 = Microsoft support + blogs.
# Facts, read 3 Nov 2026:
#   - Microsoft Support "Reconnect your File History drive in Windows" (Windows 11 and 10): the drive "has been disconnected
#     for too long"; external drive: make sure it's connected; network: Control Panel, File History, reselect the network;
#     then wait for the next backup, or Control Panel, File History, Run now.
#   - Microsoft Q&A (Dec 2024): Windows 10 route Settings, Update & security, Backup, More options, Back up now.
#   - BleepingComputer 21 Sep 2026 (Microsoft alert WI1474330): the September 2026 security updates - KB5124012 (W11 26H1),
#     KB5124008 (24H2/25H2), KB5122880 (23H2), KB5122878 (W10 21H2/22H2), KB5122876 / KB5123099 (LTSC 2019 / 2016) - left some
#     PCs unable to create or update File History backups: incorrect "Reconnect your drive" messages with the drive working,
#     "Last Backup" not updating, "No previous version available", FileHistory.exe crash events.
#   - BleepingComputer 24 Sep 2026: fixed for Windows 11 in optional KB5124010 (24H2/25H2) and KB5124006 (26H1), and for
#     everyone else on Windows 11 with the 13 October updates. No Windows 10 fix confirmed there: the page says so with care.
# The app box is the existing Backup box: the app names File History when it is the backup that's on, and when it last
# finished (what-windows-backup-backs-up uses the same box).
FILEHIST = {
    'slug': 'reconnect-your-file-history-drive',
    'title': 'Reconnect Your File History Drive? How to Fix It (Windows)',
    'metaDesc': 'File History keeps saying &ldquo;Reconnect your drive&rdquo;? Plug it in, choose the drive again, back up now, and get the update that fixed the September 2026 bug.',
    'ogTitle': '&ldquo;Reconnect your drive&rdquo;: how to fix File History',
    'crumbName': 'Reconnect Your File History Drive',
    'eyebrow': '// &ldquo;RECONNECT YOUR DRIVE&rdquo;?',
    'h1': 'File History says <em class="grad grad--cyan">reconnect your drive</em>? Fix it',
    'lede': 'A message pops up: &ldquo;Reconnect your drive&rdquo;. It&rsquo;s File History, Windows&rsquo; own backup, saying it hasn&rsquo;t reached its backup drive for too long, so your files aren&rsquo;t being copied. Usually the drive just needs plugging in, or choosing again. Since September 2026 there&rsquo;s a second cause: a Windows update made the message appear even with the drive plugged in. Here&rsquo;s how to fix both, and check the backup really works.',
    'chips': ['Quickest fix first', 'Windows 11 and 10', 'The September 2026 update bug'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the quick fix', '#s1'],
    'ctaHead': 'Still saying reconnect?',
    'ctaSub': 'With your permission we connect to your Windows PC, get File History backing up again and check that a file reads back. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it means', 'File History hasn&rsquo;t reached its backup drive for too long, so new copies aren&rsquo;t being made.'),
        ('First', 'Plug the backup drive in, then File History in Control Panel, <strong>Run now</strong>.'),
        ('Plugged in already?', 'Install the latest Windows updates, then choose the drive again with <strong>Select drive</strong>.'),
        ('A network drive', 'Switch on the computer or box it backs up to, then reselect it in File History.'),
        ('September 2026', 'A Windows update caused false &ldquo;reconnect&rdquo; messages. The later updates fix it on Windows 11.'),
        ('Check it worked', 'File History shows <strong>Files last copied on</strong> with today&rsquo;s date.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE QUICK FIX', 'h2': 'Plug the drive in and back up now',
         'html': '<ol>'
                 '<li><strong>Plug in the backup drive,</strong> usually a USB drive or an external hard drive, straight into the PC rather than through a hub.</li>'
                 '<li>Click Start, type <strong>File History</strong> and open it. It&rsquo;s in Control Panel, under System and Security.</li>'
                 '<li>Check it shows your drive, then click <strong>Run now</strong>.</li>'
                 '<li>When it finishes, File History says <strong>Files last copied on</strong> with today&rsquo;s date. That&rsquo;s the proof it worked.</li>'
                 '</ol>'
                 '<p>On Windows 10 there&rsquo;s a second way in: Settings, Update &amp; Security, Backup, More options, <strong>Back up now</strong>. Backing up to a network drive or another computer? Switch that on first, then in File History reselect the network location, as Microsoft advises.</p>'},
        {'eyebrow': '/02 &mdash; STILL SAYS RECONNECT', 'h2': 'The drive is plugged in, but it still says reconnect',
         'html': '<ol>'
                 '<li><strong>Install the latest Windows updates</strong> and restart: a 2026 update caused exactly this (see the next section).</li>'
                 '<li><strong>Choose the drive again.</strong> In File History click <strong>Select drive</strong>, pick your backup drive, click OK, then <strong>Run now</strong>.</li>'
                 '<li><strong>Can you see the drive in File Explorer?</strong> If not, the problem is the drive or its connection, not File History: try another socket and cable, and see <a href="/usb-device-not-recognised/">USB device not recognised</a>. It may only need a drive letter, in Disk Management.</li>'
                 '<li><strong>Clicking, very slow, or errors when you open it?</strong> Backup drives wear out like any other. Copy what you need off it and replace it; don&rsquo;t keep relying on it.</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; THE SEPTEMBER 2026 UPDATE', 'h2': 'The 2026 update that broke File History',
         'html': '<p>In September 2026 Microsoft confirmed that its monthly security updates for Windows 10 and Windows 11 stopped File History working on some PCs. The signs, from Microsoft&rsquo;s own list:</p>'
                 '<ul>'
                 '<li>&ldquo;Reconnect your drive&rdquo; messages even though the backup drive is connected and working;</li>'
                 '<li>the date of the <strong>last backup</strong> not moving on;</li>'
                 '<li><strong>&ldquo;No previous version available&rdquo;</strong> on files that were backed up before.</li>'
                 '</ul>'
                 '<p>The updates were KB5124008 (Windows 11 24H2 and 25H2), KB5122880 (Windows 11 23H2), KB5124012 (Windows 11 26H1) and KB5122878 (Windows 10). Microsoft fixed it for Windows 11 in the optional updates KB5124010 and KB5124006 at the end of September, and in the October updates for everyone else. <strong>So the fix is to install the latest updates:</strong> Settings, Windows Update, <strong>Check for updates</strong>, restart, then File History, <strong>Run now</strong>.</p>'
                 '<p><strong>Don&rsquo;t format the backup drive or delete its FileHistory folder</strong> to make the message go away: that really would lose your old copies. If it still won&rsquo;t back up after updating, especially on Windows 10, ring us.</p>'},
        {'eyebrow': '/04 &mdash; GETTING FILES BACK', 'h2': 'Restoring files from File History',
         'html': '<ol>'
                 '<li>Plug in the backup drive and open <strong>File History</strong>.</li>'
                 '<li>Click <strong>Restore personal files</strong>, and use the arrows at the bottom to go back to the day you want.</li>'
                 '<li>Select the files or folders and click the green <strong>Restore</strong> button. To put them somewhere else instead of over today&rsquo;s copies, right-click the button and choose <strong>Restore to</strong>.</li>'
                 '</ol>'
                 '<p>Or right-click a folder in File Explorer, <strong>Properties</strong>, <strong>Previous Versions</strong>. <strong>On a new PC</strong>, plug in the old backup drive, open File History, <strong>Select drive</strong>, tick <strong>I want to use a previous backup on this File History drive</strong>, choose it and turn File History on; then use Restore personal files.</p>'},
        {'eyebrow': '/05 &mdash; STOP THE MESSAGES', 'h2': 'Stop it nagging, without losing your backup',
         'html': '<ul>'
                 '<li><strong>A new backup drive:</strong> plug it in, File History, <strong>Select drive</strong>, choose it, OK, then Run now.</li>'
                 '<li><strong>A laptop that&rsquo;s often away from its drive:</strong> the message comes back whenever it&rsquo;s been away too long. Plug the drive in once a week and click Run now, and keep it unplugged in between, so ransomware can&rsquo;t reach it.</li>'
                 '<li><strong>The drive is full:</strong> Advanced settings, <strong>Keep saved versions</strong>, choose <strong>Until space is needed</strong>, or use <strong>Clean up versions</strong>.</li>'
                 '<li><strong>Switching it off</strong> (File History, <strong>Turn off</strong>) stops the messages, but it stops the backup too. Only do that once something else is backing up your files: see <a href="/what-windows-backup-backs-up/">what Windows Backup really backs up</a>.</li>'
                 '</ul>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check your backup', 'html': '__APP_BOX_BACKUP__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' A backup drive that has stopped working altogether, with files you need on it, is a <a href="/data-recovery/">data recovery</a> job: stop using it and ring us first.')
                 + '<p style="font-size:.85rem;color:var(--muted)">Sources: Microsoft Support, <a href="https://support.microsoft.com/windows/reconnect-your-file-history-drive-4eecf398-5c15-bbe7-13b2-9ed4b3db8bb7" rel="noopener" target="_blank">Reconnect your File History drive in Windows</a>; BleepingComputer, <a href="https://www.bleepingcomputer.com/news/microsoft/microsoft-september-updates-break-file-history-backup-feature/" rel="noopener" target="_blank">September updates break File History</a> and <a href="https://www.bleepingcomputer.com/news/microsoft/microsoft-fixes-windows-backup-feature-broken-by-september-updates/" rel="noopener" target="_blank">Microsoft fixes it</a>. Read 3 November 2026.</p>'},
    ],
    'howToName': 'How to fix the File History &ldquo;Reconnect your drive&rdquo; message',
    'howToSteps': [
        {'name': 'Plug in the backup drive', 'text': 'Connect the File History drive straight to the PC, not through a hub.'},
        {'name': 'Back up now', 'text': 'Open File History in Control Panel and click Run now.'},
        {'name': 'Install the latest updates', 'text': 'Settings, Windows Update, Check for updates, then restart: the September 2026 updates caused false reconnect messages.'},
        {'name': 'Choose the drive again', 'text': 'In File History click Select drive, pick the backup drive, click OK, then Run now.'},
        {'name': 'Check the drive itself', 'text': 'If File Explorer can&rsquo;t see the drive, try another socket and cable; a failing drive needs replacing.'},
    ],
    'faqs': [
        {'q': 'Why does my PC keep saying reconnect your drive?', 'a': '<p>File History, Windows&rsquo; backup to a USB or network drive, hasn&rsquo;t reached its backup drive for too long. Plug it in and click Run now. Since September 2026 a Windows update has also caused the message with the drive connected: install the latest updates.</p>'},
        {'q': 'Will I lose my files?', 'a': '<p>No: the files on your PC are untouched. It&rsquo;s the backup that&rsquo;s out of date until the drive is reconnected. Don&rsquo;t format the backup drive or delete its FileHistory folder.</p>'},
        {'q': 'Where is File History in Windows 11?', 'a': '<p>In Control Panel, under System and Security: or click Start and type File History. It isn&rsquo;t in Windows 11&rsquo;s Settings.</p>'},
        {'q': 'The drive is plugged in but it still says reconnect. Why?', 'a': '<p>Most likely the September 2026 Windows update bug: install the latest updates and restart. If it carries on, choose the drive again with Select drive, then Run now.</p>'},
        {'q': 'How do I stop the reconnect your drive message?', 'a': '<p>Reconnect the drive and run a backup, or choose a different drive. Turning File History off stops the message, but it stops the backup too.</p>'},
        {'q': 'Can I restore File History backups on a new PC?', 'a': '<p>Yes. Plug in the old drive, open File History, Select drive, tick I want to use a previous backup on this File History drive, then use Restore personal files.</p>'},
        {'q': 'Is File History the same as Windows Backup?', 'a': '<p>No. File History copies your folders to a drive you own and keeps older versions. The Windows Backup app copies some folders to OneDrive. See <a href="/what-windows-backup-backs-up/">what Windows Backup really backs up</a>.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC, get File History backing up again and check that a file reads back. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/what-windows-backup-backs-up/">what Windows Backup really backs up</a>, <a href="/how-to-back-up-your-photos/">how to back up your photos</a>, <a href="/usb-device-not-recognised/">USB device not recognised</a>, <a href="/how-to-recover-deleted-files/">how to recover deleted files</a> and <a href="/data-recovery/">data recovery</a>.</p>',
}


# ============================================================ 33. Restore a Windows 7 backup on Windows 11 or 10
# 3 Nov 2026 (owner: "build the Windows 7 backup restore page next"; seo-research/backup-programs-2026-11-03): Bing, 3 Aug-
# 31 Oct 2026, "backup and restore windows 7" 2.8K (UK 251), "windows 7 backup and restore" 882 (52), "system image backup"
# 2.4K (289), "windowsimagebackup" 1K (29), "restore backup windows 11" 247 (21). Fits the home + retired customer base.
# Facts, read 3 Nov 2026:
#   - Microsoft Support "Find lost files after upgrading Windows" (Windows 11 and 10): connect the drive, Control Panel,
#     search "backup", Backup and restore (Windows 7), select another backup to restore files from, pick the drive in
#     Restore Files (Advanced), follow the wizard.
#   - How-To Geek "How to restore Windows 7 backups on Windows 8.1 or 10": same route; by hand, the PC-named folder, a dated
#     Backup Set, Backup Files folders of "Backup files #.zip", extracted oldest to newest (7-Zip recommended).
#   - Seven Forums "Backup - manually extract files from in Vista & Windows 7": Backup Files folders are incremental; large
#     files span consecutive zips; MediaID.bin stays with the backup or Windows may not recognise it.
#   - Windows Latest, 4 Dec 2024: Microsoft's "Backup and recovery tools in Windows" still recommends the Windows 7 tool.
#   - Our own memory (customer-backup-standard): Windows 7 Backup and Restore has no encryption.
# Attach VHD read-only is Disk Management's own option; never "System Image Recovery" a Windows 7 image onto a new PC.
WIN7RESTORE = {
    'slug': 'restore-windows-7-backup-on-windows-11',
    'title': 'How to Restore a Windows 7 Backup on Windows 11 or 10',
    'metaDesc': 'Old Windows 7 backup on a drive? Restore the files on Windows 11 or 10, open the backup&rsquo;s zip files by hand, or get files out of a system image.',
    'ogTitle': 'How to restore a Windows 7 backup on Windows 11 or 10',
    'crumbName': 'Restore a Windows 7 Backup',
    'eyebrow': '// AN OLD WINDOWS 7 BACKUP?',
    'h1': 'Restore a <em class="grad grad--cyan">Windows 7 backup</em> on Windows 11 or 10',
    'lede': 'You&rsquo;ve got a drive with a backup made by Windows 7 (or Vista), and a newer PC. Windows 11 and 10 can still read it, with the same tool that made it, tucked away in Control Panel. If that won&rsquo;t play, the files are in ordinary zip files you can open yourself. Here&rsquo;s how, and how to get files out of a whole-PC &ldquo;system image&rdquo; too.',
    'chips': ['Windows 11 and 10', 'Files, folders and photos', 'Nothing to buy'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Restore the files', '#s2'],
    'ctaHead': 'Rather we got them back for you?',
    'ctaSub': 'With your permission we connect to your Windows PC, restore the old backup into a folder of its own and set up a backup for the new PC. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Where', 'Control Panel, System and Security, <strong>Backup and Restore (Windows 7)</strong>.'),
        ('The link to use', '<strong>Select another backup to restore files from</strong>, then pick the drive.'),
        ('Where to put them', '<strong>In the following location</strong>: a new folder, so nothing is overwritten.'),
        ('Won&rsquo;t find it?', 'The files are in numbered <strong>.zip</strong> files inside the backup folder: open them yourself.'),
        ('A system image?', 'Attach its <strong>.vhd</strong> file read-only and copy files out. Never restore it onto your new PC.'),
        ('Passwords?', 'None: Windows 7 backups aren&rsquo;t encrypted, so keep the drive somewhere safe.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT YOU&rsquo;VE GOT', 'h2': 'What a Windows 7 backup looks like',
         'html': '<p>Plug the drive in and open it in File Explorer. A backup made by Windows 7 or Vista&rsquo;s <strong>Backup and Restore</strong> has one or both of these:</p>'
                 '<ul>'
                 '<li><strong>A folder named after the old computer</strong> (for example <code>JOHN-PC</code>) with dated <strong>Backup Set</strong> folders inside, and a small file called <code>MediaID.bin</code>. That&rsquo;s a backup of your <strong>files</strong>: documents, photos, music and so on.</li>'
                 '<li><strong>A folder called WindowsImageBackup:</strong> a <strong>system image</strong>, a copy of the old computer&rsquo;s whole drive, Windows and programs included.</li>'
                 '</ul>'
                 '<p>Don&rsquo;t move, rename or tidy anything in them: Windows finds the backup by its folders and that MediaID.bin file. If you want a spare copy first, copy the whole drive&rsquo;s contents, exactly as they are, to another drive.</p>'},
        {'eyebrow': '/02 &mdash; THE WINDOWS WAY', 'h2': 'Restore the files with Backup and Restore (Windows 7)',
         'html': '<ol>'
                 '<li>Plug in the backup drive.</li>'
                 '<li>Open <strong>Control Panel</strong> (click Start and type Control Panel), search it for <strong>backup</strong>, and open <strong>Backup and Restore (Windows 7)</strong>. Despite the name, it&rsquo;s still in Windows 11 and 10.</li>'
                 '<li>Click <strong>Select another backup to restore files from</strong>. Not &ldquo;Restore my files&rdquo;: that one is for backups this PC made itself.</li>'
                 '<li>Pick the backup drive, and the backup by date if there&rsquo;s more than one, then click Next.</li>'
                 '<li>Choose what to restore: <strong>Browse for folders</strong> (Users, then your old name, gets you everything of yours), <strong>Browse for files</strong> or <strong>Search</strong>. Tick <strong>Select all files from this backup</strong> to have the lot.</li>'
                 '<li>Choose <strong>In the following location</strong> and pick a new folder, such as <code>Old PC files</code> on the Desktop, so nothing on the new PC is overwritten. Click <strong>Restore</strong>.</li>'
                 '</ol>'
                 '<p>Then look through that folder and move things into Documents, Pictures and so on. It&rsquo;s the route Microsoft gives for backups made before upgrading.</p>'},
        {'eyebrow': '/03 &mdash; IF IT WON&rsquo;T FIND IT', 'h2': 'If Windows won&rsquo;t find the backup: open the zip files',
         'html': '<p>The files in a Windows 7 backup are kept in ordinary <strong>zip files</strong>, so you can get them out without the restore tool. If you have room, copy the backup to the new PC first and work on the copy.</p>'
                 '<ol>'
                 '<li>Open the folder named after the old computer, then the <strong>Backup Set</strong> with the date you want.</li>'
                 '<li>Inside are one or more <strong>Backup Files</strong> folders, full of numbered files: <code>Backup files 1.zip</code>, <code>Backup files 2.zip</code> and so on.</li>'
                 '<li>Open them and copy out what you need. Windows opens a zip file by itself; for hundreds of them, a free program such as <strong>7-Zip</strong> extracts them all at once.</li>'
                 '<li>Later Backup Files folders hold only what changed, so extract the oldest first and the newest last, letting the newer copies replace the older ones.</li>'
                 '</ol>'
                 '<p>A very large file can be split across neighbouring zip files. If one won&rsquo;t open, that&rsquo;s usually why: ring us rather than give up on it.</p>'},
        {'eyebrow': '/04 &mdash; A SYSTEM IMAGE', 'h2': 'Getting files out of a system image',
         'html': '<p>A system image is the old computer&rsquo;s whole drive in one large file ending <strong>.vhd</strong>, inside <code>WindowsImageBackup</code>, then the old computer&rsquo;s name, then a dated <strong>Backup</strong> folder. You can open it like a drive:</p>'
                 '<ol>'
                 '<li>Right-click Start and open <strong>Disk Management</strong>.</li>'
                 '<li>Click <strong>Action</strong>, <strong>Attach VHD</strong>, <strong>Browse</strong> to the biggest .vhd file, tick <strong>Read-only</strong> and click OK.</li>'
                 '<li>It appears in File Explorer as another drive. Copy what you need from Users, then your old name.</li>'
                 '<li>When you&rsquo;ve finished, right-click it in Disk Management and choose <strong>Detach VHD</strong>.</li>'
                 '</ol>'
                 '<p>No drive letter? Right-click it in Disk Management, <strong>Change Drive Letter and Paths</strong>, Add. <strong>Never use &ldquo;System Image Recovery&rdquo; to put it on your new PC:</strong> it would replace everything on the new PC with the old computer&rsquo;s Windows 7.</p>'},
        {'eyebrow': '/05 &mdash; AFTERWARDS', 'h2': 'Then give the new PC a backup of its own',
         'html': '<p>Once your files are safe, set up a backup for the new PC: File History to a USB drive, plus OneDrive if you use it. See <a href="/what-windows-backup-backs-up/">what Windows Backup really backs up</a>, and if File History ever says &ldquo;Reconnect your drive&rdquo;, <a href="/reconnect-your-file-history-drive/">here&rsquo;s the fix</a>.</p>'
                 '<p>Windows 7 backups aren&rsquo;t encrypted: anyone with the drive can open them. Keep the old drive somewhere safe, or wipe it once you&rsquo;re sure you have everything.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check the new backup', 'html': '__APP_BOX_BACKUP__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' Still got the old computer? We can move everything straight across from it: see <a href="/how-to-transfer-files-to-a-new-computer/">moving files to a new computer</a>.')
                 + '<p style="font-size:.85rem;color:var(--muted)">Sources: Microsoft Support, <a href="https://support.microsoft.com/en-US/Windows/Deployment/Install-Upgrade/find-lost-files-after-upgrading-windows" rel="noopener" target="_blank">Find lost files after upgrading Windows</a>; How-To Geek, <a href="https://www.howtogeek.com/212768/how-to-restore-windows-7-backups-on-windows-8.1-or-10" rel="noopener" target="_blank">restoring Windows 7 backups</a>; Seven Forums, <a href="https://www.sevenforums.com/threads/backup-manually-extract-files-from-in-vista-windows-7.174270/" rel="noopener" target="_blank">extracting a backup by hand</a>. Read 3 November 2026.</p>'},
    ],
    'howToName': 'How to restore a Windows 7 backup on Windows 11 or 10',
    'howToSteps': [
        {'name': 'Open Backup and Restore (Windows 7)', 'text': 'With the backup drive plugged in, open Control Panel, search for backup, and open Backup and Restore (Windows 7).'},
        {'name': 'Select another backup', 'text': 'Click Select another backup to restore files from, and pick the backup drive and date.'},
        {'name': 'Choose the files', 'text': 'Browse for folders or files, or tick Select all files from this backup.'},
        {'name': 'Restore to a new folder', 'text': 'Choose In the following location, pick a new folder, then Restore.'},
        {'name': 'If it is not found', 'text': 'Open the Backup Files folders and extract the numbered zip files, oldest first.'},
    ],
    'faqs': [
        {'q': 'Can Windows 11 restore a Windows 7 backup?', 'a': '<p>Yes. Open Control Panel, Backup and Restore (Windows 7), and click Select another backup to restore files from. Windows 10 works the same way.</p>'},
        {'q': 'Where is Backup and Restore (Windows 7) in Windows 11?', 'a': '<p>In Control Panel, under System and Security. The quickest way: open Control Panel and type backup in its search box.</p>'},
        {'q': 'Windows can&rsquo;t find my old backup. What now?', 'a': '<p>Check the drive still has the folder named after the old computer and the MediaID.bin file, untouched. If it still won&rsquo;t show, open the numbered zip files in the Backup Files folders and copy the files out yourself.</p>'},
        {'q': 'Can I restore a Windows 7 system image on a new computer?', 'a': '<p>Don&rsquo;t: it would replace the new computer&rsquo;s Windows with Windows 7. Attach the image&rsquo;s .vhd file read-only in Disk Management and copy your files out instead.</p>'},
        {'q': 'Will my programs come back?', 'a': '<p>No. Restoring brings back files; programs need installing again on the new PC, from the maker&rsquo;s website or your account with them.</p>'},
        {'q': 'Does this work for a Windows Vista backup?', 'a': '<p>Usually, yes: Vista&rsquo;s Backup and Restore made the same kind of backup, with the same zip files.</p>'},
        {'q': 'Can you do it for me?', 'a': '<p>Yes. With the drive plugged into your PC, we can connect with your permission and restore it into a folder of its own. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-transfer-files-to-a-new-computer/">how to transfer files to a new computer</a>, <a href="/what-windows-backup-backs-up/">what Windows Backup really backs up</a>, <a href="/reconnect-your-file-history-drive/">File History says reconnect your drive</a>, <a href="/open-gho-file/">open an old Norton Ghost backup</a>, <a href="/macrium-reflect-free-ended/">Macrium Reflect Free has ended</a> and <a href="/data-recovery/">data recovery</a>.</p>',
}


# ============================================================ 34. Macrium Reflect Free has ended
# 3 Nov 2026 (owner: "build the Macrium Reflect page next"; seo-research/backup-programs-2026-11-03): Bing, 3 Aug-31 Oct 2026,
# "macrium reflect" 44.5K (UK 2,582), "macrium reflect free" 16.3K (836), "macrium reflect free download" 6.2K (623), "macrium
# free" 1.2K, "macrium reflect free edition" 1.2K. Those searching for the free download find nothing official: say so plainly.
# Facts, read 3 Nov 2026 in the browser (macrium.com refuses plain fetches):
#   - Macrium Product Support Policy, "Macrium Reflect Free Product - End Of Life (EOL)": v8.0 the last version with feature,
#     compatibility or bug fix updates; security patches until 1 January 2024, no changes after; "you can continue to use the
#     software in perpetuity, your license to use the software is unaffected. It is no longer available to download."; v8.0 Free
#     supports Windows XP SP3 up to Windows 10 & 11 version 22H2, no support for later Windows updates.
#   - macrium.com/products/home: Macrium Reflect Home (Reflect X) offers a "Free 30-Day Trial". No price stated on the page.
#   - Free "data migration" tools from SSD makers (Samsung Data Migration, Acronis True Image for Crucial / for Western Digital).
# A brand page: says clearly we are not Macrium (the Netcraft lesson). No claim that WE read .mrimg files (not proven), and no
# promise to restore with a trial copy for paid work (trial licences are for evaluation).
MACRIUM = {
    'slug': 'macrium-reflect-free-ended',
    'title': 'Macrium Reflect Free Has Ended: What to Do About Your Backups',
    'metaDesc': 'Macrium Reflect Free is no longer updated or downloadable. Can you still use it, how to get files out of an old backup, and what to use instead.',
    'ogTitle': 'Macrium Reflect Free has ended: what to do about your backups',
    'crumbName': 'Macrium Reflect Free Has Ended',
    'eyebrow': '// BACKING UP WITH MACRIUM REFLECT FREE?',
    'h1': '<em class="grad grad--cyan">Macrium Reflect Free</em> has ended: what now?',
    'lede': 'Macrium Reflect Free was the go-to free way to back up or copy a whole PC, and lots of people still rely on it. Macrium has stopped updating it and no longer offers it for download. Your copy hasn&rsquo;t stopped working, but it&rsquo;s getting riskier with every Windows update. Here&rsquo;s what changed, how to check your backups, and what to use instead. (365 Techies isn&rsquo;t connected with Macrium Software: this is our own independent advice.)',
    'chips': ['What changed', 'Check your backups', 'What to use instead'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['What changed', '#s1'],
    'ctaHead': 'Want a backup you can count on?',
    'ctaSub': 'With your permission we connect to your Windows PC, set up a backup that covers everything that matters and test that a file reads back. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What happened', 'Macrium stopped updating Reflect Free: security fixes ended on 1 January 2024.'),
        ('Can I keep using it?', 'Yes: Macrium says your licence is unaffected. But nothing gets fixed if Windows breaks it.'),
        ('Download it?', 'Macrium no longer offers it. Copies on other sites are unofficial: avoid them.'),
        ('Newer Windows', 'Macrium says Free supports Windows 10 and 11 up to version 22H2, and nothing later.'),
        ('Old backups', 'Open them with Reflect&rsquo;s own browse option and copy files out. Keep your rescue USB.'),
        ('Instead', 'File History (free, built in) for your files; the SSD maker&rsquo;s free tool for moving to a new drive.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT CHANGED', 'h2': 'What happened to Macrium Reflect Free',
         'html': '<p>Macrium&rsquo;s own support policy spells it out:</p>'
                 '<ul>'
                 '<li><strong>Version 8.0 was the last</strong> to get any feature, compatibility or bug-fix updates.</li>'
                 '<li><strong>Security fixes stopped on 1 January 2024.</strong> Nothing in the free version has changed since.</li>'
                 '<li><strong>You can keep using it:</strong> Macrium says your licence to use it is unaffected, for good.</li>'
                 '<li><strong>It&rsquo;s no longer available to download</strong> from Macrium.</li>'
                 '<li><strong>It supports Windows 10 and 11 up to version 22H2.</strong> Macrium says there will be no support for later Windows updates. Windows 10&rsquo;s last version is 22H2, but a Windows 11 PC kept up to date is now on a later one (23H2 or newer).</li>'
                 '</ul>'
                 '<p>Macrium&rsquo;s current product, Reflect Home, is paid for, with a free 30-day trial.</p>'},
        {'eyebrow': '/02 &mdash; STILL USING IT?', 'h2': 'Still using Reflect Free? Check it&rsquo;s really working',
         'html': '<p>It may carry on for years, or a Windows update may stop it working one night with no fix coming. Either way, don&rsquo;t take it on trust:</p>'
                 '<ol>'
                 '<li><strong>Open it and check the last backup</strong>: when it ran, and that it finished without errors.</li>'
                 '<li><strong>Test it:</strong> open the newest backup with Reflect&rsquo;s browse option, which shows it as a drive, and open one of your files from it. Then detach it.</li>'
                 '<li><strong>Find your rescue USB</strong>, the one Reflect made to start the PC and restore it if Windows won&rsquo;t start. No rescue USB means no easy way back from a dead drive.</li>'
                 '<li><strong>Keep a second copy another way</strong>, such as File History to a USB drive (below), so you&rsquo;re not relying on software that no longer gets fixes.</li>'
                 '</ol>'
                 '<p>Don&rsquo;t uninstall it until the new backup is working: it&rsquo;s still the easiest way to open the backups it made.</p>'},
        {'eyebrow': '/03 &mdash; OLD BACKUPS', 'h2': 'Getting files out of a Macrium backup',
         'html': '<p>Macrium&rsquo;s backups are files ending <strong>.mrimg</strong>. Windows can&rsquo;t open them by itself, and neither can 7-Zip: you need Macrium Reflect.</p>'
                 '<ul>'
                 '<li><strong>Reflect Free still installed?</strong> Use its browse option on the backup: it appears as a drive in File Explorer, and you copy what you need from Users, then your name.</li>'
                 '<li><strong>On a new PC without it?</strong> Macrium&rsquo;s current Reflect Home has a free 30-day trial, from Macrium&rsquo;s own website.</li>'
                 '<li><strong>Whole PC won&rsquo;t start?</strong> That&rsquo;s what the rescue USB is for: start the PC from it and restore the backup.</li>'
                 '</ul>'
                 '<p>Keep the backup drive as it is while you work: don&rsquo;t move or rename the .mrimg files.</p>'},
        {'eyebrow': '/04 &mdash; WHAT TO USE INSTEAD', 'h2': 'What to use instead',
         'html': '<ul>'
                 '<li><strong>For your files: File History.</strong> It&rsquo;s free and built into Windows 11 and 10: it copies your folders to a USB drive and keeps older versions. Click Start, type File History, plug in a drive and click Turn on. If it ever nags you, see <a href="/reconnect-your-file-history-drive/">File History says reconnect your drive</a>.</li>'
                 '<li><strong>For a copy of the whole PC:</strong> Windows still has the older <strong>Backup and Restore (Windows 7)</strong> in Control Panel, which can make a system image. Or buy a current, supported program: Macrium&rsquo;s Reflect Home is one.</li>'
                 '<li><strong>For copying the PC onto a new SSD (&ldquo;cloning&rdquo;):</strong> most SSD makers give you a free tool for their own drives, such as Samsung&rsquo;s Data Migration, or Acronis True Image for Crucial or for Western Digital. Or let us fit it: see <a href="/hard-drive-upgrade/">drive upgrades</a>.</li>'
                 '<li><strong>Don&rsquo;t download &ldquo;Macrium Reflect Free&rdquo; from other sites.</strong> Macrium no longer offers it, so those copies are unofficial, and some are cracked versions of the paid one, which can carry malware. Backup software can read every file you own.</li>'
                 '</ul>'
                 '<p>Whatever you choose, <strong>test a restore</strong> once it&rsquo;s set up. See also <a href="/what-windows-backup-backs-up/">what Windows Backup really backs up</a>.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app check your new backup', 'html': '__APP_BOX_BACKUP__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We set up a backup that covers everything that matters to you, test that a file reads back, and leave you knowing how to check it. For businesses, see <a href="/backup-support/">backup support</a>.')
                 + '<p style="font-size:.85rem;color:var(--muted)">Macrium and Macrium Reflect are Macrium Software&rsquo;s; 365 Techies isn&rsquo;t connected with them. Sources: Macrium, <a href="https://www.macrium.com/product-support-policy" rel="noopener" target="_blank">product support policy</a> (&ldquo;Macrium Reflect Free Product - End Of Life&rdquo;) and <a href="https://www.macrium.com/products/home" rel="noopener" target="_blank">Reflect Home</a>. Read 3 November 2026.</p>'},
    ],
    'howToName': 'What to do now Macrium Reflect Free has ended',
    'howToSteps': [
        {'name': 'Check your last backup', 'text': 'Open Macrium Reflect and check when the last backup ran and that it finished without errors.'},
        {'name': 'Test a restore', 'text': 'Open the newest backup with Reflect&rsquo;s browse option and open one of your files from it.'},
        {'name': 'Find your rescue USB', 'text': 'Make sure you still have the USB stick Reflect made to restore the PC if Windows won&rsquo;t start.'},
        {'name': 'Add a second backup', 'text': 'Turn on File History to a USB drive, so you are not relying on software that no longer gets fixes.'},
        {'name': 'Plan the replacement', 'text': 'Choose a supported backup program before a Windows update stops Reflect Free, and avoid unofficial downloads.'},
    ],
    'faqs': [
        {'q': 'Is Macrium Reflect Free still available?', 'a': '<p>No. Macrium no longer offers it for download. Version 8.0 was the last, and its security fixes ended on 1 January 2024.</p>'},
        {'q': 'Can I still use Macrium Reflect Free?', 'a': '<p>Yes. Macrium says your licence to use it is unaffected. But it gets no more fixes, so a future Windows update could stop it working.</p>'},
        {'q': 'Does Macrium Reflect Free work on Windows 11 24H2?', 'a': '<p>Macrium says the free version supports Windows 10 and 11 up to version 22H2, with no support for later updates. It may still run, but test a restore and keep a second backup.</p>'},
        {'q': 'Where can I download Macrium Reflect Free?', 'a': '<p>Not from Macrium any more. Avoid copies on other sites: they&rsquo;re unofficial, and some are cracked versions that can carry malware. Macrium&rsquo;s paid Reflect Home has a free 30-day trial.</p>'},
        {'q': 'How do I open a .mrimg file?', 'a': '<p>With Macrium Reflect: its browse option opens the backup as a drive, so you can copy files out. Windows and 7-Zip can&rsquo;t open it.</p>'},
        {'q': 'What is a free alternative to Macrium Reflect?', 'a': '<p>For your files, Windows&rsquo; own File History to a USB drive. For moving to a new SSD, the SSD maker&rsquo;s free tool. Whatever you use, test a restore.</p>'},
        {'q': 'Are you Macrium?', 'a': '<p>No. 365 Techies is an independent IT support company in Bournemouth; Macrium Reflect is Macrium Software&rsquo;s product. This page is our own advice.</p>'},
        {'q': 'Can you set up a new backup for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, set up a backup and test that a file reads back. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/reconnect-your-file-history-drive/">File History says reconnect your drive</a>, <a href="/what-windows-backup-backs-up/">what Windows Backup really backs up</a>, <a href="/restore-windows-7-backup-on-windows-11/">restore an old Windows 7 backup</a>, <a href="/open-gho-file/">open an old Norton Ghost backup</a> and <a href="/hard-drive-upgrade/">drive upgrades</a>.</p>',
}


# ============================================================ 35-38. Office and Outlook gaps (19 Nov 2026)
# Owner, 19 Nov 2026: "do everything" after the GSC + Bing opportunity read (memory gsc-bing-read-2026-11-19). Bing keyword
# research, 19 Aug-16 Nov 2026 (world | UK): "recover unsaved word document" 3.4K | 788, "recover unsaved excel file" 1.7K | 119,
# "hotmail not working" 1.4K | 213, "recover deleted emails outlook" 545 | 159, "microsoft authenticator new phone" 460 | 77.
# None had a page (sitemap checked). Bing's audience leans to our Outlook / Microsoft 365 pages, so these four fill gaps there.
# Facts read on Microsoft Support, 19 Nov 2026:
#   - "Recover your Microsoft 365 files" / "Recover your Word files and documents": Document Recovery opens by itself next time
#     after Office closes unexpectedly; lists versions from the last save, AutoSave (OneDrive/SharePoint, subscribers) or
#     AutoRecover; Close -> "Yes, I want to view these files later (safest option)".
#   - "Recover an earlier version of an Office file": File > Info > Manage Document > Recover Unsaved Workbooks (Excel) /
#     Presentations (PowerPoint); "(when I closed without saving)" versions under Manage; Restore / Compare.
#   - "Recover and restore deleted items in Outlook": Deleted Items emptied after 30 days on Outlook.com, then recoverable 30
#     days; "Recover items deleted from this folder" (Outlook.com, new Outlook); classic Outlook Home > "Recover Deleted Items
#     From Server" > "Restore Selected Items" (online only); a Trash folder or no command = the account can't recover from the
#     server; work accounts follow the organisation's policy.
#   - "Back up / Restore one-time password codes in Microsoft Authenticator": personal + third-party codes backed up; work or
#     school accounts NOT (account name only, sign in and register again; keep the old phone until done); same device type only
#     (iPhone to iPhone, Android to Android); Android: menu > Settings > Cloud Backup + a Microsoft personal account (from January
#     2027 Google One backup instead); iPhone: iCloud Drive, iCloud Keychain and iCloud Backup on, then install and open.
#   - Outlook.com = "the current name for Microsoft's email service, which was formerly known as Hotmail"; problems page points to
#     the Service Health Status site; Basic Authentication for Microsoft accounts ended 16 September 2024: Outlook 2007, 2010, 2013,
#     2016 (MSI), 2019 (LTSC) and POP/IMAP set-ups can't use modern authentication with Outlook.com - add the account again with
#     automatic set-up, or use an app that supports it (Thunderbird: OAuth2).
# Not stated on any page read, so left out: storage sizes in GB. The AutoRecover default (every 10 minutes) and the UnsavedFiles
# folder are long-standing Word Options facts, worded as "usually".

WORDRECOVER = {
    'slug': 'recover-unsaved-word-document',
    'title': 'Recover an Unsaved Word Document (or Excel File)',
    'metaDesc': 'Closed Word without saving, or the PC crashed? Where Word keeps unsaved and AutoRecover copies, how to open them, and the Excel version too.',
    'ogTitle': 'Recover an unsaved Word document (or Excel file)',
    'crumbName': 'Recover an Unsaved Word Document',
    'eyebrow': '// CLOSED WORD WITHOUT SAVING?',
    'h1': 'Recover an <em class="grad grad--cyan">unsaved</em> Word document',
    'lede': 'You clicked Don&rsquo;t Save, the laptop went flat, or Word crashed mid-letter. Don&rsquo;t panic, and don&rsquo;t start typing it all again yet: Word keeps hidden copies as you work, and there are four places to look before you give up. The same steps work for Excel.',
    'chips': ['Word and Excel', 'Microsoft 365 and Office 2021', 'Quickest place first'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with the first place to look', '#s1'],
    'ctaHead': 'Still can&rsquo;t find it?',
    'ctaSub': 'With your permission we connect to your Windows PC and search every place Word and Windows keep copies, while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('First', 'Open Word again: after a crash, Document Recovery appears on the left by itself.'),
        ('Closed without saving', 'File, Info, Manage Document, Recover Unsaved Documents.'),
        ('Saved before?', 'File, Info: look under Manage Document for &ldquo;when I closed without saving&rdquo;.'),
        ('On OneDrive', 'File, Info, Version History shows every saved version.'),
        ('Excel', 'The same place: Manage Workbook, Recover Unsaved Workbooks.'),
        ('Next time', 'Turn on AutoSave, or AutoRecover every few minutes.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; AFTER A CRASH', 'h2': 'Open Word again and look for Document Recovery',
         'html': '<p>If Word, Excel or the whole PC closed unexpectedly, Microsoft says <strong>Document Recovery</strong> opens by itself the next time you start the program. It&rsquo;s a pane down the left-hand side listing the files you had open.</p>'
                 '<ol>'
                 '<li><strong>Open Word</strong> (or Excel) as normal. Don&rsquo;t open a new blank document first.</li>'
                 '<li>In the <strong>Document Recovery</strong> pane, look at the date and time under each file name. If there are several versions of the same file, the newest time usually has the most of your work.</li>'
                 '<li>Click it to open it, check it&rsquo;s what you wanted, then <strong>File, Save As</strong> and save it somewhere you&rsquo;ll find it, such as Documents.</li>'
                 '<li>When you close the pane, choose <strong>&ldquo;Yes, I want to view these files later&rdquo;</strong> if you&rsquo;re not sure. That keeps the recovered copies for another look.</li>'
                 '</ol>'},
        {'eyebrow': '/02 &mdash; CLOSED WITHOUT SAVING', 'h2': 'Clicked &ldquo;Don&rsquo;t Save&rdquo;? Recover Unsaved Documents',
         'html': '<p>If you never saved the document at all, Word may still have kept a copy:</p>'
                 '<ol>'
                 '<li>Open Word and go to <strong>File</strong>, then <strong>Info</strong>.</li>'
                 '<li>Click <strong>Manage Document</strong>, then <strong>Recover Unsaved Documents</strong>.</li>'
                 '<li>A folder opens with any unsaved copies. Pick yours by its date and time, and click <strong>Open</strong>.</li>'
                 '<li>In the bar across the top, click <strong>Save As</strong> and save it properly.</li>'
                 '</ol>'
                 '<p><strong>Excel:</strong> the same place is called <strong>Recover Unsaved Workbooks</strong> (File, Info, Manage Workbook). PowerPoint has Recover Unsaved Presentations.</p>'
                 '<p>The folder these come from is usually <strong>C:\\Users\\<em>your name</em>\\AppData\\Local\\Microsoft\\Office\\UnsavedFiles</strong>. Copies there are cleared after a few days, so do this soon.</p>'},
        {'eyebrow': '/03 &mdash; SAVED IT BEFORE?', 'h2': 'Saved it once, then lost the changes',
         'html': '<ol>'
                 '<li>Open the file you were working on.</li>'
                 '<li>Go to <strong>File</strong>, then <strong>Info</strong>. Under <strong>Manage Document</strong> (Manage Workbook in Excel), look for a version labelled <strong>&ldquo;(when I closed without saving)&rdquo;</strong> or with a recent AutoRecover time.</li>'
                 '<li>Open it. In the bar at the top, <strong>Restore</strong> puts it back over the saved file; in Word, <strong>Compare</strong> shows you the differences first.</li>'
                 '</ol>'
                 '<p><strong>File saved in OneDrive or SharePoint?</strong> Use <strong>File, Info, Version History</strong> instead: it lists every version AutoSave kept, and you can open any of them. The same list is in OneDrive online: right-click the file, Version history.</p>'
                 '<p><strong>Saved on the PC and File History is on?</strong> Right-click the file in File Explorer, <strong>Properties</strong>, <strong>Previous Versions</strong>.</p>'},
        {'eyebrow': '/04 &mdash; STILL MISSING', 'h2': 'Still missing? Three more places',
         'html': '<ul>'
                 '<li><strong>The Recycle Bin.</strong> If the file was deleted rather than unsaved, it&rsquo;s probably there: right-click it, Restore.</li>'
                 '<li><strong>Search the whole PC for the name.</strong> Click Start and type a word from the file name, or in File Explorer search This PC. Files saved &ldquo;somewhere&rdquo; often turn up in Downloads or OneDrive.</li>'
                 '<li><strong>Search for AutoRecover files.</strong> In File Explorer, search This PC for <strong>*.asd</strong>, the ending Word gives its AutoRecover copies. Open an .asd file from Word&rsquo;s File, Open, Browse, choosing All Files.</li>'
                 '</ul>'
                 '<p><strong>Important:</strong> while you&rsquo;re searching, don&rsquo;t install recovery programs or save big files on the same PC. New files can write over the space an old copy sits in. If it really matters, ring us before you try anything else. See also <a href="/how-to-recover-deleted-files/">how to recover deleted files</a> and <a href="/microsoft-word-wont-open/">Word won&rsquo;t open</a>.</p>'},
        {'eyebrow': '/05 &mdash; NEXT TIME', 'h2': 'Make sure it can&rsquo;t happen again',
         'html': '<ol>'
                 '<li><strong>Save files in OneDrive and turn on AutoSave</strong> (the switch at the top left of Word) if you have Microsoft 365. Microsoft calls it the safest way to work: every change is saved as you type.</li>'
                 '<li><strong>Or shorten AutoRecover:</strong> File, Options, Save. Tick <strong>Save AutoRecover information every</strong> and set it to 2 or 3 minutes (it&rsquo;s usually 10), and tick <strong>Keep the last AutoRecovered version if I close without saving</strong>.</li>'
                 '<li><strong>Press Ctrl + S</strong> every few minutes. It&rsquo;s the oldest habit and still the best.</li>'
                 '<li><strong>Back up the PC</strong>, so a lost or damaged file is never the only copy.</li>'
                 '</ol>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check your backup', 'html': '__APP_BOX_BACKUP__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We look in every place Word, Excel and Windows keep copies, and if the file was deleted we can try <a href="/data-recovery/">data recovery</a>. If it isn&rsquo;t anywhere, we say so straight away.')
                 + '<p style="font-size:.85rem;color:var(--muted)">Sources: Microsoft Support, <a href="https://support.microsoft.com/en-gb/office/collab-files/recover-your-microsoft-365-files" rel="noopener" target="_blank">Recover your Microsoft 365 files</a> and <a href="https://support.microsoft.com/en-gb/office/collab-files/recover-an-earlier-version-of-an-office-file" rel="noopener" target="_blank">Recover an earlier version of an Office file</a>. Read 19 November 2026.</p>'},
    ],
    'howToName': 'How to recover an unsaved Word document',
    'howToSteps': [
        {'name': 'Open Word again', 'text': 'After a crash, the Document Recovery pane opens on the left. Open the newest version and use Save As.'},
        {'name': 'Recover Unsaved Documents', 'text': 'Go to File, Info, Manage Document, Recover Unsaved Documents, open the file and save it.'},
        {'name': 'Check earlier versions', 'text': 'Open the file, go to File, Info and look under Manage Document for a version from when you closed without saving.'},
        {'name': 'Check Version History', 'text': 'For a file in OneDrive, go to File, Info, Version History and open an earlier version.'},
        {'name': 'Look in the Recycle Bin and search', 'text': 'Restore the file from the Recycle Bin, or search the PC for its name or for .asd files.'},
    ],
    'faqs': [
        {'q': 'Can I recover a Word document I didn&rsquo;t save?', 'a': '<p>Often, yes. Go to File, Info, Manage Document, Recover Unsaved Documents. Word keeps unsaved copies for a few days, so look soon.</p>'},
        {'q': 'Where does Word save unsaved documents?', 'a': '<p>Usually in C:\\Users\\your name\\AppData\\Local\\Microsoft\\Office\\UnsavedFiles. Recover Unsaved Documents opens that folder for you.</p>'},
        {'q': 'How do I recover an unsaved Excel file?', 'a': '<p>File, Info, Manage Workbook, Recover Unsaved Workbooks. After a crash, open Excel again and use the Document Recovery pane.</p>'},
        {'q': 'Why isn&rsquo;t my document in Document Recovery?', 'a': '<p>Document Recovery only lists files Word recovered after closing unexpectedly. If you clicked Don&rsquo;t Save, use Recover Unsaved Documents instead.</p>'},
        {'q': 'How often does Word AutoRecover save?', 'a': '<p>Usually every 10 minutes. Change it in File, Options, Save; 2 or 3 minutes loses less work. AutoSave on OneDrive files saves continuously.</p>'},
        {'q': 'Is AutoRecover the same as AutoSave?', 'a': '<p>No. AutoRecover keeps a rescue copy every few minutes. AutoSave, for files in OneDrive or SharePoint, saves the real file as you type.</p>'},
        {'q': 'Can you get my document back for me?', 'a': '<p>We can look in every place it might be, remotely on your Windows PC. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/microsoft-word-wont-open/">Word won&rsquo;t open</a>, <a href="/stop-word-saving-to-onedrive/">stop Word saving to OneDrive</a>, <a href="/excel-onedrive-sync-conflicts/">Excel sync conflicts</a>, <a href="/how-to-recover-deleted-files/">how to recover deleted files</a>, <a href="/onedrive-files-disappeared/">OneDrive files disappeared</a> and <a href="/data-recovery/">data recovery</a>.</p>',
}

DELETEDMAIL = {
    'slug': 'recover-deleted-emails-outlook',
    'title': 'How to Recover Deleted Emails in Outlook and Hotmail',
    'metaDesc': 'Deleted an email in Outlook, or emptied Deleted Items? How to get it back in Outlook.com, the new Outlook and classic Outlook, and how long you have.',
    'ogTitle': 'Recover deleted emails in Outlook',
    'crumbName': 'Recover Deleted Emails in Outlook',
    'eyebrow': '// DELETED AN EMAIL BY MISTAKE?',
    'h1': 'Recover <em class="grad grad--cyan">deleted emails</em> in Outlook',
    'lede': 'An important email has gone: deleted by mistake, swept out with the rest, or the Deleted Items folder was emptied. With a Hotmail, Outlook.com or Microsoft 365 address there&rsquo;s a second safety net most people never see, and you usually have 30 days. Here&rsquo;s where to look, in each version of Outlook.',
    'chips': ['Outlook.com and Hotmail', 'New and classic Outlook', 'Microsoft 365'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start with Deleted Items', '#s1'],
    'ctaHead': 'Still can&rsquo;t find it?',
    'ctaSub': 'With your permission we connect to your Windows PC and look in every place the email could be, while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('First', 'Look in Deleted Items, then Junk Email, and search the whole mailbox.'),
        ('Emptied Deleted Items?', '&ldquo;Recover items deleted from this folder&rdquo;, at the top of Deleted Items.'),
        ('Classic Outlook', 'Home tab: Recover Deleted Items From Server (you must be online).'),
        ('How long', 'Outlook.com: 30 days in Deleted Items, then 30 more days to recover.'),
        ('BT, Sky, Virgin', 'These accounts don&rsquo;t have the safety net: check the provider&rsquo;s webmail bin.'),
        ('Important', 'Stop and ring us before you try recovery programs on the PC.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE QUICK CHECKS', 'h2': 'Check Deleted Items, Junk and search first',
         'html': '<ol>'
                 '<li><strong>Open the Deleted Items folder</strong> (some accounts call it Trash or Bin). Found it? Right-click it, <strong>Move</strong>, Inbox.</li>'
                 '<li><strong>Check Junk Email.</strong> An email you think you deleted may have been filed as junk. Outlook.com keeps junk for 30 days.</li>'
                 '<li><strong>Search all folders.</strong> Type a word from the subject or the sender&rsquo;s name in the search box, and make sure it&rsquo;s searching <strong>All folders</strong> or All mailboxes. Emails dragged by accident often turn up in Archive or another folder.</li>'
                 '<li><strong>Check the rules.</strong> A rule can move or delete emails as they arrive: see <a href="/outlook-rules-not-working/">Outlook rules</a>.</li>'
                 '</ol>'},
        {'eyebrow': '/02 &mdash; EMPTIED THE BIN', 'h2': 'Emptied Deleted Items? Recover them from the server',
         'html': '<p>On an <strong>Outlook.com, Hotmail, Live or Microsoft 365</strong> address, emails removed from Deleted Items go to a hidden <strong>Recoverable Items</strong> folder first. To get them back:</p>'
                 '<h3>Outlook.com (Hotmail) in a browser, and the new Outlook</h3>'
                 '<ol>'
                 '<li>Click <strong>Deleted Items</strong>.</li>'
                 '<li>At the top of the list, click <strong>Recover items deleted from this folder</strong>.</li>'
                 '<li>Tick the emails you want and click <strong>Restore</strong>. They go back to Deleted Items; move them to the Inbox from there.</li>'
                 '</ol>'
                 '<h3>Classic Outlook (the older desktop Outlook)</h3>'
                 '<ol>'
                 '<li>Click <strong>Deleted Items</strong>, then on the <strong>Home</strong> tab click <strong>Recover Deleted Items From Server</strong>.</li>'
                 '<li>Select the emails and choose <strong>Restore Selected Items</strong>, then OK.</li>'
                 '</ol>'
                 '<p>Outlook needs to be online for this. If you see a <strong>Trash</strong> folder instead of Deleted Items, or there&rsquo;s no Recover Deleted Items button, Microsoft says the account doesn&rsquo;t support recovering from the server: see the next section.</p>'},
        {'eyebrow': '/03 &mdash; HOW LONG YOU HAVE', 'h2': 'How long deleted emails can be recovered',
         'html': '<ul>'
                 '<li><strong>Outlook.com and Hotmail:</strong> Microsoft empties Deleted Items automatically after <strong>30 days</strong>, and items removed from it are recoverable for another <strong>30 days</strong>.</li>'
                 '<li><strong>Work and school Microsoft 365 accounts:</strong> it depends on the rules your organisation has set. Ask whoever runs your Microsoft 365, or us if that&rsquo;s us. If an email must never be lost, a <a href="/microsoft-365-backup-do-you-need-it/">Microsoft 365 backup</a> keeps it for longer.</li>'
                 '<li><strong>Emptied by Outlook.com each time you sign out?</strong> Settings, Mail, Message handling: untick <strong>Empty my deleted items folder</strong> under When signing out.</li>'
                 '</ul>'},
        {'eyebrow': '/04 &mdash; BT, SKY, VIRGIN, GMAIL', 'h2': 'BT, Sky, Virgin Media or Gmail in Outlook',
         'html': '<p>If your email address is from BT, Sky, TalkTalk, Virgin Media, Plusnet or Gmail, Outlook is only showing what&rsquo;s on that provider&rsquo;s server, and Microsoft&rsquo;s second safety net doesn&rsquo;t apply. Instead:</p>'
                 '<ul>'
                 '<li><strong>Sign in to the provider&rsquo;s own webmail</strong> and look in its Trash or Bin folder. Gmail keeps deleted emails in Bin for 30 days.</li>'
                 '<li><strong>Check any other device</strong> that still has the email: an old laptop, tablet or phone that hasn&rsquo;t synced since.</li>'
                 '<li><strong>Stop using Outlook on this PC and ring us.</strong> Outlook keeps a copy of your email in a file on the PC, and it reuses the space of deleted emails quickly. Every minute Outlook stays open makes recovery less likely. We have recovered emails from that file when nothing else could, but only when we got to it early.</li>'
                 '</ul>'
                 '<p>See also <a href="/emails-on-computer-but-not-phone/">emails on the computer but not the phone</a> and <a href="/outlook-search-not-finding-old-emails/">search can&rsquo;t find older emails</a>.</p>'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' If the email is gone from the server, we can look for it in the Outlook data file on your PC. Ring before you try recovery programs: installing them can write over what we would recover.')
                 + '<p style="font-size:.85rem;color:var(--muted)">Source: Microsoft Support, <a href="https://support.microsoft.com/en-gb/office/recover-deleted-email-messages-in-outlook-com-cf06ab1b-ae0b-418c-a4d9-4e895f83ed50" rel="noopener" target="_blank">Recover and restore deleted items in Outlook</a>. Read 19 November 2026.</p>'},
    ],
    'howToName': 'How to recover deleted emails in Outlook',
    'howToSteps': [
        {'name': 'Check Deleted Items and Junk', 'text': 'Open Deleted Items and Junk Email, and search all folders for the subject or sender.'},
        {'name': 'Recover from the server', 'text': 'In Deleted Items, click Recover items deleted from this folder (or Recover Deleted Items From Server in classic Outlook).'},
        {'name': 'Restore the emails', 'text': 'Tick the emails you want, click Restore, then move them back to the Inbox.'},
        {'name': 'Check the provider&rsquo;s webmail', 'text': 'For BT, Sky, Virgin Media or Gmail addresses, look in the Trash or Bin folder of the provider&rsquo;s own webmail.'},
        {'name': 'Stop and ask for help', 'text': 'If it is still missing, close Outlook and get help before installing any recovery program.'},
    ],
    'faqs': [
        {'q': 'Can I recover emails after emptying Deleted Items?', 'a': '<p>On Outlook.com, Hotmail and Microsoft 365, usually yes: open Deleted Items and click Recover items deleted from this folder.</p>'},
        {'q': 'How long are deleted emails kept in Outlook.com?', 'a': '<p>30 days in Deleted Items, then Microsoft says they&rsquo;re recoverable for another 30 days.</p>'},
        {'q': 'Why is there no Recover Deleted Items button?', 'a': '<p>The account doesn&rsquo;t support recovery from the server, usually because it&rsquo;s a BT, Sky, Virgin or other provider&rsquo;s address. Check that provider&rsquo;s webmail bin.</p>'},
        {'q': 'Can I recover emails deleted more than 30 days ago?', 'a': '<p>Not from Outlook.com. Look on any other device that still has them, in a backup, or ask us to check the Outlook file on your PC.</p>'},
        {'q': 'Does Shift + Delete delete emails for ever?', 'a': '<p>Not straight away on Microsoft accounts: they skip Deleted Items and go to the hidden Recoverable Items folder, so recover them the same way.</p>'},
        {'q': 'Can you get my emails back?', 'a': '<p>Often, if we start early. With your permission we connect to your Windows PC and look. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/outlook-problems/">Outlook problems and fixes</a>, <a href="/outlook-contacts-missing/">Outlook contacts missing</a>, <a href="/outlook-search-not-finding-old-emails/">search can&rsquo;t find older emails</a>, <a href="/hotmail-not-working/">Hotmail not working</a>, <a href="/microsoft-365-backup-do-you-need-it/">do you need a Microsoft 365 backup?</a> and <a href="/data-recovery/">data recovery</a>.</p>',
}

HOTMAIL = {
    'slug': 'hotmail-not-working',
    'title': 'Hotmail Not Working? How to Fix It (Outlook.com)',
    'metaDesc': 'Hotmail not working, won&rsquo;t sign in, or stopped in an old email program? Check if Microsoft is down, then the fixes for sign-in, sending and old Outlook.',
    'ogTitle': 'Hotmail not working? How to fix it',
    'crumbName': 'Hotmail Not Working',
    'eyebrow': '// HOTMAIL STOPPED WORKING?',
    'h1': 'Hotmail <em class="grad grad--cyan">not working</em>? Here&rsquo;s the fix',
    'lede': 'Hotmail still works: Microsoft just calls it <strong>Outlook.com</strong> now, and your @hotmail.co.uk or @hotmail.com address carries on as before. When it stops, it&rsquo;s nearly always one of four things: Microsoft having a problem, a sign-in check, a full mailbox, or an older email program Microsoft no longer lets in. Here&rsquo;s how to tell which, quickest check first.',
    'chips': ['@hotmail, @live and @outlook addresses', 'Windows PCs', 'Quickest check first'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Is it Microsoft?', '#s1'],
    'ctaHead': 'Still not working?',
    'ctaSub': 'With your permission we connect to your Windows PC, find out why Hotmail stopped and get it working again while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Hotmail is Outlook.com', 'Same account, same address; sign in at outlook.com.'),
        ('Is it Microsoft?', 'Check Microsoft&rsquo;s service status, or our live checker.'),
        ('Works online but not in the program', 'Older Outlook (2016 and earlier) and POP/IMAP set-ups were shut out in 2024: add it again.'),
        ('Can&rsquo;t sign in', 'Use Microsoft&rsquo;s own Forgot password page, never a number from a search advert.'),
        ('Won&rsquo;t send', 'Check your Microsoft account security info, and that the storage isn&rsquo;t full.'),
        ('Scam warning', 'Microsoft never rings you about Hotmail. Hang up.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; IS IT MICROSOFT?', 'h2': 'First: is Hotmail down for everyone?',
         'html': '<ol>'
                 '<li><strong>Try it in a web browser</strong> at <strong>outlook.com</strong>. If it works there, the problem is your email program or phone app: skip to section 3.</li>'
                 '<li><strong>Check whether Microsoft has a problem.</strong> Our <a href="/is-outlook-down/">is Outlook down?</a> page checks for you, or see Microsoft&rsquo;s own service status page.</li>'
                 '<li><strong>If Microsoft is down,</strong> there&rsquo;s nothing to fix on your PC: wait, and don&rsquo;t change your password or remove the account while it&rsquo;s down.</li>'
                 '</ol>'},
        {'eyebrow': '/02 &mdash; CAN&rsquo;T SIGN IN', 'h2': 'Can&rsquo;t sign in to Hotmail',
         'html': '<ul>'
                 '<li><strong>Check the address carefully:</strong> @hotmail.co.uk and @hotmail.com are different accounts, as are @live and @outlook.</li>'
                 '<li><strong>Forgotten the password?</strong> Use <strong>Forgot password</strong> on Microsoft&rsquo;s own sign-in page. It sends a code to your recovery phone or email.</li>'
                 '<li><strong>Asked for a code that goes to an old phone number?</strong> Microsoft&rsquo;s account recovery form is the way back in. It&rsquo;s slow, but it&rsquo;s the only real one.</li>'
                 '<li><strong>Never ring a &ldquo;Hotmail support&rdquo; number from a search advert.</strong> Microsoft&rsquo;s real help is on its own website, and &ldquo;Hotmail helpline&rdquo; numbers in adverts are usually scammers. See <a href="/online-scams/">how online scams work</a>.</li>'
                 '</ul>'
                 '<p>More help: <a href="/outlook-cant-sign-in/">can&rsquo;t sign in to Outlook</a>, <a href="/outlook-keeps-asking-for-password/">Outlook keeps asking for the password</a>.</p>'},
        {'eyebrow': '/03 &mdash; OLD PROGRAMS', 'h2': 'Works online, but not in Outlook or Windows Mail?',
         'html': '<p>This is the one that catches most people. Since <strong>16 September 2024</strong>, Microsoft only lets programs sign in to Hotmail with its newer, safer sign-in (&ldquo;modern authentication&rdquo;). Microsoft lists what that left behind:</p>'
                 '<ul>'
                 '<li><strong>Outlook 2007, 2010, 2013, 2016 (bought outright) and 2019 (LTSC)</strong> can&rsquo;t connect to Hotmail any more.</li>'
                 '<li><strong>Any program set up with POP or IMAP</strong> for Hotmail stops working, even a newer Outlook.</li>'
                 '<li><strong>Windows Live Mail</strong> can&rsquo;t do it at all: see <a href="/windows-live-mail-not-working/">Windows Live Mail not working</a>.</li>'
                 '</ul>'
                 '<p><strong>The fix, in Microsoft 365&rsquo;s Outlook:</strong> remove the Hotmail account and add it again, typing only your address and password, so Outlook sets it up automatically. If that won&rsquo;t take, <a href="/recreate-outlook-profile-without-losing-emails/">make a new Outlook profile</a> first. In Thunderbird, set the sign-in method to <strong>OAuth2</strong>.</p>'
                 '<p>Older Outlook with no Microsoft 365? The free Outlook in Windows 11, or your web browser, still works. See <a href="/download-classic-outlook/">download classic Outlook</a> if you have Microsoft 365.</p>'},
        {'eyebrow': '/04 &mdash; WON&rsquo;T SEND OR RECEIVE', 'h2': 'Hotmail won&rsquo;t send or isn&rsquo;t getting new emails',
         'html': '<ul>'
                 '<li><strong>Can&rsquo;t send?</strong> Microsoft says this can be its account checks: sign in to your Microsoft account&rsquo;s <strong>security info</strong> page and confirm your phone or email.</li>'
                 '<li><strong>Storage full?</strong> When your Microsoft storage is full, Hotmail can stop sending and receiving. Emails with big attachments use it up, and so do OneDrive photos. See <a href="/onedrive-full-cant-send-email/">OneDrive full and email bouncing</a>.</li>'
                 '<li><strong>Emails not arriving?</strong> Look in Junk Email and Other (next to Focused), and check no rule is moving them: see <a href="/outlook-not-showing-new-emails/">new emails not arriving</a>.</li>'
                 '<li><strong>An attachment refused?</strong> Big or unusual files can be blocked: share it as a OneDrive link instead.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; ON A PHONE', 'h2': 'Hotmail not working on a phone',
         'html': '<p>Microsoft&rsquo;s free <strong>Outlook app</strong> is the most reliable way to get Hotmail on a phone. On Android, see <a href="/outlook-app-asking-to-sign-in-android/">Outlook app keeps asking you to sign in</a> and <a href="/outlook-not-syncing-android/">Outlook not syncing on Android</a>.</p>'
                 '<p><strong>We don&rsquo;t support iPhones or iPads:</strong> Apple doesn&rsquo;t allow our remote-support tool to take control of them. On an iPhone, Microsoft&rsquo;s Outlook help is the place to start.</p>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' We find out why Hotmail stopped, get it working in Outlook or the program you use, and check your account&rsquo;s recovery details are up to date so you can always get back in.')
                 + '<p style="font-size:.85rem;color:var(--muted)">Hotmail and Outlook.com are Microsoft&rsquo;s; 365 Techies isn&rsquo;t connected with Microsoft. Sources: Microsoft Support, <a href="https://support.microsoft.com/en-gb/topic/8c95d913-d96b-4065-9171-e1fa44b03ff5" rel="noopener" target="_blank">Fixes or workarounds for recent issues on Outlook.com</a> and <a href="https://support.microsoft.com/en-gb/topic/c5d65390-9676-4763-b41f-d7986499a90d" rel="noopener" target="_blank">Modern Authentication for Outlook.com</a>. Read 19 November 2026.</p>'},
    ],
    'howToName': 'How to fix Hotmail not working',
    'howToSteps': [
        {'name': 'Try outlook.com in a browser', 'text': 'Sign in at outlook.com. If it works there, the problem is your email program or app.'},
        {'name': 'Check Microsoft&rsquo;s status', 'text': 'Check whether Outlook.com is down for everyone before changing anything.'},
        {'name': 'Sort the sign-in', 'text': 'Use Forgot password on Microsoft&rsquo;s own sign-in page, never a phone number from an advert.'},
        {'name': 'Add the account again', 'text': 'In Outlook, remove the Hotmail account and add it again with automatic set-up, not POP or IMAP.'},
        {'name': 'Check storage and security info', 'text': 'Make sure your Microsoft storage isn&rsquo;t full and your account security info is confirmed.'},
    ],
    'faqs': [
        {'q': 'Does Hotmail still exist?', 'a': '<p>Yes. Microsoft renamed it Outlook.com, but @hotmail addresses still work. Sign in at outlook.com.</p>'},
        {'q': 'Why has Hotmail stopped working in Outlook?', 'a': '<p>Usually because it was set up with POP or IMAP, or it&rsquo;s Outlook 2016 or older. Since September 2024 those can&rsquo;t sign in to Hotmail. Add the account again with automatic set-up.</p>'},
        {'q': 'Is Hotmail down today?', 'a': '<p>Check our <a href="/is-outlook-down/">is Outlook down?</a> page or Microsoft&rsquo;s service status. If outlook.com works in a browser, it isn&rsquo;t down.</p>'},
        {'q': 'Is there a Hotmail phone number?', 'a': '<p>Microsoft&rsquo;s real help for Hotmail is on its own website. &ldquo;Hotmail support&rdquo; numbers in search adverts are usually scammers: don&rsquo;t ring them.</p>'},
        {'q': 'Why won&rsquo;t Hotmail send emails?', 'a': '<p>Microsoft says it can be an account check: confirm your security info. A full Microsoft storage allowance also stops sending.</p>'},
        {'q': 'Can you fix my Hotmail?', 'a': '<p>Yes, on a Windows PC: with your permission we connect and sort it while you watch. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/is-outlook-down/">is Outlook down?</a>, <a href="/outlook-problems/">Outlook problems and fixes</a>, <a href="/recover-deleted-emails-outlook/">recover deleted emails</a>, <a href="/how-to-secure-your-microsoft-365-account/">secure your Microsoft account</a> and <a href="/email-support/">email support</a>.</p>',
}

AUTHPHONE = {
    'slug': 'microsoft-authenticator-new-phone',
    'title': 'Move Microsoft Authenticator to a New Phone, Safely',
    'metaDesc': 'New phone? Back up Microsoft Authenticator first, restore it on the new one, then sign in again to work accounts. Keep the old phone until you have.',
    'ogTitle': 'Move Microsoft Authenticator to a new phone',
    'crumbName': 'Microsoft Authenticator on a New Phone',
    'eyebrow': '// GOT A NEW PHONE?',
    'h1': 'Move <em class="grad grad--cyan">Microsoft Authenticator</em> to a new phone',
    'lede': 'New phone for Christmas? Before you wipe, sell or trade in the old one, move Microsoft Authenticator across. Its codes are how you sign in to email, Microsoft 365 and often your bank or Facebook, and getting back in without them can take days. It takes ten minutes if you do it in the right order.',
    'chips': ['Android and iPhone', 'Personal and work accounts', 'Old phone still in hand'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Start on the old phone', '#s1'],
    'ctaHead': 'Locked out after a new phone?',
    'ctaSub': 'If it&rsquo;s a Microsoft 365 work account we look after, we can reset your sign-in method the same day. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Golden rule', 'Keep the old phone, working, until everything signs in on the new one.'),
        ('Step 1', 'On the old phone, turn on Cloud Backup in Authenticator&rsquo;s settings.'),
        ('Step 2', 'Install Authenticator on the new phone and restore the backup.'),
        ('Step 3', 'Work and school accounts don&rsquo;t restore: sign in to each again.'),
        ('Same kind of phone', 'Backups only restore iPhone to iPhone, or Android to Android.'),
        ('Lost the old phone?', 'Use each account&rsquo;s recovery, or ask your IT admin to reset it.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; ON THE OLD PHONE', 'h2': 'Back up Authenticator on the old phone',
         'html': '<p><strong>On an Android phone:</strong></p>'
                 '<ol>'
                 '<li>Open <strong>Microsoft Authenticator</strong>, tap the menu, then <strong>Settings</strong>.</li>'
                 '<li>Turn on <strong>Cloud Backup</strong> and choose the <strong>Microsoft personal account</strong> to keep it in (your Hotmail or Outlook.com address). Microsoft says that from January 2027 Android backups move to Google One instead.</li>'
                 '<li>Tap <strong>OK</strong>.</li>'
                 '</ol>'
                 '<p><strong>On an iPhone:</strong> Authenticator backs up through iCloud. Turn on the backup in Authenticator&rsquo;s Settings, and make sure <strong>iCloud Drive, iCloud Keychain and iCloud Backup</strong> are on.</p>'
                 '<p>&ldquo;Something went wrong&rdquo; when you turn backup on? Microsoft says it means you aren&rsquo;t signed in: turn the switch on again and choose Continue or Change account to sign in.</p>'},
        {'eyebrow': '/02 &mdash; ON THE NEW PHONE', 'h2': 'Restore it on the new phone',
         'html': '<ol>'
                 '<li><strong>Install Microsoft Authenticator</strong> from the Play Store or App Store. Check the publisher is Microsoft Corporation.</li>'
                 '<li>Open it and choose to <strong>restore from backup</strong>, signing in with the same account you backed up to (on an iPhone, the same iCloud account).</li>'
                 '<li>Your codes and accounts appear. Any account showing <strong>Sign in to restore your account</strong> needs a tap on Sign in, your password, and a code to your email or phone.</li>'
                 '</ol>'
                 '<p><strong>Same kind of phone only:</strong> Microsoft says a backup made on an iPhone can&rsquo;t be restored on an Android phone, or the other way round. Switching sides? Add each account to the new phone by hand (section 4) while the old one still works.</p>'},
        {'eyebrow': '/03 &mdash; WORK ACCOUNTS', 'h2': 'Work and school accounts: sign in to each again',
         'html': '<p>The backup <strong>doesn&rsquo;t</strong> carry work or school accounts across: only their names come back. For each one:</p>'
                 '<ol>'
                 '<li>On a computer, sign in to your work account&rsquo;s <strong>Security info</strong> page (Microsoft&rsquo;s My Sign-ins). The old phone approves the sign-in.</li>'
                 '<li>Click <strong>Add sign-in method</strong>, choose <strong>Microsoft Authenticator</strong>, and scan the QR code with the new phone.</li>'
                 '<li>Test it: sign out and in again, approving on the new phone. Then delete the old phone from the list.</li>'
                 '</ol>'
                 '<p>Your workplace can block this step; if it does, the person who runs your Microsoft 365 resets it for you.</p>'},
        {'eyebrow': '/04 &mdash; EVERYTHING ELSE', 'h2': 'Banks, Facebook and other codes',
         'html': '<ul>'
                 '<li><strong>Codes for Facebook, LinkedIn and other sites</strong> come back with the backup (the six-digit codes that change every 30 seconds).</li>'
                 '<li><strong>Codes that didn&rsquo;t come back</strong> (or a phone switch from iPhone to Android): sign in to that site on a computer, open its security or two-step settings, turn the authenticator app off and on again, and scan the new QR code.</li>'
                 '<li><strong>Bank apps</strong> usually have their own way to move to a new phone: follow the bank&rsquo;s app, not Authenticator.</li>'
                 '<li><strong>Only then</strong> wipe or trade in the old phone.</li>'
                 '</ul>'
                 '<p>Setting this up for the first time? See <a href="/how-to-set-up-two-factor-authentication/">how to set up two-factor authentication</a>.</p>'},
        {'eyebrow': '/05 &mdash; OLD PHONE GONE', 'h2': 'Lost the old phone, or already wiped it?',
         'html': '<ul>'
                 '<li><strong>Personal Microsoft account:</strong> sign in with another method you set up (a text or email code). If there&rsquo;s none, Microsoft&rsquo;s account recovery form is the way back in.</li>'
                 '<li><strong>Work Microsoft 365 account:</strong> ask whoever runs your Microsoft 365 to reset your sign-in methods. If that&rsquo;s us, ring us.</li>'
                 '<li><strong>Other sites:</strong> use the recovery codes you were given when you set up two-step sign-in, or that site&rsquo;s own account recovery.</li>'
                 '</ul>'
                 '<p><strong>Be wary of anyone who rings offering to help you back in.</strong> Microsoft and your bank won&rsquo;t ring you about it; scammers will. See <a href="/online-scams/">how online scams work</a>.</p>'
                 '<p><strong>We don&rsquo;t support iPhones or iPads:</strong> Apple doesn&rsquo;t allow our remote-support tool to take control of them. The account side of a Microsoft 365 business we look after is different: we reset that from our end.</p>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _CALL.format(extra=' For Microsoft 365 businesses we look after, we reset a lost phone&rsquo;s sign-in the same day and help set up the new one.')
                 + '<p style="font-size:.85rem;color:var(--muted)">Microsoft Authenticator is Microsoft&rsquo;s; 365 Techies isn&rsquo;t connected with Microsoft. Sources: Microsoft Support, <a href="https://support.microsoft.com/en-gb/authenticator/back-up-your-accounts-in-microsoft-authenticator" rel="noopener" target="_blank">Back up one-time password codes</a> and <a href="https://support.microsoft.com/en-gb/authenticator/restore-account-credentials-from-microsoft-authenticator" rel="noopener" target="_blank">Restore one-time password codes</a>. Read 19 November 2026.</p>'},
    ],
    'howToName': 'How to move Microsoft Authenticator to a new phone',
    'howToSteps': [
        {'name': 'Back up the old phone', 'text': 'In Authenticator, open Settings and turn on Cloud Backup (iCloud on an iPhone).'},
        {'name': 'Install on the new phone', 'text': 'Install Microsoft Authenticator from Microsoft Corporation and restore from the backup.'},
        {'name': 'Sign in where asked', 'text': 'Tap Sign in on any account that says Sign in to restore your account.'},
        {'name': 'Re-add work accounts', 'text': 'On a computer, open your work account&rsquo;s Security info, add Microsoft Authenticator and scan the QR code.'},
        {'name': 'Then retire the old phone', 'text': 'Only wipe or trade in the old phone once every account signs in on the new one.'},
    ],
    'faqs': [
        {'q': 'How do I move Microsoft Authenticator to a new phone?', 'a': '<p>Turn on Cloud Backup in Authenticator&rsquo;s settings on the old phone, install it on the new phone and restore. Then sign in to work accounts again.</p>'},
        {'q': 'Why didn&rsquo;t my work account transfer?', 'a': '<p>Microsoft doesn&rsquo;t back up work or school accounts. Add the new phone from your work account&rsquo;s Security info page.</p>'},
        {'q': 'Can I move Authenticator from iPhone to Android?', 'a': '<p>Not with the backup: Microsoft says it only restores to the same kind of phone. Add each account to the new phone by hand.</p>'},
        {'q': 'I lost my phone with Authenticator on it. What now?', 'a': '<p>Use another sign-in method or Microsoft&rsquo;s account recovery. For a work account, your Microsoft 365 administrator resets it.</p>'},
        {'q': 'Should I wipe my old phone first?', 'a': '<p>No. Keep the old phone working until every account signs in on the new one.</p>'},
        {'q': 'Can you help?', 'a': '<p>For a Microsoft 365 business we look after, yes: we reset sign-in methods the same day. We don&rsquo;t support iPhones directly.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-set-up-two-factor-authentication/">how to set up two-factor authentication</a>, <a href="/how-to-secure-your-microsoft-365-account/">secure your Microsoft 365 account</a>, <a href="/locked-out-microsoft-365-admin-account/">locked out of the Microsoft 365 admin account</a>, <a href="/how-to-use-a-password-manager/">how to use a password manager</a> and <a href="/microsoft-365-support/">Microsoft 365 support</a>.</p>',
}

# ============================================================ Windows update error pages (19 Dec 2026)
# Why two pages and not one per code. Bing Webmaster, 19 Sep - 16 Dec 2026 (read 19 Dec): /windows-update-stuck/, /windows-reinstall/
# and /windows-11-upgrade-service/ had NO impressions at all, while pages named after one exact error or symptom rank at 5-9
# (the Outlook 0x800ccc.. pages, /printer-disappeared-after-windows-update/ 1,388 impressions, /windows-11-26h2-update/). So the
# December error gets its own page, named the way Windows prints it ("Install error - 0x800f081f"), and the other codes share
# ONE page with a real, different fix under each: never a template page per code (owner's rule: no thin pages).
# Bing impressions, 3 months, world / UK: 0x800f081f 8.4K / 251; "install error - 0x800f081f" 2.7K / 378; kb5135566 UK 549
# (new, no trend yet); 0x80070643 5K / 381; 0x80070002 6.2K / 227; 0x800f0831 3.6K / 164; 0xc1900101 3.8K / 137;
# 0x80073712 4.5K / 136; 0x800f0922 2.8K / 127. Service phrases: reinstall windows 11 13.6K / 1.8K; how to reinstall windows 11
# 4.7K / 547; reinstall windows 10 2.4K / 348; ...without losing data 700 / 131; upgrade to windows 11 115.4K / 6.3K;
# install windows 11 on unsupported pc 726 / 161; "windows reinstall service" + "windows 7 to windows 11" = no data.
# Sources for the fixes: Microsoft's release health page (0x800f081f entry, read 19 Dec 2026), "Troubleshoot problems updating
# Windows" and "Fix Windows Update corruptions and installation failures" (learn.microsoft.com). Microsoft gives NO count of
# affected PCs and NO edition split for the December fault: don't add one.
ERR081F = {
    'slug': 'windows-update-error-0x800f081f',
    'title': 'Install Error 0x800f081f: Do You Have to Reinstall Windows?',
    'metaDesc': 'Windows update failing with install error 0x800f081f (KB5135566)? What Microsoft says, the fix that keeps your files, or we do it remotely for £60.',
    'ogTitle': 'Install error 0x800f081f: do you have to reinstall Windows?',
    'crumbName': 'Install Error 0x800f081f',
    'eyebrow': '// INSTALL ERROR - 0x800f081f',
    'h1': 'Install error <em class="grad grad--cyan">0x800f081f</em>: do you have to reinstall Windows?',
    'lede': 'The December 2026 Windows 11 update downloads, then fails with &ldquo;Install error - 0x800f081f&rdquo;, and the news says Microsoft recommends reinstalling Windows. It sounds drastic. It isn&rsquo;t a wipe: the reinstall Microsoft means keeps your files, programs and settings, and many PCs won&rsquo;t need it at all. Here is what to try, in order.',
    'chips': ['Keeps your files', 'Microsoft&rsquo;s own fix', 'Or we do it, &pound;60'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['The fix, in order', '#s3'],
    'ctaHead': 'Rather have it done for you?',
    'ctaSub': 'We make sure everything is backed up, reinstall Windows remotely wherever you are in the UK, and check the updates go on afterwards. A fixed &pound;60. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'The December 2026 security update (KB5135566) fails to install on some Windows 11 PCs.'),
        ('Is it a wipe?', 'No. The reinstall Microsoft suggests keeps your files, programs and settings.'),
        ('Try first', 'Restart, then Check for updates again: Microsoft now repairs many PCs automatically.'),
        ('If it still fails', 'Settings, System, Recovery, Fix problems using Windows Update, Reinstall now.'),
        ('Before you press it', 'Back up your important files, plug the PC in and stay online.'),
        ('Don&rsquo;t use', 'Reset this PC, or any &ldquo;error fixer&rdquo; download.'),
        ('Have us do it', 'Done remotely, UK-wide, for a fixed &pound;60, backup included.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT YOU&rsquo;RE SEEING', 'h2': 'What the error looks like',
         'html': '<p>In Settings, Windows Update, a line reads something like <strong>&ldquo;2026-12 Security Update (KB5135566)&rdquo;</strong> with <strong>&ldquo;Install error - 0x800f081f&rdquo;</strong> underneath and a Retry button. Pressing Retry downloads it again and fails again, sometimes after the progress reaches 99%. The PC itself carries on working normally.</p>'
                 '<p>It affects Windows 11 versions <strong>24H2, 25H2 and 26H2</strong>. To see which you have, press the Windows key, type <strong>winver</strong> and press Enter. To see the failed update, open Settings, Windows Update, <strong>Update history</strong>.</p>'},
        {'eyebrow': '/02 &mdash; WHAT MICROSOFT SAYS', 'h2': 'What Microsoft has actually said',
         'html': '<ul>'
                 '<li><strong>The fault is Microsoft&rsquo;s, not your PC&rsquo;s.</strong> It is listed as a known issue on Microsoft&rsquo;s Windows release health page, opened on 11 December 2026.</li>'
                 '<li><strong>Which PCs:</strong> ones that had the October 2026 preview update (KB5127936) installed before the December update arrived. Microsoft describes that as what the affected PCs have in common.</li>'
                 '<li><strong>The automatic repair:</strong> Microsoft says PCs that hit the error are now repaired through Windows Update, after which the update installs. It marked the issue &ldquo;mitigated&rdquo;, last updated 18 December 2026.</li>'
                 '<li><strong>The reinstall:</strong> only if that doesn&rsquo;t happen. It is the <strong>Reinstall now</strong> button in Settings, which Microsoft says repairs Windows and keeps your apps, files and settings.</li>'
                 '<li><strong>A permanent fix:</strong> promised in a future Windows update, with no date given.</li>'
                 '</ul>'
                 '<p>Microsoft hasn&rsquo;t said how many PCs are affected. Source: <a href="https://learn.microsoft.com/en-us/windows/release-health/status-windows-11-25h2" rel="noopener" target="_blank">Microsoft&rsquo;s Windows 11 release health page</a>, read 19 December 2026.</p>'},
        {'eyebrow': '/03 &mdash; THE FIX, IN ORDER', 'h2': 'How to fix install error 0x800f081f',
         'html': '<ol>'
                 '<li><strong>Restart the PC</strong> (Restart, not Shut down), then open Settings, Windows Update and press <strong>Check for updates</strong>. The automatic repair may already have reached you, and the update simply goes on.</li>'
                 '<li><strong>Still failing? Give it a day</strong> and try once more. The repair is being sent out through Windows Update, so it can arrive after your first try.</li>'
                 '<li><strong>Back up your important files</strong> to a USB drive or OneDrive. The next step keeps them, but a backup costs nothing and a failed repair can.</li>'
                 '<li><strong>Plug the PC in and connect it to the internet</strong>, on your home broadband rather than a phone hotspot: the repair downloads several gigabytes.</li>'
                 '<li><strong>Open Settings, System, Recovery.</strong> Under <strong>Fix problems using Windows Update</strong>, press <strong>Reinstall now</strong>, then OK.</li>'
                 '<li><strong>Leave it to finish.</strong> Windows downloads a fresh copy of the version you already have and installs it over the top. You can keep working during the download. It then restarts more than once; allow an hour or two.</li>'
                 '<li><strong>Check for updates again.</strong> The December update should now install.</li>'
                 '</ol>'
                 '<p><strong>No Reinstall now button?</strong> It is usually missing on a PC that a work or school manages, and on a PC that is behind on older updates. Microsoft&rsquo;s own page on it is <a href="https://support.microsoft.com/en-us/windows/deployment/install-upgrade/fix-issues-by-reinstalling-the-current-version-of-windows" rel="noopener" target="_blank">Fix issues by reinstalling the current version of Windows</a>. On a work PC, ask whoever looks after it.</p>'},
        {'eyebrow': '/04 &mdash; WHAT NOT TO DO', 'h2': 'What not to do',
         'html': '<ul>'
                 '<li><strong>Don&rsquo;t use Reset this PC.</strong> It sits on the same Recovery page and sounds similar, but it removes your programs, and on the &ldquo;Remove everything&rdquo; setting your files as well.</li>'
                 '<li><strong>Don&rsquo;t download an &ldquo;error fixer&rdquo;.</strong> Sites that rank for error codes often push a paid repair tool. None of them can fix a fault in Microsoft&rsquo;s own update, and some are scams.</li>'
                 '<li><strong>Don&rsquo;t fetch the update from anywhere but Microsoft.</strong> Windows Update, or Microsoft&rsquo;s own Update Catalog, only.</li>'
                 '<li><strong>Don&rsquo;t switch off mid-reinstall,</strong> even if the percentage sits still for a long time.</li>'
                 '<li><strong>Don&rsquo;t ignore it for months.</strong> While this update is stuck, the security updates after it are stuck behind it.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; AT OTHER TIMES', 'h2': 'Seeing 0x800f081f at another time?',
         'html': '<p>The code is older than this fault. It means Windows can&rsquo;t find files it needs to finish an install, and it turns up in two other places:</p>'
                 '<ul>'
                 '<li><strong>Another monthly update:</strong> Windows&rsquo; own files are damaged. Right-click Start, choose <strong>Terminal (Admin)</strong>, run <strong>DISM /Online /Cleanup-Image /RestoreHealth</strong>, then <strong>sfc /scannow</strong>, and try the update again. If that doesn&rsquo;t clear it, Reinstall now does. The steps are on <a href="/windows-update-stuck/">Windows Update stuck or failing</a>.</li>'
                 '<li><strong>Adding .NET Framework 3.5,</strong> which some older programs ask for: the PC couldn&rsquo;t download the files. Check it is online and not on a metered connection, then try again from Control Panel, Programs, Turn Windows features on or off.</li>'
                 '</ul>'
                 '<p>A different code? See <a href="/windows-update-error-codes/">Windows update error codes: what each one means</a>.</p>'},
        {'eyebrow': '/06 &mdash; HAVE US DO IT', 'h2': 'We can reinstall Windows for you: &pound;60, done remotely',
         'html': '<p>Plenty of people would rather not press a button marked Reinstall on the computer that holds their photos. Reinstalling Windows is a job we do every week, and for this one you don&rsquo;t need to leave the house.</p>'
                 '<ul>'
                 '<li><strong>A fixed &pound;60,</strong> agreed before we start and paid once it&rsquo;s done. Same price whether it takes a couple of hours or most of a day.</li>'
                 '<li><strong>Backup included:</strong> we make sure your files are safely copied before anything is touched.</li>'
                 '<li><strong>Done remotely, anywhere in the UK:</strong> with your permission we connect to your PC, and you can watch or leave us to it.</li>'
                 '<li><strong>Checked afterwards:</strong> we see the December update and any others go on, and that your programs, email and printer still work.</li>'
                 '</ul>'
                 '<p>More on the service: <a href="/windows-reinstall/">Windows reinstall, &pound;60</a>. Ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5.</p>'},
        {'eyebrow': '/07 &mdash; THE QUICK CHECK', 'h2': 'Let our free app read the update history', 'html': '__APP_BOX_UPDATES__'},
    ],
    'howToName': 'How to fix Windows install error 0x800f081f',
    'howToSteps': [
        {'name': 'Restart and check again', 'text': 'Restart the PC, then Settings, Windows Update, Check for updates. Microsoft now repairs many affected PCs automatically.'},
        {'name': 'Wait a day and retry', 'text': 'The automatic repair arrives through Windows Update, so try once more the next day.'},
        {'name': 'Back up', 'text': 'Copy your important files to a USB drive or OneDrive.'},
        {'name': 'Plug in and go online', 'text': 'Use mains power and your home broadband: the repair is a download of several gigabytes.'},
        {'name': 'Reinstall now', 'text': 'Settings, System, Recovery, Fix problems using Windows Update, Reinstall now. It keeps your files, programs and settings.'},
        {'name': 'Check for updates', 'text': 'When it has finished and restarted, check for updates again: the December update should install.'},
    ],
    'faqs': [
        {'q': 'Do I have to reinstall Windows to fix error 0x800f081f?', 'a': '<p>Often not. Microsoft now repairs affected PCs automatically through Windows Update, so restart and check for updates again first. If it still fails, Microsoft&rsquo;s fix is the Reinstall now button in Settings, System, Recovery, which reinstalls the Windows you already have.</p>'},
        {'q': 'Will I lose my files or programs?', 'a': '<p>No. Reinstall now keeps your files, programs and settings: Microsoft says so on its own page. Back up first anyway. The button to avoid is Reset this PC, which removes programs and can remove files.</p>'},
        {'q': 'What does install error 0x800f081f mean?', 'a': '<p>Windows can&rsquo;t find files it needs to finish installing an update or a feature. In December 2026 it stops the security update KB5135566 on some Windows 11 PCs. At other times it points to damaged Windows files, or to a failed download of .NET Framework 3.5.</p>'},
        {'q': 'Which update is failing?', 'a': '<p>The December 2026 security update for Windows 11, KB5135566, on versions 24H2, 25H2 and 26H2. Microsoft links it to PCs that had the October 2026 preview update, KB5127936.</p>'},
        {'q': 'Will SFC or DISM fix it?', 'a': '<p>For the December 2026 fault, Microsoft&rsquo;s page lists the automatic repair and Reinstall now, not SFC or DISM. For 0x800f081f at other times, DISM /Online /Cleanup-Image /RestoreHealth followed by sfc /scannow is the usual fix.</p>'},
        {'q': 'Is it safe to leave the update uninstalled?', 'a': '<p>For a few days, yes. Not for months: it is a security update, and the ones that follow can&rsquo;t install until it does.</p>'},
        {'q': 'How long does Reinstall now take?', 'a': '<p>Allow an hour or two. The download depends on your broadband; the install then restarts the PC more than once. Older PCs with a slow hard drive take longer.</p>'},
        {'q': 'Can you do it for me, and what does it cost?', 'a': '<p>Yes. We make sure everything is backed up, reinstall Windows remotely wherever you are in the UK, and check the updates go on afterwards, for a fixed &pound;60. See our <a href="/windows-reinstall/">Windows reinstall service</a>.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/windows-reinstall/">Windows reinstall service, &pound;60</a>, <a href="/windows-update-error-codes/">Windows update error codes</a>, <a href="/windows-update-stuck/">Windows Update stuck or failing</a>, <a href="/why-windows-updates-break-things/">why Windows updates break things</a>, <a href="/reliability-monitor/">Reliability Monitor</a> and <a href="/windows-11-upgrade-service/">Windows 11 upgrade service</a>.</p>',
}

ERRCODES = {
    'slug': 'windows-update-error-codes',
    'title': 'Windows Update Error Codes: What Each Means and the Fix',
    'metaDesc': 'Windows update error 0x80070643, 0x80070002, 0x800f0831, 0x80073712, 0x800f0922 or 0xC1900101? What each means, the fix, and when it needs a reinstall.',
    'ogTitle': 'Windows update error codes: what each one means, and the fix',
    'crumbName': 'Windows Update Error Codes',
    'eyebrow': '// WINDOWS UPDATE ERROR CODES',
    'h1': 'Windows update <em class="grad grad--cyan">error codes</em>: what each means, and the fix',
    'lede': 'Windows Update has failed and left you a code such as 0x80070643 or 0x80073712. The codes look alike, but they don&rsquo;t mean the same thing or need the same fix. Find yours below: what it means in plain words, what to try, and whether it is likely to end in reinstalling Windows.',
    'chips': ['Seven common codes', 'The right fix for each', 'Keeps your files'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Find your code', '#s1'],
    'ctaHead': 'Update still failing?',
    'ctaSub': 'With your permission we connect to your Windows PC, find out why the update fails and get it through. If Windows needs reinstalling, that is a fixed &pound;60 with your files backed up first. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('0x800f081f', 'Files the update needs are missing. In December 2026, a known Microsoft fault.'),
        ('0x80070643', 'A general &ldquo;install failed&rdquo;. Often clears on a restart and retry.'),
        ('0x80070002', 'An update file is missing. Clear the update download folder.'),
        ('0x800f0831', 'An earlier update is missing or damaged. Repair Windows&rsquo; files.'),
        ('0x80073712', 'Windows&rsquo; own file store is damaged. Repair it, or reinstall keeping your files.'),
        ('0x800f0922', 'Usually too little space on a hidden start-up partition.'),
        ('0xC1900101', 'A driver blocked the big yearly update.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; FIND YOUR CODE', 'h2': 'Where to find the error code',
         'html': '<p>Open Settings, Windows Update, then <strong>Update history</strong>. Each failed update is listed with its name, the date, and a code beginning <strong>0x</strong>. Note the code and the update&rsquo;s KB number: the KB number tells you which update it is, the code tells you why it failed.</p>'
                 '<p>Before anything else, do the three things that clear most failures whatever the code: <strong>restart</strong> (Restart, not Shut down), make sure there are <strong>several gigabytes free</strong> (Settings, System, Storage), and <strong>unplug extras</strong> such as USB drives and docks. Then press Check for updates again. The general steps are on <a href="/windows-update-stuck/">Windows Update stuck or failing</a>.</p>'},
        {'eyebrow': '/02 &mdash; 0x800f081f', 'h2': '0x800f081f: files the update needs are missing',
         'html': '<p><strong>What it means:</strong> Windows can&rsquo;t find files it needs to finish the install.</p>'
                 '<p><strong>In December 2026</strong> this is a known Microsoft fault that stops the monthly security update (KB5135566) on some Windows 11 PCs. Microsoft now repairs many of them automatically; where it doesn&rsquo;t, its fix is <strong>Reinstall now</strong>, which keeps your files and programs. The full steps, and what not to press, are on <a href="/windows-update-error-0x800f081f/">install error 0x800f081f</a>.</p>'
                 '<p><strong>Likely to need a reinstall?</strong> Sometimes, but the kind that keeps everything.</p>'},
        {'eyebrow': '/03 &mdash; 0x80070643', 'h2': '0x80070643: a general &ldquo;install failed&rdquo;',
         'html': '<p><strong>What it means:</strong> the installer for that update stopped with an error. It is the least specific code on this page.</p>'
                 '<ol>'
                 '<li><strong>Restart and retry.</strong> When it is a Microsoft Defender or .NET update, it very often goes on at the second try.</li>'
                 '<li><strong>Run the troubleshooter:</strong> Settings, System, Troubleshoot, Other troubleshooters, Windows Update.</li>'
                 '<li><strong>Check the update&rsquo;s name.</strong> If it mentions the <strong>Recovery Environment</strong> (WinRE), the hidden recovery partition is too small for it, and no amount of retrying will get it on. The fix is to make that partition bigger. <strong>We do that for you remotely:</strong> we back up first, resize the partition, then see the update install. Ring <strong>01202 775566</strong>.</li>'
                 '</ol>'
                 '<p><strong>Likely to need a reinstall?</strong> Rarely.</p>'},
        {'eyebrow': '/04 &mdash; 0x80070002', 'h2': '0x80070002: an update file is missing',
         'html': '<p><strong>What it means:</strong> &ldquo;The system cannot find the file specified&rdquo;. Part of the downloaded update is missing or damaged, so Windows keeps tripping over the same bad download.</p>'
                 '<ol>'
                 '<li><strong>Check the date and time</strong> are right (Settings, Time &amp; language). A wrong clock breaks update downloads.</li>'
                 '<li><strong>Run the Windows Update troubleshooter</strong> (Settings, System, Troubleshoot, Other troubleshooters). It clears the download folder for you.</li>'
                 '<li><strong>Or clear it by hand:</strong> right-click Start, choose <strong>Terminal (Admin)</strong>, and run these one at a time: <strong>net stop wuauserv</strong>, <strong>net stop bits</strong>, <strong>ren C:\\Windows\\SoftwareDistribution SoftwareDistribution.old</strong>, <strong>net start wuauserv</strong>, <strong>net start bits</strong>. Windows makes a fresh folder and downloads the update again. Your own files aren&rsquo;t touched.</li>'
                 '</ol>'
                 '<p><strong>Likely to need a reinstall?</strong> Rarely.</p>'},
        {'eyebrow': '/05 &mdash; 0x800f0831', 'h2': '0x800f0831: an earlier update is missing or damaged',
         'html': '<p><strong>What it means:</strong> the new update builds on an earlier one, and Windows&rsquo; record of that earlier one is missing or damaged.</p>'
                 '<ol>'
                 '<li><strong>Repair Windows&rsquo; files:</strong> in Terminal (Admin), run <strong>DISM /Online /Cleanup-Image /RestoreHealth</strong> with the PC online, then <strong>sfc /scannow</strong>. Each can take 10 to 30 minutes.</li>'
                 '<li><strong>Restart and check for updates again.</strong></li>'
                 '<li><strong>Still failing?</strong> Settings, System, Recovery, <strong>Fix problems using Windows Update</strong>, Reinstall now. It keeps your files, programs and settings.</li>'
                 '</ol>'
                 '<p><strong>Likely to need a reinstall?</strong> Fairly often, if DISM can&rsquo;t repair it.</p>'},
        {'eyebrow': '/06 &mdash; 0x80073712', 'h2': '0x80073712: Windows&rsquo; own file store is damaged',
         'html': '<p><strong>What it means:</strong> the store of Windows files that every update is built from is in an inconsistent state. Updates will keep failing until it is repaired.</p>'
                 '<ol>'
                 '<li><strong>Back up your important files</strong> first.</li>'
                 '<li><strong>Run DISM, then SFC,</strong> as in the section above. DISM fetches good copies of the damaged files from Windows Update.</li>'
                 '<li><strong>If DISM itself reports an error,</strong> go straight to <strong>Reinstall now</strong> (Settings, System, Recovery). This is the code where it is most often the real fix.</li>'
                 '</ol>'
                 '<p><strong>Likely to need a reinstall?</strong> Often. It is the repair kind, which keeps everything, and it is a job we do remotely for a fixed &pound;60: <a href="/windows-reinstall/">Windows reinstall service</a>.</p>'},
        {'eyebrow': '/07 &mdash; 0x800f0922', 'h2': '0x800f0922: no room on the start-up partition',
         'html': '<p><strong>What it means:</strong> the update got most of the way, couldn&rsquo;t finish, and undid itself. The usual cause is a small hidden partition the PC starts from being full, not your main drive.</p>'
                 '<ol>'
                 '<li><strong>Free space on the main drive</strong> anyway: Settings, System, Storage, Cleanup recommendations.</li>'
                 '<li><strong>Disconnect a VPN</strong> if you use one, then retry: the update needs to reach Microsoft directly.</li>'
                 '<li><strong>Check the hidden partition.</strong> If the PC says &ldquo;Undoing changes made to your computer&rdquo; each time, see <a href="/we-couldnt-update-the-system-reserved-partition/">we couldn&rsquo;t update the system reserved partition</a>, where we show how to check it and free the space safely.</li>'
                 '</ol>'
                 '<p><strong>Likely to need a reinstall?</strong> No. A reinstall hits the same full partition.</p>'},
        {'eyebrow': '/08 &mdash; 0xC1900101', 'h2': '0xC1900101: a driver blocked the big update',
         'html': '<p><strong>What it means:</strong> this one belongs to the big yearly version update, not the monthly ones. Windows started installing the new version, a driver or device stopped it, and it rolled back. It is followed by a second number, such as 0x20017 or 0x30018.</p>'
                 '<ol>'
                 '<li><strong>Unplug everything</strong> that isn&rsquo;t needed: USB drives, printers, docks, a second screen.</li>'
                 '<li><strong>Update the drivers and the BIOS</strong> from the PC maker&rsquo;s own support page or app.</li>'
                 '<li><strong>Uninstall third-party antivirus</strong> for the upgrade, and put it back afterwards.</li>'
                 '<li><strong>Free up space,</strong> then try again from Windows Update.</li>'
                 '</ol>'
                 '<p>More on the yearly update and this code: <a href="/windows-11-26h2-update/">Windows 11 version 26H2: how to get it</a>. An older PC that Windows Update won&rsquo;t offer the new version to at all is a different problem: see our <a href="/windows-11-upgrade-service/">Windows 11 upgrade service</a>.</p>'
                 '<p><strong>Likely to need a reinstall?</strong> No.</p>'},
        {'eyebrow': '/09 &mdash; WHEN IT IS A REINSTALL', 'h2': 'When a reinstall really is the answer',
         'html': '<p>Three signs that Windows itself is damaged, and that more retries won&rsquo;t help:</p>'
                 '<ul>'
                 '<li>The <strong>same update has failed for weeks</strong>, through restarts and the troubleshooter.</li>'
                 '<li><strong>DISM or SFC report damage they can&rsquo;t repair.</strong></li>'
                 '<li>The code is <strong>0x800f081f, 0x800f0831 or 0x80073712</strong>, the three that point at Windows&rsquo; own files.</li>'
                 '</ul>'
                 '<p>The fix is a <strong>repair reinstall</strong>: a fresh copy of the same Windows over the top, keeping your files, programs and settings. On Windows 11 that is the Reinstall now button. On Windows 10, or where the button is missing or fails, it is done from Microsoft&rsquo;s installer instead, which takes more care.</p>'
                 '<p><strong>We do the whole thing for a fixed &pound;60,</strong> remotely, anywhere in the UK. We make sure everything is backed up first, do the reinstall, then check the updates go on and your programs, email and printer still work. It is the same price whether it takes a couple of hours or most of a day: <a href="/windows-reinstall/">Windows reinstall service</a>.</p>'},
        {'eyebrow': '/10 &mdash; THE QUICK CHECK', 'h2': 'Let our free app read the update history', 'html': '__APP_BOX_UPDATES__'},
    ],
    'howToName': 'How to deal with a Windows update error code',
    'howToSteps': [
        {'name': 'Find the code', 'text': 'Settings, Windows Update, Update history. Note the code beginning 0x and the update KB number.'},
        {'name': 'Restart, free space, unplug extras', 'text': 'Restart the PC, make sure several gigabytes are free, unplug USB drives and docks, then check for updates again.'},
        {'name': 'Run the troubleshooter', 'text': 'Settings, System, Troubleshoot, Other troubleshooters, Windows Update.'},
        {'name': 'Repair Windows files', 'text': 'In Terminal (Admin), run DISM /Online /Cleanup-Image /RestoreHealth, then sfc /scannow.'},
        {'name': 'Reinstall keeping your files', 'text': 'Back up, then Settings, System, Recovery, Fix problems using Windows Update, Reinstall now.'},
    ],
    'faqs': [
        {'q': 'What do Windows update error codes mean?', 'a': '<p>Each code names the reason an update failed. Roughly: 0x80070002 and 0x80070643 are problems with that one update&rsquo;s download or installer; 0x800f081f, 0x800f0831 and 0x80073712 mean Windows&rsquo; own files are missing or damaged; 0x800f0922 is usually a full start-up partition; 0xC1900101 is a driver blocking the big yearly update.</p>'},
        {'q': 'Which Windows update errors need a reinstall?', 'a': '<p>The ones that point at Windows&rsquo; own files, when DISM and SFC can&rsquo;t repair them: 0x800f081f, 0x800f0831 and 0x80073712. It is a repair reinstall, which keeps your files, programs and settings.</p>'},
        {'q': 'How do I fix error 0x80070643?', 'a': '<p>Restart and try the update again: it often goes on the second time. Then run the Windows Update troubleshooter. If the update&rsquo;s name mentions the Recovery Environment, the hidden recovery partition is too small and needs making bigger, which we do remotely: ring 01202 775566.</p>'},
        {'q': 'How do I fix error 0x80070002?', 'a': '<p>Check the date and time are right, then run the Windows Update troubleshooter, which clears the damaged download so Windows fetches the update again.</p>'},
        {'q': 'How do I fix error 0x80073712?', 'a': '<p>Back up, then run DISM /Online /Cleanup-Image /RestoreHealth and sfc /scannow in Terminal (Admin). If the update still fails, use Reinstall now in Settings, System, Recovery, which keeps your files and programs.</p>'},
        {'q': 'Will reinstalling Windows delete my files?', 'a': '<p>Not the repair kind. Reinstall now, under Fix problems using Windows Update, keeps your files, programs and settings. Reset this PC is different: it removes programs and can remove files. Back up before either.</p>'},
        {'q': 'Are &ldquo;error fixer&rdquo; downloads safe?', 'a': '<p>Avoid them. Windows&rsquo; own tools (the troubleshooter, DISM, SFC and Reinstall now) do the real repairs, free. Paid &ldquo;fixers&rdquo; can&rsquo;t do more, and some are scams.</p>'},
        {'q': 'Can you fix a Windows update error remotely?', 'a': '<p>Usually, yes. With your permission we connect to your Windows PC and get the update through while you watch. A remote fix is usually &pound;60, and a full Windows reinstall with your files backed up is a fixed &pound;60, anywhere in the UK.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/windows-update-error-0x800f081f/">install error 0x800f081f</a>, <a href="/windows-update-stuck/">Windows Update stuck or failing</a>, <a href="/windows-reinstall/">Windows reinstall service, &pound;60</a>, <a href="/we-couldnt-update-the-system-reserved-partition/">the system reserved partition</a>, <a href="/windows-11-26h2-update/">Windows 11 version 26H2</a>, <a href="/reliability-monitor/">Reliability Monitor</a> and <a href="/why-windows-updates-break-things/">why Windows updates break things</a>.</p>',
}


def symptom_pages(setup_url):
    """The pages, with the 365 PC Manager boxes filled in (the same boxes and wording as the feature pages)."""
    import pcm_feature_pages_data as pfp
    import yt_watch
    boxes = {
        # the same box and words as /wifi-qr-code-generator/ (pfp.tool_boxes)
        '__APP_BOX_WIFICARD__': pfp._app_box('wificard', 'Print a guest Wi-Fi card from your PC',
            '<p style="margin:0">Type your Wi-Fi name and password into our free app and it makes a card with the QR code, the network name and the password on it, ready to print or save as a picture. Visitors point their phone&rsquo;s camera at it and they&rsquo;re on. Your password isn&rsquo;t kept or sent anywhere.</p>', setup_url),
        '__YT_WIFI__': yt_watch.button(yt_watch.WIFI_SHORT, 'Watch it done in %s' % yt_watch.length(yt_watch.WIFI_SHORT[1]).replace('-second', ' seconds'), shape='tall'),
        '__YT_NTL__': yt_watch.button(yt_watch.NTL_SHORT, 'Watch the checks in %d seconds' % yt_watch.NTL_SHORT[1], shape='tall'),   # 27 Oct 2026, out 29 Oct
        # 28 Oct 2026: out 2, 3 and 4 Nov at 19:00 (hidden until then)
        '__YT_SPOT__': yt_watch.button(yt_watch.SPOT_SHORT, 'Watch it done in %d seconds' % yt_watch.SPOT_SHORT[1], shape='tall'),
        '__YT_W11LEFT__': yt_watch.button(yt_watch.W11LEFT_SHORT, 'Watch it done in %d seconds' % yt_watch.W11LEFT_SHORT[1], shape='tall'),
        '__YT_W11LIKE__': yt_watch.button(yt_watch.W11LIKE10_SHORT, 'Watch four changes in %d seconds' % yt_watch.W11LIKE10_SHORT[1], shape='tall'),
        '__APP_BOX_PRINTER__': pfp._app_box('printer', 'Printers: what&rsquo;s stuck, and one button to clear it',
            '<p style="margin:0">It lists every printer as Windows sees it, shows any documents stuck in the queue with a button that cancels only those, and tells you if Windows&rsquo; printing service has stopped. '
            'It only reads, until you press a button.</p>', setup_url, clip='printers'),
        '__APP_BOX_KEEP__': pfp._app_box('keepreplace', 'Keep it, upgrade it or replace it?',
            '<p style="margin:0">Its <strong>This PC</strong> page reads the facts from Windows, including the battery&rsquo;s wear, along with the drive, the memory, Windows 11 readiness and roughly how old the processor is. '
            'Then it gives a plain verdict &mdash; keep it, upgrade a part or replace it &mdash; and a drive that&rsquo;s failing always comes first: back up. No prices and no pressure.</p>', setup_url),
        '__APP_BOX_UPDATES__': pfp._app_box('updates', 'Windows Update: is it really getting updates?',
            '<p style="margin:0">It reads Windows&rsquo; own update history &mdash; the same list as Settings, Windows Update, Update history &mdash; and says in plain words when the monthly update last installed, whether one update is failing over and over, and whether an update is waiting for a restart. '
            'It never installs, removes or changes anything.</p>', setup_url),
        # 28 Oct 2026 (PC-problem sweep): what the app really shows for each (Ui.cs, build 47)
        '__APP_BOX_RESTORE__': pfp._app_box('winsafety', 'Before you restore or reset: two checks',
            '<p style="margin:0">Its <strong>Safety</strong> page says whether <strong>System Restore</strong> is switched on, and the date of the newest restore point Windows made, so you know whether there&rsquo;s a day to go back to. '
            'Its <strong>Backup</strong> page (under Photos &amp; files) says which backup is on and when it last finished, and how big your important files are, so you know a reset can&rsquo;t take anything you haven&rsquo;t copied. It only reads.</p>', setup_url),
        '__APP_BOX_BSOD__': pfp._app_box('reliability', 'What keeps going wrong: every blue screen, in plain words',
            '<p style="margin:0">It reads the same record as Reliability Monitor and puts it in plain words: blue screens and unexpected shutdowns in the last 90 days, which programs crashed or froze in the last 30, updates that failed, and Windows&rsquo; own stability score. '
            'Fixed something? <strong>Start a fresh list</strong> counts from now, so you can see whether the blue screens come back. It never guesses at a cause, and a button opens Reliability Monitor for the stop code.</p>', setup_url),
        '__APP_BOX_DEFENDER__': pfp._app_box('programs', 'Programs check: is more than one antivirus running?',
            '<p style="margin:0">It reads Windows&rsquo; own register of security programs and says which one is protecting the PC, and warns when <strong>two are protecting at once</strong> &mdash; the usual reason Defender never settles &mdash; or when one is switched on but <strong>out of date</strong>, often a subscription that has ended. '
            'It also lists programs the PC doesn&rsquo;t need, such as tune-up tools and driver updaters, each with the reason. It only reads: you remove things in Settings.</p>', setup_url),
        '__APP_BOX_SAC__': pfp._app_box('winsafety', 'Safety settings: is the rest of Windows&rsquo; protection on?',
            '<p style="margin:0">Whatever you decide about Smart App Control, the app checks the protections that stay: which antivirus is on duty (and Defender&rsquo;s <strong>tamper protection</strong>), <strong>SmartScreen</strong>&rsquo;s check on downloads and whether a policy switched it off, the &ldquo;allow this app to make changes?&rdquo; question, and memory integrity. '
            'It doesn&rsquo;t read Smart App Control itself: that&rsquo;s in Windows Security, as above. Each button opens the right Windows setting.</p>', setup_url),
        # 29 Oct 2026 (programs like ours): the Programs check's own verdicts (programs-rules.json) - CCleaner "not needed",
        # the PC makers' apps "fine to keep"
        '__APP_BOX_CCLEANER__': pfp._app_box('programs', 'Programs check: what&rsquo;s worth keeping on your PC',
            '<p style="margin:0">It looks through your installed programs and names the ones the PC doesn&rsquo;t need &mdash; tune-up and registry cleaners (CCleaner included), driver updaters, adware and programs that no longer get security fixes &mdash; each with the reason in plain English. '
            'It also says which security program is protecting the PC, and warns when two are running at once. It doesn&rsquo;t clean anything itself: you remove things in Settings, or we can do it with you. The app&rsquo;s separate <strong>Clear junk files</strong> button empties Windows&rsquo; temporary files and leaves alone any folder that is still in use.</p>', setup_url),
        '__APP_BOX_MAKERAPP__': pfp._app_box('programs', 'Programs check: what&rsquo;s worth keeping on your PC',
            '<p style="margin:0">It looks through your installed programs and says which are fine to keep &mdash; the PC maker&rsquo;s own app, HP&rsquo;s, Lenovo&rsquo;s or Dell&rsquo;s, is one of them &mdash; and which the PC doesn&rsquo;t need: tune-up tools, driver updaters, adware and programs that no longer get security fixes, each with the reason. '
            'It also says which security program is protecting the PC. It only reads: you remove things in Settings.</p>', setup_url),
        '__APP_BOX_BACKUP__': pfp._app_box('backup', 'Backup: is it on, and would your files fit on a drive?',
            '<p style="margin:0">It says which backup is switched on &mdash; File History, OneDrive folder backup or Windows 7&rsquo;s Backup and Restore &mdash; and when it last finished, how big your important files are, and how much space each drive has, so you can see whether a USB drive would hold them. '
            '<strong>Test my backup</strong> opens one real file from the backup and checks it reads back. It never deletes anything without asking.</p>', setup_url),
        # 30 Oct 2026 (seo-research/pcm-gaps-2026-10-30): what the app really shows (Ui.cs "Windows 11 check", Sound.cs; build 47)
        '__APP_BOX_W11__': pfp._app_box('keepreplace', 'This PC: which Windows 11 check fails, in plain words',
            '<p style="margin:0">On a Windows 10 PC its <strong>This PC</strong> page gives its own Windows 11 verdict &mdash; looks ready, nearly (one setting to check) or not ready as it stands &mdash; and names each part: the <strong>TPM 2.0</strong> security chip (found, older, or not found and maybe switched off), <strong>Secure Boot</strong> (on, off, or not available) and whether the <strong>processor</strong> is new enough. '
            'It also says until when this PC gets security updates, including whether it&rsquo;s enrolled in Extended Security Updates, and gives a plain keep, upgrade or replace verdict. It only reads.</p>', setup_url),
        '__APP_BOX_SOUND__': pfp._app_box('sound', 'Sound check: where is the sound going?',
            '<p style="margin:0">It shows which device Windows is sending the sound to &mdash; laptop speakers, headphones or a TV over HDMI &mdash; whether it&rsquo;s muted, the volume, and a live level bar, with a <strong>test sound</strong> to be sure. '
            'It tests the microphone with a live bar too, and names Bluetooth headphones stuck in their muffled phone-call mode. Picking another device is Windows&rsquo; own job, so a button opens Windows&rsquo; Sound settings at the right place.</p>', setup_url),
        # 30 Oct 2026 (owner: "now do 4, 5 and 6"): what the app really shows (CamMic.cs, Sound.cs, WinSafety.cs, AppUpdates.cs; build 47)
        '__APP_BOX_CAMMIC__': pfp._app_box('cammic', 'Camera &amp; microphone: what&rsquo;s stopping them?',
            '<p style="margin:0">It says in plain words whether Windows can see the camera, whether it&rsquo;s <strong>switched off in Device Manager</strong> or reporting a problem, whether Windows&rsquo; <strong>privacy settings</strong> have the camera or microphone off for every program, and which program is <strong>using the camera right now</strong>. '
            'It lists which programs used the camera and microphone and when, and buttons open the camera and Windows&rsquo; privacy settings. Its <strong>Sound check</strong> tests the microphone with a live bar. It only reads.</p>', setup_url),
        '__APP_BOX_MEMINT__': pfp._app_box('winsafety', 'Safety settings: Windows&rsquo; own protections, at a glance',
            '<p style="margin:0">It reads Windows&rsquo; own protections and says which are on: <strong>memory integrity</strong> (shown as optional advice, never a black mark, with a button to Device security), <strong>SmartScreen</strong> and whether a policy switched it off, the <strong>&ldquo;allow this app to make changes?&rdquo;</strong> question, which antivirus is on duty and Defender&rsquo;s tamper protection. '
            'Hidden file name endings get one switch you press yourself, and it can be switched back. Everything else only reads.</p>', setup_url),
        '__APP_BOX_APPUPD__': pfp._app_box('appupdates', 'Updates for your programs: one button',
            '<p style="margin:0">On its <strong>Programs check</strong> page, <strong>Updates for your programs</strong> asks Windows&rsquo; own app installer (winget, from Microsoft&rsquo;s community list only) which of your programs have a newer version, and updates one, or <strong>all of them</strong>, when you press the button. '
            'Programs that need permission make Windows ask as usual. The same page names programs that no longer get security fixes, and ones the PC doesn&rsquo;t need.</p>', setup_url),
        # 30 Oct 2026 (owner: "do the USB and duplicate photos pages too"): DeviceFaults.cs and Dupes.cs, build 47
        '__APP_BOX_USB__': pfp._app_box('hardware', 'This PC: what Windows itself says isn&rsquo;t working',
            '<p style="margin:0">Its <strong>Hardware</strong> line reads Device Manager&rsquo;s own verdict for every device, in plain words: a device that <strong>can&rsquo;t start</strong>, has <strong>stopped responding</strong> or has a <strong>damaged or blocked driver</strong> goes on the Home page. A device with no driver, or one waiting for a restart, is a calm note, and anything switched off on purpose or not plugged in now is left out. '
            'No &ldquo;driver updater&rdquo; scare: it never judges a driver by its age. It only reads.</p>', setup_url),
        '__APP_BOX_DUPES__': pfp._app_box('dupes', 'Duplicate photos &amp; music: exact copies only',
            '<p style="margin:0">It looks through Pictures, Videos, Music, Desktop, Documents, Downloads and OneDrive&rsquo;s folder for files that are <strong>exactly the same</strong>, byte for byte, and shows which copy stays and how much space the extras take. Edited versions and different recordings of a song are never called duplicates. '
            '<strong>Nothing is deleted:</strong> &ldquo;Move the extra copies&rdquo; puts them in one folder for you to check, and <strong>Put them back</strong> undoes it. Photos only in OneDrive&rsquo;s cloud are skipped, and iTunes copies are only listed, to remove inside iTunes.</p>', setup_url),
    }
    out = []
    for d in (PRINTER, TOUCHPAD, ROTATE, CHARGING, UPDATES, PASSWORD, RESERVED, WIFI, CLIPBOARD, SECBOOT, PHONELINK, NTLWORLD, SPOTLIGHT, W11LIKE10, RESTORE, BSOD, DEFENDER, SAC, WINBACKUP, CCLEANER, HPSA, VANTAGE, W11CHECK, NOSOUND, CAMMIC, MEMINT, UPDATEALL, USBNR, DUPES, FILEHIST, WIN7RESTORE, MACRIUM, WORDRECOVER, DELETEDMAIL, HOTMAIL, AUTHPHONE, ERR081F, ERRCODES):
        d = dict(d, sections=[dict(x) for x in d['sections']])
        for x in d['sections']:
            for k, v in boxes.items():
                x['html'] = x['html'].replace(k, v)
        out.append(d)
    return out


SYMPTOM_FLOWS = {
    PRINTER['slug']: {'h2': 'Get it back online, step by step', 'ask': 'Is it printing now?',
                      'tip': 'Print a test page from the program you were using.',
                      'h3s': 'Still offline after every step? That is a remote job.'},
    TOUCHPAD['slug']: {'h2': 'Get the touchpad working, step by step', 'ask': 'Does the touchpad work now?',
                       'tip': 'Try a two-finger scroll too, to be sure the driver is right.',
                       'h3s': 'Still dead after every step? That is a hardware job.'},
    ROTATE['slug']: {'h2': 'Put the screen the right way up, step by step', 'ask': 'Is it the right way up now?',
                     'tip': 'Restart once to be sure it stays that way.',
                     'h3s': 'Still the wrong way round? That is a remote job.'},
    CHARGING['slug']: {'h2': 'Get it charging, step by step', 'ask': 'Is it charging now?',
                       'tip': 'Leave it plugged in for 20 minutes and check the percentage has gone up.',
                       'h3s': 'Still not charging after every step? That is usually the battery or socket.'},
    UPDATES['slug']: {'h2': 'Get the updates through, step by step', 'ask': 'Has it got going?',
                      'tip': 'Check for updates once more afterwards: there may be another waiting.',
                      'h3s': 'Still stuck after every step? That is a remote job.'},
    PASSWORD['slug']: {'h2': 'Get back in, step by step', 'ask': 'Are you back in?',
                       'tip': 'Write the new password somewhere safe, or keep it in a password manager.',
                       'h3s': 'Still locked out? Ring us before you reset anything.'},
    RESERVED['slug']: {'h2': 'Free the space, step by step', 'ask': 'Did the update install?',
                       'tip': 'Check the free space again after the update, and before next year&rsquo;s.',
                       'h3s': 'Still under 15 MB free, or still failing? That is a remote job.'},
    # each step is another place to look, so "Not yet" moves on and "Yes" ends it
    WIFI['slug']: {'h2': 'Find the password, quickest way first', 'ask': 'Can you see the password?',
                   'yes': 'Yes, got it', 'no': 'Not yet',
                   'lede': 'One place to look at a time, quickest first. Tell it whether you found it and it shows the next place. Nothing here leaves your device.',
                   'h3f': 'Found it{mins}. Nice work.', 'plan_lead': 'Rather we looked after the Wi-Fi and printers for you?',
                   'tip': 'Use the QR code to get visitors on without reading the password out.',
                   'h3s': 'Still can&rsquo;t find it? That is a quick remote job.'},
    CLIPBOARD['slug']: {'h2': 'Set it up, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                        'last_yes': 'Done, all set', 'ask': 'Done that step?',
                        'lede': 'Work through it one step at a time: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                        'h3f': 'All set{mins}. Nice work.',
                        'tip': 'Pin your address and phone number: they&rsquo;ll always be two keys away.',
                        'h3s': 'Stuck at a step? We can set it up with you, remotely.'},
    SECBOOT['slug']: {'h2': 'Check it and sort it, step by step', 'ask': 'Does it say Fully updated?',
                      'yes': 'Yes, fully updated', 'no': 'Not yet',
                      'tip': 'Look again after next month&rsquo;s updates, to be sure it stays that way.',
                      'h3s': 'Still not updated after every step? That is a remote job.'},
    PHONELINK['slug']: {'h2': 'Set it up, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                        'last_yes': 'Done, all set', 'ask': 'Done that step?',
                        'lede': 'Work through it one step at a time: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                        'h3f': 'All linked{mins}. Nice work.',
                        'tip': 'Copy your photos into a folder, and keep a second copy: see how to back up your photos.',
                        'h3s': 'Stuck at a step? We can do the PC side with you, remotely.'},
    NTLWORLD['slug']: {'h2': 'Get your email back, step by step', 'ask': 'Is your email working now?',
                       'tip': 'Find Virgin&rsquo;s email about Junara and note your sign-up date.',
                       'h3s': 'Still not working after every step? That is a remote job.'},
    SPOTLIGHT['slug']: {'h2': 'Get rid of it, step by step', 'ask': 'Has the icon gone?',
                        'yes': 'Yes, it&rsquo;s gone', 'no': 'Not yet',
                        'tip': 'Do the lock screen too, in Settings, Personalisation, Lock screen.',
                        'h3s': 'Still there, or the settings are greyed out? That is a quick remote job.'},
    W11LIKE10['slug']: {'h2': 'Set it up, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                        'last_yes': 'Done, all set', 'ask': 'Done that step?',
                        'lede': 'Work through it one change at a time: press <strong>Done</strong> when you have finished each one, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                        'h3f': 'All set{mins}. Welcome home.',
                        'tip': 'Pin the programs you use most, so they are always one click away.',
                        'h3s': 'Stuck at a step? We can set it up with you, remotely.'},
    RESTORE['slug']: {'h2': 'Put Windows right, lightest fix first', 'ask': 'Is it working properly now?',
                      'tip': 'Switch System Restore on, and make a restore point, for next time.',
                      'h3s': 'Still wrong after every step? Ring us before you reset.'},
    BSOD['slug']: {'h2': 'Stop the blue screens, step by step', 'ask': 'Has it stopped happening?',
                   'tip': 'Give it a week, then look at Reliability Monitor again to be sure.',
                   'h3s': 'Still blue-screening? That is a job for the crash dump files.'},
    DEFENDER['slug']: {'h2': 'Calm it down, step by step', 'ask': 'Has it settled down?',
                       'tip': 'Leave the PC on and plugged in for an hour once a week, so scans run while you are away.',
                       'h3s': 'Still busy all day? That is a remote job.'},
    SAC['slug']: {'h2': 'Get the program running safely, step by step', 'ask': 'Is it running now?',
                  'tip': 'Keep the installer from the maker&rsquo;s own site, so you can reinstall it later.',
                  'h3s': 'Still blocked, and not sure about switching it off? Ring us.'},
    WINBACKUP['slug']: {'h2': 'Check your backup, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                        'last_yes': 'Done, all covered', 'ask': 'Done that step?',
                        'lede': 'Work through it one step at a time: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                        'h3f': 'All covered{mins}. Nice work.',
                        'tip': 'Plug the USB drive in once a week, and keep it unplugged in between.',
                        'h3s': 'Stuck at a step? We can set it up with you, remotely.'},
    CCLEANER['slug']: {'h2': 'Tidy the PC the Windows way, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                       'last_yes': 'Done, all tidy', 'ask': 'Done that step?',
                       'lede': 'Work through it one step at a time: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                       'h3f': 'All tidy{mins}. Nice work.',
                       'tip': 'Switch on Storage Sense, so the junk files clear themselves from now on.',
                       'h3s': 'Stuck at a step? We can tidy it with you, remotely.'},
    HPSA['slug']: {'h2': 'Quieten it, step by step', 'ask': 'Has it gone quiet?',
                   'yes': 'Yes, it&rsquo;s quiet', 'no': 'Not yet',
                   'tip': 'Check for HP BIOS updates now and then, or keep the app for that alone.',
                   'h3s': 'Still popping up? That is a quick remote job.'},
    VANTAGE['slug']: {'h2': 'Quieten it, step by step', 'ask': 'Has it gone quiet?',
                      'yes': 'Yes, it&rsquo;s quiet', 'no': 'Not yet',
                      'tip': 'If the laptop is plugged in most of the time, use the battery conservation mode.',
                      'h3s': 'Still popping up? That is a quick remote job.'},
    W11CHECK['slug']: {'h2': 'Find the reason and fix it, step by step', 'ask': 'Does PC Health Check pass now?',
                       'tip': 'Run PC Health Check once more after a restart to be sure.',
                       'h3s': 'Still failing, or the processor is too old? Ring us for the honest options.'},
    NOSOUND['slug']: {'h2': 'Get the sound back, step by step', 'ask': 'Can you hear it now?',
                      'tip': 'Play something for a minute to be sure it stays.',
                      'h3s': 'Still silent after every step? That is a remote job.'},
    CAMMIC['slug']: {'h2': 'Get them working, step by step', 'ask': 'Do the camera and microphone work now?',
                     'tip': 'Make a test call with a friend, or use our webcam and microphone test.',
                     'h3s': 'Still not working after every step? That is a remote job.'},
    MEMINT['slug']: {'h2': 'Switch it on, step by step', 'ask': 'Is memory integrity on now?',
                     'tip': 'Check Windows Security again after the next big Windows update.',
                     'h3s': 'Still blocked by a driver? That is a remote job.'},
    UPDATEALL['slug']: {'h2': 'Update everything, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                        'last_yes': 'Done, all up to date', 'ask': 'Done that step?',
                        'lede': 'Work through it one step at a time: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                        'h3f': 'All up to date{mins}. Nice work.',
                        'tip': 'Do it again once a month, or let our free app remind you.',
                        'h3s': 'Stuck at a step? We can update them with you, remotely.'},
    USBNR['slug']: {'h2': 'Get it recognised, step by step', 'ask': 'Does Windows see it now?',
                    'tip': 'Unplug it and plug it back in once more to be sure it stays.',
                    'h3s': 'Still not recognised after every step? That is a remote job, or the device.'},
    MACRIUM['slug']: {'h2': 'Make your backups safe, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                      'last_yes': 'Done, all covered', 'ask': 'Done that step?',
                      'lede': 'Work through it one step at a time: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                      'h3f': 'All covered{mins}. Nice work.',
                      'tip': 'Test a restore every few months: open one file from the newest backup.',
                      'h3s': 'Stuck at a step? We can set up a new backup with you, remotely.'},
    WIN7RESTORE['slug']: {'h2': 'Get your old files back, step by step', 'ask': 'Have your files come back?',
                          'tip': 'Look through the new folder, then move things into Documents and Pictures.',
                          'h3s': 'Still can&rsquo;t get at them? That is a remote job.'},
    FILEHIST['slug']: {'h2': 'Get File History backing up, step by step', 'ask': 'Does it back up now?',
                       'tip': 'Plug the drive in once a week, click Run now, and keep it unplugged in between.',
                       'h3s': 'Still saying reconnect after every step? That is a remote job.'},
    # 19 Nov 2026: each step is another place to look, so "Not yet" moves on and "Yes" ends it
    WORDRECOVER['slug']: {'h2': 'Find your document, most likely place first', 'ask': 'Have you found it?',
                          'yes': 'Yes, found it', 'no': 'Not yet',
                          'tip': 'Save it straight away with File, Save As, then turn on AutoSave.',
                          'h3s': 'Still missing after every place? Ring us before you try recovery programs.'},
    DELETEDMAIL['slug']: {'h2': 'Get the email back, step by step', 'ask': 'Have you found it?',
                          'yes': 'Yes, found it', 'no': 'Not yet',
                          'tip': 'Move it out of Deleted Items into the Inbox, or a folder of its own.',
                          'h3s': 'Still missing? Close Outlook and ring us before anything else.'},
    HOTMAIL['slug']: {'h2': 'Get Hotmail working, step by step', 'ask': 'Is Hotmail working now?',
                      'tip': 'Check your account&rsquo;s recovery phone and email are up to date.',
                      'h3s': 'Still not working after every step? That is a remote job.'},
    AUTHPHONE['slug']: {'h2': 'Move it across, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                        'last_yes': 'Done, all moved', 'ask': 'Done that step?',
                        'lede': 'Work through it one step at a time, with both phones in front of you: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                        'h3f': 'All moved{mins}. Nice work.',
                        'tip': 'Sign in to one account on each phone tomorrow too, before you part with the old one.',
                        'h3s': 'Stuck at a step? Keep the old phone and ring us.'},
    DUPES['slug']: {'h2': 'Clear the copies, step by step', 'mode': 'seq', 'yes': 'Done, next step', 'no': 'I am stuck here',
                    'last_yes': 'Done, all tidy', 'ask': 'Done that step?',
                    'lede': 'Work through it one step at a time: press <strong>Done</strong> when you have finished each step, or <strong>I am stuck here</strong> and we will take it from there. Nothing here leaves your device.',
                    'h3f': 'All tidy{mins}. Nice work.',
                    'tip': 'Import the phone into one folder from now on, so the copies don&rsquo;t come back.',
                    'h3s': 'Stuck at a step? We can tidy them with you, remotely.'},
}
