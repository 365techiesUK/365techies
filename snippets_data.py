# -*- coding: utf-8 -*-
"""Central title/description overrides for click-through repair.

WHY THIS FILE EXISTS
--------------------
GSC 30 Jul 2026: 185 pages were ranking on page one and earning 0.94% CTR
between them. 105 of those 185 had a broken search snippet - either a
description amputated with an ellipsis by _meta_desc(), or a title over 60
characters that Google cuts off mid-phrase. A page at position 7 with a
sentence that stops mid-word looks abandoned, so nobody clicks it.

Rankings take weeks to move. A snippet takes effect the moment Google
recrawls, and needs no position change at all - which is why this was the
first thing fixed.

RULES FOR ANYTHING ADDED HERE
-----------------------------
1. desc must be a COMPLETE thought and <= 155 characters, so that
   build_pages._meta_desc() never has to trim it. If _meta_desc puts an
   ellipsis back on, the entry has failed.
2. title <= 60 characters. Drop "| 365 Techies" before dropping meaning -
   Google appends the site name itself.
3. Front-load the answer, not the topic. "Yes, with caveats" outranks
   "a guide to whether". Position 7 has to earn the click off the page.
4. Do not change what the page is ABOUT. These pages already rank; the
   query language that earns the impressions must survive the rewrite.
5. No prices (the one exception: a plan page may quote its own real from-price,
   the figure on the page's plan cards), no invented specs, no VAT-inclusive
   figures, no claims the page body does not support. Same standard as
   everywhere else on this site.
6. Plain ASCII in desc (no & or curly quotes) - it lands in an HTML
   attribute, and entities would be counted against the 155 by _meta_desc
   while rendering shorter. Titles use &amp; per site convention.

Applied centrally in build_pages.add(), so it wins over every data module.
Verify with:  py -X utf8 tools_check_snippets.py
"""

from html import unescape as _unescape

import web_prices as _wp

# slug -> {"title": ..., "desc": ...}  (either key optional)
SNIPPETS = {
    "cyber-essentials": {
        # 29 Oct 2026 (owner: "do all the pages ... SEO and AI"): rewritten as the April 2026 (v3.3) rules guide with the free
        # app check and Cyber Essentials Ready. Bing: "cyber essentials requirements/certification/check" are the queries.
        "title": "Cyber Essentials 2026: Requirements, Costs &amp; Free PC Check",
        "desc": "The April 2026 Cyber Essentials rules in plain English: the 5 controls, the 14-day update rule, what it costs, and a free check for any Windows PC.",
    },
    "printer-wont-connect-to-ee-smart-hub": {
        # 20 Oct 2026 (owner: "improve the SEO and the AI and the SERPs"): GSC ~2,000 imps, 65 clicks, 3.2% CTR at pos ~5 - low for
        # page one. The page now carries a real job (WPA3-Personal-Transition refused a 2013 HP; Compatible WiFi fixed it), so the
        # snippet leads with the symptom people type ("password is wrong") and the remote price. Judge ~17 Nov.
        "title": "Printer Won't Connect to EE Smart Hub? The Fix That Works",
        "desc": "Printer says your EE Wi-Fi password is wrong? It usually isn't. Turn on EE's Compatible WiFi (2.4GHz, WPA2) and it joins. Steps, or we fix it, usually £60.",
    },
    "wifi-support": {
        # 5 Sep 2026: this page had ZERO search impressions in 28 days despite ~709 inbound
        # links - Google associated it with nothing. Not a CTR play (head-term title fixes
        # were falsified the same day); a RELEVANCE title naming what the page covers.
        "title": "Wi-Fi &amp; Network Support for Homes and Businesses, Dorset",
    },

    # ---- top of the funnel: Dell buying advice (the biggest impression block)
    "are-dell-latitude-laptops-good": {
        "title": "Are Dell Latitude Laptops Good? An Honest 2026 Verdict",
        "desc": "Yes, with caveats. A 25-year Dell specialist on build quality, real lifespan, and why a refurbished Latitude beats a new budget laptop every time.",
    },
    "dell-latitude-series-explained-3000-5000-7000": {
        # GSC 17 Aug: the head term "dell latitude" (671 imps, pos 7, 0 clicks) lands
        # here - lead the title with the term people typed, then the decision.
        "title": "Dell Latitude Explained: 3000 vs 5000 vs 7000, Which to Buy",
        "desc": "3000 for everyday work, 5000 for mainstream business, 7000 for premium ultralight. What you gain at each tier, and where the extra money is wasted.",
    },
    "password-generator": {
        # GSC 17 Aug: "password generator" 528 imps at pos 4, 0 clicks - the old title
        # narrowed the tool to "three random words"; the page does both, so say so.
        "title": "Free Password Generator: Random or Three-Word Passphrase",
        # 27 Oct 2026: + the "My own words" tab (GSC ~1,100 imps/3 mo at pos 28-38 for "generate password from words" etc.)
        "desc": "Free password generator: a strong random password, an easy three-word passphrase, or one made from your own words. Made in your browser, never sent.",
    },
    "dell-optiplex-micro-sff-tower-which-to-buy": {
        "desc": "Micro hides behind the monitor, SFF still takes a graphics card, Tower upgrades for years. Choose by what you will add later, not just desk space.",
    },
    "dell-latitude-5300-refurbished-worth-it": {
        "desc": "Light, well built and cheap now, but check the processor generation before you buy. Honest advice on this 13.3-inch business laptop and who it suits.",
    },
    "is-it-safe-to-buy-a-refurbished-laptop": {
        "desc": "Worried a refurbished laptop might be a risk? A fair question. The honest answer, the real risks to avoid, and how to buy one safely in the UK.",
    },
    "refurbished-laptops-dorset": {
        "desc": "Refurbished Dell Latitude laptops and OptiPlex PCs in Bournemouth, Poole and across Dorset. Tested, fitted with a new Samsung Pro SSD, and supported.",
    },
    "how-to-set-an-alarm-on-your-computer": {   # 13 Oct 2026 CTR test (owner: "do the alarm page next"): 1,060 imps, 2 clicks, pos 4.8 in 3 months. 4 Nov 2026 read: the 13 Oct "Can You Set an Alarm..." title got 59 clicks from 13,459 imps (0.4%) at pos 4.1, so the test failed; the top queries are "how to set alarm on laptop" / "how to set an alarm on a laptop", so the title now leads with them
        "title": "How to Set an Alarm on a Laptop or PC (and Make It Go Off)",
        "desc": "Yes, you can: the Windows Clock app sets an alarm in a minute. But it stays silent if the laptop goes to sleep, so here is how to make sure it goes off.",
    },
    "dell-precision-vs-latitude": {   # 13 Oct 2026 CTR test (seo-research/dell-2026-10-13): 3,698 imps, 8 clicks, pos 7.2; judge ~10 Nov
        "title": "Dell Latitude vs Precision: Which Do You Actually Need?",
        "desc": "Precision is a mobile workstation, Latitude is a business laptop. What certified drivers and ECC memory actually buy you, and when they buy you nothing.",
    },
    "dell-latitude-7000-guide": {   # 13 Oct 2026 CTR test: 2,942 imps, 7 clicks, pos 12.1 (old title had no model numbers); judge ~10 Nov
        "title": "Dell Latitude 7000 Series: 7420, 7430 and 7440 Guide",
        "desc": "The Dell Latitude 7320 to 7440 explained: which have soldered memory, which SSD fits, the ports and screens, and honest buying advice.",
    },
    "dell-optiplex-vs-inspiron-desktop": {   # 13 Oct 2026 CTR test: 1,765 imps, 8 clicks, pos 5.3 ("optiplex vs inspiron" pos 3.5-5, 0 clicks); judge ~10 Nov
        "title": "Dell OptiPlex vs Inspiron: the Difference, and Which to Buy",
        "desc": "OptiPlex is Dell's business desktop: tougher, standard parts and upgradeable for years. Inspiron is the home line, built to a price. Which to buy.",
    },
    "how-long-do-dell-latitude-laptops-last": {
        "desc": "Five to eight years is normal, and the battery goes long before the laptop does. What actually kills them, and the two cheap upgrades that add years.",
    },
    "dell-latitude-5420-vs-5430-which-to-buy": {
        "desc": "The 5430 gains a newer processor and better thermals; the 5420 is the value buy secondhand. What genuinely changed between them, and which to pay for.",
    },
    "dell-caps-lock-light-blinking-wont-turn-on": {
        "desc": "A blinking Caps Lock light on a dead Dell is a diagnostic code, not a fault light. Count the blinks to find the failed part before spending anything.",
    },

    # ---- Dell: can this machine take Windows 11
    "dell-latitude-e5550-upgrade": {
        "title": "Dell Latitude E5550 in 2026: Upgrade or Replace?",
        "desc": "Is the Latitude E5550 still good in 2026? It cannot run Windows 11 officially, and Windows 10 support ended in October 2025. Your three honest options.",
    },
    "dell-latitude-e5540-upgrade": {
        "title": "Dell Latitude E5540 in 2026: Upgrade or Replace?",
        "desc": "Is the Latitude E5540 still good? It cannot run Windows 11 officially, and Windows 10 support ended in October 2025. Your three honest options.",
    },
    "dell-optiplex-9020-upgrade": {
        "title": "Dell OptiPlex 9020 in 2026: Windows 11 &amp; Upgrades",
        "desc": "Is the OptiPlex 9020 still good? Honest answers on the Windows 11 route, when an SSD still makes sense, and what to replace it with when it does not.",
    },
    "dell-optiplex-790-upgrade": {
        "title": "Dell OptiPlex 790 in 2026: Windows 11 &amp; Upgrades",
        "desc": "The OptiPlex 790 cannot run Windows 11 and Windows 10 support ended on 14 October 2025. Honest upgrade advice, and the right replacement for the money.",
    },
    "dell-inspiron-15-3000-windows-11": {
        "title": "Dell Inspiron 15 3000 &amp; Windows 11: Can Yours Upgrade?",
        "desc": "Some Inspiron 15 3000 laptops upgrade to Windows 11 happily, others never will, and two machines share the 3520 name. How to check yours in 30 seconds.",
    },
    "dell-inspiron-15-5000-windows-11": {
        "title": "Dell Inspiron 15 5000 &amp; Windows 11: Which Qualify?",
        "desc": "Two identical-looking Inspiron 5570s can get opposite Windows 11 answers. Here is why, the 30-second CPU check, and a model-by-model table from 5547 on.",
    },
    "dell-inspiron-desktop-windows-11": {
        "title": "Dell Inspiron Desktop &amp; Windows 11: Which Can Upgrade?",
        "desc": "Which Dell Inspiron desktops can run Windows 11? The 3670, 3880, 3891 and newer qualify. The 3650 and 3668 have no supported path at all. Full table.",
    },

    # ---- Dell: hardware faults
    "dell-xps-swollen-battery": {
        "title": "Dell XPS Swollen Battery: Touchpad Lifting or Not Clicking",
        "desc": "XPS touchpad bulging or not clicking? It is very likely a swollen battery. What Dell says to do and not do, plus safe replacement with free collection.",
    },
    "dell-g15-overheating": {
        "title": "Dell G15 Overheating or Fans Screaming? Free Fixes First",
        "desc": "Dell G15 hitting 90C with fans at full blast? Try these free fixes first, then the honest answer on fan cleaning and repaste, with free local collection.",
    },
    "dell-laptop-hinge-repair": {
        "title": "Dell Laptop Hinge Repair, Free Collection in Dorset",
    },
    "dell-precision-workstation-repair-support-dorset": {
        "title": "Dell Precision Workstation Repair &amp; Support, Dorset",
        "desc": "Independent Dell Precision workstation repair, upgrades and business support across Bournemouth, Poole and Dorset. Free collection, no posting it away.",
    },

    # ---- Outlook (the second biggest block)
    "outlook-cannot-open-the-outlook-window": {
        "desc": "Cannot start Microsoft Outlook, cannot open the Outlook window? Run outlook.exe /resetnavpane to rebuild the corrupt profile file. Full fix order here.",
    },
    "new-outlook-not-syncing": {
        "title": "New Outlook Not Syncing Emails Automatically? How to Fix",
        "desc": "New Outlook not syncing emails automatically? Press F9 to force a sync now, reset the offline setting, then check the account is still connected.",
    },
    "new-outlook-no-send-receive-button": {
        "desc": "There is no Send/Receive button in new Outlook, by design. What replaced it, how to force a sync now, and what to do when mail still will not arrive.",
    },
    "new-outlook-blank-screen": {
        "desc": "New Outlook showing a blank white screen on Windows 11? It is usually graphics or a corrupt cache. Accurate fix steps in the order that actually works.",
    },
    "new-outlook-search-not-working": {
        "desc": "New Outlook search returning nothing? It only searches synced mail. Widen Days of email to save, clear filter chips and include deleted items.",
    },
    "outlook-app-crashing-android": {
        "desc": "Outlook keeps crashing on Android? The usual cause is an out-of-date Android System WebView. Update it and Chrome, clear the cache, check battery settings.",
    },
    "outlook-not-syncing-android": {
        "desc": "Outlook not syncing on Android? Battery optimisation is the number one cause. Set Outlook to Unrestricted, allow background data, then reset the account.",
    },
    "outlook-app-asking-to-sign-in-android": {
        "desc": "Outlook on Android stuck in a sign-in loop? Clear the app cache, turn off battery and permission cleanups, then re-add the account in the right order.",
    },
    "outlook-search-greyed-out": {
        "desc": "Outlook search greyed out or returning no results? The real fix: the Windows Search service, not running as admin, and rebuilding the index properly.",
    },
    "outlook-shared-mailbox-sent-items": {
        "desc": "Mail sent from a shared mailbox landing in your own Sent Items? Fix it in Microsoft 365 with MessageCopyForSentAsEnabled, or the per-PC registry route.",
    },
    "outlook-error-0x800ccc1a": {
        "desc": "Outlook error 0x800CCC1A is an SSL/TLS mismatch: wrong secure ports or encryption. The correct port settings for classic Outlook, plus the OAuth2 fix.",
    },
    "outlook-error-0x800ccc0e": {
        "desc": "Outlook error 0x800ccc0e or 0x800ccc0f means Outlook cannot reach your mail server. A plain-English fix for classic Outlook on Windows, in order.",
    },
    "outlook-cant-sign-in": {
        "desc": "Something went wrong, we cannot sign you in right now, in Outlook on the web? Why it happens and how to fix it fast, in the right order.",
    },
    "outlook-ost-file-corrupt": {
        "desc": "Outlook saying errors have been detected in the file, for your .ost? The safe classic-Outlook fix with no email lost, and when to just let us do it.",
    },
    "outlook-autocomplete-not-working": {
        "desc": "Outlook autocomplete not working and your name suggestions have disappeared? How to switch it back on and rebuild the list, step by step.",
    },
    "outlook-problems": {
        "desc": "Outlook not working? Plain-English fixes for the most common problems: send and receive errors, will not open, password loops and mail not syncing.",
    },

    # ---- Microsoft 365 / Office / OneDrive
    "microsoft-office-unlicensed-product-error": {
        "title": "Fix the Office Unlicensed Product Error in Word &amp; Excel",
        "desc": "Word or Excel says Unlicensed Product? Open File, then Account, and check you're signed in with the account that pays for it. Then try these fixes.",
    },
    "laptop-turns-off-when-unplugged": {
        "desc": "Laptop dies the moment you unplug it? The battery is usually worn out. Run Windows' own battery report to check, then see what else it could be.",
    },
    "microsoft-365-vs-google-workspace": {
        "desc": "An even-handed comparison for business: desktop apps, offline working, email, video, storage, security and price. Which one actually suits your team.",
    },
    "which-microsoft-365-plan": {
        "desc": "Which Microsoft 365 plan do you actually need? Answer a couple of quick questions, Personal, Family, Business Basic, Standard or Premium, and find out.",
    },
    "microsoft-365-migration": {
        "title": "Microsoft 365 Migration in Bournemouth &amp; Dorset",
        "desc": "Microsoft 365 migration across Bournemouth, Poole and Dorset. Email, contacts, calendars and files moved from Gmail, Exchange or any host, by hand.",
    },
    "stop-word-saving-to-onedrive": {
        "title": "Stop Word Saving to OneDrive: Turn Off Cloud Saving",
        "desc": "Word now saves new documents straight to OneDrive with a date for a name. Why it changed, where your files went, and the setting that puts it back.",
    },
    "onedrive-moved-my-desktop-and-documents": {
        "title": "OneDrive Moved My Desktop &amp; Documents: How to Undo It",
        "desc": "Windows 11 moved your Desktop and Documents into OneDrive without asking? Your files are not lost. How to turn off Folder Backup and move them back safely.",
    },
    "files-missing-from-onedrive": {
        "title": "Files Missing From OneDrive? A 10-Minute Checklist",
        "desc": "OneDrive files disappeared? They are usually hiding, not deleted. A calm 10-minute checklist: wrong account, cloud icons, recycle bin clocks and more.",
    },
    "onedrive-problems": {
        "title": "OneDrive Problems: Files Moved, Missing, Full or Stuck",
        "desc": "OneDrive moved your files, hid them or stopped syncing? Start here. Plain-English triage from a family-run Dorset firm supporting Microsoft software.",
    },
    "excel-onedrive-sync-conflicts": {
        "title": "Excel Could Not Merge the Changes: OneDrive Conflict Fix",
        "desc": "Excel says it could not merge your changes? Your edits are almost never lost. Find the conflict copy, rescue it with Version History, and stop it again.",
    },
    "teams-keeps-opening-wrong-account": {
        "title": "Teams Keeps Opening the Wrong Account? The Real Fix",
    },
    "former-it-provider-controls-microsoft-365": {
        "title": "Former IT Provider Controls Your Microsoft 365?",
        "desc": "A former IT company still holds the admin keys to your Microsoft 365? Three honest routes to take back control of your own tenant, with or without them.",
    },

    # ---- printers
    "printer-disappeared-after-windows-update": {
        "desc": "Printer gone from Windows 11 after an update? The calm fix order: restart the print spooler, re-add it, reinstall the driver, then roll back the update.",
    },
    "printer-says-wifi-password-incorrect": {
        "desc": "Printer rejecting a WiFi password you know is right? The real causes, 2.4GHz bands, WPA3, channel 13 and old firmware, and the fixes in the right order.",
    },
    "printer-wont-connect-to-bt-smart-hub": {
        "desc": "Wireless printer will not join your BT Smart Hub wifi? The honest fix order for Smart Hub 2 and 3: the 2.4GHz band trick, Smart Scan and WPS.",
    },
    "printer-wont-connect-after-moving-house": {
        "desc": "Just moved and your printer will not join the new WiFi? It still remembers the old network. How to reconnect HP, Epson, Canon or Brother printers.",
    },

    # ---- Windows / files / data
    "shared-folders-not-working-after-windows-11-24h2-update": {
        "title": "Shared Folders Not Working After Windows 11 24H2",
        "desc": "Shared folders stopped working after the Windows 11 24H2 update? It is the new SMB signing and guest-access security. The safe way to get back in.",
    },
    "data-recovery": {
        "title": "Data Recovery Bournemouth &amp; Poole | Hard Drives &amp; Laptops",
        "desc": "Data recovery in Bournemouth and Poole: deleted files, failed or clicking drives, dead laptops and SD cards. Honest odds and a clear quote before we start.",
    },
    "how-to-recover-deleted-files": {
        "desc": "Deleted something important by accident? Do not panic. There are several places to look, and acting quickly gives you the best chance of getting it back.",
    },
    "laptop-clicking-noise-wont-turn-on": {
        "desc": "A laptop making a clicking noise that will not turn on usually means a failing hard drive. Stop powering it on. Dorset data recovery on 01202 775566.",
    },
    "worth-repairing-old-laptop": {
        "desc": "Is it worth repairing a five-year-old laptop in the UK, or replacing it? An honest guide: the 50% rule, cheap SSD and RAM upgrades, and when to stop.",
    },
    "repair-or-replace-advisor": {
        "desc": "Repair or replace your computer? Answer four quick questions for an honest recommendation based on its age, the problem and any repair quote you have.",
    },
    "how-to-wipe-and-recycle-old-computer": {
        "title": "How to Safely Wipe &amp; Recycle an Old Computer (UK)",
        "desc": "How to safely wipe an old computer before selling or recycling it: Windows reset, why delete is not enough, SSD versus hard drive, and where to take it.",
    },
    "windows-accessibility-features-guide": {   # 12 Oct 2026: features by the names people search (Bing), read aloud + Sticky Keys added
        "desc": "Free in Windows 10 and 11: bigger text and pointer, Magnifier, voice typing, read aloud, live captions and Sticky Keys, with steps to switch them on.",
    },
    "windows-10-esu-free-enrolment-help": {
        "desc": "Windows 10 ESU free enrolment help. What consumer Extended Security Updates are, and the three ways to enrol, including free via a Microsoft account.",
    },

    # ---- accounts software
    "basic-paye-tools-could-not-access-the-database": {
        "desc": "Basic PAYE Tools could not access the database, right before payroll? Fix it safely without losing your RTI data, or get same-day remote help.",
    },
    "sage-50-multi-user-cannot-connect": {
        "title": "Sage 50 Multi-User Cannot Connect to Shared Data",
    },

    # ---- email migrations
    "move-virgin-media-email-to-gmail": {
        # 29 Sep 2026 launch: the move is free with 365 PC Manager v30; the GBP 60 done-for-you stays
        # 23 Nov 2026 (Search Console, 3 months): searchers say "TRANSFER" (transfer virgin media email to gmail 427 impressions,
        # how to transfer... 303 + 312, ...blueyonder 146 + 75) at position 7-8; the title said "Move"
        "title": "How to Transfer Virgin Media Email to Gmail, Free",
        "desc": "Transfer Virgin Media, blueyonder or ntlworld email to Gmail free, every folder kept: our add-on copies it in Chrome, our app puts it in Gmail. Or we do it.",
    },
    "virgin-media-email-moving-to-junara": {
        # 29 Sep 2026 (Search Console, 24 h): "junara email cost" and its variants are the biggest query group on this
        # page (~200 impressions a day at position ~9, almost no clicks). Lead with the cost; the H1 stays.
        "title": "Junara Email Cost for Virgin Media: Deadline &amp; Free Move",
        # 23 Nov 2026: with the prices users reported to MoneySavingExpert (attributed on the page)
        "desc": "Junara: 12 months free if you still have Virgin (plus 99p), then paid per mailbox - users report £59 to £99 a year. Your deadline, or move to Gmail free.",
    },
    "move-plusnet-email-to-gmail": {
        "desc": "Plusnet is closing its email service and moving mailboxes to Greenby. How to move your Plusnet email and years of messages to Gmail before you lose them.",
    },

    # ---- security / scams
    "ive-been-scammed-what-to-do": {
        "title": "I've Been Scammed: What To Do Right Now (UK Steps)",
    },
    "smishing-and-vishing": {
        "title": "Smishing &amp; Vishing: What They Are, How to Stay Safe",
    },
    "online-safety": {
        "title": "Online Safety Hub: Stay Safe Online, in Plain English",
        "desc": "Staying safe online, made simple. Learn the common threats, test yourself, and pick up easy habits that keep you and your family safe.",
    },
    "be-ready-digital-checklist": {"desc": "The government's Be Ready campaign asks homes to cope for 3 days without services. The tech side: phones, internet, power cuts, backups and cyber attacks."},   # 18 Nov 2026
    "cyber-threats": {
        "desc": "Cyber attacks in the UK, explained: what a cyber attack is, the latest attacks, how AI is changing them, and the eight steps that keep you safe.",   # 18 Nov 2026: hub rebuilt as "cyber attacks in the UK"
    },
    "how-to-choose-antivirus": {
        "desc": "A plain-English guide to choosing antivirus and online protection: what good security really includes, free versus paid, and whether you need a VPN.",
    },
    "password-strength-checker": {
        "desc": "Free, private password strength checker and three-word passphrase generator. Test how strong your password is, all in your browser. Nothing is sent.",
    },
    "emergency-it-help": {
        "desc": "Something gone wrong? Start here. Quick-action help for IT emergencies: scams, hacked accounts, lost phones, ransomware, viruses and dead computers.",
    },

    # ---- business / plans
    "what-to-do-when-an-employee-leaves": {
        "title": "What to Do When an Employee Leaves Your Business",
        "desc": "When someone leaves, their access does not disappear on its own. A simple offboarding checklist to keep your business secure, in the order to do it.",
    },
    "how-onboarding-works": {
        "title": "How Onboarding Works: Your First Few Weeks With Us",
        "desc": "What happens when you become a 365 Techies customer, from your first hello to settling into the six-weekly rhythm of planned visits.",
    },
    "it-support-for-gyms-fitness": {
        "desc": "IT support for gyms, fitness studios and leisure centres across Dorset. Keeping membership and booking software, door access and card payments running.",
    },
    "it-support-for-hotels-holiday-lets": {
        "desc": "IT support for hotels, bed and breakfasts, guest houses and holiday lets across Dorset and the New Forest. Booking systems, guest Wi-Fi, card payments.",
    },
    "it-support-for-estate-agents": {
        "desc": "IT support for estate and letting agents. Keeping property portals, CRM, email, mobile working and branch networks running so you never miss a lead.",
    },
    "server-network-support": {
        "desc": "Design, setup and support for business servers, NAS storage and networks. Wired and wireless networking, shared files and secure remote access, in Dorset.",
    },
    "mobile-tablet-support": {
        "desc": "Help with Android phones and tablets, Samsung and Windows devices: email setup, syncing, backups, security and app problems, across Bournemouth and Dorset.",
    },
    "plain-english": {
        "desc": "The most common IT terms and services explained in plain English: backups, online security, Microsoft 365, remote support and monthly support plans.",
    },
    "cost-calculator": {
        "desc": "Work out your monthly IT support cost in seconds. A live calculator for home and business: set the number of people and computers, and Microsoft 365 licences.",
    },
    "coverage-checker": {
        "desc": "Do we cover your area? Enter your postcode and instantly see whether 365 Techies offers on-site IT support near you across Dorset and the New Forest.",
    },
    "pc-benchmark": {
        # 12 Oct 2026: "pc benchmark" is 11.9K Bing searches in 3 months (US 5.1K, UK 1.3K) and the page earned
        # 3 Google impressions for it - the title said "Test My Computer Speed". Lead with the head term and
        # keep the speed-test words, which are what clicks today ("pc speed test" 22 clicks @ 8.4).
        "title": "PC Benchmark &amp; Computer Speed Test, Free Online",
        "desc": "Free PC benchmark and speed test. Six real tests of your processor, memory, graphics and storage, in your browser, scored out of 100. Nothing to install.",
    },
    "is-it-down": {
        # 5 Sep 2026: the page is a SERVICE status checker (WhatsApp, M365, Gmail, PlayStation) and its H1 says
        # "Is it down, or is it just you?" - but the title said "Is My Broadband Down", mis-describing the page and
        # colliding with /broadband-down/. The queries that click are "is it down or just me" (162 imps @ 8.5) and
        # "down or just me" (50 @ 6.6). Align the title with the H1 and the queries. Not a head-term fix: those
        # were falsified 5 Sep (password generator 835 imps @ 4.1 = 0 clicks); this page already converts.
        "title": "Is It Down or Just Me? Live Status for 30+ Services",
        "desc": "Is it down, or is it just you? Live status for 30+ big services including WhatsApp, Microsoft 365, Gmail and PlayStation, plus a check of your own line.",
    },
    "custom-pc-builder": {
        # 16 Nov 2026 (GSC 28 days): "budget pc build" 564 impressions at position 7.7, 0 clicks, under the title "How to
        # Split a PC Build Budget", which reads like an essay, not the planner it is. The page is unchanged.
        "title": "Budget PC Build Planner: Where to Spend Your Money",
        "desc": "Planning a budget PC build? Set your budget and use, gaming, creative, office or CAD, and see an experienced builder's split of where the money should go.",
    },

    # ---- broadband / WiFi
    "computer-asking-for-bitlocker-recovery-key": {
        # 16 Nov 2026 (GSC 28 days): "bitlocker recovery key" 777 impressions at position 8.5, 2 clicks. The searcher wants
        # to find the key, and the page already sends them to Microsoft's own page for it; the title only described the
        # symptom ("Computer Asking for a BitLocker Recovery Key? What to Do").
        "title": "BitLocker Recovery Key: Where to Find Yours, Step by Step",
        "desc": "Computer asking for a BitLocker recovery key? Where to find yours in your Microsoft account, what to try if it is not there, and what not to do.",
    },
    "how-to-choose-broadband": {
        "desc": "A plain-English guide to choosing broadband: FTTP full fibre, FTTC, 4G/5G and Starlink explained, and how much speed you really need at home.",
    },
    "broadband-help": {
        "title": "Broadband Setup &amp; Help in Bournemouth &amp; Dorset",
        "desc": "Broadband setup and help in Bournemouth, Poole and Dorset. New line setup, switching providers, FTTP upgrades, no-internet fixes and dealing with your ISP.",
    },
    "wifi-uk-buildings-heat": {
        "title": "Why UK Houses Kill WiFi: Walls, Insulation &amp; Heat",
        "desc": "Measured signal loss through brick, concrete and low-E glass, what foil-backed insulation really does to WiFi, and how many nodes UK housing needs.",
    },
    "business-access-point-end-of-life": {
        "title": "Access Point End-of-Support Dates: When to Replace",
    },
    "access-points-dropping-off-controller": {
        "title": "Access Points Keep Dropping Off the Controller",
        "desc": "Access points going offline and coming back is usually not a Wi-Fi fault. An ordered diagnostic method for controller-managed estates: power, cabling, PoE.",
    },
    "cisco-access-point-wont-join-controller": {
        "title": "Cisco Access Point Won't Join Controller? Check the Date",
        "desc": "A Cisco access point that worked yesterday and refuses today is often a ten-year certificate expiring, not a hardware failure. How to prove it and fix it.",
    },

    # ---- Victron / dashboards
    "customise-victron-vrm-dashboard": {
        "desc": "The stock VRM main dashboard layout is fixed. Exactly what you can and cannot customise, the Advanced tab limits, and two real routes to a custom screen.",
    },
    "victron-vrm-api-dashboard": {
        "desc": "A worked example of building a custom dashboard on the Victron VRM API: the endpoints that matter, polling versus MQTT, hosting, and the real upkeep.",
    },
    "cerbo-gx-mqtt-dashboard": {
        "desc": "How to turn a Cerbo GX MQTT feed into an always-on dashboard: local Venus OS broker versus the VRM cloud broker, keepalive, TLS, and why REST falls short.",
    },
    "victron-vrm-tv-kiosk-display": {
        "desc": "Put live Victron VRM data on a wall TV, showroom screen or kiosk. The honest DIY Raspberry Pi route and its limits, plus our built and hosted alternative.",
    },
    "victron-gps-tracking": {
        "title": "Victron GPS Tracking: VRM Maps, Geofence &amp; Routes",
        "desc": "Victron GPS tracking explained: three ways to add GPS to a GX device, VRM's free fleet map and geofence, honest update rates, and custom route dashboards.",
    },
    "embed-victron-vrm-on-website": {
        "desc": "How to embed a Victron VRM dashboard on your website with the built-in share iframe, its real limits, and a live custom alternative you can click through.",
    },
    "lithium-battery-installs-dorset": {
        "desc": "Lithium LiFePO4 battery and power upgrades for boats and off-grid buildings across Dorset. Victron battery banks, solar and DC-DC charging, installed.",
    },
    "unitree-robots": {
        "desc": "As a Scan partner, 365 Techies supplies, sets up and supports the full Unitree range: agile quadruped robot dogs (Go2, B2, A2) and humanoid robots.",
    },

    # ---- SimplyBook engineering write-ups
    "simplybook-custom-booking-page": {
        "desc": "How to replace the SimplyBook.me widget with your own booking page: the server-side proxy pattern that keeps credentials private, and the API calls needed.",
    },
    "simplybook-custom-email-notifications": {
        "desc": "How to replace SimplyBook.me customer emails with your own: why templates are admin-only, the safe parallel-run switch-off order, and the sender bug.",
    },
    "simplybook-callback-url-not-working": {
        "title": "SimplyBook Callback URL Not Working? The Real Setup",
        "desc": "SimplyBook.me callback URL not working? What it actually POSTs, how to authenticate an unsigned webhook, and why the field silently empties itself.",
    },
    "simplybook-integration-traps": {
        "title": "Six SimplyBook Traps That Bite You in Production",
        "desc": "Six SimplyBook.me integration traps found on a live system: recurring services booking a whole series, iCal files with no timezone, empty callback URLs.",
    },

    # ---- web
    "web-designer-disappeared": {
        "title": "Web Designer Disappeared? How to Get Your Website Back",
        "desc": "Ghosted by your web designer, or has the firm gone bust? A calm, step-by-step UK guide to recovering your domain, hosting, email and website.",
    },
    "website-speed-local-seo": {
        "title": "Does Website Speed Affect Local SEO? The Honest Answer",
        "desc": "Does website speed affect local search rankings? What Google actually says about relevance, distance and prominence, and where speed really matters.",
    },

    # ---- courses / older beginners
    "setting-up-a-computer-for-an-older-relative": {
        "title": "Setting Up a Computer or Tablet for an Older Relative",
        "desc": "How to set up a computer or tablet for an older relative: choosing a simple device, making it easy to see and use, and keeping it safe from scams.",
    },
    "smart-tv-streaming-setup-help": {
        "title": "Smart TV &amp; Streaming Setup Help for the Elderly",
    },
    "ai-for-beginners-course": {
        "desc": "Learn what AI chatbots like ChatGPT really are, what they do brilliantly, and what never to tell them. Free, senior-paced lessons with printable notes.",
    },
    "nhs-app-course": {
        "title": "The NHS App, Gently: A Free Course for Beginners",
    },
    "online-shopping-safely-course": {
        "title": "Free Online Shopping Safety Course for Over-60s",
    },

    # ================================================================
    # STRIKING DISTANCE: position 11-20 with real impressions. Same fix,
    # applied before these pages arrive on page one rather than after -
    # 27 pages carrying 1,074 impressions and 4 clicks between them.
    # ================================================================
    "malwarebytes-premium": {
        "title": "Malwarebytes Premium with VPN | Official Partner",
        "desc": "365 Techies is a Malwarebytes Partner. We set up and manage Malwarebytes Premium with VPN for homes and businesses across Dorset, and support it after.",
    },
    "new-outlook-wont-open": {
        "desc": "New Outlook will not open on Windows 11 and nothing happens when you click it? Rename the Olk and OneAuth cache folders. The safe fix, step by step.",
    },
    "outlook-search-not-returning-all-results": {
        "desc": "Classic Outlook search missing results or capped at 250? Set the scope to All Mailboxes, finish indexing, untick the results limit, include deleted items.",
    },
    "cloud-hosted-desktops": {
        "title": "Cloud &amp; Hosted Desktops Dorset | Work Anywhere",
        "desc": "Cloud and hosted desktops for small businesses across Bournemouth, Poole and Dorset. Windows 365 and Azure Virtual Desktop, set up and managed for you.",
    },
    "cybersecurity-support": {
        "title": "Cyber Security Bournemouth, Poole &amp; Dorset | Small Business",
        "desc": "Cyber security for small businesses in Bournemouth, Poole and Dorset, with prices on the page: antivirus, email filtering, staff training and passwords.",
    },
    "how-to-go-back-to-classic-outlook": {
        "desc": "Want to go back to classic Outlook from new Outlook? Turn off the toggle in the top-right corner. If it is missing, use the Help tab or the Start menu.",
    },
    "outlook-cant-add-account-new-outlook": {
        "desc": "New Outlook will not add your Gmail, Yahoo or IMAP account? The plain-English fix: enable IMAP, use an app password, and check your work policies.",
    },
    "i-think-ive-been-hacked": {
        "title": "I Think I've Been Hacked: How To Take Back Control",
        "desc": "Think you have been hacked? A calm, step-by-step recovery guide: secure your email first, reset key passwords, revoke unknown sign-ins, then scan.",
    },
    "dell-docking-station-not-working": {
        "title": "Dell Docking Station Not Working? WD19 &amp; WD22 Fixes",
        "desc": "Dell WD19 or WD22 dock not working? Step-by-step fixes for no power, a laptop that will not charge, and monitors not detected. Most faults are fixable.",
    },
    "email-security-checker": {
        "title": "Can Someone Spoof My Email? Free Domain Check",
        "desc": "Free check: can a scammer send email that looks like it's from you? Test your domain's SPF, DKIM and DMARC in seconds, with plain-English fixes.",
    },
    "outlook-modern-authentication-not-working": {
        "desc": "Classic Outlook keeps asking for a password because basic authentication has been retired. Update Office for OAuth 2.0 and clear cached credentials.",
    },
    "website-hacked-what-to-do": {
        "title": "Website Hacked? A Calm First-Hour Checklist (UK)",
        "desc": "Website hacked? A calm first-hour checklist for UK small businesses: take it offline, change every password, assess your ICO duty, then decide honestly.",
    },
    "365-ai-os": {
        "desc": "The 365 AI OS is a real, browser-based desktop with a built-in agentic AI assistant. Sign in to your own profile, take notes, and let the AI do the work.",
    },
    "outlook-needs-to-repair-your-profile": {
        "desc": "Outlook needs to repair your profile, or the information store could not be opened? The reliable fix is a clean new mail profile. How to do it safely.",
    },
    "outlook-running-slow": {
        "desc": "Classic Outlook slow to open, laggy or hogging memory? The real fix: trim add-ins, shrink the OST, empty bulky folders, then repair Office. In order.",
    },
    "broadband-down": {
        "desc": "A calm, ordered checklist for when your business broadband goes down. How to tell whether it is your kit or the line, and what to say when you report it.",
    },
    "slow-wordpress-site-fix-or-rebuild": {
        "title": "Slow WordPress Site: Fix or Rebuild? An Honest Guide",
        "desc": "Slow WordPress site even with caching? A 20-minute triage, the cheap fixes that genuinely work, and an honest test for when a rebuild beats a plugin.",
    },
    "it-support-for-digital-nomads": {
        "desc": "Work from anywhere, supported from everywhere. Reliable remote IT support for digital nomads and location-independent workers, on UK time or yours.",
    },
    "heatwave-tech-guide": {
        "desc": "The friendly heatwave survival guide for your tech. How hot is too hot, keeping laptops, phones, PCs, routers and servers safe, and the warning signs.",
    },
    "emergency-internet": {
        "desc": "Broadband down? We bring fast internet to you, delivered from our solar-powered off-grid van, over WiFi or wired straight into your business network.",
    },
    "it-support-uk-europe": {
        "title": "IT Support Across the UK &amp; Europe | Remote Help",
        "desc": "Remote IT support across the whole of the UK and Europe. Fast, secure online help and fully managed monthly plans for homes, remote teams and businesses.",
    },
    "website-held-hostage": {
        "title": "Website Held Hostage by Your Web Designer? What To Do",
    },
    "it-support-for-churches-faith": {
        "desc": "Friendly, affordable IT support for churches, faith groups and community organisations across Dorset. Keeping your AV, livestreaming and member data safe.",
    },
    "refer-a-friend": {
        "title": "Refer a Friend: Their First Service Free, a Month Free",
        "desc": "Refer a friend to 365 Techies. Their first Computer Service and Health Check is free, and you get a month free on your own support plan. No limit.",
    },
    "outlook-can-send-but-not-receive": {
        "desc": "Outlook can send but not receive email? That is the incoming side or a filter. Check the incoming server and port, Work Offline, Junk, Focused and rules.",
    },
    "lost-or-stolen-laptop-what-to-do": {
        "title": "Lost or Stolen Laptop? Do These Things Now (UK Guide)",
        "desc": "Lost or stolen laptop? Step-by-step UK help: lock it with Find my device, change your key passwords, and report it to the police for a crime reference.",
    },
    "simplybook-integration": {
        "title": "Custom SimplyBook.me Integration: Your Booking, Your Brand",
    },

    # ================================================================
    # COMMERCIAL PAGES. Found by the build-time snippet guard, not by GSC -
    # these earn fewer impressions than the pages above but they are the ones
    # that convert, so a snippet that stops mid-sentence costs a customer
    # rather than a pageview. Prices here are the real published per-PC
    # GoCardless figures only: home 18.25, business from 24.38, MS365 4.85 (home only).
    # Never a rounded guess, never VAT-inclusive - the firm is not VAT
    # registered. See the pricing-truth note before touching a number.
    # ================================================================
    "alienware-dell-g-series-repair-bournemouth": {
        "title": "Alienware &amp; Dell G-Series Repair, Free Dorset Collection",
        "desc": "Alienware and Dell G15/G16 repair with free collection across Bournemouth, Poole and Dorset. Overheating, screens, batteries and upgrades, done honestly.",
    },
    "backup-support": {
        # 5 Sep 2026: this page had ZERO search impressions in 28 days despite ~709 inbound
        # links - Google associated it with nothing. Not a CTR play (head-term title fixes
        # were falsified the same day); a RELEVANCE title naming what the page covers.
        "title": "Backup Support: OneDrive, Cloud &amp; Local Backups Set Up",
        "desc": "Automatic, verified backup and rapid data recovery for homes and businesses across Dorset. Photos, documents, whole computers and Microsoft 365 protected.",
    },
    "book-a-collection": {
        "desc": "Book a computer or laptop collection with 365 Techies in Bournemouth, Poole and Dorset. We collect, diagnose, repair and return it. Collection is free.",
    },
    "break-fix-vs-monthly-vs-in-house-it-support": {
        "desc": "Pay per problem, take a monthly plan, or hire someone in-house? A plain-English comparison of the three ways to get IT support, and who each one suits.",
    },
    "business-broadband-connectivity": {
        "desc": "Business broadband and connectivity across Bournemouth, Poole and Dorset. Full-fibre, leased lines and automatic failover, arranged, set up and managed.",
    },
    "business-continuity-internet": {
        "desc": "Build a written broadband emergency procedure before you need it: impact analysis, objective trigger points, named roles and an escalation ladder.",
    },
    "business-email-compromise": {
        "title": "Business Email Compromise: What It Is, How to Stay Safe",
        "desc": "What is business email compromise? A plain-English guide for small businesses: how invoice and CEO-fraud scams work, and the warning signs to teach staff.",
    },
    "business-hacked-emergency-help": {
        "desc": "Hacked, hit by ransomware or had money diverted? 365 Techies give Dorset businesses same-day emergency help to contain it, recover, and close the hole.",
    },
    # GSC 13 Sep 2026: "it support plans" at 4.5 for 46 impressions, "business it
    # support poole" at 11.2 - zero clicks between them. Jobs pass, round 1: the
    # snippet says what a small business gets, the real from-price, no lock-in and
    # the number to ring. The price is the page's own plan-card figure.
    "business-it-support-plans": {
        "title": "Business IT Support Plans | From £24.38, No Lock-In",
        "desc": "Small business IT support from £24.38 a month per computer, no lock-in. Remote help anywhere in the UK, visits across Dorset. Call 01202 775566.",
    },
    "business-wifi-installation": {
        "desc": "What business WiFi installation actually costs in Dorset, and what a proper job includes: VLANs, fast roaming, captive portals, licence traps and PoE.",
    },
    "choosing-it-support": {
        "desc": "A free buyer's guide: 10 questions to ask before choosing an IT support company in Dorset, covering contracts, response times and who helps you.",
    },
    "dell-monitor-dock-support-dorset": {
        "title": "Dell Monitor &amp; Docking Station Support, Dorset",
        "desc": "Dell monitor showing no signal, or a dock not detecting your screens? Honest diagnosis, multi-monitor and dock setup across Bournemouth and Poole.",
    },
    "dell-xps-repair-bournemouth": {
        "title": "Dell XPS Repair in Bournemouth, Poole &amp; Dorset",
        "desc": "Independent Dell XPS repair across Bournemouth, Poole and Dorset. Swollen batteries, overheating, coil whine, screens and SSD upgrades, priced honestly.",
    },
    "disaster-recovery": {
        "desc": "What a business continuity plan is, what to put in it, and a free printable template for small businesses. Plus tested backups and disaster recovery.",   # 18 Nov 2026: rebuilt around the business continuity plan + template
    },
    "downtime-cost-calculator": {
        "desc": "What could IT downtime be costing your business? Answer four quick questions for a friendly estimate based on your own numbers, not an industry average.",
    },
    "email-support": {
        # 5 Sep 2026: this page had ZERO search impressions in 28 days despite ~709 inbound
        # links - Google associated it with nothing. Not a CTR play (head-term title fixes
        # were falsified the same day); a RELEVANCE title naming what the page covers.
        "title": "Email Support: Outlook, BT, Sky, TalkTalk &amp; Virgin Media",
        "desc": "Email won't send or arrive? We fix Outlook, BT, Sky, TalkTalk, Virgin Media and Microsoft 365 email remotely, anywhere in the UK, usually for £60.",
    },
    "event-wifi-dorset": {
        "desc": "Internet for events, live streams and content production anywhere in Dorset, delivered from a solar-powered off-grid van that needs no mains power.",
    },
    "family-it-support": {
        "desc": "Monthly support for households with several computers, tablets, printers and email accounts. One friendly plan that keeps the whole family working.",
    },
    "google-workspace-support": {
        "desc": "Setup, migration and support for Google Workspace. Gmail, Drive, Docs and Meet set up properly, secured and working smoothly for your home or business.",
    },
    "home-network-setup": {
        "desc": "Home network setup in Bournemouth, Christchurch, Poole and Dorset. We configure your router, connect every device and secure the lot, on site or remotely.",
    },
    "independent-it-support": {
        "desc": "An honest comparison of local independent IT support against big-box repair desks and DIY remote tools: who actually helps you, speed, and repair honesty.",
    },
    "mesh-wifi-setup-guide": {
        "title": "Mesh WiFi Setup Guide UK: Step by Step, ISP by ISP",
        "desc": "How to set up mesh WiFi properly in a UK home: router placement, AP versus bridge mode on BT, Sky and Virgin, wired backhaul, and choosing channels.",
    },
    "mesh-wifi-systems-uk": {
        "title": "Mesh WiFi UK: Honest Buying Guide &amp; Comparison",
        "desc": "Which mesh WiFi system actually suits a UK home? Real models with dated UK prices, honest coverage figures, and ISP mesh compared with buying your own.",
    },
    "new-computer-setup": {
        "desc": "We set up your new computer or laptop properly: files, email and settings transferred, software installed, and security and backups in place from day one.",
    },
    "password-manager-setup": {
        "desc": "Password manager setup for homes and small businesses across Bournemouth, Poole and Dorset. We install the vault, import your logins and show you how.",
    },
    "pay": {
        "desc": "Paying 365 Techies is simple and safe. The price is always agreed before work starts, and you never need an account or an app to settle up.",
    },
    "pricing": {
        # 5 Sep 2026: position 57.8 on 393 impressions, titled just "Pricing". The real
        # price in the title is the honest signal for a pricing page; the body already states it.
        "title": "IT Support Pricing: From &pound;18.25 a Month Per Computer",
        "desc": "Transparent monthly IT support: homes £18.25 per person, per computer (Microsoft 365 £4.85 per user), business from £24.38 per person, per computer. No call-out fee, ever.",
    },
    "pstn-switch-off-business": {
        "title": "PSTN Switch-Off: The Business Lines That Aren't Phones",
        "desc": "The UK analogue phone network switches off on 31 January 2027. The lines that catch businesses out are lifts, fire panels, alarms and card machines.",
    },
    "quick-quote": {
        "desc": "Get a free, no-obligation IT support quote in under a minute. Tell us about your home or business setup and we will reply with real numbers.",
    },
    "quickbooks-sage-running-slow": {
        "desc": "QuickBooks or Sage 50 running slow, freezing or dropping over your office network? We diagnose and fix the real cause for Dorset businesses, same day.",
    },
    "ransomware-recovery": {
        "desc": "Ransomware recovery for homes and small businesses across Bournemouth, Poole and Dorset. Do not pay the ransom. We contain it, then restore from backup.",
    },
    "remote-it-support": {
        "desc": "Remote computer help anywhere in the UK, usually £60, agreed before we start. We connect securely, you watch on screen, and most jobs start in minutes.",
    },
    "rural-and-farm-wifi-dorset": {
        "desc": "Wi-Fi and internet for farms, glamping sites, holiday lets and rural businesses across Dorset. Site surveys, long-range outdoor Wi-Fi, Starlink and 4G/5G.",
    },
    "security-awareness-training": {
        "desc": "Friendly security awareness training, phishing simulation and dark-web monitoring for small businesses in Bournemouth, Poole and Dorset. Staff, not slides.",
    },
    "server-down-emergency-support": {
        "desc": "Business server down, crashed or will not boot in Dorset? We get local businesses back up the same day: remote triage first, then on site.",
    },
    "service-level-agreement": {
        "desc": "The 365 Techies Service Level Agreement: support hours, priority levels, target response and resolution times, availability and how escalation works.",
    },
    "services": {
        "desc": "Everything 365 Techies provides: monthly IT support for homes and businesses, Microsoft 365, cyber security, computer repairs and off-grid Victron energy.",
    },
    "simplybook-addclient-value-is-required-error": {
        "title": "SimplyBook addClient: Value Is Required Error, Solved",
        "desc": "SimplyBook.me addClient failing with Value is required and cannot be empty? The -32070 error payload names the missing custom client field. How to read it.",
    },
    "slow-computer-repair": {
        "desc": "Slow computer repair in Bournemouth, Poole and Dorset. We diagnose why your PC or laptop is slow and fix it: SSD upgrades, malware, startup bloat.",
    },
    "small-business-it-support": {
        "desc": "Your small business IT looked after from £24.38 a month per computer: Microsoft 365, security, backups and staff support, anywhere in the UK. No lock-in.",
    },
    "static-site-vs-wordpress-small-business": {
        "title": "Static Site vs WordPress for Small Business",
        "desc": "Static site or WordPress for your small business? An honest comparison from a Dorset firm that ran WordPress for years, then rebuilt its own site static.",
    },
    "victron-installer-dorset": {
        "desc": "Victron installer covering Dorset. Design, supply, installation and remote monitoring of off-grid and backup power for homes, businesses, vans and boats.",
    },
    "voip-business-phones": {
        "desc": "Modern business phone systems powered by Voipfone. Clear UK calls over the internet, lower bills, work-from-anywhere numbers and smart call handling.",
    },
    "website-maintenance-cost-uk": {
        "title": "Website Maintenance Cost UK 2026: What Should You Pay?",
        "desc": "What should website maintenance actually cost in the UK? Verified 2026 market rates, what a legitimate plan includes, and the red flags to walk away from.",
    },
    "why-monthly-it-support-beats-per-repair": {
        "desc": "Paying per repair feels cheaper, until something breaks at the worst possible moment. Why a monthly IT support plan usually works out better value.",
    },
    "wifi-signal-test": {
        "title": "WiFi Signal Test: Room-by-Room Survey &amp; Best Spot",
        "desc": "Free room-by-room WiFi survey for homes, businesses and life on the move. A live signal game, a real speed test in every room, and star-rated results.",
    },
    "wifi-troubleshooting": {
        "desc": "Symptom-by-symptom WiFi troubleshooting for UK homes and small offices: slow WiFi, drop-outs at the same time daily, and WiFi calling that fails.",
    },
    "windows-11-support": {
        "desc": "Help with Windows 11 upgrades, compatibility checks, updates, slow performance and new PC setup. Remotely anywhere in the UK, or in person in Dorset.",
    },
    "windows-11-upgrade-service": {
        "title": "Windows 11 Upgrade Service, &pound;60: Done Remotely, UK-Wide",
        "desc": "Windows 11 upgrade for a fixed £60, done remotely across the UK. From Windows 10, 8.1, 8 or 7, even on older PCs. Files backed up first, no fix, no fee.",
    },
    "windows-reinstall": {
        "title": "Reinstall Windows 11 or 10: Done for You Remotely, &pound;60",
        "desc": "We reinstall Windows 11 or 10 for a fixed £60, remotely, anywhere in the UK. Your files are backed up first, then your programs and email are put back.",
    },
    "your-first-6-weekly-service": {
        "desc": "A step-by-step walkthrough of what your first 6-weekly computer service actually feels like, from the friendly call beforehand to the report afterwards.",
    },

    # ================================================================
    # TITLE-ONLY: every remaining page whose <title> exceeded 60 characters,
    # so Google was cutting it off mid-phrase. Most were only a few characters
    # over and the fix is dropping "| 365 Techies" - Google appends the site
    # name itself, so those 13 characters were buying nothing and costing the
    # end of the headline.
    # ================================================================
    "dell-inspiron-repair-bournemouth": {
        "title": "Dell Inspiron Repair &amp; Upgrades, Bournemouth &amp; Dorset",
    },
    "dell-vostro-repair-support-dorset": {
        "title": "Dell Vostro Repair &amp; Small Business Support, Dorset",
    },
    "dell-killer-wifi-problems": {
        "title": "Dell Wi-Fi Keeps Dropping? Killer AX1650 Problems Fixed",
    },
    "firewall-licence-expired-what-happens": {
        "title": "What Happens When Your Firewall Licence Expires, By Vendor",
        # Title-only entry left the description still being amputated by
        # _meta_desc at position 6.2. An override must set BOTH keys to fix a cut.
        "desc": "SonicWall, Fortinet, WatchGuard, Sophos and Cisco Meraki behave differently when a firewall licence lapses. What stops, what keeps working, by vendor.",
    },
    "stop-using-onedrive-without-losing-files": {
        "title": "How to Stop Using OneDrive Without Losing Files",
    },
    "how-we-rebuilt-our-website": {
        "title": "WordPress to Static Site: How We Rebuilt Our Website",
    },
    "websites-for-builders-tradesmen": {
        "title": "Websites for Builders &amp; Trades in Bournemouth &amp; Dorset",
    },
    "business-wifi-health-check-dorset": {
        "title": "Business Wi-Fi Health Check, Bournemouth &amp; Dorset",
    },
    "screen-upside-down-or-sideways": {   # 4 Nov 2026: GSC 28 days 6,794 imps, 5 clicks at pos 7.9; nearly every query is "how to turn / flip screen upside down" (on purpose), which the old "Rotate It Back" title never offered; page gained the on-purpose section the same day
        "title": "How to Turn Your Screen Upside Down, and Back, in Windows",
        "desc": "Turn a Windows screen upside down or sideways on purpose, or put it back the right way up: Display orientation, the Ctrl + Alt + arrow shortcut, and more.",
    },
    "onedrive-taking-up-space": {
        "title": "OneDrive Taking Up Space on Your PC? Free It Up Safely",
        "desc": "OneDrive filling your hard drive? Right-click, Free up space: files stay in OneDrive but leave the PC. Then set Files On-Demand and Storage Sense.",
    },
    "download-classic-outlook": {   # 4 Nov 2026: Bing 30 days 43.8K imps, 46 clicks (0.1%) at pos 6.8, mostly "outlook classic" (29.4K) and "outlook classic download"; the old "Classic Outlook Missing?" title answered a question those searchers never asked
        "title": "Outlook Classic Download: Microsoft's Own Link, Step by Step",
        "desc": "Download Outlook (classic) from the official Microsoft page, free with Microsoft 365 or Office. Why new PCs lack it, and the Store trap to avoid.",
    },
    "onedrive-full-cant-send-email": {
        "title": "OneDrive Full and Can't Send Email? The Fix, Step by Step",
    },
    "office-moves-it-relocation": {
        "title": "Office Moves &amp; IT Relocation Dorset | Minimal Downtime",
    },
    "off-grid-internet": {
        "title": "Off-Grid Internet UK: No Power, No Signal, No Problem",
        "desc": "Internet where there is no mains power and no mobile signal, delivered from a genuinely off-grid solar and lithium powered van. Plus what it cannot do.",
    },
    "how-we-price": {
        "title": "How We Price IT Support (and Why Cheapest Isn't Best)",
    },
    "business-it-consultancy": {
        "title": "IT Consultancy Dorset | Virtual IT Manager for Small Firms",
        "desc": "IT consultancy for small businesses in Bournemouth, Poole and across Dorset: a plain-English IT plan and a virtual IT manager. Free IT review to start.",
    },
    "lost-or-stolen-phone-what-to-do": {
        "title": "Lost or Stolen Phone? Do These Things Now (UK Guide)",
    },
    "it-jargon-buster/megabytes-and-gigabytes": {
        "title": "Megabytes and Gigabytes Explained in Plain English",
    },
    "starlink-internet": {
        "title": "Starlink Satellite Internet: Residential &amp; Roaming",
        "desc": "Fast internet anywhere, including rural not-spots. We help you pick the right Starlink plan for how you actually use it, install the dish and support it.",
    },
    "ruckus-access-point-end-of-life": {
        "title": "RUCKUS Access Point End-of-Life Dates: R310 to R770",
        "desc": "End-of-sale and end-of-support dates for RUCKUS R310 to R770, checked against the vendor's own table, plus the three things people get wrong about them.",
    },
    "windows-10-end-of-life": {
        "title": "Windows 10 End of Life (Oct 2025): What to Do Next",
        "desc": "Free Windows 10 security updates ended on 14 October 2025. What that means for your PC, Extended Security Updates to October 2027, and three ways forward.",
    },
    "remote-access": {
        "title": "Remote Access: Work From Anywhere on Your Own PC",
        "desc": "We set home and business users up to securely reach their own laptop or PC from anywhere with Splashtop Business. Fully encrypted and genuinely fast.",
    },
    "outgrown-wix-squarespace": {
        "title": "Outgrown Wix or Squarespace? An Honest Checklist",
        "desc": "Have you outgrown Wix or Squarespace? An honest checklist from a family-run Dorset firm, including when staying put is the right call after all.",
    },
    "dell-optiplex-guide": {
        "title": "Dell OptiPlex Guide: Ports, Monitors, UPS &amp; Care",
    },
    "threadripper-workstations": {
        "title": "AMD Threadripper Workstations | Scan 3XS Partner",
        "desc": "As a Scan partner, 365 Techies supplies and supports high-end AMD Threadripper and Threadripper PRO workstations, custom-built by Scan's 3XS division.",
    },
    "refurbished-vs-new-laptop": {
        "title": "Refurbished vs New Laptop: Which Should You Buy?",
        "desc": "Refurbished or new? An honest comparison on price, reliability, warranty and the planet, from a Dorset firm that refurbishes business laptops for a living.",
    },
    "outlook-indexing-stuck": {
        "title": "Outlook Indexing Stuck or Freezes When Searching",
    },
    "microsoft-word-wont-open": {
        "title": "Microsoft Word Won't Open? The 5-Step Fix Ladder",
        "desc": "Word will not open, crashes or only starts in safe mode? A five-step fix ladder from the likeliest cause in 2026, a Windows update, down to a clean repair.",
    },
    "malware-and-viruses": {
        "title": "Malware &amp; Viruses: What They Are, How to Stay Safe",
    },
    "it-support-for-opticians": {
        "title": "IT Support for Opticians in Bournemouth &amp; Dorset",
    },
    "hard-drive-upgrade": {
        "title": "SSD &amp; Hard Drive Upgrade in Bournemouth &amp; Dorset",
    },
    "wifi-controller-end-of-life": {
        "title": "Wi-Fi Controller End of Life: The Real Deadline",
    },
    "outlook-data-file-cannot-be-accessed": {
        "title": "Outlook Data File Cannot Be Accessed: 0x8004010f",
    },
    "it-jargon-buster/operating-system": {
        "title": "Operating System Explained in Plain English",
    },
    # 27 Oct 2026: YouTube search brings "how to free up space on windows 11" (our channel's 5th search term), Bing UK
    # "disk cleanup" 11.8K and "free up disk space" 2.2K a quarter; the page already carries the 90-second film.
    "how-to-free-up-storage-space": {
        "title": "How to Free Up Space on Windows 11 (No Cleaner Apps)",
        "desc": "C drive full? Free up space with Windows 11's own tools: temporary files, cleanup recommendations, Storage Sense and Disk Clean-up. No cleaner apps.",
    },
    "dell-it-support-dorset": {
        "title": "Dell Support &amp; Repair, Dorset (Home &amp; Business)",
    },
    "areas-covered": {
        "title": "Areas Covered: IT Support Across Bournemouth &amp; Dorset",
        "desc": "Remote and on-site IT support across Bournemouth, Christchurch, Poole, Wimborne, Ferndown and the rest of Dorset, for homes and businesses alike.",
    },

    # ================================================================
    # LAST PASS: the highest-impression pages still carrying a cut description.
    # Most sit at position 20-85, so a better snippet earns little until they
    # rank - but /about/ alone had 1,077 impressions, and leaving the hub and
    # nav pages broken would be an odd place to stop.
    # ================================================================
    "about": {
        "desc": "365 Techies is a family-run Bournemouth IT support company established in 1995. Dell specialists, Microsoft partners, and the same two faces every visit.",
    },
    "computer-spec-checker": {
        # 5 Sep 2026: every clicking query says PC - "pc specs checker" 7 clicks @ 9.1, "pc spec checker",
        # "pc checker", "check my pc specs online" (~730 imps of PC-phrased intent) - and the page said
        # "computer" everywhere. Keeps "what are my specs" (clicks @ 9.4) and "check ... online" (53 imps).
        # Already the best-clicking tool on the site (80 clicks); rank is the constraint, not CTR.
        # 18 Oct 2026: Bing showed it 12,022 times in 3 months at pos 7.4 but only 0.98% clicked (Google 3.2% at the same
        # position); Bing's words are "my pc specs" (1,470 impressions, 4 clicks), "pc specs", "my computer specs". Keeps every
        # Google-earning phrase ("pc spec checker", "what are my specs", "check ... online") and adds "my PC specs".
        # 16 Nov 2026 (GSC 28 days): queries with "how to check" showed this page 11,249 times at position 7.2 for 24 clicks
        # (0.2%): "how to check my pc specs" 1,759 imps 1 click, "how to check pc specs" 1,594, "how to see my pc specs" 828,
        # "how to check my laptop specs" 708. The page already has the how-to section ("How to check your PC specs") and
        # the film; the title never said "how to". Keeps "PC spec checker", "my PC specs", "free" and "online"; "what are
        # my specs" (12 clicks) stays in the H1 and the description. Was: "PC Spec Checker: What Are My PC Specs? Check
        # Free Online". JUDGE ~7 Dec against 345 clicks a week; put the old title back if the page's total falls.
        # 19 Dec 2026: OLD TITLE BACK. Google 28 days to 17 Dec against the 28 before: 182 clicks against 1,074, impressions
        # 12.1K against 81.6K; "my pc specs" position 13.4 against 5.9, "pc specs checker" 17.9 against 6.6. The step down was
        # 16 -> 17 Nov, the day after the "How to Check My PC Specs" title; no other tool page has that step. Bing CTR fell
        # too (0.58% in 30 days against 0.98%). Do not lead this title with "how to" again.
        "title": "PC Spec Checker: What Are My PC Specs? Check Free Online",
        "desc": "See your PC specs in seconds, free with no download: operating system, graphics card, processor cores, memory, screen and battery, read live.",
    },
    "outlook-wont-open-in-safe-mode": {
        "desc": "If classic Outlook will not open even in safe mode, the fault is past add-ins. Run Office Quick then Online Repair, make a new profile, then scanpst.",
    },
    "home-cinema-entertainment": {
        "desc": "As a Richer Sounds Bournemouth partner, 365 Techies supplies, installs and supports home entertainment systems: 4K projectors and Dolby surround sound.",
    },
    "meet-the-team": {
        "desc": "Meet the team behind 365 Techies, a family-run IT support business in Bournemouth looking after Dorset homes and businesses with patience since 1995.",
    },
    # 10 Oct 2026: the Techies One Mail product page (techies_one_page.py) - its title/desc are also its llms.txt line.
    # 16 Oct 2026: the page became Techies One (Mail, Letters, Sums, Files); the Windows Mail replacement words stay in
    # front, because that is what this page is found for.
    # 18 Oct 2026 (0.22): Albums joined (photos, Picasa), so "Photos" goes in the title.
    "techies-one-mail": {
        # 18 Oct 2026 (Bing UK, 3 months: "outlook express" 1,433, "windows live mail" 960, "windows mail" 342; Google and Bing
        # both showed the page for none of them - seo-research/bing-vs-gsc-2026-10-18): name the two old programs people search
        "title": "Free Windows Live Mail &amp; Outlook Express Replacement",
        "desc": "Techies One, free for Windows 10 and 11: email that replaces Windows Live Mail, Outlook Express and Windows Mail, plus photo albums, letters and sums.",
    },
    "free-pc-health-check": {   # 11 Oct 2026: 1,723 impressions / 3 clicks in 28 days - say what it checks, drop the "must-have"
        # 30 Oct 2026: "computer health check(s)" 616 impressions / 3 months at position 32-34 and the page never said it
        "title": "Free Computer Health Check for Windows 10 &amp; 11 | 365 PC Manager",
        "desc": "Free computer health check for Windows 10 and 11: updates, drives, backup, Wi-Fi, start-up and scams in plain English. No sign-up, no fake errors.",
    },
    "it-support-for-home-workers": {
        "desc": "Reliable IT support for people working from home. Email, Microsoft 365, Teams, printers, Wi-Fi, security and backups, all kept working so you can stay put.",
    },
    "it-support-by-industry": {
        "desc": "Specialist IT support by industry across Bournemouth, Poole and Dorset: accountants, financial advisers, solicitors, dental, care homes and manufacturers.",
    },
    "outlook-stuck-on-loading-profile": {
        "desc": "Classic Outlook frozen on the Loading Profile splash screen? End the Office tasks, start in safe mode, disable add-ins, then run a Quick Repair.",
    },
    "outlook-signature-not-showing": {
        "desc": "Outlook signature not showing on new emails or replies? The fix for classic Outlook and for new Outlook on the web: set it as default for both, in HTML.",
    },
    "it-support-for-manufacturing": {
        "desc": "IT support for manufacturers, engineering firms and workshops across Dorset. Keeping design software, stock and order systems, and the shop floor running.",
    },
    "it-jargon-buster": {
        "title": "IT Jargon Buster: A Plain-English A-Z IT Glossary",
        "desc": "A plain-English A-Z IT glossary: clear, simple explanations of the terms that get used at you, from the cloud and VPN to ransomware, MFA and phishing.",
    },
    "off-grid-victron-energy": {
        "desc": "Off-grid and backup power built on Victron Energy. Design, supply, installation and remote monitoring of solar, battery storage and inverters.",
    },
    "accreditations": {
        "desc": "365 Techies accreditations and partners: Microsoft Partner and Office Specialists, Dell specialists, Malwarebytes Partner and Sustainable Dorset member.",
    },
    "cctv-smart-home": {
        "desc": "Smart security and smart living. CCTV cameras, video doorbells, smart lighting, heating and home automation, set up properly and secured against hackers.",
    },
    "it-support-for-charities-dorset": {
        "desc": "Affordable, caring IT support for charities and nonprofits in Dorset. Free and discounted Microsoft 365 nonprofit licences, plus Cyber Essentials help.",
    },
    "free-tools": {
        "title": "Free IT Tools, No Download: Run in Your Browser",
        "desc": "Free IT tools that run entirely in your browser. No download, no sign-up, nothing installed. Check your website, test broadband, and check a password.",
    },

    # ---- last ten at position 1-20. These sat under the >=10-impression filter
    # used to build the striking-distance list, so they were missed first time.
    "victron-system-builder": {
        "desc": "Free Victron system builder. Four questions gives you the complete build: lithium battery, solar, MPPT, inverter and monitoring, plus the exact cables.",
    },
    "onedrive-files-disappeared": {
        "desc": "OneDrive files or documents vanished on Windows 11? Do not panic, they are usually recoverable. Real, safe recovery steps plus same-day remote help.",
    },
    "it-support-for-retired-users": {
        "desc": "Friendly, patient computer help for retired people, anywhere in the UK: laptops, email, printers, online accounts, photos, video calls and scam checks.",
    },
    "cisco-aironet-end-of-life": {
        "desc": "End-of-sale, end-of-software-maintenance and last-date-of-support dates for Cisco Aironet access points, from Cisco's own bulletins, and what each means.",
    },
    "case-study-colin-clark-builders": {
        "desc": "Over 15 years looking after Colin Clark Builders: laptop repairs, Dell Latitude business laptops, website and email hosting, and a full site rebuild.",
    },
    "outlook-not-responding": {
        "desc": "Outlook showing Not Responding, frozen or hanging? The safe, ordered fix: safe mode, add-ins, repair Office, then trim the data file down.",
    },

    # ---- local town pages, 1 Aug 2026. These four shared one boilerplate
    # description ("...no call-out fee, the same two faces every visit, and rated
    # 4.9 on Google") across every town, so the SERP showed the same sentence for
    # Blandford, Christchurch and the New Forest. Identical text gives a searcher
    # no reason to prefer the result that actually covers their town. Each now
    # names the villages that town page genuinely serves, taken from the lede and
    # intro in build_local.py (LOCAL) and build_pages.py (REPAIR_TOWNS) - no new
    # claims, just the ones already on the page surfaced into the snippet.
    "it-support-blandford-forum": {
        "title": "IT Support Blandford Forum | North Dorset, No Call-Out Fee",
        "desc": "IT support across Blandford Forum, Pimperne, Bryanston and the Blackmore Vale. No call-out fee, the same two faces every visit, rated 4.9 on Google.",
    },
    # Jobs pass, 13 Sep 2026 (GSC 1-12 Sep): the local job queries sit at positions
    # 2-13 and earn NOTHING - "it support christchurch" 5.2, "it support new forest"
    # 3.1, "it support poole" 10.2, "it support ringwood" 13.6, all zero clicks.
    # Every snippet here now says the same four things a searcher with a broken
    # computer wants before anything else: same day, no call-out fee, the rating
    # and the number to ring. The Starlink angle on the New Forest title (Aug 2026)
    # sat at 3.1 for zero clicks, so it goes; the page still offers Starlink.
    "it-support-christchurch": {
        "title": "IT Support Christchurch and Highcliffe | No Call-Out Fee",
        "desc": "Same-day IT support from the Quay to Mudeford and Highcliffe. No call-out fee, remote fixes in minutes, rated 4.9 on Google. Call 01202 775566.",
    },
    "it-support-new-forest": {
        "title": "IT Support New Forest | Same-Day, No Call-Out Fee",
        "desc": "Same-day IT support across the New Forest, Lyndhurst to Lymington. No call-out fee, remote fixes in minutes, rated 4.9 on Google. Call 01202 775566.",
    },
    "it-support-poole": {
        "title": "IT Support Poole | Home & Business, No Call-Out Fee",
        "desc": "Same-day IT support and computer repairs for Poole homes and businesses. No call-out fee, remote fixes in minutes, rated 4.9 on Google. Call 01202 775566.",
    },
    "it-support-ringwood": {
        "title": "IT Support Ringwood | Same-Day, No Call-Out Fee",
        "desc": "Same-day IT support for Ringwood homes and businesses. No call-out fee, remote fixes in minutes, rated 4.9 on Google. Call 01202 775566.",
    },
    # "microsoft 365 support dorset": position 1.7, 61 impressions, ZERO clicks
    # (GSC 13 Sep 2026). The old snippet led with heritage; this one leads with
    # the three jobs people ring about and the number.
    "microsoft-365-support": {
        "title": "Microsoft 365 Support Dorset | Setup, Migration & Lockouts",
        "desc": "Microsoft 365 setup, email migration and admin lockouts fixed for Bournemouth, Poole and Dorset. Microsoft Partner, rated 4.9 on Google. Call 01202 775566.",
    },
    # SEO audit 13 Sep 2026: the July call to leave amputated descriptions alone held while they all sat at
    # position 26+. These eleven now rank on page one or take clicks, and four titles ran over 60 characters.
    "solar-battery-calculator": {
        "desc": "Tick what you run each day and get a realistic lithium battery size and solar panel wattage for UK conditions. Free, no sign-up, no sales inflation.",
    },
    "home-assistant-victron-cerbo-gx": {
        "desc": "Connect a Victron Cerbo GX to Home Assistant with the official integrations, MQTT or Modbus (we measured both), and skip the old custom-component route.",
    },
    "computer-help-for-seniors": {   # 12 Oct 2026: 169 impressions at position 11, 2 clicks (GSC 28 days) - say how, and the price
        "title": "Computer Help for Seniors: Patient Help by Phone or Screen",
        "desc": "Patient computer help for older people, by phone or on your own screen: email, video calls, scams and banking. Unlimited help for £18.25 a month per PC.",
    },
    "bournemouth/live-map": {
        "title": "Bournemouth Live Map: Buses, Traffic, Floods, Sea Quality",
        "desc": "Live buses, flights, road closures, river levels, flood warnings, bathing water, storm overflows, bike bays and the latest satellite pass on one free map.",
    },
    "mobile-signal-check": {
        "title": "Mobile Signal Check: Test Your Phone Where You Stand",
        "desc": "One tap measures your phone's real mobile data speed on the spot and compares it with your part of Bournemouth. Ten seconds, no app, no sign-up.",
    },
    "website-checker": {
        "desc": "Test any website's speed, SEO, mobile-friendliness, accessibility and security in one instant report with Google's Lighthouse engine. Free, no sign-up.",
    },
    "broadband-speed-checker": {
        "desc": "Test your real broadband speed live, download, upload and ping, then see the speed your household needs and what to do if you are falling short. Free.",
    },
    "it-support-cost-guide": {
        "title": "How Much Does IT Support Cost? Real Dorset Prices (2026)",
        "desc": "What IT support costs, with our real prices: homes £18.25 and businesses from £24.38 a month per person, per computer, no VAT. Per user or per computer, compared.",
    },
    "case-study-signal-map": {
        "title": "Case Study: A Live Signal-Mapping Platform for Dorset",
        "desc": "How we built a live mobile-signal measurement platform for Bournemouth, Christchurch and Poole: a ten-second browser test feeding a public map.",
    },
    "ai/case-studies": {
        "title": "AI & Automation Case Studies: Real Systems, Real Dates",
        "desc": "Shipped systems with dates, not promises: the automation and AI running 365 Techies' own business every day, from booking rescue to the review pipeline.",
    },
    "our-values": {
        "title": "Our Values: How a Family-Run Dorset IT Team Works",
        "desc": "How our family-run Dorset IT team works and its promises: no upsell, honest independent advice, repair before replace, the same people every time.",
    },
    "computer-repair-wimborne": {
        "desc": "Broken or slow computer in Wimborne, Colehill or Corfe Mullen? Free collection, 12-month warranty, and no fix means no fee. Family-run since 1995.",
    },

    # NB the two remaining amputated descriptions that still sit at a clickable
    # position - firewall-licence (6.2) and starlink (20.5) - are fixed at their
    # EXISTING entries above, not repeated here; a second entry for the same slug
    # silently discards the first. tools_check_snippets.py --gsc finds 101 cut
    # descriptions in total, but the other 99 rank between position 26 and 88,
    # where the snippet is not what costs the click. Those are left alone on
    # purpose - rewriting a snippet for a page nobody sees is churn, not traffic.
    # 26 Sep 2026 site audit item 4: the six pages WITH clicks whose descriptions were still cut with an ellipsis.
    "custom-pc-builds": {
        "desc": "Bespoke desktop PCs for home, office, gaming or creative work: specced to what you do, built and tested, then set up by your local Dorset team.",
    },
    "it-support-for-sole-traders": {
        "desc": "Monthly IT support for sole traders: your computer, email, phone, printer and cloud kept working, without the cost of an IT department.",
    },
    "it-support-for-disabled-people": {
        "desc": "Patient, accessible IT support across Dorset: computers, tablets and phones set up around your needs, with accessibility features and friendly help.",
    },
    "graphics-card-benchmark": {
        "desc": "Free graphics card benchmark in your browser: a live 3D WebGL test with a GPU score, live FPS and 1% lows. Nothing to install, safe to run.",
    },
    "gaming-pcs": {
        "desc": "Custom NVIDIA GeForce RTX gaming PCs built to your games and budget by Scan 3XS, then set up, optimised and supported locally in Dorset.",
    },
    "computer-fault-checker": {
        "desc": "Computer playing up? Pick what's wrong and our free checker shows the likely cause, whether it's worth repairing, and the easiest next step.",
    },
    # 10 Oct 2026: email-page snippets from the fan-out review, each checked by a sceptic against the page body and GSC (seo-research/email-pages-seo-2026-10-10/check.json)
    "outlook-stuck-in-outbox": {
        "desc": "Outlook email stuck in the Outbox? Usually one attachment over about 25MB is jamming the queue. Go offline, move it to Drafts and send a link instead.",
    },
    "emails-on-computer-but-not-phone": {
        "desc": "Emails on your computer but not your phone? Usually the computer is using POP and taking mail off the server first, or the phone missed a password change.",
    },
    "outlook-add-in-not-loading": {
        "desc": "Outlook add-in not loading, missing from the ribbon or disabled? Re-tick it in COM Add-ins, enable it from Disabled Items, then set it to Always enable.",
    },
    "new-outlook-only-showing-recent-emails": {
        "desc": "New Outlook only showing recent emails, not old ones? It keeps at most 180 days on your PC, but the rest is almost certainly safe on the server.",
    },
    "outlook-rules-not-working-new-outlook": {
        "desc": "Outlook rules not working in the new Outlook? Client-only rules from classic Outlook do not carry over. Recreate them in Settings and switch them on.",
    },
    "outlook-out-of-office-not-working": {
        "desc": "Outlook Automatic Replies greyed out? It usually means a POP or IMAP account, which has no Out of Office button. How to check, and what works instead.",
    },
    "new-outlook-emails-stuck-in-drafts": {
        "desc": "New Outlook has no Outbox for many accounts, so an email that fails to send slips back into Drafts. Nothing is lost: check Sent, then press Send again.",
    },
    "outlook-not-showing-new-emails": {
        "desc": "Outlook not showing new emails but says this folder is up to date? Press F9, turn off Work Offline and reset the view, then rebuild the OST.",
    },
    "outlook-working-offline-wont-turn-off": {
        "desc": "Outlook stuck on Working Offline? Click Work Offline on the Send / Receive tab so it un-highlights. Greyed out? Try Safe Mode, then repair the account.",
    },
    "take-over-email-domain-after-buying-business": {
        "desc": "Bought a small business? Secure the domain first, because it controls the email. What to ask the seller for, and what to do when nobody has the logins.",
    },
    # 12 Oct 2026 (owner: "go ahead with the five improvements"). Title kept: it ranks (913 impressions, position 9); the
    # description now says it checks a website address too (Bing: "is this website a scam", the UK the top country).
    # 12 Oct 2026: the description was cut mid-sentence ("...how to turn it on for...") - Bing shows it at position 6
    # (2,100 impressions, no clicks). A complete sentence that names the accounts the page covers.
    "how-to-set-up-two-factor-authentication": {
        "desc": "Turn on two-factor authentication (2FA) for your email, bank, Facebook and WhatsApp: which method is safest, the steps, and how not to get locked out.",
    },
    "link-safety-checker": {
        "desc": "Paste a link or a website address to spot the warning signs of a scam before you click or buy. Free and instant, and it never opens the link.",
    },
    "laptop-set-up-for-elderly-parent": {
        "title": "Laptop Set Up for an Elderly Parent, Ready to Use",
        "desc": "Send us the laptop or choose a refurbished Dell from £510. We set up large text, email, video calls, the printer and security, with 30 days of help.",
    },
    # ================================================================
    # 27 Oct 2026 site pass: pages whose description was cut short ("...") and that earn impressions (GSC 3 months),
    # plus the Teams guide (586 impressions for "how to use microsoft teams" at pos 10, 0 clicks) and the fuel title (69 chars).
    # ================================================================
    "how-to-use-microsoft-teams": {
        "desc": "How to use Microsoft Teams: sign in, chat and call from the left-hand bar, join a meeting from a link, mute, turn the camera on and share your screen.",
    },
    "fuel-prices": {
        "title": "UK Fuel Prices Today: Cheapest Petrol &amp; Diesel Near You",
        "desc": "UK fuel prices today from every forecourt: average petrol and diesel prices, the cheapest near you by postcode, and what a full tank costs.",
    },
    "dell-latitude-charging-on-the-go": {
        "desc": "Why a Dell Latitude drains on a car USB-C adapter: it wants 65 W. Which models charge over USB-C, and the adapter, cable and power bank that keep up.",
    },
    "it-support-for-property-management": {
        "desc": "IT support for property managers, managing agents and lettings teams in Dorset: software, tenant data, email and security looked after on a monthly plan.",
    },
    "web-design-hosting": {
        "desc": f"Web design and hosting in Bournemouth: a new website is £{_wp.NEW} for up to 10 pages, then £{_wp.MONTHLY} a month. Test our own site live, then compare any other.",
    },
    "it-advice": {
        "desc": "Free, plain-English IT guides from 365 Techies: every step-by-step fix by topic, for Windows, Microsoft 365, email, printers, Wi-Fi, security and more.",
    },
    "using-ai-safely": {
        "desc": "A plain-English guide to using AI safely: what Copilot, ChatGPT, Gemini and Claude can do, the golden rules, and how to switch Copilot off on your PC.",
    },
    "help-in-dorset": {
        "desc": "Where to get help in Dorset beyond computers: the trusted free services we point people to, from Citizens Advice and Age UK to the Samaritans.",
    },
    "outlook-not-sending-emails": {
        "desc": "Outlook receiving emails but not sending? That is an outgoing (SMTP) problem. Check the server, port 587 and sign-in step by step, or let us fix it.",
    },
    "outlook-error-0x80042109": {
        "desc": "Outlook error 0x80042109 means it cannot reach your outgoing (SMTP) server, often because of a VPN or the wrong port. Step-by-step fix for classic Outlook.",
    },
    "how-to-transfer-files-to-a-new-computer": {
        "desc": "Got a new computer? Move your files across safely: the cloud way, the USB drive way, or our free Techies Move app, step by step and in plain English.",
    },
    "how-to-update-windows-safely": {
        "desc": "Install Windows updates safely and on your terms: check for updates, set active hours so it never restarts mid-task, and what to do before a big update.",
    },
    "how-to-set-up-email-on-your-phone": {
        "desc": "Set up your email on your phone in a few minutes: add the account, sign in, and check it sends and receives. Works for most email providers and phones.",
    },
    "how-to-spot-a-fake-website": {
        "desc": "How to tell a fake shopping or login site from a real one: why the padlock proves nothing, the password manager check, and what to do next.",
    },
    "how-to-use-a-password-manager": {
        # 18 Nov 2026 rework: Bing UK "what is a password manager" 7,474 exact/3 months; lead point = it won't fill on a fake site.
        "title": "What Is a Password Manager? How to Use One Safely",
        "desc": "What a password manager is, why it will not fill in on a fake website, whether the one in Chrome or Edge is enough, and how to set one up.",
    },
    "how-to-choose-a-laptop": {
        "desc": "Choosing a laptop or desktop in plain English: the five things that matter (processor, RAM, SSD, screen, battery), which type, and mistakes to avoid.",
    },
}


# ---- 16 Nov 2026: tools_check_snippets.py reported 78 broken snippets (71 descriptions cut with an ellipsis, 8 titles
# over 60), among them the it-support-for-* sector pages and the service pages that are meant to bring in work. Each
# description below says what the page's own cut one said, as a complete thought inside 155 characters. Merged over
# the table above, so a page that already had a title keeps it. Left alone on purpose: /free-pc-health-check/'s
# 63-character title (that page is mid-test until ~27 Nov, pcm_page_compact.py).
SNIPPETS_2026_11_16 = {
    "access-point-poe-af-at-upgrade-trap": {"desc": "Older access points run on 802.3af; their replacements need 802.3at. What switches off when power is short, model by model, from the makers' datasheets."},
    "ai/learn": {"desc": "Free, plain-English AI learning for work or home: a beginners' course, a safe-use guide and honest answers from an IT support company in Bournemouth."},
    "avoiding-tech-overwhelm": {"desc": "Feeling overwhelmed by technology? A warm, reassuring guide with small, practical habits to feel calmer and more in control of your devices."},
    "bournemouth/fuel-prices": {"title": "Petrol &amp; Diesel Prices Today: Bournemouth &amp; Poole", "desc": "Fuel prices in Bournemouth, Christchurch and Poole today: the cheapest petrol and diesel near you from every forecourt, against the UK average."},
    "bournemouth/games/seafront": {"desc": "A free browser game on the real Bournemouth seafront. Ride an eFoil, a jet ski or a RIB past the pier, and save it from a Viking raid."},
    "bournemouth/live-map/app": {"title": "Bournemouth365: Bournemouth, Christchurch &amp; Poole Live in 3D"},
    "bournemouth/sunrise-sunset": {"desc": "Today's sunrise and sunset times for Bournemouth seafront, worked out live, plus the best places to watch, photographed by us."},
    "broadband-checker": {"desc": "Free Dorset broadband checker. Enter your postcode and current provider to see which broadband providers serve your area, and what to ask them."},
    "camera-or-microphone-not-working": {"desc": "Laptop camera or microphone not working in Teams, Zoom or anything else? Check Windows' privacy switches, the camera key and the right device."},
    "cloud-backup": {"desc": "Secure, automatic cloud backup for homes and businesses in Bournemouth, Poole and Dorset: encrypted, versioned, off-site copies of your files."},
    "cloud-migration": {"desc": "Move to the cloud the right way: email, files and systems migrated to Microsoft 365 with no downtime and nothing lost."},
    "computer-help-for-elderly-parents": {"desc": "Live far from Mum or Dad in Bournemouth or Dorset? Set up patient, local computer help for them from anywhere. We phone first, and you can cancel anytime."},
    "data-migration": {"desc": "Safe data migration in Bournemouth, Christchurch, Poole and Dorset. We move files, photos, email and settings to a new PC, or off a failing drive."},
    "dell-latitude-charging-on-the-go": {"title": "Charging a Dell Latitude in the Car or on the Move"},
    "dell-optiplex-990-upgrade": {"desc": "The OptiPlex 990 can't officially run Windows 11, and Windows 10 support ended in October 2025. Honest advice on whether to upgrade it or replace it."},
    "domain-expiry-checker": {"desc": "Free domain expiry checker. See when any domain expires, who the registrar is and whether it is transfer-locked, straight from the official registry."},
    "email-basics-course": {"desc": "Learn email at your own gentle pace: reading, replying, reply-all, attachments and staying safe. Free lessons with a printable certificate."},
    "email-migration": {"desc": "Email migration in Bournemouth, Poole and Dorset: mailboxes, contacts and calendars moved to Microsoft 365 with nothing lost and no downtime."},
    "email-signature-generator": {"desc": "Free email signature generator. Make a professional, email-safe signature with a live preview and copy it straight into Outlook or Gmail."},
    "faqs": {"desc": "Answers about 365 Techies IT support: remote help across the UK, what's included, home and business support, repairs, pricing and how to start."},
    "file-transfer": {"desc": "File and photo transfer in Bournemouth, Poole and Dorset. We move files, photos and email from an old PC, phone, memory card or failing drive."},
    "gdpr-it-compliance": {"desc": "GDPR and IT compliance support: practical data security, access control, MFA, encryption, backups and breach readiness for your business."},
    "glamping-power-monitoring": {"desc": "Put every glamping pod's battery, solar and alerts on one reception screen. We build, host and support Victron VRM dashboards for off-grid sites."},
    "hard-drive-upgrade": {"desc": "SSD and hard drive upgrades in Bournemouth, Poole and Dorset. Make a slow Windows PC fast again: we clone your files across, with a 12-month warranty."},
    "how-we-price": {"desc": "A plain-English explanation of how 365 Techies prices IT support: one predictable monthly fee, what drives the cost and what's always included."},
    "how-we-rebuilt-our-website": {"desc": "We replaced our WordPress site with a hand-built static site in June 2026. Real before-and-after PageSpeed numbers, and what broke on the way."},
    "is-my-ruckus-r510-too-old": {"desc": "RUCKUS supports the R510 until 31 December 2028. What that means, the four things that make an R510 estate a problem, and how to tell."},
    "is-outlook-down": {"desc": "Is Outlook or Microsoft 365 down right now? A live check of Microsoft's status feed and of Outlook from your own connection, and what to do in an outage."},   # 5 Dec 2026: + Microsoft 365
    "it-health-check-tool": {"desc": "Free, instant IT and cyber security health check for homes and businesses. Answer a few questions and get a score out of 100 on screen."},
    "it-jargon-buster/operating-system": {"desc": "What is an operating system? A plain-English guide for non-techies: Windows and Android explained simply, and why updates matter."},
    "it-support-for-care-homes": {"desc": "Reliable IT support for care homes: care management systems, resident records, Wi-Fi, staff devices and communications kept working."},
    "it-support-for-creative-agencies": {"desc": "IT support for web, design and creative agencies in Bournemouth, Poole and Dorset: fast Adobe workstations, safe project files and client site uptime."},
    "it-support-for-dental-medical": {"desc": "Reliable, compliant IT support for dental and medical practices: patient data protected and clinical and practice management systems kept running."},
    "it-support-for-ecommerce": {"desc": "IT support for online retailers across Dorset: your order, stock and payment systems, email and security kept fast and dependable."},
    "it-support-for-education": {"desc": "Reliable, safe IT support for schools, nurseries, colleges and education providers: classrooms, networks, devices and online safety kept running."},
    "it-support-for-financial-advisers": {"desc": "IT support for financial advisers, IFAs and mortgage brokers across Bournemouth, Poole and Dorset: secure, confidential and reliable systems."},
    "it-support-for-garages-automotive": {"desc": "Plain-English IT support for independent garages, MOT centres and bodyshops across Dorset: garage-management software and the MOT connection kept working."},
    "it-support-for-nurseries-dorset": {"desc": "Friendly, reliable IT support for nurseries and pre-schools across Poole and Dorset: Windows PCs, Wi-Fi, printers and backups."},
    "it-support-for-recruitment-agencies": {"desc": "IT support for recruitment agencies across Bournemouth, Poole and Dorset: your ATS, email, phones and candidate data kept fast and reliable."},
    "it-support-for-retail-hospitality": {"desc": "IT support for shops, cafes, restaurants and hospitality: tills and EPOS, card payments, bookings, guest Wi-Fi and back-office systems kept running."},
    "it-support-for-salons-beauty": {"desc": "Friendly, jargon-free IT support for hair salons, spas, nail bars and beauty businesses across Dorset: booking software and card payments kept working."},
    "it-support-for-solicitors": {"desc": "IT support for solicitors and law firms: confidential, compliant and reliable systems for case management, document security, email and remote work."},
    "it-support-for-tradespeople": {"desc": "IT support for tradespeople, builders and construction firms: help with quoting and invoicing apps, email, job management and devices."},
    "it-support-for-vets": {"desc": "IT support for veterinary practices across Dorset: practice-management software, digital imaging, networks and client records kept running."},
    "leave-a-review": {"desc": "Leave a Google review for 365 Techies in Bournemouth. One button, about thirty seconds, plus a plain guide if you have never left one before."},
    "macrium-reflect-free-ended": {"title": "Macrium Reflect Free Has Ended: What to Do About Backups"},
    "madasafish-freenetname-email-greenby": {"desc": "Madasafish, Freenetname, Globalnet and other old Plusnet email is moving to Greenby. What it costs, the problems people report, and your choices."},
    "memory-integrity-is-off": {"title": "Memory Integrity Is Off? What It Means, and Turning It On"},
    "mobile-signal-check/data": {"title": "Mobile Data Speeds Measured by the Public: BCP Open Data"},
    "office-moves-it-relocation": {"desc": "Moving office in Bournemouth, Poole or Dorset? We handle the whole IT relocation: servers, network, computers, phones and broadband."},
    "onedrive-full-cant-send-email": {"desc": "OneDrive full, email bouncing, account frozen? Your files are not deleted. A plain-English fix, one step at a time."},
    "open-gho-file": {"desc": "Found an old Norton Ghost backup (.gho or .ghs)? What it is, how to keep it safe, how to open it with Ghost Explorer, and why it won't open."},
    "our-guarantees": {"desc": "The 365 Techies guarantees: fast response, clear pricing, no contracts, plain English, secure support and a satisfaction promise."},
    "outlook-error-0x8004060c": {"desc": "Outlook error 0x8004060c means the message store is full. Empty Deleted Items, compact the data file and run scanpst, step by step."},
    "outlook-error-0x80040610": {"desc": "Outlook error 0x80040610 usually means an oversized or stuck message is jamming send and receive. The plain-English fix for classic Outlook."},
    "outlook-error-0x80042108": {"desc": "Outlook error 0x80042108 means it cannot connect to your incoming POP3 or IMAP mail server. The causes, and a step-by-step fix."},
    "outlook-error-0x800ccc90": {"desc": "Outlook error 0x800ccc90 means your POP3 login was rejected. A step-by-step fix for classic Outlook: username, app password, port and security."},
    "outlook-rules-not-working": {"desc": "Outlook rules not running by themselves in classic Outlook? Why it happens (client-only rules, disabled rules, the size quota) and how to fix it."},
    "pre-call-checklists": {"desc": "Print-friendly checklists to help you get ready before remote support, a repair, Microsoft 365 help or a new computer."},
    "preventative-maintenance": {"desc": "Stop problems before they start. Every monthly plan includes a full computer service every six weeks: a proper tune-up with software and driver updates."},
    "privacy-policy": {"desc": "Privacy policy for 365 Techies Limited: how we collect, use, store and protect your personal data, who we share it with and how long we keep it."},
    "ransomware": {"desc": "What is ransomware? A plain-English guide to how it works, the warning signs, how to protect your home or business, and what to do if you're hit."},
    "resources": {"desc": "Free IT resources and guides from 365 Techies: advice articles, cyber threats explained, a security checklist, an IT cost guide and a jargon buster."},
    "safe-online-banking-for-beginners": {"desc": "Is online banking safe? Yes. How to set it up safely, the golden rules to follow every time, and how to spot a banking scam."},
    "secure-it-disposal": {"desc": "Secure IT disposal and data destruction across Bournemouth, Poole and Dorset: old computers, laptops, phones and drives wiped or destroyed."},
    "server-or-cloud-picker": {"desc": "Do you need a server or the cloud? Answer three questions and get a clear, jargon-free steer: cloud, a local server, or a mix of the two."},
    "share-internet-between-two-buildings": {"desc": "Want to share one broadband connection between two buildings in the UK? The options, from a long Ethernet cable to a wireless bridge."},
    "sustainability": {"desc": "How 365 Techies works more sustainably: repair before replace, longer lives for computers, secure wiping and responsible recycling."},
    "switching-it-provider": {"desc": "Switching IT support provider to 365 Techies: we manage the whole handover with no downtime, so the move is smooth for your business."},
    "teams-keeps-opening-wrong-account": {"desc": "Teams keeps signing in to the wrong Microsoft account? One email address can hold two identities. Plain-English fixes, and the permanent cure."},
    "usb-device-not-recognised": {"desc": "USB device not recognised, code 43, or a USB drive that won't show up? Try another port and cable, then Device Manager and power settings."},
    "van-signal-map/data": {"title": "Measured 4G/5G Data, Bournemouth: for Researchers"},
    "web-care": {"desc": f"New websites at £{_wp.NEW}, old ones revamped, then £{_wp.MONTHLY} a month for hosting, changes and Google work. Fixed prices from an IT company in Bournemouth."},
    "website-rebuild": {"desc": "Website not getting calls? We rebuild it at a fixed price without losing your Google rankings. Free live check of your site on this page."},
    "websites-for-builders-tradesmen": {"desc": "Honest, fast websites for builders and trades across Bournemouth, Poole and Dorset, built to load fast and bring in enquiries."},
    "what-would-you-lose": {"desc": "What would you lose if your computer or phone died today? A friendly check of how safe your photos, documents and records really are."},
    "why-choose-365-techies": {"desc": "Why choose 365 Techies for IT support: monthly support options, friendly help, remote support, local Bournemouth knowledge and Microsoft 365 experience."},
}
for _slug, _fix in SNIPPETS_2026_11_16.items():
    SNIPPETS.setdefault(_slug, {}).update(_fix)

def check():
    """Self-test: every entry must be within the limits it exists to enforce.

    Titles are measured AFTER entity decoding, because "&amp;" is five
    characters in the source and one in the search result - counting the
    source would reject perfectly good titles.

    Also re-reads this file to catch duplicate slugs. A Python dict literal
    keeps only the last of a repeated key, so a second entry for a slug
    silently discards the first one's description. That happened once.
    """
    import io as _io
    import os as _os
    import re as _re
    from collections import Counter as _Counter
    bad = []
    try:
        _src = _io.open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),
                                      "snippets_data.py"), encoding="utf-8").read()
        _keys = _re.findall(r'^    "([^"]+)": \{', _src, _re.M)
        for _k, _n in _Counter(_keys).items():
            if _n > 1:
                bad.append("%s: duplicate key (%d times) - the earlier entry is lost" % (_k, _n))
    except OSError:
        pass
    for slug, s in SNIPPETS.items():
        t, d = s.get("title"), s.get("desc")
        if t is not None and len(_unescape(t)) > 60:
            bad.append("%s: title %d chars" % (slug, len(_unescape(t))))
        if d is not None:
            if len(d) > 155:
                bad.append("%s: desc %d chars" % (slug, len(d)))
            if "&" in d or "’" in d or "—" in d:
                bad.append("%s: desc has an entity or smart character" % slug)
            if not d.rstrip().endswith((".", "?", "!")):
                bad.append("%s: desc does not end a sentence" % slug)
    return bad


if __name__ == "__main__":
    problems = check()
    print("SNIPPETS: %d entries" % len(SNIPPETS))
    if problems:
        print("FAILED %d:" % len(problems))
        for p in problems:
            print("  " + p)
    else:
        print("all entries within limits")
