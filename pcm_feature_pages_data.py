# -*- coding: utf-8 -*-
"""365 PC Manager feature pages: one real problem each, solved on the page, with the free app as the quick check.

Owner, 8 Oct 2026: "pages on each individual feature ... research all the SEO, AI ... SERPs ... funnels into people
getting them to download it and install it", then "yes, draft those". The research (memory pcm-feature-pages-research):
our own Search Console says one-problem fix pages and free in-page tools earn (spec checker 841 clicks, printer
disappeared 123) while general how-to guides earn nothing, so each page here answers ONE search a person types, in the
shape of printer-disappeared-after-windows-update (built by build_extra.build_new_page from this data).

Every claim about the app is pinned to what the RELEASED app does (365 PC Manager v35, unchanged in v36 - released 8 Oct;
v36 moved all four under My PC in its new menu):
  Sound check  (Sound.cs)   where the sound goes, mute and volume, a test sound and a microphone test; names Bluetooth
                            headphones stuck in phone-call ("Hands-Free") mode from the format Windows reports. It never
                            changes the default device - it opens Windows' Sound settings.
  Screen check (Screens.cs) each screen's name and age, the size and refresh rate it runs at, its own size, and a better
                            setting when Windows offers one. It never changes the setting itself.
  Printers     (Ui.cs)      each printer as Windows sees it, documents stuck in the queue with a button that cancels only
                            those, and whether Windows' printing service is running.
  Power & running cost      on a laptop running on battery, the whole laptop; on a desktop, the processor (and an NVIDIA
                            graphics card) only - never the screen or disks; hour-by-hour history; your own price a unit;
                            the Eco / Everyday / Full speed modes.
Added 11 Oct 2026 (owner: "go ahead with all of them"), both FREE (no IsPro gate in Ui.cs):
  Remote access (RemoteAccess.cs, v36)  'connected now' ONLY from Windows' own signals (an RDP session, Quick Assist /
                            Remote Assistance open, 365's Splashtop); AnyDesk, TeamViewer, UltraViewer, ScreenConnect, RustDesk,
                            Chrome Remote Desktop listed as running/installed, never 'connected'; AnyDesk connection_trace.txt
                            (ProgramData or AppData/Roaming) and TeamViewer Connections_incoming.txt read on the customer's tap;
                            Cut them off = close those programs or netsh wlan disconnect.
  Browser safety (Addons.cs) every add-on in Chrome/Edge/Brave (+ Firefox v36) and HKLM/HKCU SOFTWARE/Policies, read-only:
                            forced add-ons, policy-locked search engine / home page, program- or developer-installed add-ons.
Added 11 Oct 2026 (owner: "yeah go ahead with 1 to 3"), all FREE (no IsPro in DriveLock.cs / WinSafety.cs / GamingCheck.cs):
  Drive encryption (DriveLock.cs, v36)  Explorer's System.Volume.BitLockerProtection for the system drive (no admin) and the
                            'BitLocker Management' log lines saying the recovery key was backed up (Microsoft account / work or
                            school / AD) or failed; never reads the key. No log line = "we can't see where its key is saved" + the
                            three steps; button opens account.microsoft.com/devices/recoverykey. NB only state 2 (off) confirmed on
                            our PCs so far - an unknown value shows "we couldn't tell", never "not encrypted". Picture = QA demo state.
  Safety settings (WinSafety.cs, v32)   the antivirus on duty (SecurityCenter2), Defender real-time + tamper protection
                            (MSFT_MpComputerStatus), UAC, SmartScreen (and whether a policy switched it off), memory integrity,
                            admin account, file name endings. It does NOT read Defender's policies - the page never says it does.
  Gaming check (GamingCheck.cs, v35)    driver + age (flag >= 9 months); NVIDIA only (NVML): temperature, slow-down point, fan,
                            PCIe link; Watch while I play up to 1 h (non-NVIDIA = processor only); Game Mode, power mode, screen
                            below its refresh rate, two-chip laptop, memory. Added as a box on gaming-pc-slow-wont-load-games.
Added 11 Oct 2026 later (owner: "yeah go ahead with all of them"), all FREE (no IsPro in PhotoTools.cs / Program.cs Programs
check / Reliability.cs / CamMic.cs):
  Photo tools (PhotoTools.cs, v36)  shrink to 1600 px JPEG q85 into Pictures/Smaller for email; HEIC -> JPG through Windows'
                            own codecs (WIC) into Pictures/Converted from HEIC, EXIF turn applied; photos -> one PDF (A4 page each)
                            in Documents. ⚠ A .heic needs HEIF Image Extensions (free) + an HEVC extension: the free 'from Device
                            Manufacturer' one is NOT generally in the Store (Windows Latest, Jul 2025); Microsoft's HEVC Video
                            Extensions 9NMZLZ57R3T7 costs US$0.99. The app's HEVC button points at 9N4WGH0Z6VHQ - fix in v37.
  Programs check (Program.cs)       Security Center register: who protects in real time, two at once, one on duty but out of
                            date; installed programs vs 365's rules list (tune-up tools, driver updaters, adware, no longer
                            patched). Read-only. Picture = QA demo (McAfee + Norton at once).
  What keeps going wrong (Reliability.cs, v34)  Reliability Monitor via WMI: stability 1-10, crashes/freezes 30 days, blue
                            screens + unexpected shutdowns 90 days, failed updates. Picture = QA demo.
  Camera & microphone (CamMic.cs, v32)  ConsentStore LastUsedTimeStart/Stop per program; "Windows has no record", never
                            "never used". Its button links to /youve-been-hacked-email-bitcoin-scam/ - that page gets the box.
Added 11 Oct 2026 (owner: "yeah do the two upgrades now"), boxes on EXISTING pages only (no new URLs while this week's
pages get indexed), both on This PC (FREE):
  Microsoft Office (OfficeLicence.cs, v32)  which Office + Office's own licence record: licensed (+ date Microsoft last
                            confirmed it) / grace = subscription ended, works until a date / lapsed = 'Unlicensed product' /
                            not signed in with the subscription's account; bought-once Office = when security fixes end; the
                            older licensing system is never guessed at. Nothing personal kept. -> office unlicensed page.
  Keep it, upgrade it or replace it? (KeepOrReplace.cs, v36)  Windows 11 / processor, SSD or hard drive + Windows' drive
                            check, memory, battery wear, processor age; NO prices; a failing drive first = back up. Picture =
                            QA demo (a sample Dell Latitude 7490). -> repair-or-replace-advisor (tool box).
Added 12 Oct 2026 (owner: "Yeah, I do that uh, dementia clock thing"; Bing: "dementia clock" 1,300 searches in 3 months,
the UK the top country), one new page, FREE (no IsPro in DayDate.cs / BuildScreensaver):
  Dementia clock  the page's own clock, in the browser (day, morning/afternoon/evening/night by the app's own hours -
                            5, 12, 17, 21 - the date, the time; year off by default, after Alzheimer's Society's calendar clock),
                            plus the Day and date screensaver (DayDate.cs, v36): Photos & files > Screensaver & photos; day, date,
                            part of the day and time; "Show my photos behind the words" (dimmed); "24-hour clock"; the words drift;
                            a touch of the mouse or keyboard ends it. Start after 5/10/15/30 min; screen off 10 min..Never.
NOT the v36 volume boost / equaliser: that only works on music and radio played in the app's own player - never claim
it makes YouTube, calls or games louder.

LIVE went True on 8 Oct 2026 with the released v36 app's own screens (it had held them back for the new look).
Preview locally: set PCM_FEATURE_PREVIEW=1 and build; build again without it before committing anything else.
The electricity price is Ofgem's cap for 1 Oct - 31 Dec 2026 (Direct Debit, GB average), read on ofgem.gov.uk on
8 Oct 2026: 26.32p a kWh, 54.83p a day standing charge. Update PRICE_P / PRICE_FROM each quarter.
"""
import yt_watch   # 19 Oct 2026: the voiced YouTube Short under each 9-second clip (yt_watch.PCM_SHORTS)
import battery_report_tool   # 19 Oct 2026: the battery report checker on how-to-check-laptop-battery-health

LIVE = True

PRICE_P = 26.32            # pence per kWh, Ofgem price cap, Direct Debit, GB average
PRICE_FROM = "1 October to 31 December 2026"
PRICE_SRC = '<a href="https://www.ofgem.gov.uk/information-consumers/energy-advice-households/get-energy-price-cap-standing-charges-and-unit-rates-region" rel="noopener" target="_blank">Ofgem</a>'

# the app screens: the released v36 app CATCHING each problem (a made-up sample PC), cropped to the page below its menu bar,
# 2x (scratchpad 8682606b art36/feat36.py). (file, width, height, alt, where it is in the app's menu)
SHOTS = {
    'sound':   ('/images/pcm-feat-sound-v36.webp', 1272, 1440, 'Sound check in 365 PC Manager saying the headphones are in phone-call mode, so sound is muffled: the Hands-Free headset is in use at 16 kHz mono, with a Play a test sound button', ('My PC', 'Sound check')),
    'screen':  ('/images/pcm-feat-screen-v36.webp', 1272, 1012, 'Screen check in 365 PC Manager saying a sharper or smoother setting is available: a 2560 x 1440 monitor running at 60 Hz that can do 144 Hz', ('My PC', 'Screen check')),
    'printer': ('/images/pcm-feat-printers-v36.webp', 1272, 864, 'Printers in 365 PC Manager saying 2 documents are stuck in the queue, with a Clear stuck documents button', ('My PC', 'Printers')),
    'power':   ('/images/pcm-feat-power-v36.webp', 1272, 1408, 'Power and running cost in 365 PC Manager: hours on in the last 30 days, the energy and roughly what it cost, the Eco, Everyday and Full speed modes and an hour-by-hour power history', ('My PC', 'Power &amp; running cost')),
    'radio':   ('/images/pcm-feat-radio-v36.webp', 1864, 890, 'Radio in 365 PC Manager: radio for listeners in the United Kingdom, with the Near you list of Dorset stations - Hot Radio, Forest FM, Radio Wimborne, Nation Radio South Coast, Heart Dorset - and buttons for the BBC stations', ('Music &amp; games', 'the Radio tab')),
    'passwords': ('/images/pcm-feat-passwords-v36.webp', 1292, 684, 'Scam check in 365 PC Manager: Has one of my passwords leaked? with a Check safely button, and Make me a strong password showing Nectar-Pelican-Sunflower-976% with Make another and Copy buttons', ('Safety', 'Scam check')),
    'qr':      ('/images/pcm-feat-qr-v36.webp', 1300, 670, 'The QR code maker in 365 PC Manager: a web address, phone number or note turned into a QR code, with Save as a picture, Copy and Print buttons', ('Internet &amp; email', 'More internet tools, then QR code maker')),
    'wificard': ('/images/pcm-feat-wificard-v36.webp', 1320, 724, 'The Guest Wi-Fi card in 365 PC Manager: the Wi-Fi name and password typed in, and a printable card with the QR code, the network name and the password', ('Internet &amp; email', 'More internet tools, then Guest Wi-Fi card')),
    'alarm':   ('/images/pcm-feat-alarm-v36.webp', 1132, 962, 'The wake-up alarm in 365 PC Manager: it rings at 07:00 on weekdays with Radio Wimborne, up to 40% volume, rising over 10 minutes from almost silent, with Try it now and Save buttons', ('Music &amp; games', 'Big view, then Alarms &amp; timers')),
    'hometimer': ('/images/pcm-feat-hometimer-v36.webp', 1132, 962, 'The Someone&rsquo;s home timer in 365 PC Manager: it plays Radio Wimborne from 08:00 until 10:30 every day at 35% volume, with Shift the times a little each day switched on, and Try it now and Save buttons', ('Music &amp; games', 'Big view, then Alarms &amp; timers')),
    'remote':  ('/images/pcm-feat-remote-v36.webp', 1272, 882, 'Remote access in 365 PC Manager: No Remote Desktop, Quick Assist or Splashtop session right now, the remote-control programs on this PC with which are running, who has connected from the programs&rsquo; own lists, and a warning that real companies never ring out of the blue asking to connect', ('Safety', 'Remote access')),
    'browser': ('/images/pcm-feat-browser-v36.webp', 1272, 1662, 'Browser safety in 365 PC Manager saying 3 things in your browsers need putting right: Chrome&rsquo;s dangerous-site warnings switched off, a site allowed to send pop-up alerts, and a policy that sets Google Chrome&rsquo;s search engine so it can&rsquo;t be changed in the browser, marked best removed', ('Safety', 'Browser safety')),
    'updates': ('/images/pcm-feat-updates-v36.webp', 1272, 1072, 'Windows Update in 365 PC Manager: Windows is getting its monthly updates, the last monthly update installed on 24 Sep 2026, and the most recent updates, starting with Windows 11, version 26H2, each marked Installed', ('My PC', 'Windows Update')),
    'bitlocker': ('/images/pcm-feat-bitlocker-v36.webp', 1272, 720, 'Drive encryption in 365 PC Manager saying this PC&rsquo;s drive is encrypted with BitLocker and it can&rsquo;t see where its recovery key is saved, with three steps to check the key and a See my recovery keys button', ('Safety', 'Drive encryption')),
    'winsafety': ('/images/pcm-feat-winsafety-v36.webp', 1272, 1236, 'Safety settings in 365 PC Manager saying Windows&rsquo; own protections are switched on: Malwarebytes is the antivirus on duty, the allow changes question, SmartScreen and memory integrity are on, with notes on the account and file name endings', ('Safety', 'Safety settings')),
    'gaming':  ('/images/pcm-feat-gaming-v36.webp', 1272, 1260, 'Gaming check in 365 PC Manager saying 1 thing could be costing you frames: two NVIDIA graphics cards with their driver age, temperatures, fans and slots, a Watch while I play button, and the power mode set to Eco with a Switch to Full speed button', ('My PC', 'Gaming check')),
    'phototools': ('/images/pcm-feat-phototools-v36.webp', 1272, 1000, 'Photo tools in 365 PC Manager: Shrink photos to email them, Change phone photos (.HEIC) to JPG and Turn photos into a PDF, each with a Pick photos button, and a note that Windows needs two Microsoft add-ons to open .HEIC photos', ('Photos &amp; files', 'Photo tools')),
    'programs': ('/images/pcm-feat-programs-v36.webp', 1272, 1168, 'Programs check in 365 PC Manager saying two security programs are protecting at once, McAfee LiveSafe and Norton 360, with Microsoft Defender standing by, then programs this PC doesn&rsquo;t need and one that no longer gets security fixes', ('Safety', 'Programs check')),
    'crashes': ('/images/pcm-feat-crashes-v36.webp', 1272, 1112, 'What keeps going wrong in 365 PC Manager: Windows rates this PC 4.2 out of 10, Microsoft Outlook crashed 9 times and froze 4 times in the last 30 days, 3 blue screens, one unexpected shutdown and an update that failed to install', ('My PC', 'What keeps going wrong')),
    'cammic':  ('/images/pcm-feat-cammic-v36.webp', 1272, 1328, 'Camera and microphone in 365 PC Manager: Zoom Workplace is using the camera and microphone right now, WhatsApp and Sound Recorder with the dates they last used them, and a note on the I recorded you on your webcam email', ('Safety', 'Camera &amp; microphone')),
    'officelicence': ('/images/pcm-feat-officelicence-v36.webp', 1272, 332, 'The Microsoft Office row on This PC in 365 PC Manager: Microsoft 365 for home, licensed, Microsoft last confirmed the subscription on 7 October 2026, Office renews this by itself whenever the PC is online', ('My PC', 'This PC')),
    'keepreplace': ('/images/pcm-feat-keepreplace-v36.webp', 1272, 848, 'This PC in 365 PC Manager on a sample Dell Latitude 7490, about 8 years old: keep it, upgrade it or replace it? Back up first, then decide - the drive check is warning, it can probably move to Windows 11 for free, the battery holds about 61% of its charge, it has an SSD and 8 GB of memory', ('My PC', 'This PC')),
    'cds':     ('/images/pcm-feat-cds-v36.webp', 1272, 668, 'The CDs tab in 365 PC Manager on a PC with no CD drive: it explains that a plug-in USB CD drive works, under the music player (a sample library)', ('Music &amp; games', 'the CDs tab')),
    'daydate': ('/images/pcm-feat-daydate-v36.webp', 1272, 976, 'Screensaver and photos in 365 PC Manager: the Day and date screensaver picked, its preview showing Thursday, 8 October 2026, Afternoon, 4:47pm, with Start after 5, 10, 15 or 30 minutes and Use this, Try it now and Its settings buttons', ('Photos &amp; files', 'Screensaver &amp; photos')),
    'shares':  ('/images/pcm-feat-shares-v37.webp', 1296, 988, 'Shared folders in 365 PC Manager: this PC has Windows 11 24H2, which blocks folders shared without a password and insists on signed connections; NAS Photos on drive P opens fine, OFFICE-PC Accounts turned down the username or password, OLD-NAS Public is blocked because it lets anyone in without a password, each with a button to read the fix', ('Internet &amp; email', 'Shared folders')),
    # 13 Oct 2026 (owner: "do them all"): the boxes on the battery, is-it-down, Windows 10, Wi-Fi and startup pages
    'isitdown': ('/images/pcm-feat-isitdown-v36.webp', 1272, 1444, 'Is it down, or just me? in 365 PC Manager saying one service isn&rsquo;t reaching this PC and the rest are fine: Gmail, Outlook and Microsoft 365, BBC iPlayer, Facebook, WhatsApp, Instagram, YouTube, Amazon, Spotify and X working, Netflix working for everyone else but not reachable from this PC, and Zoom working with some people having problems', ('Internet &amp; email', 'Is it down, or just me?')),
    'thispcwin': ('/images/pcm-feat-thispcwin-v36.webp', 1272, 296, 'The Windows rows on This PC in 365 PC Manager: Windows 11 Pro 26H2, already on Windows 11, Windows updates until 10 October 2028 for version 26H2, and start-up certificates up to date', ('My PC', 'This PC')),
    'netcheck': ('/images/pcm-feat-netcheck-v36.webp', 1272, 824, 'Network check in 365 PC Manager saying your connection is set up well: the connection, a lag test with Run the lag test and Full speed test buttons, and settings that matter such as no VPN running and which DNS looks up web addresses', ('Internet &amp; email', 'Network check')),
    'battery': ('/images/pcm-feat-keepreplace-v36.webp', 1272, 848, 'This PC in 365 PC Manager on a sample Dell Latitude 7490 laptop: the battery holds about 61% of its original charge, alongside the drive check and whether it can move to Windows 11 for free', ('My PC', 'This PC')),
    'startup': ('/images/pcm-feat-startup-v36.webp', 1272, 724, 'What starts with Windows in 365 PC Manager: 10 programs start with Windows, listed by name - Microsoft OneDrive, Epic Games Launcher, Steam, NVIDIA Broadcast, QuickLook and Signal', ('My PC', 'Startup')),
}

# the picture's caption, where "catching it" doesn't fit
CAPS = {'updates': 'The real app, on our office PC.', 'remote': 'The real app, on our office PC (our own support program is the one listed).', 'radio': 'The real app (a sample PC).', 'passwords': 'The real app, on our office PC.', 'qr': 'The real app, on our office PC.', 'wificard': 'The real app (sample details).', 'alarm': 'The real app&rsquo;s alarm (a sample setting).', 'hometimer': 'The real app&rsquo;s timer (a sample setting).', 'winsafety': 'The real app, on our office PC (Malwarebytes is the antivirus there).', 'gaming': 'The real app, on our office PC: it caught the power mode holding games back.', 'phototools': 'The real app, on our office PC.', 'officelicence': 'The real app, on our office PC.', 'shares': 'The real app (sample shared folders).', 'daydate': 'The real app, with the Day and date screensaver in its preview.', 'isitdown': 'The real app (a sample check).', 'thispcwin': 'The real app, on our office PC.', 'netcheck': 'The real app, on our office PC, which is on a cable; on Wi-Fi it shows the signal, band and link speed as well.', 'startup': 'The real app, on our office PC. In the free version the list is to look at; switching programs off from the app comes with the paid version.', 'battery': 'The real app on a sample laptop: the battery holds about 61% of its original charge.'}
# wave 2 (13 Oct 2026, owner: "yes start with number 1"): Devices on your network, for the EE-hub printer and CCTV pages
# 30 Oct 2026: Updates for your programs sits further down the Programs check page - the same real screenshot, captioned so
SHOTS['appupdates'] = ('/images/pcm-feat-programs-v36.webp', 1272, 1168, 'The Programs check page in 365 PC Manager: two security programs protecting at once, McAfee LiveSafe and Norton 360, then programs this PC doesn&rsquo;t need and one that no longer gets security fixes. Updates for your programs is further down the same page', ('Safety', 'Programs check'))
CAPS['appupdates'] = 'The real app&rsquo;s Programs check page (a sample PC); Updates for your programs is further down the same page.'
# 30 Oct 2026: real build-47 screens (session audit47): Hardware on This PC (our office PC), Duplicates (sample files, banner cropped)
SHOTS['hardware'] = ('/images/pcm-feat-hardware-v47.webp', 704, 494, 'This PC in 365 PC Manager on our office PC: the processor, memory and four drives, all healthy, the graphics card, and Hardware saying Windows reports no faults, with a note that Windows has no driver for one gadget plugged in once - nothing to do unless it should work', ('My PC', 'This PC'))
CAPS['hardware'] = 'The real app, on our office PC.'
SHOTS['dupes'] = ('/images/pcm-feat-dupes-v47.webp', 752, 484, 'Duplicate photos and music in 365 PC Manager: 4 extra copies taking 21 MB - a song and a photo saved more than once, exactly the same file each time, each showing the copy that stays and where the extras are, and a note that nothing is deleted', ('My PC', 'Duplicate photos &amp; music'))
CAPS['dupes'] = 'The real app (sample files).'
SHOTS['devices'] = ('/images/pcm-feat-devices-v40.webp', 1272, 1334, 'Devices on your network in 365 PC Manager: 4 devices found in 9 seconds on a cable connection - the router (Linksys, 192.168.1.1), a phone hiding its identity with a private Wi-Fi address and an ASUS device - and the network printer this PC has set up, an HP ENVY Photo 6200', ('Internet &amp; email', 'Devices on your network'))
CAPS['devices'] = 'The real app, on our office network.'
# 28 Oct 2026 (PC-problem sweep): Photos & files > Backup, rendered from build 47 (PCM_SNAPTABS=backup) on our office PC
SHOTS['backup'] = ('/images/pcm-feat-backup-v47.webp', 736, 430, 'Backup in 365 PC Manager on our office PC: Windows Backup and Restore is switched on, last completed 25 Oct 2026; the important files come to about 6.6 GB, with each drive&rsquo;s free space, including a USB drive with 84.4 GB free', ('Photos &amp; files', 'Backup'))
CAPS['backup'] = 'The real app, on our office PC.'
# 21 Oct 2026: Storage & space, cut from the real app screen in the free-up-space film (file names were blurred there)
SHOTS['storage'] = ('/images/pcm-feat-storage-v41.webp', 1116, 800, 'Storage and space in 365 PC Manager: drive C, the Windows drive, is 90% full with 85.6 GB free of 893.2 GB, the other drives each show how full they are, temporary files come to 375 MB, with Clear temporary files and Scan for my biggest files buttons and the biggest files found, each with Open, Folder, Move and Delete (file names blurred)', ('Tools', 'Storage &amp; space'))
CAPS['storage'] = 'The real app, on our office PC (file names blurred).'
# 17 Oct 2026 (36.4 keyword wave): cropped from the SIGNED 36.4 exe's renders at 1x (scratchpad sp433 make_feat.py)
SHOTS['reliability'] = ('/images/pcm-feat-reliability-v41.webp', 720, 538, 'What keeps going wrong in 365 PC Manager on a sample PC: Windows rates it 4.2 out of 10, Microsoft Outlook crashed 9 times and froze 4 times in the last 30 days, Microsoft Edge froze twice and HP Smart crashed once, with 3 blue screens, one unexpected shutdown and one update that failed to install', ('My PC', 'What keeps going wrong'))
SHOTS['laptopheat'] = ('/images/pcm-feat-laptopheat-v41.webp', 720, 504, 'Temperatures in 365 PC Manager on a sample laptop: something is running hot - its hard drive is at 61&deg;C, too hot, while its Samsung SSD is fine at 58&deg;C against its maker&rsquo;s warning level of 82&deg;C, and inside the laptop Windows is limiting the processor to 72% of its speed to cool it down', ('My PC', 'Temperatures'))
SHOTS['drivehealth'] = ('/images/pcm-feat-drivehealth-v41.webp', 720, 388, 'This PC and Temperatures in 365 PC Manager on our office PC: two Samsung NVMe SSDs, both healthy, at 59&deg;C and 51&deg;C, each against its maker&rsquo;s own warning level of 86&deg;C and 82&deg;C', ('My PC', 'This PC, and Temperatures'))
SHOTS['gputemps'] = ('/images/pcm-feat-gputemps-v41.webp', 720, 385, 'Temperatures in 365 PC Manager: two NVIDIA GeForce RTX 3090 graphics cards at 47&deg;C and 52&deg;C, each with a bar for its hottest temperature on each of the last 30 days, under the white line at 93&deg;C where it starts slowing itself down (sample history)', ('My PC', 'Temperatures'))
CAPS['drivehealth'] = 'The real app, on our office PC.'
CAPS['gputemps'] = 'The real app (a sample temperature history).'
SHOTS['lightshow'] = ('/images/pcm-feat-lightshow-v41.webp', 870, 530, 'The light show in 365 PC Manager&rsquo;s music window: the Dream scene, a glowing rose-window shape in pink and gold, beside the Adjust the light show panel showing Dream and the mood Follow the music, under the Picture, Dream, Mix, Scenes, Adjust and Full screen buttons', ('Music &amp; games', 'Music, then Big view, then Now playing'))
CAPS['lightshow'] = 'The real app, with the Adjust panel open (a sample tune).'
# 18 Oct 2026: the 36.3 cards from /free-pc-health-check/'s What's new (real screens from the signed build 40)
SHOTS['webcams'] = ('/images/pcm-new-webcams-v40.webp', 684, 345, 'World webcams in 365 PC Manager: cameras near Bournemouth - Salterns Marina in Poole, Swanage Bay, the Swanage lifeboat station and the Needles - each with the time it last sent a picture. Webcams provided by windy.com', ('Music &amp; games', 'Music, then Big view, then World webcams'))
CAPS['webcams'] = 'The real app. Webcam pictures from windy.com.'
SHOTS['books'] = ('/images/pcm-new-books-v40.webp', 684, 345, 'Audiobooks in 365 PC Manager: the most listened-to LibriVox books - The Art of War, Alice&rsquo;s Adventures in Wonderland, The Adventures of Tom Sawyer, Sherlock Holmes and Moby Dick - with their covers, how long each is and a My books button', ('Music &amp; games', 'Music, then Big view, then Audiobooks'))
CAPS['books'] = 'The real app. LibriVox recordings, from the Internet Archive.'


# 13 Oct 2026: clip = a 9-second silent clip of the same screen (images/pcm-clip-<clip>.mp4 + .jpg poster, made in
# reels/pcm-problem-clips-2026-10-13) shown instead of the still: muted, plays only while on screen; with reduced motion it
# never starts by itself (poster + controls).
_CLIP_JS = ('<script>(function(){var f=document.currentScript&&document.currentScript.previousElementSibling;'
            'var v=f&&f.querySelector("video");if(!v)return;function still(){v.controls=true;}'
            'if((window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)||!("IntersectionObserver" in window)){still();return;}'
            'new IntersectionObserver(function(es){for(var i=0;i<es.length;i++){if(es[i].isIntersecting){v.preload="auto";var p=v.play();'
            'if(p&&p.catch)p.catch(still);}else{v.pause();}}},{threshold:.6}).observe(v);})();</script>')


def _app_box(key, head, what_html, setup_url, note='', clip=''):
    src, w, h, alt, where = SHOTS[key]
    return (f'<div class="pfa" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:1.3rem;align-items:center;margin:.4rem 0 0;padding:1.2rem 1.3rem;'
            f'border-radius:18px;border:1px solid rgba(29,151,227,.42);background:linear-gradient(135deg,rgba(29,151,227,.10),rgba(255,255,255,.02))">'
            f'<div><p class="mono" style="margin:0 0 .4rem;font-size:.72rem;letter-spacing:.08em;color:var(--cyan-soft)">FREE &middot; WINDOWS 10 &amp; 11 &middot; NO SIGN-UP</p>'
            f'<h3 style="margin:0 0 .5rem;font-size:1.25rem;line-height:1.25">{head}</h3>{what_html}'
            f'<p style="margin:.6rem 0 0;font-size:.92rem">In the app: <b>{where[0]}</b>, then <b>{where[1]}</b>.</p>'
            f'<p style="margin:1rem 0 0;display:flex;flex-wrap:wrap;gap:.6rem"><a class="button primary" href="{setup_url}" download data-pfa-dl="{key}" style="text-decoration:none">Download 365 PC Manager free &#8595;</a>'
            f'<a class="button secondary" href="/free-pc-health-check/" style="text-decoration:none">What else it checks</a></p>'
            f'<p style="margin:.7rem 0 0;font-size:.82rem;color:var(--muted)">Made by us, a family IT firm in Bournemouth since 1995, and digitally signed by 365 Techies Ltd.{note}</p></div>'
            + (f'<figure style="margin:0"><div style="border-radius:12px;overflow:hidden;border:1px solid rgba(125,170,220,.3);box-shadow:0 22px 50px -26px rgba(0,0,0,.8);aspect-ratio:16/9;background:#060c1c">'
               f'<video muted loop playsinline preload="none" poster="/images/pcm-clip-{clip}.jpg" width="1280" height="720" aria-label="{alt}" '
               f'style="display:block;width:100%;height:100%;object-fit:cover"><source src="/images/pcm-clip-{clip}.mp4" type="video/mp4"></video></div>'
               f'<figcaption style="font-size:.72rem;color:var(--muted);margin-top:.4rem">The real app on sample PCs &middot; 9 seconds, no sound</figcaption>'
               + yt_watch.pcm_short(clip) + '</figure>' + _CLIP_JS + '</div>'
               if clip else
               f'<figure style="margin:0"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async" '
               f'style="display:block;width:100%;height:auto;border-radius:12px;border:1px solid rgba(125,170,220,.3);box-shadow:0 22px 50px -26px rgba(0,0,0,.8)">'
               f'<figcaption style="font-size:.72rem;color:var(--muted);margin-top:.4rem">{CAPS.get(key, "The real app catching it (a sample PC).")}</figcaption></figure></div>')
            +             f'<style>@media (max-width:820px){{.pfa{{grid-template-columns:1fr!important}}}}</style>'
            f'<script>(function(){{var a=document.querySelectorAll("[data-pfa-dl]");for(var i=0;i<a.length;i++)a[i].addEventListener("click",function(){{'
            f'try{{if(typeof window.gtag==="function")window.gtag("event","pcm_download_click",{{page:location.pathname,place:"feature_"+this.getAttribute("data-pfa-dl")}});}}catch(e){{}}}});}})();</script>')


def _call_us(what):
    return ('<p>' + what + ' Ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5. With your permission we '
            'connect to your Windows PC and sort it while you watch: usually the same day, remote help, usually &pound;60, and no fix, no fee.</p>')


# ============================================================ 1. Bluetooth headphones sound muffled
BT = {
    'slug': 'bluetooth-headphones-sound-muffled-on-pc',
    'title': 'Bluetooth Headphones Sound Muffled on PC? Fix | 365 Techies',
    'metaDesc': 'Bluetooth headphones sound muffled or tinny on your Windows PC, often only on calls? Windows has put them in phone-call mode. Here is the fix.',
    'ogTitle': 'Bluetooth headphones sound muffled on your PC? Here&rsquo;s why',
    'crumbName': 'Bluetooth Headphones Sound Muffled',
    'eyebrow': '// BLUETOOTH HEADPHONES SOUND MUFFLED',
    'h1': 'Bluetooth headphones <em class="grad grad--cyan">sound muffled</em> on your PC?',
    'lede': 'Your headphones sounded fine yesterday and now they sound flat, tinny or like an old phone line. They are almost never broken: Windows has switched them into phone-call mode because something wants their microphone. Here&rsquo;s how to tell, and three ways to get proper sound back.',
    'chips': ['Usually a two-minute fix', 'Free sound check app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['See remote support', '/remote-support/'],
    'ctaHead': 'Still muffled? We&rsquo;ll sort it.', 'ctaSub': 'We connect to your Windows PC and get proper sound back while you watch, usually the same day. No fix, no fee. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Most likely cause', 'Windows has switched them to phone-call (&lsquo;Hands-Free&rsquo;) mode, because an app opened their microphone.'),
        ('Are the headphones broken?', 'Almost never. The same headphones sound normal again the moment the microphone is let go.'),
        ('Quickest fix', 'Choose the &lsquo;Headphones&rsquo; output, not &lsquo;Headset &hellip; Hands-Free&rsquo;, and use the laptop&rsquo;s own microphone for calls.'),
        ('Stop it for good', 'Untick &lsquo;Hands-free Telephony&rsquo; in the headphones&rsquo; Properties. The headset microphone then stops working on that PC; you can tick it again.'),
        ('Newer kit', 'Windows 11 24H2 with a PC and headset that both support Bluetooth LE Audio keeps stereo sound during calls.'),
        ('Free check', 'The Sound check in our free 365 PC Manager app names phone-call mode when it finds it.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Muffled Bluetooth headphones on a PC? Start here',
         'html': '<p>If your Bluetooth headphones suddenly sound <strong>muffled, tinny, flat or like a phone call</strong> on your Windows PC, the cause is almost always the same: Windows has switched them out of their music mode and into their <strong>phone-call mode</strong>. It does that the moment any program opens the headphones&rsquo; microphone &mdash; a Teams or Zoom call, Discord, WhatsApp on the PC, a game&rsquo;s voice chat, or a website that asked to use your microphone.</p>'
                 '<p>You can see it for yourself. Click the <strong>speaker icon</strong> by the clock, then the small arrow next to the volume slider (on Windows 10, click the name above the slider). If your headphones appear twice &mdash; once as <strong>Headphones</strong> and once as <strong>Headset</strong> or <strong>Hands-Free</strong> &mdash; and the Headset one is ticked, that is your muffled sound.</p>'
                 '<p>It happens on Windows 10 and Windows 11, with every make: AirPods, Sony, Bose, Jabra, cheap earbuds alike. The fixes below are free and take a couple of minutes.</p>'},
        {'eyebrow': '/02 &mdash; WHY IT HAPPENS', 'h2': 'Why Windows makes them sound like a phone line',
         'html': '<p>Ordinary Bluetooth headphones have two ways of talking to a computer. <strong>Stereo mode</strong> sends good-quality music one way only, with the microphone switched off. <strong>Phone-call mode</strong> (Windows calls it Hands-Free) carries your voice both ways, but squeezes the sound down to mono at a much lower quality &mdash; roughly what a landline gives you. The two can&rsquo;t run at once on most headphones, so as soon as a program wants the microphone, Windows drops into phone-call mode and everything you hear goes muffled with it, music and game sound included.</p>'
                 '<p>The newer Bluetooth <strong>LE Audio</strong> standard fixes this: with Windows 11 version 24H2, a PC and headset that <em>both</em> support it keep stereo sound during calls. Most headphones and laptops in use today don&rsquo;t, so the fixes below are still the way.</p>'},
        {'eyebrow': '/03 &mdash; FIX 1', 'h2': 'Pick the stereo output, and a different microphone',
         'html': '<ol>'
                 '<li><strong>Choose the Headphones output.</strong> Click the speaker icon by the clock, then the arrow next to the volume slider, and pick <strong>Headphones (your headphones&rsquo; name)</strong>, not the one called Headset or Hands-Free. Or open <strong>Settings &gt; System &gt; Sound</strong> and choose it under Output.</li>'
                 '<li><strong>Give calls a different microphone.</strong> In the same Sound settings, under Input, choose the laptop&rsquo;s own microphone (often called Microphone Array) or a USB microphone, so programs stop grabbing the headset&rsquo;s.</li>'
                 '<li><strong>Tell your call program too.</strong> In Teams, Zoom or Discord, open its settings and set the speaker to your headphones and the microphone to the laptop or USB microphone. Programs remember their own choice and can ignore Windows&rsquo;.</li>'
                 '</ol><p>Play some music. If it sounds full again, you&rsquo;re done: the headphones were never broken.</p>'},
        {'eyebrow': '/04 &mdash; FIX 2', 'h2': 'Keeps switching back? Turn off phone-call mode for good',
         'html': '<p>If a program keeps flipping the headphones back into phone-call mode, you can switch that mode off for those headphones on this PC. The trade-off: their built-in microphone stops working on the PC (it still works with your phone), so use the laptop&rsquo;s microphone for calls.</p>'
                 '<ol><li><strong>Open the classic Devices and Printers window.</strong> Press <strong>Windows key + R</strong>, paste <strong>shell:::{A8A91A66-3A7D-4424-8D24-04E180695C7A}</strong> and press Enter.</li>'
                 '<li><strong>Open the headphones&rsquo; Properties.</strong> Right-click your headphones and choose <strong>Properties</strong>, then the <strong>Services</strong> tab.</li>'
                 '<li><strong>Untick Hands-free Telephony</strong> and press OK. Windows may take a few seconds to reconnect them.</li></ol>'
                 '<p>Changed your mind? Tick it again the same way and the headset microphone comes back.</p>'},
        {'eyebrow': '/05 &mdash; FIX 3', 'h2': 'Still muffled with no microphone in use?',
         'html': '<ul><li><strong>Remove and pair them again.</strong> In Settings &gt; Bluetooth &amp; devices, remove the headphones, put them in pairing mode and add them again. That clears a muddled connection.</li>'
                 '<li><strong>Update the Bluetooth driver.</strong> Get it from your PC or laptop maker&rsquo;s support page for your model, or from Windows Update &gt; Advanced options &gt; Optional updates.</li>'
                 '<li><strong>Turn off sound effects you didn&rsquo;t ask for.</strong> In Sound settings, open the headphones and switch off Audio enhancements, then compare.</li>'
                 '<li><strong>Use a headset with its own USB dongle for calls.</strong> Headsets that come with a small USB receiver don&rsquo;t use Bluetooth&rsquo;s phone-call mode at all, so they keep good sound and a microphone together.</li></ul>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_SOUND__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the sound is still muffled after all three fixes, or the headphones keep dropping out, it&rsquo;s worth a proper look.')
                 + '<p>It may also be the PC&rsquo;s own Bluetooth: older laptops and cheap plug-in Bluetooth adapters can struggle, and a modern adapter costs little. We&rsquo;ll tell you honestly which it is.</p>'},
    ],
    'howToName': 'How to fix muffled Bluetooth headphones on a Windows PC',
    'howToSteps': [
        {'name': 'Check which mode Windows is using', 'text': 'Click the speaker icon by the clock and the arrow next to the volume slider. If your headphones are listed twice and the Headset or Hands-Free one is ticked, Windows has put them in phone-call mode.'},
        {'name': 'Choose the Headphones output', 'text': 'Pick Headphones (your headphones&rsquo; name) instead, or choose it in Settings, System, Sound, under Output.'},
        {'name': 'Use a different microphone for calls', 'text': 'In Sound settings, under Input, choose the laptop&rsquo;s own microphone or a USB microphone, and set the same in Teams, Zoom or Discord.'},
        {'name': 'Turn off Hands-free Telephony if it keeps switching', 'text': 'Press Windows key + R, paste shell:::{A8A91A66-3A7D-4424-8D24-04E180695C7A}, right-click the headphones, choose Properties, then Services, and untick Hands-free Telephony. The headset microphone then stops working on that PC.'},
        {'name': 'Pair them again and update the Bluetooth driver', 'text': 'Remove the headphones in Settings, Bluetooth &amp; devices, pair them again, and get the latest Bluetooth driver from your PC maker or Windows Update&rsquo;s optional updates.'},
    ],
    'faqs': [
        {'q': 'Why do my headphones sound fine until I join a Teams or Zoom call?', 'a': '<p>Because the call opens the headphones&rsquo; microphone, and on most Bluetooth headphones Windows can only use the microphone in phone-call mode, which is mono and much lower quality. Set the call program&rsquo;s microphone to the laptop&rsquo;s own, and the headphones stay in stereo.</p>'},
        {'q': 'Why do my Bluetooth headphones sound muffled in games?', 'a': '<p>Usually a voice chat &mdash; Discord, or the game&rsquo;s own &mdash; has opened the headset microphone, so Windows switched to phone-call mode for everything, game sound included. Point the chat at another microphone, or untick Hands-free Telephony as in fix 2.</p>'},
        {'q': 'Will unticking Hands-free Telephony break anything?', 'a': '<p>Only the headphones&rsquo; own microphone on this PC: it stops working there. Sound to the headphones gets better, and they still work normally with your phone. Tick it again any time to undo it.</p>'},
        {'q': 'Are my headphones faulty?', 'a': '<p>Almost certainly not, if they sound fine on your phone or sound normal again once the call ends. That is phone-call mode, not a fault.</p>'},
        {'q': 'Does it happen with AirPods?', 'a': '<p>Yes. On a Windows PC, AirPods use the same two modes as any Bluetooth headphones, so they go muffled whenever a program uses their microphone.</p>'},
        {'q': 'Can I have good sound and the headset microphone at the same time?', 'a': '<p>With ordinary Bluetooth headphones, no &mdash; that is a limit of how they connect. A headset with its own USB dongle can, and so can a PC and headset that both support Bluetooth LE Audio on Windows 11 24H2.</p>'},
        {'q': 'Does this work on Windows 10?', 'a': '<p>Yes. The cause and the fixes are the same; only the Settings screens look a little different.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC, set the right sound devices and test them with you, usually the same day. Remote help is usually &pound;60 and no fix, no fee. Ring 01202 775566.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/webcam-mic-test/">test your webcam and microphone</a>, <a href="/how-to-use-microsoft-teams/">using Microsoft Teams</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/remote-support/">remote support</a>.</p>',
}

# ============================================================ 2. Monitor stuck at 60Hz
HZ = {
    'slug': 'monitor-stuck-at-60hz',
    'title': '144Hz Monitor Stuck at 60Hz in Windows 11? Fix | 365 Techies',
    'metaDesc': 'Bought a 144Hz or 165Hz monitor but Windows says 60Hz? It&rsquo;s usually one setting, the cable, or the socket it&rsquo;s plugged into. The fix, in order.',
    'ogTitle': 'Monitor stuck at 60Hz? Here&rsquo;s the fix',
    'crumbName': 'Monitor Stuck at 60Hz',
    'eyebrow': '// MONITOR STUCK AT 60HZ',
    'h1': 'Monitor <em class="grad grad--cyan">stuck at 60Hz</em>?',
    'lede': 'You paid for a 144Hz, 165Hz or 240Hz monitor, but Windows says 60Hz and games don&rsquo;t feel any smoother. The monitor is almost never faulty: it&rsquo;s a setting, the cable, the socket, or the graphics driver. Here&rsquo;s the order to check them in.',
    'chips': ['Usually a five-minute fix', 'Free screen check app', 'Gaming PC tune-ups in Dorset'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Gaming PC tune-up', '/gaming-pc-tune-up/'],
    'ctaHead': 'Still stuck at 60Hz? We&rsquo;ll sort it.', 'ctaSub': 'We connect to your Windows PC and get the screen running at its proper rate while you watch. No fix, no fee. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Is the monitor faulty?', 'Rarely. Windows has set it to 60Hz, or the cable, socket or driver can&rsquo;t carry more.'),
        ('First check', 'Settings &gt; System &gt; Display &gt; Advanced display &gt; Choose a refresh rate.'),
        ('144Hz not in the list?', 'Then it&rsquo;s the cable, the socket or the graphics driver &mdash; work down the fixes below.'),
        ('Desktop trap', 'The screen plugged into the motherboard&rsquo;s socket instead of the graphics card&rsquo;s.'),
        ('Laptop trap', 'Some laptops drop the screen to 60Hz on battery: plug the charger in and check again.'),
        ('Free check', 'The Screen check in our free 365 PC Manager app shows the rate each screen runs at and the best one Windows offers.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Monitor stuck at 60Hz? Start here',
         'html': '<p>When you plug in a new monitor, Windows usually starts it at a safe <strong>60Hz</strong> &mdash; sixty pictures a second &mdash; even if it can do 144Hz or more. So the first thing to check is simply what Windows has chosen.</p>'
                 '<p>On Windows 11, open <strong>Settings &gt; System &gt; Display &gt; Advanced display</strong>. Pick the right screen at the top if you have more than one, then look at <strong>Choose a refresh rate</strong>. On Windows 10 it&rsquo;s <strong>Settings &gt; System &gt; Display &gt; Advanced display settings</strong>.</p>'
                 '<p>If 144Hz (or whatever your monitor promises) is in that list, choose it and you&rsquo;re done. If the list stops at 60Hz, something between the computer and the screen can&rsquo;t carry more, and the fixes below find what.</p>'},
        {'eyebrow': '/02 &mdash; WHY IT HAPPENS', 'h2': 'Why a fast monitor runs at 60Hz',
         'html': '<ul><li><strong>Windows picked 60Hz.</strong> It plays safe with a new screen and never raises the rate on its own.</li>'
                 '<li><strong>The cable or socket can&rsquo;t carry it.</strong> Older HDMI sockets and cables often can&rsquo;t send more than 60Hz at higher resolutions, and many monitors only allow their top rate over DisplayPort.</li>'
                 '<li><strong>It&rsquo;s plugged into the wrong socket.</strong> On a desktop with a graphics card, the sockets near the USB ports belong to the motherboard, not the graphics card.</li>'
                 '<li><strong>The graphics driver is missing.</strong> If Windows is using its own basic display driver, it only offers 60Hz.</li>'
                 '<li><strong>Something in between limits it.</strong> Docking stations, USB-C hubs and adapters often cap the refresh rate.</li></ul>'},
        {'eyebrow': '/03 &mdash; THE FIXES', 'h2': 'Get it running at its proper rate, in order',
         'html': '<ol>'
                 '<li><strong>Choose the refresh rate.</strong> Settings &gt; System &gt; Display &gt; Advanced display &gt; Choose a refresh rate, and pick the highest. Windows asks whether to keep it; say yes if the picture looks right.</li>'
                 '<li><strong>Use the graphics card&rsquo;s socket.</strong> On a desktop, plug the monitor into the sockets on the graphics card &mdash; usually a row lower down on the back &mdash; not the ones beside the USB ports.</li>'
                 '<li><strong>Use the right cable.</strong> Use the DisplayPort cable that came with the monitor, or an HDMI cable marked Premium High Speed or Ultra High Speed into an HDMI 2.0 or 2.1 socket. Leave out adapters and docks while you test.</li>'
                 '<li><strong>Install the proper graphics driver.</strong> Right-click Start, choose Device Manager, open Display adapters. If it says Microsoft Basic Display Adapter, install the driver from NVIDIA, AMD or Intel, or your PC maker&rsquo;s support page.</li>'
                 '<li><strong>Check the monitor&rsquo;s own menu.</strong> Some monitors need their high-refresh or DisplayPort setting switched on in their own buttons-and-menu, and a few hide their top rate behind an overclock option. The manual says which.</li>'
                 '</ol><p>After each step, go back to Choose a refresh rate and see if the higher number has appeared.</p>'},
        {'eyebrow': '/04 &mdash; LAPTOPS', 'h2': 'On a laptop: check it on the charger',
         'html': '<p>Many laptops lower the screen&rsquo;s refresh rate on battery to make it last longer, and some show a <strong>Dynamic</strong> option that changes the rate on its own. Plug the charger in, then look at Choose a refresh rate again. For a second, external screen, the same cable and socket rules apply: a USB-C or Thunderbolt socket with DisplayPort, or the laptop&rsquo;s HDMI socket if it is HDMI 2.0 or newer.</p>'},
        {'eyebrow': '/05 &mdash; BLURRY TOO?', 'h2': 'Text blurry as well? Check the size',
         'html': '<p>A screen looks its sharpest at its own size &mdash; its <strong>native resolution</strong>, the one Windows marks <strong>(Recommended)</strong> under Settings &gt; System &gt; Display &gt; Display resolution. Running a 2560&nbsp;&times;&nbsp;1440 monitor at 1920&nbsp;&times;&nbsp;1080 makes text soft and fuzzy. If you lowered it to make things bigger, set it back to the recommended size and use <strong>Scale</strong> on the same page instead: it makes everything bigger without blurring.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_SCREEN__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If it still won&rsquo;t go above 60Hz with the right cable, socket and driver, or the picture flickers or goes blank at a higher rate, we&rsquo;ll find out why.')
                 + '<p>Building or upgrading a gaming PC? Our <a href="/gaming-pc-tune-up/">gaming PC tune-up</a> sets the screen, the drivers and the power settings up properly in one go.</p>'},
    ],
    'howToName': 'How to fix a monitor stuck at 60Hz in Windows',
    'howToSteps': [
        {'name': 'Choose the refresh rate in Windows', 'text': 'Open Settings, System, Display, Advanced display, pick the screen, and choose the highest rate under Choose a refresh rate.'},
        {'name': 'Plug into the graphics card&rsquo;s socket', 'text': 'On a desktop, connect the monitor to the sockets on the graphics card, usually a row lower down on the back, not the ones beside the USB ports.'},
        {'name': 'Use a DisplayPort or high-speed HDMI cable', 'text': 'Use the DisplayPort cable that came with the monitor, or an HDMI cable marked Premium High Speed or Ultra High Speed into an HDMI 2.0 or 2.1 socket, with no adapters or docks in between.'},
        {'name': 'Install the proper graphics driver', 'text': 'In Device Manager, under Display adapters, if it says Microsoft Basic Display Adapter, install the driver from NVIDIA, AMD or Intel or your PC maker.'},
        {'name': 'Check the monitor&rsquo;s own menu', 'text': 'Switch on the monitor&rsquo;s high-refresh or DisplayPort setting in its own menu if it has one, then check Choose a refresh rate again.'},
    ],
    'faqs': [
        {'q': 'How do I know my monitor is running at 144Hz?', 'a': '<p>Windows shows it: Settings &gt; System &gt; Display &gt; Advanced display, under Choose a refresh rate. Many monitors also show the rate in their own on-screen menu. Our free 365 PC Manager app shows the rate each screen is running at too.</p>'},
        {'q': 'Can HDMI do 144Hz?', 'a': '<p>Yes, with HDMI 2.0 or 2.1 at both ends and a cable marked Premium High Speed or Ultra High Speed. Older HDMI often stops at 60Hz at higher resolutions, and some monitors only offer their top rate over DisplayPort, so DisplayPort is the safer choice.</p>'},
        {'q': 'Why did it go back to 60Hz after an update or a restart?', 'a': '<p>Usually a graphics driver update reset the setting, or Windows briefly used its basic driver. Set it again in Advanced display; if the higher rate has gone from the list, reinstall the graphics driver.</p>'},
        {'q': 'Why does my laptop screen only show 60Hz?', 'a': '<p>Many laptops lower the rate on battery to save power. Plug the charger in and check again; a Dynamic option means the laptop changes it as it goes.</p>'},
        {'q': 'Is 60Hz bad for ordinary use?', 'a': '<p>No. For email, browsing and films, 60Hz is fine. A higher rate makes the pointer, scrolling and games feel smoother, which is why it matters most for gaming.</p>'},
        {'q': 'Does a higher refresh rate use more electricity?', 'a': '<p>A little, mostly through the graphics card working harder in games. See <a href="/how-much-does-it-cost-to-run-a-pc-uk/">what a PC costs to run</a> for the bigger picture.</p>'},
        {'q': 'Can you set it up for me?', 'a': '<p>Yes. We connect to your Windows PC remotely and set the screen, driver and settings up while you watch, usually the same day. Remote help is usually &pound;60 and no fix, no fee. Ring 01202 775566.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/refresh-rate-test/">free refresh rate test</a>, <a href="/how-to-set-up-a-second-monitor/">setting up a second monitor</a>, <a href="/gaming-pc-tune-up/">gaming PC tune-up</a>, <a href="/gaming-pc-slow-wont-load-games/">games running slow</a>, <a href="/pc-benchmark/">free PC benchmark</a>, <a href="/computer-spec-checker/">check your PC&rsquo;s specs</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}

# ============================================================ 3. Documents stuck in the print queue
PQ = {
    'slug': 'documents-stuck-in-print-queue',
    'title': 'Document Stuck in Print Queue? How to Clear It | 365 Techies',
    'metaDesc': 'A document stuck in the Windows print queue holds up everything behind it. How to clear it: Cancel all, restart the Print Spooler, then empty the queue.',
    'ogTitle': 'Document stuck in the print queue? Here&rsquo;s how to clear it',
    'crumbName': 'Document Stuck in Print Queue',
    'eyebrow': '// DOCUMENT STUCK IN THE PRINT QUEUE',
    'h1': 'Document <em class="grad grad--cyan">stuck in the print queue</em>?',
    'lede': 'Nothing will print, and one document sits in the queue saying Printing, Error or Deleting forever. That one stuck document is holding up everything behind it. Here&rsquo;s how to clear it, from a one-click cancel to emptying the queue by hand.',
    'chips': ['Usually a one-minute fix', 'Free printer check app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['See remote support', '/remote-support/'],
    'ctaHead': 'Still stuck? We&rsquo;ll clear it.', 'ctaSub': 'We connect to your Windows PC and get it printing again while you watch, often the same day. No fix, no fee. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Why nothing prints', 'One stuck document at the front of the queue holds up everything behind it.'),
        ('First fix', 'Open the print queue and choose Cancel all, then switch the printer off and on.'),
        ('Says &lsquo;Deleting&rsquo; forever?', 'Restart the PC, or restart the Print Spooler service.'),
        ('Last resort', 'Stop the Print Spooler and empty C:\\Windows\\System32\\spool\\PRINTERS.'),
        ('Will I lose anything?', 'Only the stuck print jobs. Your documents are untouched; print them again.'),
        ('Free check', 'The Printers tool in our free 365 PC Manager app shows stuck documents and cancels just those.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Document stuck in the print queue? Start here',
         'html': '<p>Windows prints one document at a time, in order. If the one at the front gets stuck &mdash; the printer went offline halfway through, ran out of paper, or choked on a big file &mdash; <strong>everything behind it waits</strong>, and nothing comes out at all.</p>'
                 '<p>Most of the time, cancelling the stuck document is enough. On Windows 11, open <strong>Settings &gt; Bluetooth &amp; devices &gt; Printers &amp; scanners</strong>, click your printer, then <strong>Open print queue</strong>. Click the three dots and choose <strong>Cancel all</strong>, or right-click the stuck document and choose <strong>Cancel</strong>. Then switch the printer off for ten seconds and on again.</p>'
                 '<p>If the document still sits there saying <strong>Deleting</strong>, or comes back, Windows&rsquo; printing service itself is stuck, and the fixes below clear it.</p>'},
        {'eyebrow': '/02 &mdash; WHY IT HAPPENS', 'h2': 'Why print jobs get stuck',
         'html': '<ul><li><strong>The printer dropped off mid-job</strong> &mdash; switched off, asleep, or lost the Wi-Fi.</li>'
                 '<li><strong>Paper, ink or a jam</strong> stopped it, and the job didn&rsquo;t recover when you sorted it.</li>'
                 '<li><strong>A big or unusual file</strong> &mdash; a long PDF, a photo, a web page &mdash; was more than the driver could handle.</li>'
                 '<li><strong>The Print Spooler got stuck.</strong> That is the Windows service that holds the queue. When it hangs, it can&rsquo;t let go of the job.</li></ul>'},
        {'eyebrow': '/03 &mdash; THE FIXES', 'h2': 'Clear the queue, in order',
         'html': '<ol>'
                 '<li><strong>Cancel it in the print queue.</strong> Settings &gt; Bluetooth &amp; devices &gt; Printers &amp; scanners &gt; your printer &gt; Open print queue, then Cancel all. On Windows 10 it&rsquo;s Settings &gt; Devices &gt; Printers &amp; scanners.</li>'
                 '<li><strong>Switch the printer off and on.</strong> Leave it off for ten seconds, so it drops any half-received job.</li>'
                 '<li><strong>Restart the PC.</strong> A full restart restarts Windows&rsquo; printing service and clears most stuck jobs.</li>'
                 '<li><strong>Restart the Print Spooler.</strong> Press Windows key + R, type <strong>services.msc</strong> and press Enter. Find <strong>Print Spooler</strong>, right-click it and choose <strong>Restart</strong>.</li>'
                 '<li><strong>Empty the queue by hand.</strong> In the same Services window, right-click Print Spooler and choose <strong>Stop</strong>. Open <strong>C:\\Windows\\System32\\spool\\PRINTERS</strong> (Windows asks for permission; say Continue), delete everything inside it &mdash; not the folder itself &mdash; then go back and <strong>Start</strong> Print Spooler.</li>'
                 '</ol><p>Then print a test page. The files you deleted were only the stuck print jobs, never your documents.</p>'},
        {'eyebrow': '/04 &mdash; THE COMMAND WAY', 'h2': 'Prefer to type it? Three commands',
         'html': '<p>Step 5 can be done in one go. Click Start, type <strong>cmd</strong>, right-click Command Prompt and choose <strong>Run as administrator</strong>, then type these three lines, pressing Enter after each:</p>'
                 '<pre style="white-space:pre-wrap;overflow-x:auto;padding:.9rem 1rem;border-radius:10px;background:rgba(0,0,0,.35);border:1px solid rgba(125,170,220,.22)"><code>net stop spooler\ndel /Q /F /S "%systemroot%\\System32\\spool\\PRINTERS\\*"\nnet start spooler</code></pre>'
                 '<p>The first stops the printing service, the second deletes the stuck jobs, and the third starts it again.</p>'},
        {'eyebrow': '/05 &mdash; STILL NOT PRINTING?', 'h2': 'Queue clear but still not printing?',
         'html': '<p>If the queue is empty and new documents get stuck again, the printer itself is usually offline or its driver needs reinstalling. Our guides cover the common causes: <a href="/printer-disappeared-after-windows-update/">printer disappeared after a Windows update</a>, <a href="/why-does-my-printer-keep-disconnecting/">printer keeps disconnecting</a>, and <a href="/printer-support/">every printer problem, by symptom</a>.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_PRINTER__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If documents keep getting stuck, or the Print Spooler keeps stopping on its own, it&rsquo;s usually a printer driver that needs replacing properly.')},
    ],
    'howToName': 'How to clear a document stuck in the Windows print queue',
    'howToSteps': [
        {'name': 'Cancel it in the print queue', 'text': 'Open Settings, Bluetooth &amp; devices, Printers &amp; scanners, choose your printer, then Open print queue, and choose Cancel all.'},
        {'name': 'Switch the printer off and on', 'text': 'Leave the printer off for ten seconds so it drops any half-received job, then switch it on again.'},
        {'name': 'Restart the PC', 'text': 'A full restart restarts Windows&rsquo; printing service and clears most stuck jobs.'},
        {'name': 'Restart the Print Spooler', 'text': 'Press Windows key + R, type services.msc, find Print Spooler, right-click it and choose Restart.'},
        {'name': 'Empty the queue by hand', 'text': 'Stop Print Spooler, delete everything inside C:\\Windows\\System32\\spool\\PRINTERS (not the folder), then start Print Spooler again and print a test page.'},
    ],
    'faqs': [
        {'q': 'Why does it say Deleting but never goes?', 'a': '<p>Windows&rsquo; printing service, the Print Spooler, has got stuck holding the job. Restarting the PC or the Print Spooler usually lets it go; emptying the spool folder always does.</p>'},
        {'q': 'Will clearing the print queue delete my document?', 'a': '<p>No. The queue only holds a copy made for the printer. Your document is wherever you saved it; just print it again.</p>'},
        {'q': 'Is it safe to delete the files in spool\\PRINTERS?', 'a': '<p>Yes, with the Print Spooler stopped first. They are only waiting print jobs. Don&rsquo;t delete the PRINTERS folder itself or anything else in System32.</p>'},
        {'q': 'Why does it keep happening?', 'a': '<p>Usually a printer that drops off the Wi-Fi mid-job, or a driver that struggles with some files. Giving the printer a fixed connection and reinstalling its driver from the maker&rsquo;s website normally stops it.</p>'},
        {'q': 'What if the Print Spooler keeps stopping?', 'a': '<p>That points to a faulty printer driver. Removing the printer, deleting its driver and installing the maker&rsquo;s current one fixes most cases. We can do that remotely.</p>'},
        {'q': 'Does this work on Windows 10?', 'a': '<p>Yes. The Print Spooler and the spool folder are the same; on Windows 10 the printers are under Settings &gt; Devices &gt; Printers &amp; scanners.</p>'},
        {'q': 'Can you clear it remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC and get it printing while you watch, often the same day. Remote help is usually &pound;60 and no fix, no fee. Ring 01202 775566.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/printer-support/">printer support</a>, <a href="/printer-offline/">printer says offline</a>, <a href="/printer-disappeared-after-windows-update/">printer disappeared after a Windows update</a>, <a href="/why-does-my-printer-keep-disconnecting/">printer keeps disconnecting</a>, <a href="/how-to-set-up-a-printer/">how to set up a printer</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/remote-support/">remote support</a>.</p>',
}


# ============================================================ 4. What a PC costs to run (UK calculator)
def _p(watts, hours, days=1):
    """Cost in pence of `watts` for `hours` a day over `days`, at PRICE_P."""
    return watts / 1000.0 * hours * days * PRICE_P

def _money(pence):
    return ('&pound;%.2f' % (pence / 100)) if pence >= 100 else ('%.1fp' % pence)

def _year(pence_day):
    return '&pound;%d' % round(pence_day * 365 / 100)

# the worked examples: (what, watts while on, hours a day) - typical figures, said so on the page
_EX = [
    ('A laptop for email and browsing', 30, 6),
    ('An office desktop and its screen', 80, 8),
    ('A gaming PC and screen, 3 hours of games', 380, 3),
    ('A desktop left on day and night, mostly idle', 80, 24),
]
_EX_ROWS = "".join(
    f'<tr><th scope="row">{w}</th><td>{n}&nbsp;W, {h} hours a day</td><td>{_money(_p(n, 1))}</td><td>{_money(_p(n, h))}</td><td>{_year(_p(n, h))}</td></tr>'
    for w, n, h in _EX)

_CALC = ('<div class="pcc" id="pcc">'
         '<div class="pcc__in">'
         '<label class="pcc__f"><span>What kind of computer?</span><select id="pcc-kind">'
         '<option value="30">Laptop, email and browsing (about 30 W)</option>'
         '<option value="60">Laptop working hard (about 60 W)</option>'
         '<option value="80" selected>Office desktop and screen (about 80 W)</option>'
         '<option value="120">Gaming PC, browsing (about 120 W)</option>'
         '<option value="380">Gaming PC and screen, gaming (about 380 W)</option>'
         '<option value="550">High-end gaming PC, gaming (about 550 W)</option>'
         '<option value="custom">I know the watts</option></select></label>'
         '<label class="pcc__f"><span>Watts</span><input id="pcc-w" type="number" min="1" max="3000" step="1" value="80" inputmode="numeric"></label>'
         '<label class="pcc__f"><span>Hours a day</span><input id="pcc-h" type="number" min="0.5" max="24" step="0.5" value="8" inputmode="decimal"></label>'
         f'<label class="pcc__f"><span>Price a unit (p per kWh)</span><input id="pcc-p" type="number" min="1" max="100" step="0.01" value="{PRICE_P}" inputmode="decimal"></label>'
         '</div>'
         '<div class="pcc__out" aria-live="polite">'
         '<div><b id="pcc-hr">&ndash;</b><span>an hour</span></div><div><b id="pcc-day">&ndash;</b><span>a day</span></div>'
         '<div><b id="pcc-mo">&ndash;</b><span>a month</span></div><div><b id="pcc-yr">&ndash;</b><span>a year</span></div></div>'
         f'<p class="pcc__note">At your price a unit, from the watts and hours above. Standing charge not included: you pay that whether the PC is on or not. '
         f'The price filled in is the price cap for {PRICE_FROM} ({PRICE_SRC}, Direct Debit, average across Great Britain); your bill shows your own. Nothing you type leaves this page.</p>'
         '</div>'
         '<style>.pcc{margin:1rem 0 0;padding:1.2rem 1.25rem;border-radius:18px;border:1px solid rgba(29,151,227,.42);background:linear-gradient(135deg,rgba(29,151,227,.10),rgba(255,255,255,.02))}'
         '.pcc__in{display:grid;grid-template-columns:2fr 1fr 1fr 1.2fr;gap:.8rem}.pcc__f{display:flex;flex-direction:column;gap:.35rem;font-size:.86rem;color:var(--muted)}'
         '.pcc__f select,.pcc__f input{min-height:46px;padding:.55rem .7rem;border-radius:10px;border:1px solid rgba(125,170,220,.35);background:rgba(0,0,0,.3);color:var(--ink,#eaf4ff);font:inherit;font-size:1rem}'
         '.pcc__out{margin:1.1rem 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.7rem}'
         '.pcc__out div{padding:.9rem .8rem;border-radius:14px;border:1px solid rgba(125,170,220,.22);background:rgba(255,255,255,.03);text-align:center}'
         '.pcc__out b{display:block;font-size:1.6rem;line-height:1.15;font-variant-numeric:tabular-nums;color:var(--ink,#eaf4ff)}'
         '.pcc__out span{display:block;margin-top:.2rem;font-size:.8rem;color:var(--muted)}'
         '.pcc__note{margin:.9rem 0 0;font-size:.8rem;line-height:1.5;color:var(--muted)}.pcc__note a{color:var(--cyan-soft)}'
         '@media (max-width:760px){.pcc__in{grid-template-columns:1fr 1fr}.pcc__in .pcc__f:first-child{grid-column:1/-1}.pcc__out{grid-template-columns:1fr 1fr}}</style>'
         '<script>(function(){var k=document.getElementById("pcc-kind"),w=document.getElementById("pcc-w"),h=document.getElementById("pcc-h"),p=document.getElementById("pcc-p");if(!k)return;'
         'function m(pence){if(!isFinite(pence)||pence<0)return "\\u2013";if(pence<100)return pence.toFixed(1)+"p";var l=pence/100;return "\\u00a3"+(l<10?l.toFixed(2):Math.round(l).toLocaleString("en-GB"));}'   # as the table: 0.1p, pennies under GBP 10, whole pounds above
         'function go(){var W=+w.value,H=Math.min(24,+h.value),P=+p.value,hr=W/1000*P,day=hr*H;'
         'document.getElementById("pcc-hr").textContent=m(hr);document.getElementById("pcc-day").textContent=m(day);'
         'document.getElementById("pcc-mo").textContent=m(day*365/12);document.getElementById("pcc-yr").textContent=m(day*365);}'
         'k.addEventListener("change",function(){if(k.value!=="custom")w.value=k.value;go();});'
         '[w,h,p].forEach(function(x){x.addEventListener("input",function(){if(x===w)k.value="custom";go();});});go();})();</script>')

PC = {
    'slug': 'how-much-does-it-cost-to-run-a-pc-uk',
    'title': 'How Much Does a PC Cost to Run? UK Calculator | 365 Techies',
    'metaDesc': f'What your PC or gaming PC costs to run at today&rsquo;s UK price cap ({PRICE_P}p a unit): an hour, a day, a year. Free calculator, plus the easy ways to cut it.',
    'ogTitle': 'How much does your PC cost to run? UK calculator',
    'crumbName': 'What a PC Costs to Run',
    'eyebrow': '// WHAT A PC COSTS TO RUN, UK PRICES',
    'h1': 'How much does your PC <em class="grad grad--cyan">cost to run</em>?',
    'lede': f'Pick your kind of computer, how long it&rsquo;s on and your price a unit, and the calculator works out the cost an hour, a day, a month and a year at UK prices. Filled in with today&rsquo;s price cap of {PRICE_P}p a unit.',
    'chips': ['Free calculator', 'UK price cap, October 2026', 'Nothing you type is sent anywhere'],
    'primaryCta': ['Download the free app', '__PCM_SETUP__'], 'secondaryCta': ['Gaming PC tune-up', '/gaming-pc-tune-up/'],
    'ctaHead': 'Want to know exactly what yours uses?', 'ctaSub': 'Our free 365 PC Manager app records the power your PC uses, hour by hour, and what it costs at your own price a unit.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Price a unit used', f'{PRICE_P}p a kWh, Ofgem&rsquo;s price cap for {PRICE_FROM} (Direct Debit, GB average).'),
        ('A laptop, 6 hours a day', f'About {_year(_p(30, 6))} a year at 30 watts.'),
        ('An office desktop and screen, 8 hours a day', f'About {_year(_p(80, 8))} a year at 80 watts.'),
        ('A gaming PC, 3 hours of games a day', f'About {_year(_p(380, 3))} a year at 380 watts.'),
        ('Left on day and night', f'An 80-watt desktop idling around the clock: about {_year(_p(80, 24))} a year.'),
        ('Biggest saving', 'Let it sleep, and switch it off overnight. A sleeping PC uses a watt or two.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE CALCULATOR', 'h2': 'Work out what your PC costs to run',
         'html': '<p>Choose the kind of computer, or type its watts if you know them, then how many hours a day it&rsquo;s on. The figures are typical; yours will differ with what you do on it, and the app below measures the real thing.</p>' + _CALC},
        {'eyebrow': '/02 &mdash; WORKED EXAMPLES', 'h2': f'What typical PCs cost at {PRICE_P}p a unit',
         'html': '<div class="price-table-wrap" tabindex="0" role="group" aria-label="Running costs (scrolls sideways on a small screen)"><table class="price-table price-table--facts"><thead><tr><th scope="col">Computer</th><th scope="col">Power and use</th><th scope="col">An hour</th><th scope="col">A day</th><th scope="col">A year</th></tr></thead><tbody>'
                 + _EX_ROWS + '</tbody></table></div>'
                 f'<p style="font-size:.85rem;color:var(--muted)">Typical figures, at {PRICE_P}p a unit, without the standing charge. Price from {PRICE_SRC}, {PRICE_FROM}.</p>'},
        {'eyebrow': '/03 &mdash; WHAT USES IT', 'h2': 'Where the power goes',
         'html': '<ul><li><strong>The graphics card, when you game.</strong> In a gaming PC it uses more than everything else put together while a game runs, and very little when you&rsquo;re just browsing.</li>'
                 '<li><strong>The processor.</strong> Busy when you&rsquo;re working it, idling the rest of the time.</li>'
                 '<li><strong>The screen.</strong> Usually 15 to 40 watts for a desktop monitor, more for a big or very bright one.</li>'
                 '<li><strong>Being left on.</strong> An idle desktop still draws tens of watts, all day and all night. Asleep, it&rsquo;s a watt or two.</li></ul>'
                 '<p>The size of the power supply doesn&rsquo;t set the bill: a 750-watt supply only gives the parts what they ask for.</p>'},
        {'eyebrow': '/04 &mdash; CUT THE COST', 'h2': 'Easy ways to cut it',
         'html': '<ol><li><strong>Let it sleep.</strong> Settings &gt; System &gt; Power: put the screen and the PC to sleep after 10 to 15 minutes.</li>'
                 '<li><strong>Switch it off overnight.</strong> Modern PCs don&rsquo;t mind being switched off, and they start in seconds.</li>'
                 '<li><strong>Use a power-saving mode for everyday work.</strong> Email, browsing and films don&rsquo;t need full speed.</li>'
                 '<li><strong>Cap the frame rate in games.</strong> A game running at hundreds of frames a second on a 144Hz screen burns power for nothing.</li>'
                 '<li><strong>Turn the screen&rsquo;s brightness down a little.</strong> It&rsquo;s easier on the eyes too.</li></ol>'},
        {'eyebrow': '/05 &mdash; MEASURE YOURS', 'h2': 'Measure what yours really uses',
         'html': '<p>A plug-in energy meter between the wall and the PC&rsquo;s plug gives the whole figure, screen included. Or let the app below measure as you go:</p>__APP_BOX_POWER__'},
    ],
    'howToName': 'How to work out what a PC costs to run',
    'howToSteps': [
        {'name': 'Find the watts', 'text': 'Use a plug-in energy meter, the 365 PC Manager app, or a typical figure: about 30 watts for a laptop, 80 for an office desktop and screen, 380 for a gaming PC and screen while gaming.'},
        {'name': 'Multiply by the hours', 'text': 'Watts times hours a day, divided by 1,000, gives the units (kWh) it uses a day.'},
        {'name': 'Multiply by your price a unit', 'text': f'Units times your price a unit gives the cost a day. The October to December 2026 price cap is {PRICE_P}p a unit.'},
        {'name': 'Multiply by 365', 'text': 'Cost a day times 365 gives the cost a year. Leave the standing charge out: you pay it either way.'},
    ],
    'faqs': [
        {'q': 'How much does a gaming PC cost to run an hour?', 'a': f'<p>A gaming PC and screen drawing about 380 watts while gaming costs about {_money(_p(380, 1))} an hour at {PRICE_P}p a unit. A high-end one drawing 550 watts, about {_money(_p(550, 1))} an hour.</p>'},
        {'q': 'Is it cheaper to leave a PC on or switch it off?', 'a': f'<p>Switch it off, or let it sleep. An 80-watt desktop left on day and night costs about {_year(_p(80, 24))} a year; asleep it uses a watt or two. Starting up again uses very little.</p>'},
        {'q': 'Does a PC use electricity when it is switched off?', 'a': '<p>A very small amount while it&rsquo;s plugged in, usually well under a watt or two. Switching off at the wall stops even that.</p>'},
        {'q': 'Is the standing charge included?', 'a': '<p>No. You pay the standing charge whether the PC is on or not, so it isn&rsquo;t part of what the PC costs to run.</p>'},
        {'q': 'Does a bigger power supply mean a bigger bill?', 'a': '<p>No. A power supply only provides what the parts ask for, so a 1,000-watt supply in a PC drawing 200 watts uses about 200 watts.</p>'},
        {'q': 'What price a unit should I use?', 'a': f'<p>The unit rate on your electricity bill. If you&rsquo;re on the standard variable tariff, it&rsquo;s close to the price cap: {PRICE_P}p a unit for {PRICE_FROM}, on average, paying by Direct Debit.</p>'},
        {'q': 'Why does 365 PC Manager show a lower figure on my desktop?', 'a': '<p>On a desktop the app measures the processor and an NVIDIA graphics card, which Windows and the card report, but not the screen, disks or the rest of the PC. A plug-in meter at the wall gives the whole figure. On a laptop running on battery, the app reads the whole laptop.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/pc-benchmark/">free PC benchmark</a>, <a href="/computer-spec-checker/">check your PC&rsquo;s specs</a>, <a href="/gaming-pc-tune-up/">gaming PC tune-up</a>, <a href="/monitor-stuck-at-60hz/">monitor stuck at 60Hz</a>, <a href="/will-a-power-cut-damage-my-computer/">will a power cut damage my computer?</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}

# ============================================================ 5. The radio on a computer (v36's Radio)
RD = {
    'slug': 'how-to-listen-to-the-radio-on-your-computer',
    # 18 Oct 2026: Bing UK, 3 months - "internet radio" 31,009, "listen to radio online" 1,130, "uk radio stations online" 501
    # (seo-research/bing-vs-gsc-2026-10-18); the page already sits ~3-4 on Google for "radio on pc"-type phrasings.
    'title': 'Listen to UK Radio Online on Your Computer, Free',
    'metaDesc': 'Internet radio, free: listen to BBC, Heart and local UK stations online on a Windows PC or laptop with BBC Sounds, Global Player, Radioplayer or our app.',
    'ogTitle': 'How to listen to the radio on your computer',
    'crumbName': 'Listen to the Radio on Your Computer',
    'eyebrow': '// THE RADIO ON YOUR COMPUTER',
    'h1': 'How to listen to the <em class="grad grad--cyan">radio</em> on your computer',
    'lede': 'Every UK station plays free on a Windows PC or laptop, with no aerial and no licence. BBC stations play on BBC Sounds, Heart, Capital, Classic FM and the other Global stations on Global Player, and most of the rest, local stations included, on Radioplayer or the station&rsquo;s own website. Here&rsquo;s the easy way to each, and what to do if there&rsquo;s no sound.',
    'chips': ['Free, no aerial needed', 'Free radio app for Windows', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['See remote support', '/remote-support/'],
    'ctaHead': 'Want it set up for you?', 'ctaSub': 'We connect to your Windows PC and set up your favourite stations, one click each, while you watch. Usually the same day. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Does it cost anything?', 'No. Listening is free, and you don&rsquo;t need a TV licence for radio. It only uses some of your broadband.'),
        ('BBC stations', 'BBC Sounds, at bbc.co.uk/sounds, with a free BBC account (the same one as BBC iPlayer).'),
        ('Heart, Capital, Classic FM, Smooth, LBC', 'Global Player, at globalplayer.com. Global keeps its stations to its own player.'),
        ('Most other UK stations', 'Radioplayer, at radioplayer.co.uk, or the station&rsquo;s own website. Local and community stations nearly all have a Listen live button.'),
        ('No sound?', 'Check the volume, where the sound is going (speakers, headphones or a TV), and that the browser tab isn&rsquo;t muted.'),
        ('Easiest of all', 'Our free 365 PC Manager app lists the stations near you and plays them in one click.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'The quickest way: in your web browser',
         'html': '<p>You don&rsquo;t need to install anything to listen to the radio on a computer. Open your web browser &mdash; Edge, Chrome or Firefox &mdash; and go to the station&rsquo;s own player:</p>'
                 '<ul><li><strong>BBC stations</strong> (Radio 2, Radio 4, 5 Live, your local BBC station such as Radio Solent): go to <strong>bbc.co.uk/sounds</strong>, choose <strong>Stations</strong>, pick one and press play. You&rsquo;ll be asked to sign in with a free <strong>BBC account</strong> &mdash; if you use BBC iPlayer, it&rsquo;s the same one.</li>'
                 '<li><strong>Heart, Capital, Classic FM, Smooth, LBC, Gold and Radio X</strong>: these belong to Global, which plays them on its own <strong>Global Player</strong> at <strong>globalplayer.com</strong>.</li>'
                 '<li><strong>Most other UK stations</strong>: <strong>Radioplayer</strong> at <strong>radioplayer.co.uk</strong>, set up by the BBC and commercial radio together, puts hundreds of stations in one place. Or search for the station&rsquo;s name: almost every station&rsquo;s website has a <strong>Listen live</strong> button.</li></ul>'
                 '<p>Found one you like? Press <strong>Ctrl + D</strong> to bookmark it, so next time it&rsquo;s one click.</p>'},
        {'eyebrow': '/02 &mdash; LOCAL RADIO', 'h2': 'Local radio around Bournemouth, Poole and Dorset',
         'html': '<p>Local stations are the ones people miss most when they move to listening on a computer. Around here they include <strong>BBC Radio Solent</strong> (on BBC Sounds), <strong>Heart Dorset</strong> (on Global Player), <strong>Greatest Hits Radio Dorset</strong>, <strong>Hot Radio</strong>, <strong>Nation Radio South Coast</strong>, <strong>Wave 105</strong>, and community stations such as <strong>Forest FM</strong> and <strong>Radio Wimborne</strong>, which play on their own websites.</p>'
                 '<p>Search for the station&rsquo;s name and &ldquo;listen live&rdquo;, and check you&rsquo;ve landed on the station&rsquo;s own website before you press play.</p>'},
        {'eyebrow': '/03 &mdash; THE EASY WAY', 'h2': 'Or let our free app find them for you',
         'html': '__APP_BOX_RADIO__'},
        {'eyebrow': '/04 &mdash; NO SOUND?', 'h2': 'No sound, or it keeps stopping?',
         'html': '<ul><li><strong>Check where the sound is going.</strong> Click the speaker icon by the clock: make sure it isn&rsquo;t muted, then use the arrow next to the volume slider to pick your speakers or headphones &mdash; not a TV that&rsquo;s switched off or headphones in a drawer.</li>'
                 '<li><strong>Check the browser tab isn&rsquo;t muted.</strong> A small crossed-out speaker on the tab means it is: right-click the tab and choose <strong>Unmute site</strong> (or Unmute tab).</li>'
                 '<li><strong>Press play yourself.</strong> Browsers don&rsquo;t let a page start sound on its own, so a radio player can sit there silently until you press its play button.</li>'
                 '<li><strong>Stops and starts?</strong> That&rsquo;s the internet connection struggling. Move nearer the router, close other tabs (videos especially), or plug the computer into the router with a cable. Our <a href="/wifi-signal-test/">Wi-Fi signal test</a> shows how good your signal is.</li>'
                 '<li><strong>&ldquo;Not available in your area&rdquo;?</strong> Many stations can only be played in the UK, because their music licences only cover UK listeners.</li></ul>'
                 '<p>No sound from anything at all, not just the radio? See our <a href="/bluetooth-headphones-sound-muffled-on-pc/">muffled headphones fix</a>, or ring us.</p>'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the radio won&rsquo;t play, there&rsquo;s no sound from the computer at all, or you&rsquo;d just like your favourite stations set up as one-click buttons, we&rsquo;re happy to help.')},
    ],
    'howToName': 'How to listen to the radio on a Windows computer',
    'howToSteps': [
        {'name': 'Open your web browser', 'text': 'Open Edge, Chrome or Firefox. You don&rsquo;t need to install anything.'},
        {'name': 'Go to the right player for the station', 'text': 'BBC stations: bbc.co.uk/sounds, signed in with a free BBC account. Heart, Capital, Classic FM, Smooth and LBC: globalplayer.com. Most others: radioplayer.co.uk or the station&rsquo;s own website.'},
        {'name': 'Press play', 'text': 'Choose the station and press its play button. Browsers wait for you to press play before they make any sound.'},
        {'name': 'Bookmark it', 'text': 'Press Ctrl + D to bookmark the page, so next time the station is one click away.'},
        {'name': 'No sound? Check the output', 'text': 'Click the speaker icon by the clock, make sure it isn&rsquo;t muted, and pick your speakers or headphones. Right-click the browser tab and choose Unmute site if it is muted.'},
    ],
    'faqs': [
        {'q': 'What is internet radio?', 'a': '<p>It&rsquo;s ordinary radio stations, and some that only exist online, played over your broadband instead of through an aerial. Every UK station you can hear on a radio set plays this way too, along with stations from round the world.</p>'},
        {'q': 'Which UK radio stations can I listen to online?', 'a': '<p>Nearly all of them: every BBC national and local station on BBC Sounds, Global&rsquo;s stations (Heart, Capital, Classic FM, Smooth, LBC) on Global Player, and most others, from Greatest Hits Radio to small community stations, on Radioplayer or their own websites.</p>'},
        {'q': 'Is listening to the radio on a computer free?', 'a': '<p>Yes. The stations are free to listen to and you don&rsquo;t need a TV licence for radio. It uses some of your broadband: roughly 30 to 150 MB an hour, depending on the station&rsquo;s sound quality, which home broadband handles easily.</p>'},
        {'q': 'Why do I have to sign in to BBC Sounds?', 'a': '<p>The BBC asks everyone to sign in with a free BBC account to listen on BBC Sounds. If you watch BBC iPlayer, you already have one: use the same email and password.</p>'},
        {'q': 'Why can&rsquo;t I find Heart or Classic FM on other radio apps?', 'a': '<p>Global, which owns Heart, Capital, Classic FM, Smooth, LBC, Gold and Radio X, plays them on its own Global Player (globalplayer.com) rather than other apps. The BBC does the same with BBC Sounds.</p>'},
        {'q': 'Can I listen to my local station?', 'a': '<p>Almost always. Local BBC stations are on BBC Sounds, and nearly every local and community station has a Listen live button on its own website. Around Bournemouth that includes Radio Solent, Heart Dorset, Greatest Hits Radio Dorset, Hot Radio, Forest FM and Radio Wimborne.</p>'},
        {'q': 'Can I wake up to the radio on my computer?', 'a': '<p>Yes, with our free 365 PC Manager app: its wake-up alarm starts the radio or your music almost silent and lets it rise gently. BBC and Global stations play only in their own apps, so they can&rsquo;t be used as alarms; other stations can.</p>'},
        {'q': 'Can I listen to UK radio when I&rsquo;m abroad?', 'a': '<p>Some stations, not all. Many can only be played in the UK, because their music licences only cover UK listeners.</p>'},
        {'q': 'Is a radio app safe to install?', 'a': '<p>Stick to the broadcasters&rsquo; own players and apps you trust. Our free 365 PC Manager is digitally signed by 365 Techies Ltd, a family IT firm in Bournemouth since 1995, and has no adverts.</p>'},
        {'q': 'Can you set it up for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC and set up your favourite stations as one-click buttons while you watch, usually the same day. Remote help is usually &pound;60 and no fix, no fee. Ring 01202 775566.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/how-to-set-an-alarm-on-your-computer/">waking up to the radio on your computer</a>, <a href="/make-your-house-look-lived-in-while-away/">a radio on a timer while you&rsquo;re away</a>, <a href="/how-to-play-a-cd-on-windows-11/">playing CDs on Windows 11</a>, <a href="/bluetooth-headphones-sound-muffled-on-pc/">muffled headphones</a>, <a href="/music-visualiser-for-windows/">a music visualiser that moves to the radio</a>, <a href="/free-audiobooks/">free audiobooks</a>, <a href="/live-webcams/">live webcams</a>, <a href="/wifi-signal-test/">Wi-Fi signal test</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/remote-support/">remote support</a>.</p>',
}

# ============================================================ 6. CDs on Windows 11 (v36's CDs)
CD = {
    'slug': 'how-to-play-a-cd-on-windows-11',
    'title': 'How to Play a CD on Windows 11 (and Copy It) | 365 Techies',
    'metaDesc': 'CD won&rsquo;t play on Windows 11, or your laptop has no CD drive? How to play and copy CDs on Windows 11, step by step, with free tools and a cheap USB drive.',
    'ogTitle': 'How to play a CD on Windows 11',
    'crumbName': 'Play a CD on Windows 11',
    'eyebrow': '// CDs ON WINDOWS 11',
    'h1': 'How to play a <em class="grad grad--cyan">CD</em> on Windows 11',
    'lede': 'Put the CD in and Windows 11&rsquo;s Media Player should start it. If nothing happens, open Media Player and choose the CD, or open it from File Explorer. And if your laptop has no CD drive &mdash; most new ones don&rsquo;t &mdash; a plug-in USB CD drive, usually under &pound;25, works straight away. Here&rsquo;s each step, and how to copy your CDs onto the computer.',
    'chips': ['Works with any USB CD drive', 'Free CD player and copier', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['See remote support', '/remote-support/'],
    'ctaHead': 'CDs still won&rsquo;t play? We&rsquo;ll sort it.', 'ctaSub': 'We connect to your Windows PC, get the CD drive working and set up your music, while you watch. Usually the same day. No fix, no fee. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('To play a CD', 'Put it in. If nothing starts, open Media Player from the Start menu and choose the CD, or open the CD drive in File Explorer.'),
        ('No CD drive?', 'Most new laptops have none. A USB CD or DVD drive, usually under &pound;25, plugs in and works with no setup.'),
        ('The old Windows Media Player', 'Still there on Windows 11 as Windows Media Player Legacy, and can be added from Optional features if it&rsquo;s missing.'),
        ('Copying CDs', 'Media Player copies to AAC, FLAC, WMA or ALAC, but not MP3. The old Windows Media Player and our free app copy to MP3.'),
        ('Not recognised?', 'Check the drive appears under This PC, plug a USB drive straight into the computer, and try a different CD.'),
        ('Free check', 'Our free 365 PC Manager app plays CDs, copies them to MP3 with the song names, and tells you if there&rsquo;s no drive.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Playing a CD on Windows 11, step by step',
         'html': '<ol><li><strong>Put the CD in</strong>, label side up. Give it ten seconds or so to spin up. Windows may ask what to do with audio CDs: choose <strong>Play audio CD</strong>.</li>'
                 '<li><strong>Nothing happened?</strong> Click Start, type <strong>Media Player</strong> and open it. The CD appears in its list on the left: choose it and press <strong>Play</strong>.</li>'
                 '<li><strong>Or use File Explorer.</strong> Open File Explorer (the folder on the taskbar), click <strong>This PC</strong> and double-click the CD drive. Double-click <strong>Track01</strong> to start playing.</li></ol>'
                 '<p>Prefer the old Windows Media Player you know? It&rsquo;s still in Windows 11 as <strong>Windows Media Player Legacy</strong> &mdash; type that name in the Start menu. If it isn&rsquo;t there, open <strong>Settings &gt; System &gt; Optional features</strong> (on some versions, <strong>Settings &gt; Apps &gt; Optional features</strong>), choose <strong>View features</strong>, search for <strong>Windows Media Player Legacy</strong>, tick it and choose <strong>Next</strong>, then <strong>Add</strong>.</p>'},
        {'eyebrow': '/02 &mdash; NO CD DRIVE?', 'h2': 'No CD drive on your laptop? A USB one works',
         'html': '<p>Most laptops made in the last few years have no CD drive, and many desktops don&rsquo;t either. You don&rsquo;t need a new computer: a <strong>USB CD or DVD drive</strong> &mdash; a slim box with a USB lead, usually under &pound;25 &mdash; plugs into any USB socket and Windows uses it straight away, with nothing to install.</p>'
                 '<ul><li>Plug it <strong>straight into the computer</strong>, not into a USB hub or the keyboard: CD drives need more power than a hub gives.</li>'
                 '<li>Some come with a <strong>Y-shaped lead with two USB plugs</strong>: if the drive won&rsquo;t spin, plug in both.</li>'
                 '<li>Newer laptops may only have the small, oval <strong>USB-C</strong> sockets: buy a drive with a USB-C lead, or use a small adapter.</li></ul>'},
        {'eyebrow': '/03 &mdash; NOT RECOGNISED?', 'h2': 'CD won&rsquo;t play or isn&rsquo;t recognised?',
         'html': '<ul><li><strong>Is the drive there?</strong> In File Explorer, click This PC. You should see a <strong>DVD RW Drive</strong> or similar. If it&rsquo;s missing, unplug a USB drive and plug it into a different socket; for a built-in drive, restart the computer.</li>'
                 '<li><strong>Try another CD.</strong> A scratched or dirty disc can fail. Wipe it gently from the centre outwards with a soft cloth.</li>'
                 '<li><strong>Some CDs from the early 2000s</strong> were copy-protected and refuse to play on computers. If one CD fails and others play, that may be why.</li>'
                 '<li><strong>Choose what happens when you put a CD in.</strong> Open <strong>Settings &gt; Bluetooth &amp; devices &gt; AutoPlay</strong> and set <strong>Audio CD</strong> to play it.</li>'
                 '<li><strong>Plays but no sound?</strong> Click the speaker icon by the clock and check the volume and where the sound is going &mdash; see our <a href="/how-to-listen-to-the-radio-on-your-computer/">radio guide&rsquo;s no-sound checks</a>.</li></ul>'},
        {'eyebrow': '/04 &mdash; COPY YOUR CDS', 'h2': 'Copy your CDs onto the computer',
         'html': '<p>Copying (or &ldquo;ripping&rdquo;) your CDs means you can play them without the disc, on the computer or a phone. Three free ways:</p>'
                 '<ul><li><strong>Media Player</strong> (Windows 11&rsquo;s own): choose the CD and press <strong>Rip CD</strong>. It saves to AAC, FLAC, WMA or ALAC &mdash; but not MP3. Choose the format in its Settings first.</li>'
                 '<li><strong>Windows Media Player Legacy</strong>: open <strong>Rip settings &gt; Format &gt; MP3</strong>, then <strong>Rip CD</strong>. MP3 plays on almost anything.</li>'
                 '<li><strong>Our free 365 PC Manager app</strong>: copies to MP3 and looks up the album, artist and song names for you.</li></ul>'
                 '<p>Either way, the songs land in your <strong>Music</strong> folder. Copy that folder to a USB stick or OneDrive too, so the music is safe if the computer ever fails.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Our free app plays and copies CDs',
         'html': '__APP_BOX_CDS__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the CD drive isn&rsquo;t recognised, or you&rsquo;d like your whole CD shelf copied onto the computer and kept safe, we can help.')},
    ],
    'howToName': 'How to play a CD on Windows 11',
    'howToSteps': [
        {'name': 'Put the CD in', 'text': 'Put the CD in the drive, label side up, and give it about ten seconds. If Windows asks what to do with audio CDs, choose Play audio CD.'},
        {'name': 'Open Media Player if nothing happens', 'text': 'Click Start, type Media Player and open it. Choose the CD in its list on the left and press Play.'},
        {'name': 'Or open the CD in File Explorer', 'text': 'Open File Explorer, click This PC, double-click the CD drive and double-click Track01.'},
        {'name': 'No CD drive? Plug in a USB one', 'text': 'Plug a USB CD or DVD drive straight into the computer, not a hub. If it has two USB plugs, use both. Windows uses it with nothing to install.'},
        {'name': 'Still not recognised?', 'text': 'Check the drive appears under This PC, try another USB socket and another CD, and in Settings, Bluetooth and devices, AutoPlay, set Audio CD to play.'},
    ],
    'faqs': [
        {'q': 'Does Windows 11 still play CDs?', 'a': '<p>Yes. Windows 11&rsquo;s Media Player plays audio CDs, and the old Windows Media Player is still available as Windows Media Player Legacy. What many new computers lack is the CD drive itself.</p>'},
        {'q': 'My laptop has no CD drive. What do I need?', 'a': '<p>A USB CD or DVD drive, usually under &pound;25. It plugs into a USB socket and works straight away. Check whether your laptop has the usual rectangular USB sockets or only the small oval USB-C ones, and buy a drive to match.</p>'},
        {'q': 'Where has Windows Media Player gone?', 'a': '<p>Windows 11 has a newer app called Media Player. The old one is still there as Windows Media Player Legacy: type that in the Start menu, or add it from Settings, Optional features, View features.</p>'},
        {'q': 'Can Windows 11 copy a CD to MP3?', 'a': '<p>Not with the new Media Player, which copies to AAC, FLAC, WMA or ALAC. Windows Media Player Legacy can (Rip settings, Format, MP3), and so can our free 365 PC Manager app.</p>'},
        {'q': 'Why does one CD play and another not?', 'a': '<p>Usually a scratched or dirty disc. A few CDs from the early 2000s were also copy-protected in ways that stop them playing on computers.</p>'},
        {'q': 'Is it legal to copy my own CDs in the UK?', 'a': '<p>Strictly, UK law has had no exception for copying your own CDs since 2015, when the High Court overturned the one brought in the year before. In practice, copying music you own for your own listening is widely done; never share or sell the copies.</p>'},
        {'q': 'Will my copied songs have their names?', 'a': '<p>Media Player and Windows Media Player Legacy look the names up online when they can. Our free app looks the album, artist and song names up on MusicBrainz, the free online music encyclopaedia, and lets you correct them.</p>'},
        {'q': 'Can you copy all my CDs for me?', 'a': '<p>Yes. We can set it up remotely so copying each CD is one click, or do the whole shelf for you. Remote help is usually &pound;60 and no fix, no fee. Ring 01202 775566.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/how-to-listen-to-the-radio-on-your-computer/">listening to the radio on your computer</a>, <a href="/music-visualiser-for-windows/">a free music visualiser</a>, <a href="/how-to-back-up-your-photos/">backing up your photos</a>, <a href="/transfer-photos-to-a-new-computer-bournemouth/">moving to a new computer</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/remote-support/">remote support</a>.</p>',
}

# ============================================================ 7. A house that looks and sounds lived-in (v36's timer)
LV = {
    'slug': 'make-your-house-look-lived-in-while-away',
    'title': 'Make Your Home Look Lived-In While You&rsquo;re Away | 365 Techies',
    'metaDesc': 'Going away? Police-backed ways to make your home look and sound lived-in: lamps and a radio on timers, post and curtains sorted, and a free PC radio timer.',
    'ogTitle': 'Make your house look lived-in while you&rsquo;re away',
    'crumbName': 'Make Your House Look Lived-In',
    'eyebrow': '// GOING AWAY? MAKE IT LOOK LIVED-IN',
    'h1': 'Make your house look <em class="grad grad--cyan">lived-in</em> while you&rsquo;re away',
    'lede': 'Most burglars are opportunists looking for an empty house, so the aim is simple: make yours look and sound as if someone&rsquo;s home. Police advice is lamps and a radio on timers, no post piling up, curtains and the garden left looking normal, and every door and window properly locked. Here&rsquo;s the full checklist, and a free way to put the radio on a timer using your computer.',
    'chips': ['Police-backed checklist', 'Free radio timer for your PC', 'Bournemouth family firm since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['See remote support', '/remote-support/'],
    'ctaHead': 'Want it set up before you go?', 'ctaSub': 'We connect to your Windows PC and set the radio timer up with you, test it, and check the PC will wake for it. Usually the same day. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('The biggest wins', 'A lamp on a timer in the evening, a radio playing when someone would normally be in, and no post or parcels piling up.'),
        ('Which radio station?', 'Police suggest a talk station: voices sound like people at home having a conversation. Keep it at normal speaking volume.'),
        ('Timer plugs', 'A plug-in timer for a lamp or a radio costs a few pounds. Many digital ones have a random setting, so the times vary.'),
        ('Using your computer', 'Our free 365 PC Manager plays the radio or your music between set times, shifting them a little each day. The PC can sleep, but must stay switched on.'),
        ('Post and deliveries', 'Ask a neighbour to clear the post and parcels, or use Royal Mail&rsquo;s paid Keepsafe service. Cancel milk and papers.'),
        ('Keep it quiet', 'Don&rsquo;t post that you&rsquo;re away until you&rsquo;re back, and keep your home address off the outside of luggage labels.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'The going-away checklist',
         'html': '<p>Secured by Design, the police&rsquo;s own crime-prevention initiative, puts it simply: most burglars want to get in quickly, take something and get out, so an empty-looking house is what they look for. Make yours look lived-in, and make it hard to get into:</p>'
                 '<ul><li><strong>Lights on timers.</strong> A lamp in the front room on a plug-in timer for the evening, and perhaps one upstairs later on. Not a light on all day and night: that looks just as empty.</li>'
                 '<li><strong>A radio on a timer.</strong> Voices from inside at the times someone would usually be in &mdash; there&rsquo;s more on this below.</li>'
                 '<li><strong>No post piling up.</strong> Ask a neighbour to push post right through the letterbox and take in parcels, or use Royal Mail&rsquo;s paid Keepsafe service, which holds your post until you&rsquo;re back. Cancel milk and newspapers.</li>'
                 '<li><strong>Curtains as normal.</strong> Closed curtains in the daytime are a giveaway. Leave them as you would during the day, or ask a neighbour to open and close them.</li>'
                 '<li><strong>A tidy garden and the bins.</strong> Cut the grass just before you go, and ask a neighbour to put your bins out and back on collection day. A car on the drive helps, if a neighbour can use it.</li>'
                 '<li><strong>Lock up, and hide the keys.</strong> Lock every door and window, take the keys out of the locks and put them somewhere safe, away from the letterbox. Set the burglar alarm if you have one.</li>'
                 '<li><strong>Valuables out of sight.</strong> Laptops, tablets and jewellery away from windows; important documents locked away or left with family.</li>'
                 '<li><strong>Keep it quiet.</strong> Share the holiday photos when you&rsquo;re home, not while you&rsquo;re away, and keep your address on the inside of luggage labels.</li>'
                 '<li><strong>Tell one trusted neighbour.</strong> Give them your mobile number and, if you&rsquo;re happy to, a key.</li></ul>'},
        {'eyebrow': '/02 &mdash; THE RADIO', 'h2': 'Why a radio on a timer helps, and how to set one up',
         'html': '<p>A burglar checking a house often listens at the door or a window. Voices inside are a reason to move on, which is why police advice includes a radio on a timer &mdash; ideally a <strong>talk station</strong>, so it sounds like people chatting rather than a radio left on.</p>'
                 '<p><strong>With a plug-in timer and a radio</strong> (the classic way):</p>'
                 '<ol><li>Plug the timer into a socket near the front of the house, and the radio into the timer.</li>'
                 '<li>Tune the radio to a talk station and set the volume to ordinary speaking level: loud enough to hear at the front door, not across the street.</li>'
                 '<li>Set the timer for the times someone would normally be in &mdash; say late morning and early evening. If it&rsquo;s a digital timer with a <strong>random</strong> setting, use it, so the times aren&rsquo;t the same every day.</li>'
                 '<li>Leave the radio <strong>switched on</strong> at its own switch, so it plays whenever the timer gives it power. Test it a day or two before you go.</li></ol>'
                 '<p>Smart plugs and smart bulbs do the same from a phone app, and many have an &ldquo;away&rdquo; mode that varies the times by itself. We can <a href="/cctv-smart-home/">set up smart lights and cameras</a> for you.</p>'},
        {'eyebrow': '/03 &mdash; USING YOUR COMPUTER', 'h2': 'No timer plug? Let your computer play the radio',
         'html': '__APP_BOX_HOMETIMER__'},
        {'eyebrow': '/04 &mdash; FOR A PET', 'h2': 'Company for a pet left at home',
         'html': '<p>The same timer works on ordinary days for a dog or cat left at home. Many dogs settle better with voices in the house, and council advice on barking dogs suggests leaving a radio on low &mdash; a talk station, or calm music rather than anything loud and heavy. Keep the volume gentle, or the neighbours will hear it too.</p>'
                 '<p>A radio is company, not care: the RSPCA advises not leaving a dog alone for more than four hours.</p>'},
        {'eyebrow': '/05 &mdash; WHAT IT COSTS', 'h2': 'What it costs to leave the computer on',
         'html': '<p>Very little. Playing the radio, with the screen off, a laptop uses roughly 8 to 15 watts and a typical desktop 40 to 80 watts; asleep in between, a watt or three. With the radio on for four hours a day, that comes to roughly <strong>1p to 3p a day for a laptop</strong> and <strong>5p to 10p a day for a desktop</strong> at the current price cap of 26.32p a unit. A radio on a timer plug uses even less.</p>'
                 '<p>Want the exact figure for your own computer? Try our <a href="/how-much-does-it-cost-to-run-a-pc-uk/">PC running cost calculator</a>.</p>'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If you&rsquo;d like the radio timer set up and tested before you go, or you&rsquo;d like smart lights or a camera you can check from your phone, we&rsquo;re happy to help.')},
    ],
    'howToName': 'How to make your house look and sound lived-in while you are away',
    'howToSteps': [
        {'name': 'Put a lamp on a timer', 'text': 'Plug a lamp in the front room into a timer set for the evening, and perhaps one upstairs for later. Don&rsquo;t leave lights on all day and night.'},
        {'name': 'Put a radio on a timer', 'text': 'Plug a radio into a timer near the front of the house, tuned to a talk station at speaking volume, set for times someone would usually be in. Or use the Someone&rsquo;s home timer in the free 365 PC Manager app.'},
        {'name': 'Stop the post piling up', 'text': 'Ask a neighbour to clear the post and parcels, or use Royal Mail&rsquo;s paid Keepsafe service, and cancel milk and newspapers.'},
        {'name': 'Leave the house looking normal', 'text': 'Leave curtains as they are in the daytime, cut the grass before you go, and ask a neighbour to put the bins out and back.'},
        {'name': 'Lock up and keep it quiet', 'text': 'Lock every door and window, hide the keys away from the letterbox, set the alarm, and don&rsquo;t post that you&rsquo;re away until you&rsquo;re back.'},
    ],
    'faqs': [
        {'q': 'Does leaving a radio on really put burglars off?', 'a': '<p>It helps as one part of making a house look occupied, which is why police advice includes lamps and radios on timers. Most burglars are opportunists looking for an empty house; voices inside and a lamp coming on in the evening make yours look like the wrong choice. It&rsquo;s no substitute for good locks and an alarm.</p>'},
        {'q': 'Talk radio or music?', 'a': '<p>Talk, if you can: police advice is that voices sound like people at home having a conversation. Music is better than silence.</p>'},
        {'q': 'Should I leave a light on all the time?', 'a': '<p>No. A light left on day and night looks as empty as one never switched on. Put lamps on timers for the evening, the way you&rsquo;d use them yourself.</p>'},
        {'q': 'Will my computer switch itself on for the radio?', 'a': '<p>If it&rsquo;s asleep, yes: the free 365 PC Manager app wakes it a minute or so early using Windows&rsquo; own wake timer, as long as the power plan allows wake timers (the app shows this and can switch them on). If the computer is switched off, nothing can run. A laptop must be left plugged in.</p>'},
        {'q': 'What if the internet goes off while I&rsquo;m away?', 'a': '<p>Then the radio can&rsquo;t play, because it comes over the internet. If your broadband is unreliable, set the timer to play your own songs instead: they&rsquo;re on the computer, so they play either way.</p>'},
        {'q': 'Can I use BBC Radio 4 or LBC?', 'a': '<p>Not in our app: the BBC and Global (which runs LBC, Heart and Classic FM) only let their stations play in their own apps. Use another station or your own music, or put a real radio tuned to Radio 4 on a timer plug.</p>'},
        {'q': 'Is it safe to leave the computer on while I&rsquo;m away?', 'a': '<p>Yes, much like leaving the broadband router on. It sleeps between plays. Leave it on a hard surface with its air vents clear, not on a bed or in a cupboard.</p>'},
        {'q': 'Can you set it up for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, set the timer, test it with you and check the PC will wake for it, usually the same day. Remote help is usually &pound;60 and no fix, no fee. Ring 01202 775566.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-listen-to-the-radio-on-your-computer/">listening to the radio on your computer</a>, <a href="/how-to-set-an-alarm-on-your-computer/">a wake-up alarm on your computer</a>, <a href="/cctv-smart-home/">CCTV and smart home setup</a>, <a href="/lost-or-stolen-laptop-what-to-do/">lost or stolen laptop</a>, <a href="/how-much-does-it-cost-to-run-a-pc-uk/">what a PC costs to run</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>. The checklist follows the advice of <a href="https://www.securedbydesign.com/" rel="noopener" target="_blank">Secured by Design</a>, the police&rsquo;s crime-prevention initiative.</p>',
}

# ============================================================ 8. An alarm on a laptop or PC (v36's wake-up alarm)
AL = {
    'slug': 'how-to-set-an-alarm-on-your-computer',
    'title': 'How to Set an Alarm on Your Laptop or PC | 365 Techies',
    'metaDesc': 'Set an alarm on a Windows laptop or PC: the Clock app, why its alarm stays silent when the PC sleeps, and a free alarm that wakes it gently with the radio.',
    'ogTitle': 'How to set an alarm on your laptop or PC',
    'crumbName': 'Set an Alarm on Your Computer',
    'eyebrow': '// AN ALARM ON YOUR COMPUTER',
    'h1': 'How to set an <em class="grad grad--cyan">alarm</em> on your laptop or PC',
    'lede': 'Windows has an alarm built in: the Clock app. The catch is that it only goes off while the computer is awake, and only with its own chimes &mdash; so if the PC has gone to sleep, nothing happens. Here&rsquo;s how to set it, how to stop it failing silently, and a free alarm that wakes the PC itself and starts the radio or your music softly, getting gently louder.',
    'chips': ['Built into Windows 10 &amp; 11', 'Free radio alarm app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['See remote support', '/remote-support/'],
    'ctaHead': 'Want it set up for you?', 'ctaSub': 'We connect to your Windows PC, set your alarm, test it with you and check the PC will wake for it. Usually the same day. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Built into Windows', 'The Clock app: Start, type Clock, then Alarm and Add an alarm. Free, nothing to install.'),
        ('The catch', 'Clock alarms only go off while the computer is awake. If it has gone to sleep, the alarm stays silent.'),
        ('Stop it failing silently', 'Keep the computer plugged in, stop it sleeping for the night, and check the volume and speakers.'),
        ('Waking to the radio or your music', 'The Clock app only has its own sounds. Our free 365 PC Manager plays a radio station or your songs.'),
        ('Gentle wake-up', 'Our app starts almost silent and rises to the volume you choose, over 3 to 30 minutes.'),
        ('Asleep is fine with our app', 'It wakes the PC a minute early on its own. A laptop must be plugged in, and nothing can wake a PC that&rsquo;s switched off.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Set an alarm with Windows&rsquo; Clock app',
         'html': '<ol><li>Click <strong>Start</strong>, type <strong>Clock</strong> and open the Clock app. (On Windows 10 it may be called <strong>Alarms &amp; Clock</strong>.)</li>'
                 '<li>Choose <strong>Alarm</strong> on the left, then <strong>Add an alarm</strong> (the <strong>+</strong> button).</li>'
                 '<li>Set the time and give it a name if you like. Tick <strong>Repeat alarm</strong> and choose the days, or leave it for just once.</li>'
                 '<li>Pick a <strong>sound</strong> and a <strong>snooze time</strong>, then choose <strong>Save</strong>.</li></ol>'
                 '<p>Each alarm has an on/off switch, so you can keep your usual ones and switch them off for the weekend. Before you rely on it, read the next part: the Clock app warns that its notifications only show if the PC is awake.</p>'},
        {'eyebrow': '/02 &mdash; IT DIDN&rsquo;T GO OFF?', 'h2': 'Why the alarm didn&rsquo;t go off, and how to fix it',
         'html': '<p>Almost always, the computer had gone to <strong>sleep</strong>. The Clock app can&rsquo;t wake it, so the alarm passes in silence. To make it reliable:</p>'
                 '<ul><li><strong>Keep it awake for the night.</strong> Open <strong>Settings &gt; System &gt; Power &amp; battery</strong> (on a desktop, just <strong>Power</strong>; on Windows 10, <strong>Power &amp; sleep</strong>), open <strong>Screen and sleep</strong> (<strong>Screen, sleep &amp; hibernate timeouts</strong> on newer versions), and set the <strong>sleep</strong> setting for when it&rsquo;s plugged in to <strong>Never</strong>. Letting the <strong>screen</strong> turn off is fine.</li>'
                 '<li><strong>Keep a laptop plugged in, with the lid open.</strong> Closing the lid usually sends a laptop to sleep.</li>'
                 '<li><strong>Check the sound.</strong> Click the speaker icon by the clock: not muted, the volume up, and the sound going to speakers that are switched on &mdash; not headphones on the bedside table.</li>'
                 '<li><strong>Test it.</strong> Set an alarm for two minutes&rsquo; time, walk away, and listen.</li></ul>'
                 '<p>Leaving a computer awake all night costs very little, but it does cost something. If you&rsquo;d rather it slept, use an alarm that can wake it, like ours below.</p>'},
        {'eyebrow': '/03 &mdash; THE GENTLE WAY', 'h2': 'Wake up to the radio, getting gently louder',
         'html': '__APP_BOX_ALARM__'},
        {'eyebrow': '/04 &mdash; PHONE OR COMPUTER?', 'h2': 'Phone or computer: which makes the better alarm?',
         'html': '<p>For most people a phone by the bed is the simplest alarm. A computer earns its place when it&rsquo;s in the bedroom or the kitchen with proper speakers: you can wake to your favourite station or your own music at a sensible volume, without a phone under the pillow. It&rsquo;s also handy as a second alarm for important mornings &mdash; an early flight, a hospital appointment &mdash; in case the phone&rsquo;s been silenced.</p>'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If your alarm keeps failing, the computer won&rsquo;t wake, or there&rsquo;s no sound, we&rsquo;ll find out why and set it up properly with you.')},
    ],
    'howToName': 'How to set an alarm on a Windows laptop or PC',
    'howToSteps': [
        {'name': 'Open the Clock app', 'text': 'Click Start, type Clock and open the Clock app (Alarms &amp; Clock on Windows 10).'},
        {'name': 'Add an alarm', 'text': 'Choose Alarm, then Add an alarm. Set the time, tick Repeat alarm and choose the days, pick a sound and a snooze time, and choose Save.'},
        {'name': 'Stop the computer sleeping', 'text': 'The Clock app only rings while the computer is awake. In Settings, System, Power and battery, set sleep when plugged in to Never for the night, and keep a laptop plugged in with the lid open.'},
        {'name': 'Check the sound', 'text': 'Make sure the volume is up, not muted, and going to speakers that are switched on. Test with an alarm two minutes ahead.'},
        {'name': 'Or use an alarm that wakes the PC', 'text': 'The free 365 PC Manager app wakes the computer from sleep a minute early and starts the radio or your music, rising gently to the volume you choose.'},
    ],
    'faqs': [
        {'q': 'Why didn&rsquo;t my alarm go off on my laptop?', 'a': '<p>Usually because the laptop was asleep: closing the lid or leaving it idle sends it to sleep, and the Clock app&rsquo;s alarms only sound while it&rsquo;s awake. Keep it plugged in with the lid open and sleep set to Never for the night, or use an alarm that can wake it.</p>'},
        {'q': 'Will an alarm work if the computer is asleep?', 'a': '<p>Not the Clock app&rsquo;s. Our free 365 PC Manager&rsquo;s wake-up alarm wakes the computer a minute early using Windows&rsquo; own wake timer, as long as it&rsquo;s plugged in. Nothing can ring on a computer that&rsquo;s switched off.</p>'},
        {'q': 'Can I wake up to the radio or my own music?', 'a': '<p>Not with the Clock app, which only has its own sounds. Our free app plays a radio station, your favourite songs, all your music shuffled, or a playlist.</p>'},
        {'q': 'Can the alarm get louder gradually?', 'a': '<p>Yes, with our app: it starts almost silent and rises to the volume you choose over 3, 5, 10, 15, 20 or 30 minutes &mdash; or starts straight at that volume if you prefer.</p>'},
        {'q': 'What if the internet is down in the morning?', 'a': '<p>Our app won&rsquo;t fail silently: if the station won&rsquo;t play, your songs play instead, and if there are none, Windows&rsquo; own alarm sound. It also turns Windows&rsquo; sound up to at least 30% if it was muted or very low.</p>'},
        {'q': 'Can I wake up to BBC Radio 2 or Heart?', 'a': '<p>Not in our app: the BBC and Global (Heart, Capital, Classic FM, Smooth) only let their stations play in their own apps, so they can&rsquo;t be alarms. Choose another station, or your own music.</p>'},
        {'q': 'What happens if I sleep through it?', 'a': '<p>The Clock app snoozes for the time you chose. Our app shows a Good morning window with Stop and Snooze (10 minutes), and switches itself off after an hour.</p>'},
        {'q': 'Can you set it up for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, set the alarm, test it with you and check the computer wakes for it, usually the same day. Remote help is usually &pound;60 and no fix, no fee. Ring 01202 775566.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-listen-to-the-radio-on-your-computer/">listening to the radio on your computer</a>, <a href="/make-your-house-look-lived-in-while-away/">a radio on a timer while you&rsquo;re away</a>, <a href="/how-much-does-it-cost-to-run-a-pc-uk/">what a PC costs to run</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/remote-support/">remote support</a>.</p>',
}

# the step-by-step panels (build_extra FIX_FLOW_PAGES format); the calculator page has none
# ============================================================ 9. Is someone remotely accessing my computer?
RA = {
    'slug': 'is-someone-remotely-accessing-my-computer',
    'title': 'Is Someone Remotely Accessing My Computer? How to Check',
    'metaDesc': 'Mouse moving on its own, or worried a scammer still has access? How to check for a live remote connection on Windows, see who connected, and cut them off.',
    'ogTitle': 'Is someone remotely accessing your computer? How to check',
    'crumbName': 'Is Someone Remotely Accessing My Computer?',
    'eyebrow': '// IS SOMEONE ON MY PC?',
    'h1': 'Is someone <em class="grad grad--cyan">remotely accessing</em> your computer?',
    'lede': 'The mouse moved on its own, a window opened that you didn&rsquo;t open, or someone &ldquo;from Microsoft&rdquo; or your bank was on your PC yesterday. Here&rsquo;s how to check, in Windows itself, whether anyone is connected right now, which remote-control programs are on the PC, and how to cut them off.',
    'chips': ['Cut them off in seconds', 'Free remote access check app', 'Scam recovery specialists'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Scam recovery help', '/scam-recovery/'],
    'ctaHead': 'Worried someone still has a way in?', 'ctaSub': 'We check the computer properly, remove what the scammer left behind and help you secure your accounts, while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Happening right now?', 'Disconnect from the internet first: switch Wi-Fi off or unplug the cable. That ends any remote connection.'),
        ('The usual way in', 'A remote-control program someone talked you into installing: AnyDesk, TeamViewer, UltraViewer, ScreenConnect, RustDesk and similar.'),
        ('Installed is not connected', 'These programs stay running all day so a helper can reach them. Running does not mean someone is watching.'),
        ('What Windows can tell you', 'For its own tools &mdash; Remote Desktop, Quick Assist and Remote Assistance &mdash; Windows knows for certain when they are in use.'),
        ('Then', 'Uninstall the program, run a full scan, change your passwords from another device, and ring your bank if you paid or shared card details.'),
        ('Free check', 'The Remote access check in our free 365 PC Manager app shows what is connected and what is installed, and can cut them off.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Think someone is on your PC right now?',
         'html': '<p><strong>If the mouse is moving or windows are opening by themselves right now, disconnect from the internet straight away.</strong> Click the network icon by the clock and switch Wi-Fi off, or pull out the network cable. A remote connection needs the internet, so that ends it immediately. Then work through the checks below calmly.</p>'
                 '<p>Not every odd thing is a person. A pointer that drifts slowly is usually a worn mouse or a touchpad catching a sleeve; a pop-up saying &ldquo;virus found&rdquo; is usually a website&rsquo;s alert, not someone on the PC. What points to a real person is deliberate movement: the pointer going to the Start menu, typing, opening your email or online banking.</p>'},
        {'eyebrow': '/02 &mdash; HOW THEY GET IN', 'h2': 'How someone gets remote access in the first place',
         'html': '<p>In almost every scam it starts with a phone call or a pop-up: someone claiming to be from Microsoft, your broadband provider, your bank or Amazon says there is a problem and asks you to install a program so they can &ldquo;fix it&rdquo;. Microsoft warns that scammers ask you to install software that lets them access your computer, then present normal Windows messages as faults (<a href="https://support.microsoft.com/en-gb/windows/protect-yourself-from-tech-support-scams-2ebf91bd-f94c-2a8a-e541-f5c800d18435" rel="noopener" target="_blank">Microsoft</a>).</p>'
                 '<ul><li><strong>The programs used are real, legitimate tools</strong> &mdash; AnyDesk, TeamViewer, UltraViewer, ScreenConnect, RustDesk, or Windows&rsquo; own Quick Assist. Companies use them for genuine support too.</li>'
                 '<li><strong>Once installed, some can be left so they connect without anyone clicking Accept</strong> &mdash; &ldquo;unattended access&rdquo; &mdash; which is how a scammer comes back later.</li>'
                 '<li><strong>Remote Desktop</strong>, built into Windows Pro, can also be switched on and used from outside if a router has been opened up for it. Windows Home cannot accept Remote Desktop connections.</li></ul>'},
        {'eyebrow': '/03 &mdash; CHECK WINDOWS ITSELF', 'h2': 'Check for remote-control programs, in order',
         'html': '<ol>'
                 '<li><strong>Look by the clock.</strong> Click the small arrow next to the clock and look for an AnyDesk, TeamViewer or other remote-control icon you don&rsquo;t recognise.</li>'
                 '<li><strong>Look in Task Manager.</strong> Press Ctrl, Shift and Esc together, click Processes, and look for AnyDesk, TeamViewer, UltraViewer, ScreenConnect, RustDesk or remoting_host (Chrome Remote Desktop).</li>'
                 '<li><strong>Look at what&rsquo;s installed.</strong> Open Settings, then Apps, then Installed apps, and sort by date installed. Anything installed on the day of a phone call or pop-up is the first suspect.</li>'
                 '<li><strong>Check Remote Desktop.</strong> On Windows Pro, open Settings, then System, then Remote Desktop. If it is On and you don&rsquo;t use it, switch it off.</li>'
                 '<li><strong>Check for Quick Assist.</strong> If a Quick Assist window is open, someone is sharing your screen. Close it.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; WHO HAS CONNECTED?', 'h2': 'See who has connected, from the programs&rsquo; own lists',
         'html': '<p>Two of the common programs keep their own record of incoming connections, which is the closest thing to a visitors&rsquo; book:</p>'
                 '<ul><li><strong>AnyDesk</strong>: a file called <strong>connection_trace.txt</strong>, in <strong>C:\\ProgramData\\AnyDesk</strong> or in your own AppData\\Roaming\\AnyDesk folder.</li>'
                 '<li><strong>TeamViewer</strong>: a file called <strong>Connections_incoming.txt</strong>, in the TeamViewer folder inside Program Files.</li></ul>'
                 '<p>Open them in Notepad to see the dates and the IDs that connected. A missing file proves nothing either way: other programs keep no list we can read, and a file can be deleted.</p>'},
        {'eyebrow': '/05 &mdash; CUT THEM OFF', 'h2': 'Cut them off and lock them out',
         'html': '<ol>'
                 '<li><strong>Stay off the internet</strong> until the program is gone.</li>'
                 '<li><strong>Uninstall the remote-control program</strong> in Settings, then Apps, then Installed apps. If it refuses because it is running, restart the PC and try again.</li>'
                 '<li><strong>Run a full scan</strong> with Windows Security, as Microsoft advises, then a second opinion from a scanner such as Malwarebytes.</li>'
                 '<li><strong>Change your passwords from a different device you trust</strong> &mdash; email first, then banking and shopping &mdash; and turn on two-step verification.</li>'
                 '<li><strong>If you paid anything or shared card or bank details</strong>, ring your bank straight away (in the UK, 159 reaches most banks).</li>'
                 '<li><strong>Look for user accounts you don&rsquo;t recognise</strong> in Settings, then Accounts, then Other users.</li>'
                 '</ol>'
                 '<p>If you gave a scammer access and want the full checklist, our guide <a href="/gave-a-scammer-remote-access/">gave a scammer remote access to your computer?</a> goes through every step.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_REMOTE__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If a remote-control program won&rsquo;t uninstall, keeps coming back, or you are not sure what the scammer did while they were on, get the PC checked properly before you use it for banking again.')},
    ],
    'howToName': 'How to check whether someone is remotely accessing your Windows computer',
    'howToSteps': [
        {'name': 'Disconnect from the internet', 'text': 'If the mouse moves or windows open by themselves, switch Wi-Fi off or unplug the network cable. That ends any remote connection.'},
        {'name': 'Look for remote-control programs', 'text': 'Check the icons by the clock and Task Manager&rsquo;s Processes for AnyDesk, TeamViewer, UltraViewer, ScreenConnect, RustDesk or remoting_host.'},
        {'name': 'Check what was installed recently', 'text': 'Open Settings, Apps, Installed apps, sort by date installed, and look for anything installed on the day of the call or pop-up.'},
        {'name': 'Check Remote Desktop and Quick Assist', 'text': 'On Windows Pro, switch Remote Desktop off in Settings, System, Remote Desktop if you don&rsquo;t use it, and close any Quick Assist window.'},
        {'name': 'Uninstall, scan and change passwords', 'text': 'Uninstall the program, run a full Windows Security scan, change your passwords from another device and ring your bank if you paid or shared details.'},
    ],
    'faqs': [
        {'q': 'Can someone access my computer without me knowing?', 'a': '<p>They need a way in, and that is almost always a remote-control program installed with someone&rsquo;s help. Most show a banner or coloured border while connected, but a program left set up for &ldquo;unattended access&rdquo; can connect when you&rsquo;re not looking. That is why removing the program matters more than watching the screen.</p>'},
        {'q': 'Does turning off the internet stop them?', 'a': '<p>Yes. A remote connection needs the internet, so switching Wi-Fi off or unplugging the cable ends it immediately. Keep it off until the program is uninstalled.</p>'},
        {'q': 'Is it safe to uninstall AnyDesk or TeamViewer?', 'a': '<p>Yes, unless you use it with someone you trust, such as a family member or your own IT company. If you don&rsquo;t remember installing it, remove it.</p>'},
        {'q': 'How do I tell a scammer from my real IT company?', 'a': '<p>A genuine support company tells you before it connects, and you contacted them first. Microsoft, banks and broadband providers do not ring out of the blue asking to connect to your PC. If in doubt, hang up and ring the company on a number you already have.</p>'},
        {'q': 'Does a running AnyDesk mean someone is connected?', 'a': '<p>No. These programs stay running all day so a helper can reach them when needed. Running only means the door exists; whether anyone used it is in the program&rsquo;s own list of connections.</p>'},
        {'q': 'Can you check my computer remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC using our own support program, check it properly and remove anything left behind, while you watch. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/gave-a-scammer-remote-access/">gave a scammer remote access</a>, <a href="/scam-recovery/">scam recovery</a>, <a href="/fake-im-not-a-robot-scam/">the fake &ldquo;I&rsquo;m not a robot&rdquo; check</a>, <a href="/how-to-know-if-computer-has-virus/">how to know if your computer has a virus</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/virus-threat-protection-managed-by-your-organization/">virus protection says it is managed by your organisation</a>.</p>',
}

# ============================================================ 10. Chrome "Managed by your organization" on a home PC
CM = {
    'slug': 'chrome-managed-by-your-organization',
    'title': "Chrome Says 'Managed by Your Organization' on a Home PC?",
    'metaDesc': 'Chrome says Managed by your organization on your own PC? Usually a policy left by adware or an unwanted program. How to check what is set and remove it.',
    'ogTitle': 'Chrome says managed by your organization on your home PC? Here&rsquo;s why',
    'crumbName': 'Chrome Managed by Your Organization',
    'eyebrow': '// CHROME SAYS IT&rsquo;S MANAGED',
    'h1': 'Chrome says <em class="grad grad--cyan">&ldquo;managed by your organization&rdquo;</em> on your home PC?',
    'lede': 'You have never worked for an organisation, yet Chrome&rsquo;s menu says it is managed by one &mdash; and perhaps your search engine keeps switching to one you never chose. On a personal PC that is usually a policy set by an unwanted program, not your employer. Here&rsquo;s how to see what has been set, and how to get Chrome back to normal.',
    'chips': ['Find out what was set', 'Free browser safety check app', 'Adware and scam specialists'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['See remote support', '/remote-support/'],
    'ctaHead': 'Still says managed?', 'ctaSub': 'We remove the program and the policies it left behind and get your browser back to normal, while you watch. No fix, no fee. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it means', 'A policy has been set on Chrome. Google says a managed browser is one set up and maintained by a school, company or other group.'),
        ('See what was set', 'Type chrome://management, then chrome://policy, into the address bar.'),
        ('On a home PC', 'Usually an unwanted program &mdash; a search toolbar, PDF converter or coupon add-on &mdash; using the same settings companies use, so you can&rsquo;t change them back.'),
        ('Fix', 'Uninstall unknown programs, remove unknown extensions, run a scan, then reset Chrome&rsquo;s settings.'),
        ('Work or school computer?', 'Then it is normal. Leave it to your IT department.'),
        ('Free check', 'Browser safety in our free 365 PC Manager app shows every add-on and any policy forcing settings on Chrome, Edge and Firefox.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'What &ldquo;managed by your organization&rdquo; actually means',
         'html': '<p>Google describes a managed browser as one &ldquo;set up and maintained by a school, company or other group&rdquo;, where an administrator can set up or restrict features, install extensions and monitor activity (<a href="https://support.google.com/chrome/answer/9281740?hl=en-GB" rel="noopener" target="_blank">Google Chrome Help</a>). On a work or school computer that is perfectly normal.</p>'
                 '<p>On your own PC, it means something has written a <strong>policy</strong> for Chrome into Windows. Companies use policies so staff can&rsquo;t change settings; unwanted programs use exactly the same trick, because a policy cannot be undone from inside the browser. That&rsquo;s why the search engine &ldquo;keeps changing back&rdquo;.</p>'
                 '<p>(UK versions of Chrome spell it &ldquo;organisation&rdquo;. It is the same message, and the same fix.)</p>'},
        {'eyebrow': '/02 &mdash; SEE WHAT WAS SET', 'h2': 'See exactly what has been set',
         'html': '<ol>'
                 '<li><strong>Type chrome://management</strong> into Chrome&rsquo;s address bar and press Enter. It says whether the browser or your profile is managed.</li>'
                 '<li><strong>Type chrome://policy</strong> and press Enter. Each line is one setting that has been forced.</li>'
                 '<li><strong>Read the names.</strong> <em>ExtensionInstallForcelist</em> means extensions are forced in. <em>DefaultSearchProvider</em> settings lock your search engine. <em>HomepageLocation</em> or <em>RestoreOnStartupURLs</em> lock the pages Chrome opens with.</li>'
                 '<li><strong>Check the account you&rsquo;re signed in with</strong>, as Google suggests: a personal account ends in @gmail.com; a company or school one uses its own name.</li>'
                 '</ol>'
                 '<p>Microsoft Edge has the same system: <strong>edge://policy</strong> shows its policies, and it may say &ldquo;Your browser is managed by your organization&rdquo; for the same reason.</p>'},
        {'eyebrow': '/03 &mdash; THE FIX', 'h2': 'Get Chrome back to normal, in order',
         'html': '<ol>'
                 '<li><strong>Uninstall programs you don&rsquo;t recognise.</strong> Settings, then Apps, then Installed apps; sort by date installed. PDF converters, &ldquo;search&rdquo; tools, coupon and shopping helpers and free download managers are the usual culprits.</li>'
                 '<li><strong>Remove extensions you don&rsquo;t recognise</strong> at chrome://extensions. One marked &ldquo;installed by your administrator&rdquo; can&rsquo;t be removed until the policy behind it is gone.</li>'
                 '<li><strong>Run a scan</strong>: a full scan in Windows Security, then a second opinion from a scanner that looks for adware, such as Malwarebytes.</li>'
                 '<li><strong>Reset Chrome</strong>: Settings, then Reset settings, then Restore settings to their original defaults. Google lists this step too.</li>'
                 '<li><strong>Check chrome://policy again</strong> and press Reload policies. If it is now empty, you are done.</li>'
                 '</ol>'
                 '<p><strong>Still listed, with the program gone?</strong> The policies were left behind in Windows&rsquo; registry, under <em>SOFTWARE\\Policies\\Google\\Chrome</em> (for Edge, <em>SOFTWARE\\Policies\\Microsoft\\Edge</em>). Removing them is the fix, but editing the registry wrongly can stop Windows working properly, so only do it on your own PC, back up the registry first, or ask us to do it.</p>'},
        {'eyebrow': '/04 &mdash; NOT ALWAYS ADWARE', 'h2': 'When a policy is there for a good reason',
         'html': '<p>Some genuine software sets browser policies too: parental controls, some security programs, and software left over from an old work laptop or a past employer&rsquo;s set-up. If a policy names a program you trust and use, leave it. The ones to remove are those you can&rsquo;t explain, especially anything that changes your search engine or forces in an extension.</p>'},
        {'eyebrow': '/05 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_BROWSER__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If Chrome still says it is managed after these steps, or the search engine keeps switching back, the program behind it is still there or its policies were left in the registry.')},
    ],
    'howToName': 'How to remove "Managed by your organization" from Chrome on a home PC',
    'howToSteps': [
        {'name': 'See what was set', 'text': 'Type chrome://management, then chrome://policy, into the address bar to see which settings have been forced.'},
        {'name': 'Uninstall unknown programs', 'text': 'Open Settings, Apps, Installed apps, sort by date installed, and uninstall programs you don&rsquo;t recognise.'},
        {'name': 'Remove unknown extensions', 'text': 'At chrome://extensions, remove extensions you don&rsquo;t recognise.'},
        {'name': 'Run a scan', 'text': 'Run a full scan in Windows Security, then a second opinion from a scanner that looks for adware.'},
        {'name': 'Reset Chrome and check again', 'text': 'In Chrome&rsquo;s Settings, choose Reset settings, then Restore settings to their original defaults, and check chrome://policy again.'},
    ],
    'faqs': [
        {'q': 'Does managed by your organization mean someone is watching me?', 'a': '<p>Not necessarily. It means policies have been set. On a home PC they are usually an unwanted program&rsquo;s settings, such as a forced search engine or extension, rather than monitoring. chrome://policy shows exactly what has been set.</p>'},
        {'q': 'Why can&rsquo;t I remove an extension?', 'a': '<p>If it says it was installed by your administrator, a policy is forcing it in. Remove the program that set the policy, or the policy itself, and then the extension can go.</p>'},
        {'q': 'Will resetting Chrome remove it?', 'a': '<p>Resetting puts Chrome&rsquo;s own settings back to normal and switches extensions off, but a policy written into Windows survives a reset. Remove the program first, then check chrome://policy.</p>'},
        {'q': 'It&rsquo;s a work laptop. Should I remove it?', 'a': '<p>No. On a work or school computer, management is normal and expected. Leave it to your IT department.</p>'},
        {'q': 'Edge says my browser is managed too. Is that the same?', 'a': '<p>Yes. Edge uses the same policy system; edge://policy shows what has been set, and the same fix applies.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/how-to-know-if-computer-has-virus/">how to know if your computer has a virus</a>, <a href="/virus-removal/">virus removal</a>, <a href="/scam-pop-up-help-poole/">scam pop-ups</a>, <a href="/virus-threat-protection-managed-by-your-organization/">Windows Security says it&rsquo;s managed too</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}

# ============================================================ 11. Computer asking for a BitLocker recovery key
# Sources (read 11 Oct 2026): Microsoft 'Find your BitLocker recovery key' (support.microsoft.com), 'BitLocker recovery
# overview' (learn.microsoft.com, updated 8 Oct 2026), 'Device encryption in Windows' (support), 'BitLocker drive encryption
# in Windows 11 for OEMs' (learn: 24H2 drops the HSTI / Modern Standby requirement; not with local accounts), Dell KB
# 000134415 (suspend before a BIOS update or it asks on every reboot), BleepingComputer (May 2025 Windows 10 update).
BL = {
    'slug': 'computer-asking-for-bitlocker-recovery-key',
    'title': 'Computer Asking for a BitLocker Recovery Key? What to Do',
    'metaDesc': 'Blue screen asking for a BitLocker recovery key? Where to find the 48 digits, why Windows asked, how to stop it asking again, and what if there is no key.',
    'ogTitle': 'Computer asking for a BitLocker recovery key? Here&rsquo;s what to do',
    'crumbName': 'Asking for a BitLocker Recovery Key',
    'eyebrow': '// BITLOCKER RECOVERY SCREEN',
    'h1': 'Computer asking for a <em class="grad grad--cyan">BitLocker recovery key</em>?',
    'lede': 'A blue screen says &ldquo;BitLocker recovery&rdquo; and wants a 48-digit key you have never heard of. Don&rsquo;t panic, and don&rsquo;t reset anything: your files are still there, just locked. Most people find the key in a minute, on their phone. Here&rsquo;s where to look, why Windows asked, and how to stop it asking again.',
    'chips': ['Usually found in a minute', 'Free drive encryption check app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Where to find the key', '#s2'],
    'ctaHead': 'Can&rsquo;t find the key?', 'ctaSub': 'Ring us before you reset anything. We go through every place the key could be with you, then get the PC starting normally again. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'Your drive is encrypted (BitLocker, or Windows&rsquo; &ldquo;device encryption&rdquo;) and Windows couldn&rsquo;t unlock it by itself this time, so it wants the 48-digit recovery key.'),
        ('Most likely place', 'Your Microsoft account. On your phone, go to aka.ms/myrecoverykey, sign in, and match the Key ID shown on the blue screen.'),
        ('Other places', 'A work or school account (aka.ms/aadrecoverykey), a printout, a USB stick, or whoever set the PC up.'),
        ('Why now', 'Usually a BIOS update, a repair or new part, a changed start-up setting, or occasionally a Windows update.'),
        ('Asks every restart?', 'Type the key once, then suspend and resume BitLocker so Windows locks itself to the new set-up.'),
        ('No key anywhere?', 'Nobody can unlock it &mdash; not Microsoft, not us. Check every possible place before you reset anything.'),
        ('Free check', 'Drive encryption in our free 365 PC Manager app shows whether your drive is encrypted and whether Windows saved its key.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Your files are still there: don&rsquo;t reset anything yet',
         'html': '<p>The BitLocker recovery screen appears when the drive inside your PC is encrypted and Windows couldn&rsquo;t unlock it automatically as it started. Microsoft says you may be asked for the key &ldquo;due to a security risk or hardware change&rdquo; (<a href="https://support.microsoft.com/en-gb/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6" rel="noopener" target="_blank">Microsoft</a>). Everything is still on the drive. It just needs the 48-digit key to open it.</p>'
                 '<p><strong>Don&rsquo;t reset or reinstall Windows to get past it.</strong> Resetting removes all your files, and without the key they can&rsquo;t be got back. Find the key first: the next section shows where.</p>'
                 '<p>Many people are surprised their PC was encrypted at all. Windows switches on <strong>device encryption</strong> by itself on many PCs &mdash; Windows Home included &mdash; when you first set it up and sign in with a Microsoft account, and attaches the key to that account (<a href="https://support.microsoft.com/en-gb/windows/device-encryption-in-windows-cf7e2b6f-3e70-4882-9532-18633605b7df" rel="noopener" target="_blank">Microsoft</a>). Since Windows 11 version 24H2 it does so on more PCs than before (<a href="https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-bitlocker" rel="noopener" target="_blank">Microsoft Learn</a>). So the key is usually waiting for you online.</p>'},
        {'eyebrow': '/02 &mdash; FIND THE KEY', 'h2': 'Where your recovery key is, in the order to look',
         'html': '<p>On the blue screen, write down the <strong>Key ID</strong>. Microsoft says the first 8 characters are enough: they tell you which key is the right one if there are several. Then, on your phone or another computer:</p>'
                 '<ol>'
                 '<li><strong>Your Microsoft account.</strong> Go to <strong>aka.ms/myrecoverykey</strong> and sign in with the Microsoft account used on the PC &mdash; the email you sign in to Windows, Outlook.com or Xbox with. Find the key whose ID matches and type the 48 digits in. If someone else set the PC up for you, it may be in <em>their</em> account.</li>'
                 '<li><strong>A work or school account.</strong> If the PC was ever signed in to one, go to <strong>aka.ms/aadrecoverykey</strong>, sign in, choose Devices, then View BitLocker Keys &mdash; or ask that organisation&rsquo;s IT team.</li>'
                 '<li><strong>A printout or a USB stick.</strong> When BitLocker is switched on by hand, Windows offers to print the key or save it to a USB stick. Look wherever you keep the PC&rsquo;s paperwork. If it&rsquo;s on a USB stick, plug the stick into the locked PC.</li>'
                 '<li><strong>Whoever set the PC up.</strong> A shop, a relative, your employer or your IT company may have saved it.</li>'
                 '</ol>'
                 '<p>The key is eight groups of six digits. If the number keys don&rsquo;t respond, the screen itself tells you to use F1 to F10 instead (F10 for 0). The full list of places is on Microsoft&rsquo;s <a href="https://support.microsoft.com/en-gb/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6" rel="noopener" target="_blank">Find your BitLocker recovery key</a> page.</p>'},
        {'eyebrow': '/03 &mdash; WHY IT ASKED', 'h2': 'Why Windows suddenly asked for it',
         'html': '<p>BitLocker checks that nothing about how the PC starts has changed since it was locked. If something has, it wants proof it&rsquo;s you. Microsoft&rsquo;s list of common triggers includes (<a href="https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview" rel="noopener" target="_blank">Microsoft Learn</a>):</p>'
                 '<ul><li><strong>A BIOS or firmware update</strong> &mdash; the commonest on laptops, especially when the maker&rsquo;s update app or Windows Update installs one.</li>'
                 '<li><strong>A repair or new part</strong> &mdash; a new motherboard, or the drive moved into another computer.</li>'
                 '<li><strong>A changed start-up setting</strong> &mdash; the security chip (TPM) cleared or switched off, or the PC set to start from a DVD or USB stick before the hard drive.</li>'
                 '<li><strong>Docking or undocking a laptop</strong>, on some set-ups.</li>'
                 '<li><strong>Too many wrong PINs</strong>, if your PC asks for a BitLocker PIN as it starts.</li>'
                 '<li><strong>Occasionally, a Windows update.</strong> Microsoft has confirmed it more than once &mdash; for example in May 2025, when an update sent some Windows 10 business PCs to the recovery screen (<a href="https://www.bleepingcomputer.com/news/microsoft/microsoft-confirms-may-windows-10-updates-trigger-bitlocker-recovery/" rel="noopener" target="_blank">BleepingComputer</a>).</li></ul>'
                 '<p>None of these means the PC has been hacked. It&rsquo;s BitLocker doing its job.</p>'},
        {'eyebrow': '/04 &mdash; ASKS EVERY TIME?', 'h2': 'If it asks for the key every time you restart',
         'html': '<p>Dell explains that if BitLocker isn&rsquo;t suspended before a BIOS update, the PC can ask for the recovery key on every restart afterwards (<a href="https://www.dell.com/support/kbdoc/en-gb/000134415/updating-the-bios-on-dell-systems-with-bitlocker-enabled" rel="noopener" target="_blank">Dell</a>). Once you&rsquo;re in with the key, lock it to the new set-up:</p>'
                 '<ol>'
                 '<li><strong>Windows Pro:</strong> open Control Panel, then System and Security, then BitLocker Drive Encryption, and choose <strong>Suspend protection</strong>. Restart, then come back and choose <strong>Resume protection</strong> if it hasn&rsquo;t switched back on by itself.</li>'
                 '<li><strong>Windows Home</strong> (device encryption) has no BitLocker page in Control Panel. Right-click Start and choose Terminal (Admin) &mdash; on Windows 10, Windows PowerShell (Admin) &mdash; then type <strong>manage-bde -protectors -disable C: -RebootCount 1</strong> and press Enter, then restart once. Protection switches back on by itself after that restart.</li>'
                 '<li><strong>Unplug any dock or USB drive</strong> and make sure the PC is set to start from its own drive first.</li>'
                 '</ol>'
                 '<p>Microsoft says suspending leaves the drive fully encrypted, and suspending then resuming reseals the key without needing the recovery key again (<a href="https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview" rel="noopener" target="_blank">Microsoft Learn</a>). <strong>Before the next BIOS update</strong>, suspend protection first, as Dell and Microsoft both advise.</p>'},
        {'eyebrow': '/05 &mdash; NO KEY ANYWHERE?', 'h2': 'If you can&rsquo;t find the key',
         'html': '<p>This is the hard part, so it&rsquo;s worth being straight about it: <strong>without the key, nobody can unlock the drive.</strong> Microsoft says its support &ldquo;doesn&rsquo;t have the ability to retrieve, provide, or recreate a lost BitLocker recovery key&rdquo; (<a href="https://support.microsoft.com/en-gb/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6" rel="noopener" target="_blank">Microsoft</a>). Data recovery firms can&rsquo;t get round it either &mdash; that&rsquo;s the whole point of encryption &mdash; and anyone who promises otherwise is after your money.</p>'
                 '<p>Before you give up:</p>'
                 '<ul><li><strong>Check every Microsoft account</strong> anyone in the house has used, and ask whoever set the PC up.</li>'
                 '<li><strong>Undo what changed</strong>, if you can: put the old part back, or set the start-up order and BIOS settings back as they were. Microsoft suggests undoing the change if the key can&rsquo;t be found.</li>'
                 '<li><strong>Ring us</strong>, and we&rsquo;ll go through every place with you before anything is wiped.</li></ul>'
                 '<p>If the key really is gone, the only way to use the PC again is to reset it, which removes everything on it. Your files can then only come back from a backup: OneDrive, an external drive or another copy.</p>'},
        {'eyebrow': '/06 &mdash; WHILE IT WORKS', 'h2': 'Check your key now, while the PC starts normally',
         'html': '<p>If your PC is working today, take a minute now. It&rsquo;s the difference between a five-minute fix and losing everything.</p>'
                 '<ol>'
                 '<li><strong>Is your drive encrypted?</strong> Open Settings, then Privacy &amp; security, then Device encryption (on Windows Pro, also Control Panel, BitLocker Drive Encryption). On many PCs File Explorer also shows a padlock on the C: drive.</li>'
                 '<li><strong>Is the key saved?</strong> Go to aka.ms/myrecoverykey and check there&rsquo;s a key with this PC&rsquo;s name.</li>'
                 '<li><strong>Keep a copy away from the PC.</strong> Write the 48 digits down or print them, and keep them with the PC&rsquo;s paperwork &mdash; not in a file on the PC itself.</li>'
                 '<li><strong>Back up your files anyway.</strong> Encryption protects them from a thief, not from a lost key or a failed drive.</li>'
                 '</ol>'},
        {'eyebrow': '/07 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_BITLOCKER__'},
        {'eyebrow': '/08 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': '<p>Stuck at the blue screen? Ring us and we&rsquo;ll talk you through every place the key could be, on the phone, before anything is reset.</p>'
                 + _call_us('Once the PC is starting again &mdash; or if it keeps asking after you&rsquo;ve suspended and resumed protection &mdash; we can check the key is saved in two safe places, so this never catches you out again.')},
    ],
    'howToName': 'What to do when your computer asks for a BitLocker recovery key',
    'howToSteps': [
        {'name': 'Don&rsquo;t reset the PC', 'text': 'Your files are still on the drive. Resetting or reinstalling Windows removes them, and without the key they can&rsquo;t be got back.'},
        {'name': 'Note the Key ID', 'text': 'Write down the first 8 characters of the Key ID shown on the BitLocker recovery screen.'},
        {'name': 'Look in your Microsoft account', 'text': 'On your phone or another computer, go to aka.ms/myrecoverykey, sign in with the Microsoft account used on the PC, and find the key with the matching ID.'},
        {'name': 'Try the other places', 'text': 'A work or school account at aka.ms/aadrecoverykey, a printout with the PC&rsquo;s paperwork, a USB stick, or whoever set the PC up.'},
        {'name': 'Stop it asking again', 'text': 'Once in, suspend and resume BitLocker protection so Windows locks itself to the new set-up, and keep a copy of the key away from the PC.'},
    ],
    'faqs': [
        {'q': 'Why is my computer asking for a BitLocker recovery key?', 'a': '<p>Because the drive is encrypted and something about how the PC starts has changed &mdash; usually a BIOS update, a repair, a new part or a changed start-up setting &mdash; so Windows wants proof it&rsquo;s you before it unlocks the drive. Your files are still there.</p>'},
        {'q': 'Where do I find my BitLocker recovery key?', 'a': '<p>Most often in your Microsoft account: go to aka.ms/myrecoverykey on your phone, sign in, and match the Key ID on the screen. Otherwise a work or school account (aka.ms/aadrecoverykey), a printout, a USB stick, or whoever set the PC up.</p>'},
        {'q': 'Will Microsoft give me my recovery key?', 'a': '<p>Only through your own Microsoft account. Microsoft support says it can&rsquo;t retrieve, provide or recreate a lost recovery key, so if it isn&rsquo;t in an account you can sign in to, they can&rsquo;t help with it.</p>'},
        {'q': 'Why did my PC encrypt itself?', 'a': '<p>Windows switches device encryption on by itself on many PCs when they&rsquo;re first set up with a Microsoft account, and saves the key to that account. Since Windows 11 version 24H2 it happens on more PCs, Windows Home included.</p>'},
        {'q': 'Can I get past the screen without the key?', 'a': '<p>Only by resetting the PC, which erases everything on the drive. Find the key first, and ring us before you choose anything that resets or reinstalls Windows.</p>'},
        {'q': 'Should I switch BitLocker off?', 'a': '<p>Usually not. On a laptop especially, it keeps your files private if it&rsquo;s lost or stolen. What matters is that the key is saved somewhere you can get to it, and a copy is kept away from the PC.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/data-recovery/">data recovery</a>, <a href="/lost-or-stolen-laptop-what-to-do/">lost or stolen laptop</a>, <a href="/backup-support/">backup help</a>, <a href="/is-my-windows-still-supported/">is my Windows still supported?</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/forgot-windows-password-or-pin/">forgot your Windows password or PIN</a>.</p>',
}

# ============================================================ 12. "Your Virus & threat protection is managed by your organization"
# Sources (read 11 Oct 2026): Microsoft 'Add your work or school account to a Windows device' (support: Yes to device
# management lets the admin configure settings + enforce security policies; Settings > Accounts > Access work or school >
# Disconnect), 'DisableAntiSpyware' (learn: Defender turns itself off when it detects another antivirus; tamper protection on
# by default for consumers), 'Tamper protection overview' (learn: registry changes to Defender settings blocked; attackers
# try to disable security features), 'Virus & threat protection in the Windows Security app' (support: offline scan path).
# A normal PC's HKLM\SOFTWARE\Policies\Microsoft\Windows Defender holds only an empty 'Policy Manager' key (read on ours).
VT = {
    'slug': 'virus-threat-protection-managed-by-your-organization',
    'title': 'Virus &amp; Threat Protection Is Managed by Your Organization?',
    'metaDesc': 'Windows Security says virus and threat protection is managed by your organization on your own PC? What sets it, how to check, and how to fix it safely.',
    'ogTitle': 'Virus &amp; threat protection managed by your organization on a home PC? Here&rsquo;s why',
    'crumbName': 'Virus &amp; Threat Protection Managed by Your Organization',
    'eyebrow': '// WINDOWS SECURITY SAYS IT&rsquo;S MANAGED',
    'h1': 'Virus &amp; threat protection <em class="grad grad--cyan">&ldquo;managed by your organization&rdquo;</em>?',
    'lede': 'It&rsquo;s your own PC and there is no organisation, yet Windows Security says someone else is in charge of your antivirus &mdash; and some of its switches are greyed out. Usually it&rsquo;s a leftover setting, not a hacker. Here&rsquo;s how to find what set it, check your PC is actually protected, and put it back to normal.',
    'chips': ['Find out what set it', 'Free safety settings check app', 'Virus and scam specialists'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Virus removal', '/virus-removal/'],
    'ctaHead': 'Still says managed?', 'ctaSub': 'We find what set it, make sure your PC is properly protected and put Windows Security back to normal, while you watch. No fix, no fee. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it means', 'A policy has been set for Microsoft Defender, the antivirus built into Windows. Companies use policies so staff can&rsquo;t change settings.'),
        ('On a home PC, usually', 'An old work or school account connected to the PC, leftovers from another antivirus, a &ldquo;tweak&rdquo; tool, or occasionally malware.'),
        ('First check', 'Settings, then Accounts, then Access work or school. Disconnect any account you no longer use.'),
        ('Are you protected?', 'Windows Security&rsquo;s Virus &amp; threat protection page names the antivirus on duty. Another antivirus switches Defender off by design.'),
        ('Then', 'A full scan, a Microsoft Defender Offline scan, remove what set it, and switch Tamper protection on.'),
        ('Work or school PC?', 'Then it&rsquo;s normal. Leave it to your IT department.'),
        ('Free check', 'Safety settings in our free 365 PC Manager app says which antivirus is on duty and whether Defender&rsquo;s tamper protection is on.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'What the message actually means',
         'html': '<p>Windows Security says this when a <strong>policy</strong> has been set for Microsoft Defender Antivirus &mdash; a setting written into Windows that the app itself won&rsquo;t override. On a work or school computer that&rsquo;s normal: when a PC is enrolled in an organisation&rsquo;s device management, Microsoft says its administrator can configure settings and enforce security policies (<a href="https://support.microsoft.com/en-gb/windows/add-your-work-or-school-account-to-a-windows-device-a6505ceb-1a20-4b15-889c-250175481506" rel="noopener" target="_blank">Microsoft</a>).</p>'
                 '<p>On your own PC, it means something has written Defender policies there. The wording varies &mdash; &ldquo;Your Virus &amp; threat protection is managed by your organization&rdquo;, &ldquo;Some settings are managed by your organization&rdquo; or &ldquo;This setting is managed by your administrator&rdquo; &mdash; but it&rsquo;s the same thing, with the same fix.</p>'
                 '<p>(UK versions of Windows spell it &ldquo;organisation&rdquo;.)</p>'},
        {'eyebrow': '/02 &mdash; THE USUAL CAUSES', 'h2': 'What sets it on a home PC, most likely first',
         'html': '<ol>'
                 '<li><strong>A work or school account connected to the PC.</strong> Signing in to Office, Teams or Outlook with a work or school account can offer to let that organisation manage the device, and saying Yes enrols it. People often don&rsquo;t notice, and it stays after they leave the job.</li>'
                 '<li><strong>Another antivirus, now or in the past.</strong> Microsoft says Defender turns itself off when it detects another antivirus program (<a href="https://learn.microsoft.com/en-us/windows-hardware/customize/desktop/unattend/security-malware-windows-defender-disableantispyware" rel="noopener" target="_blank">Microsoft Learn</a>). That on its own is normal, and Windows Security names the other program. But one removed badly can leave settings behind.</li>'
                 '<li><strong>A &ldquo;tweak&rdquo;, debloat or privacy tool</strong> that switches Defender off to &ldquo;speed Windows up&rdquo;. These write the same policies companies use.</li>'
                 '<li><strong>Malware.</strong> Switching off the antivirus is one of the first things harmful software tries. Microsoft says attackers often try to disable security features &mdash; which is exactly what tamper protection is there to stop (<a href="https://learn.microsoft.com/en-us/defender-endpoint/prevent-changes-to-security-settings-with-tamper-protection" rel="noopener" target="_blank">Microsoft Learn</a>).</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; CHECK', 'h2': 'Find what set it, in order',
         'html': '<ol>'
                 '<li><strong>Look for a work or school account.</strong> Open Settings, then Accounts, then <strong>Access work or school</strong>. If an account is listed that you no longer use, select it and choose <strong>Disconnect</strong>. If it&rsquo;s your current employer&rsquo;s, ask their IT team first: disconnecting can take away its email and files on this PC.</li>'
                 '<li><strong>See which antivirus is on duty.</strong> Open Windows Security, then Virus &amp; threat protection. If it names another antivirus you still use and pay for, that&rsquo;s fine. If it names one you removed long ago, run that maker&rsquo;s own removal tool to clear what&rsquo;s left.</li>'
                 '<li><strong>See the policies themselves.</strong> Right-click Start and choose Terminal (Admin) &mdash; on Windows 10, Windows PowerShell (Admin) &mdash; then type <strong>reg query "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows Defender" /s</strong> and press Enter. This only reads. On a normal PC it shows just the key&rsquo;s name and an empty <em>Policy Manager</em> folder, or says the key can&rsquo;t be found. Any line with a value, such as <em>DisableAntiSpyware</em> or <em>DisableRealtimeMonitoring</em>, is a policy something has set.</li>'
                 '<li><strong>On Windows Pro</strong>, Group Policy shows the same in plain words: type <strong>gpedit.msc</strong> in the Start menu, then go to Computer Configuration, Administrative Templates, Windows Components, Microsoft Defender Antivirus. Anything that isn&rsquo;t &ldquo;Not configured&rdquo; was set by someone or something.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; THE FIX', 'h2': 'Put it back to normal',
         'html': '<ol>'
                 '<li><strong>Scan first.</strong> Run a Full scan in Windows Security, then a <strong>Microsoft Defender Offline scan</strong> (Virus &amp; threat protection, then Scan options). It restarts the PC and scans before Windows loads, so save your work first (<a href="https://support.microsoft.com/en-gb/windows/virus-and-threat-protection-in-the-windows-security-app-1362f4cd-d71a-b52a-0b66-c2820032b65e" rel="noopener" target="_blank">Microsoft</a>). A second opinion from a scanner such as Malwarebytes is worth having too.</li>'
                 '<li><strong>Remove what set it.</strong> Uninstall tweak tools and any antivirus you no longer use (Settings, then Apps, then Installed apps), then restart.</li>'
                 '<li><strong>On Windows Pro</strong>, set any Microsoft Defender Antivirus policy you didn&rsquo;t choose back to <strong>Not configured</strong> in gpedit.msc, then restart.</li>'
                 '<li><strong>Policies still listed?</strong> They were left in the registry under <em>HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows Defender</em>. Removing them is the fix, but editing the registry wrongly can stop Windows working properly, so only do it on your own PC, back up the registry first, or ask us to do it.</li>'
                 '<li><strong>Switch Tamper protection on</strong>: Windows Security, then Virus &amp; threat protection, Manage settings, Tamper protection. With it on, Microsoft says attempts to change Defender&rsquo;s settings through the registry are blocked. It&rsquo;s on by default on home PCs, so finding it off is a clue in itself.</li>'
                 '</ol>'
                 '<p>Restart and open Windows Security again: the message should be gone and every switch usable.</p>'},
        {'eyebrow': '/05 &mdash; NOT ALWAYS A PROBLEM', 'h2': 'When a policy is there for a good reason',
         'html': '<p>If the PC belongs to your employer or school, leave it alone: their IT team set it, and they look after it. Some family safety and security software sets policies on purpose too. The ones to remove are those nobody can explain &mdash; above all, anything that switches real-time protection off while no other antivirus is on duty.</p>'
                 '<p>Seeing &ldquo;managed by your organization&rdquo; in Chrome or Edge as well? That&rsquo;s the same kind of leftover policy, in the browser: see <a href="/chrome-managed-by-your-organization/">Chrome says it&rsquo;s managed by your organization</a>.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_WINSAFETY__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the message comes back after a restart, real-time protection keeps switching itself off, or a scan found something, get the PC checked properly before you use it for banking again.')},
    ],
    'howToName': 'How to fix "Your Virus & threat protection is managed by your organization" on a home PC',
    'howToSteps': [
        {'name': 'Check for a work or school account', 'text': 'Open Settings, Accounts, Access work or school, and disconnect any account you no longer use.'},
        {'name': 'See which antivirus is on duty', 'text': 'Open Windows Security, Virus &amp; threat protection, and check which antivirus it names. Remove leftovers with the maker&rsquo;s own removal tool.'},
        {'name': 'Scan the PC', 'text': 'Run a Full scan, then a Microsoft Defender Offline scan from Scan options, and a second opinion from another scanner.'},
        {'name': 'Remove what set the policy', 'text': 'Uninstall tweak tools and old antivirus, set Defender policies back to Not configured on Windows Pro, then restart.'},
        {'name': 'Switch Tamper protection on', 'text': 'In Windows Security, Virus &amp; threat protection, Manage settings, switch Tamper protection on so the settings can&rsquo;t be changed behind your back.'},
    ],
    'faqs': [
        {'q': 'Does managed by your organization mean my PC has been hacked?', 'a': '<p>Not usually. It means a policy has been set for Defender, most often by an old work or school account, a leftover from another antivirus or a tweak tool. Malware can do it too, which is why a full scan and an offline scan come first.</p>'},
        {'q': 'Is my PC protected while it says this?', 'a': '<p>Open Windows Security, then Virus &amp; threat protection. If it names an antivirus that&rsquo;s on, you&rsquo;re protected. If real-time protection is off and no other antivirus is named, you aren&rsquo;t &mdash; put that right first.</p>'},
        {'q': 'I removed Norton or McAfee and now it says managed. Why?', 'a': '<p>The program has gone but some of its settings may not have. Run the maker&rsquo;s own removal tool, restart, and Defender should take over again by itself.</p>'},
        {'q': 'It&rsquo;s a work laptop. Should I remove it?', 'a': '<p>No. On a work or school computer, management is normal and expected. Leave it to your IT department.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Yes. With your permission we connect to your Windows PC, find what set the policy, remove it safely and check you&rsquo;re properly protected, while you watch. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/chrome-managed-by-your-organization/">Chrome says it&rsquo;s managed by your organization</a>, <a href="/how-to-know-if-computer-has-virus/">how to know if your computer has a virus</a>, <a href="/virus-removal/">virus removal</a>, <a href="/is-someone-remotely-accessing-my-computer/">is someone remotely accessing my computer?</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a> and <a href="/mcafee-or-norton-expired-do-i-need-to-renew/">McAfee or Norton expired: do I need to renew?</a>.</p>',
}

# ============================================================ 13. HEIC photos won't open on Windows
# Sources (read 11 Oct 2026): Apple 'Using HEIF or HEVC media on Apple devices' (support.apple.com/en-gb/116944: Camera >
# Formats > Most Compatible = JPEG; USB imports may be converted to JPEG); Windows Latest 16 Jul 2025 (the free 'HEVC Video
# Extensions from Device Manufacturer' is an OEM version, not in the Store; HEVC Video Extensions 9NMZLZ57R3T7 = US$0.99;
# HEIF Image Extensions 9PMMSR1CGPWG free). Owner rule: NO Apple support - the page says so and sends phone questions to Apple.
PH = {
    'slug': 'heic-photos-wont-open-on-windows',
    'title': 'HEIC Photos Won&rsquo;t Open on Windows? Open or Convert to JPG',
    'metaDesc': 'Phone photos ending .HEIC won&rsquo;t open on your Windows PC? Why, the Microsoft add-ons Windows needs, and how to turn them into JPGs without uploading them.',
    'ogTitle': 'HEIC photos won&rsquo;t open on your Windows PC? Here&rsquo;s the fix',
    'crumbName': 'HEIC Photos Won&rsquo;t Open on Windows',
    'eyebrow': '// PHONE PHOTOS WON&rsquo;T OPEN',
    'h1': '<em class="grad grad--cyan">HEIC photos</em> won&rsquo;t open on your Windows PC?',
    'lede': 'You copied photos from an iPhone or iPad (or some Android phones) to your PC and they end in .HEIC. Windows shows blank icons, the Photos app asks for an extension, and the website you&rsquo;re uploading to won&rsquo;t take them. Here&rsquo;s why, what Windows needs to open them, and how to turn them into ordinary JPGs &mdash; without uploading your photos to a converter website.',
    'chips': ['Nothing uploaded', 'Free photo tools app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Turn them into JPGs', '#s3'],
    'ctaHead': 'Still won&rsquo;t open?', 'ctaSub': 'We get your Windows PC opening and converting phone photos, while you watch. We work on Windows PCs only, not phones. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What HEIC is', 'The photo format iPhones and iPads use by default, and some Android phones can too. Smaller files than JPG for the same picture.'),
        ('Why Windows won&rsquo;t open it', 'It needs two Microsoft add-ons: HEIF Image Extensions and an HEVC video extension. Many PCs don&rsquo;t have them.'),
        ('Are the photos damaged?', 'No. Windows just can&rsquo;t read the format yet.'),
        ('The add-ons', 'HEIF Image Extensions is free. The HEVC one is free on some PCs where the maker included it; otherwise Microsoft charges a small one-off fee.'),
        ('Turn them into JPGs', 'Open one in Paint and Save as JPEG, or convert a whole folder with our free app.'),
        ('Converter websites', 'They mean uploading private photos, often with their location hidden inside. Convert on your own PC instead.'),
        ('Free tool', 'Photo tools in our free 365 PC Manager app turns HEIC into JPG, shrinks photos to email and makes PDFs &mdash; nothing uploaded.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Why your PC won&rsquo;t open HEIC photos',
         'html': '<p><strong>HEIC</strong> is the photo format iPhones and iPads use by default, and some Android phones can use it too. It keeps the same picture in a smaller file than a JPG, which is why phone makers like it.</p>'
                 '<p>Windows can show HEIC photos, but only with two add-ons from Microsoft: <strong>HEIF Image Extensions</strong>, and an <strong>HEVC</strong> video extension. (The photos are compressed the same way as HEVC video, which is why a &ldquo;video&rdquo; add-on is needed for pictures.) Many PCs don&rsquo;t have them, so the photos show as blank icons, or the Photos app says you need an extension to open them.</p>'
                 '<p>The photos aren&rsquo;t damaged, and nothing is wrong with the phone or the PC. Windows simply can&rsquo;t read the format yet.</p>'},
        {'eyebrow': '/02 &mdash; OPEN THEM', 'h2': 'Get Windows to open them',
         'html': '<ol>'
                 '<li><strong>Install HEIF Image Extensions.</strong> Open the Microsoft Store app, search for <em>HEIF Image Extensions</em> (made by Microsoft) and choose Get. It&rsquo;s free.</li>'
                 '<li><strong>Install an HEVC extension.</strong> Some PCs already have the free <em>HEVC Video Extensions from Device Manufacturer</em>, which the PC&rsquo;s maker included. If yours doesn&rsquo;t, Microsoft&rsquo;s <em>HEVC Video Extensions</em> in the Store costs a small one-off fee &mdash; US$0.99 in the US (<a href="https://www.windowslatest.com/2025/07/16/can-you-get-hevc-codec-for-free-on-windows-11/" rel="noopener" target="_blank">Windows Latest</a>). Only ever install it from the Microsoft Store, never from a download site.</li>'
                 '<li><strong>Open a photo again.</strong> Close and reopen the Photos app, or restart the PC. HEIC photos should now open, and show as thumbnails in File Explorer.</li>'
                 '</ol>'
                 '<p>Every Windows program that uses Windows&rsquo; own picture support &mdash; Photos, Paint, File Explorer, and our app &mdash; needs these add-ons to read HEIC.</p>'},
        {'eyebrow': '/03 &mdash; TURN THEM INTO JPGS', 'h2': 'Turn them into JPGs, on your own PC',
         'html': '<p>Once Windows can open them, you can make ordinary JPG copies that every website, email and older program accepts:</p>'
                 '<ul><li><strong>One or two photos:</strong> open the photo in <strong>Paint</strong>, choose File, then Save as, then JPEG picture.</li>'
                 '<li><strong>A whole folder:</strong> our free app&rsquo;s Photo tools turns as many as you pick into JPGs in one go, and turns phone photos the right way up as it does (next section).</li></ul>'
                 '<p>Your originals are kept either way, so nothing is lost.</p>'},
        {'eyebrow': '/04 &mdash; THE QUICK WAY', 'h2': 'Let our free app do a whole folder',
         'html': '__APP_BOX_PHOTOTOOLS__'},
        {'eyebrow': '/05 &mdash; YOUR PRIVACY', 'h2': 'Why not just use a converter website?',
         'html': '<p>Search for &ldquo;HEIC to JPG&rdquo; and you get pages of free converter websites. Most of them work, but every one means uploading your photos to someone else&rsquo;s computer &mdash; family pictures, children, the inside of your home. Phone photos also often carry the place they were taken, hidden inside the file.</p>'
                 '<p>If the photos are private, read the site&rsquo;s privacy policy before uploading anything, or convert them on your own PC instead, where they never leave it.</p>'},
        {'eyebrow': '/06 &mdash; AT THE SOURCE', 'h2': 'Stop the phone making HEIC photos',
         'html': '<p>If you&rsquo;d rather the phone took JPGs in the first place, Apple explains the setting on its own help page: on the iPhone, Settings, then Camera, then Formats, then <strong>Most Compatible</strong>. New photos are then saved as JPG; photos already taken stay HEIC. Apple also says photos copied to a computer with a USB cable may be converted to JPG on the way (<a href="https://support.apple.com/en-gb/116944" rel="noopener" target="_blank">Apple</a>).</p>'
                 '<p>We look after Windows PCs only, not iPhones or iPads, so for anything on the phone itself, Apple&rsquo;s own help is the place to go.</p>'},
        {'eyebrow': '/07 &mdash; TOO BIG TO EMAIL', 'h2': 'Photos too big to email?',
         'html': '<p>Phone photos are often several megabytes each, and email services limit how much one email can carry &mdash; Gmail&rsquo;s limit is 25 MB of attachments. A handful of full-size photos can go over it.</p>'
                 '<p>Our app&rsquo;s <strong>Shrink photos to email them</strong> makes smaller copies (1,600 pixels on the longest side, still sharp on any screen) in a separate folder, and leaves your originals untouched. And <strong>Turn photos into a PDF</strong> puts photographed letters or forms into one PDF, a page each, ready to send. Our free <a href="/techies-pdf/">Techies PDF</a> program does that too, and can make a big PDF smaller so it fits in an email.</p>'},
        {'eyebrow': '/08 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If HEIC photos still won&rsquo;t open after both add-ons are installed, or you have hundreds to sort out on a Windows PC, we can do it with you.')
                 + '<p>We work on Windows PCs only &mdash; not iPhones, iPads or Macs.</p>'},
    ],
    'howToName': 'How to open HEIC photos on Windows and turn them into JPGs',
    'howToSteps': [
        {'name': 'Install HEIF Image Extensions', 'text': 'In the Microsoft Store app, search for HEIF Image Extensions by Microsoft and choose Get. It is free.'},
        {'name': 'Install an HEVC extension', 'text': 'If the PC doesn&rsquo;t already have HEVC Video Extensions from Device Manufacturer, get Microsoft&rsquo;s HEVC Video Extensions from the Microsoft Store.'},
        {'name': 'Open the photo again', 'text': 'Close and reopen the Photos app or restart the PC. HEIC photos now open and show as thumbnails.'},
        {'name': 'Save JPG copies', 'text': 'Open a photo in Paint and choose File, Save as, JPEG picture, or convert a whole folder with a program that works on your PC.'},
    ],
    'faqs': [
        {'q': 'What is a HEIC file?', 'a': '<p>A photo in the format iPhones and iPads use by default (some Android phones can use it too). It holds the same picture as a JPG in a smaller file, but Windows needs Microsoft add-ons to open it.</p>'},
        {'q': 'Why won&rsquo;t HEIC photos open on Windows 11?', 'a': '<p>Windows needs two Microsoft add-ons for them: HEIF Image Extensions and an HEVC video extension. Without them, Photos asks for an extension and File Explorer shows blank icons.</p>'},
        {'q': 'Is the HEVC extension free?', 'a': '<p>On some PCs, yes: the &ldquo;from Device Manufacturer&rdquo; version is free where the PC&rsquo;s maker included it. Otherwise Microsoft&rsquo;s HEVC Video Extensions costs a small one-off fee in the Microsoft Store. HEIF Image Extensions is free.</p>'},
        {'q': 'Are online HEIC to JPG converters safe?', 'a': '<p>Many work, but they all mean uploading your photos to someone else&rsquo;s server, often with the location they were taken hidden inside. For private photos, convert them on your own PC.</p>'},
        {'q': 'Does converting HEIC to JPG lose quality?', 'a': '<p>Not that you&rsquo;d notice for viewing, printing or sharing. The JPG is usually a bigger file, and your original HEIC is kept, so nothing is lost.</p>'},
        {'q': 'Can you help with my iPhone?', 'a': '<p>No. We work on Windows PCs only, not iPhones, iPads or Macs. For settings on the phone, Apple&rsquo;s own support is the place to start.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/how-to-back-up-your-photos/">backing up your photos</a>, <a href="/transfer-photos-to-a-new-computer-bournemouth/">moving photos to a new computer</a>, <a href="/how-to-take-a-screenshot/">taking a screenshot</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}

# ============================================================ 14. McAfee or Norton expired: do you need to renew?
# Sources (read 11 Oct 2026): Microsoft Learn 'Microsoft Defender Antivirus compatibility with other security products'
# (updated Sep 2026: disabled automatically under another AV; "can be re-enabled automatically if the non-Microsoft ...
# product expires, is uninstalled, or otherwise stops providing real-time protection"; Manage providers path); Which?
# 'Revealed: the traps antivirus companies use to get you to overpay' (second-year price jumps); FTC 'How to recognize a
# fake Geek Squad renewal scam' (Oct 2022). Site stance kept (how-to-choose-antivirus): Defender = decent baseline; one
# good paid product is a fair choice; never two at once. We sell Malwarebytes - this page doesn't pitch it.
AV = {
    'slug': 'mcafee-or-norton-expired-do-i-need-to-renew',
    'title': 'McAfee or Norton Expired? Do You Need to Renew?',
    'metaDesc': 'McAfee or Norton trial or subscription ran out? What happens if you don&rsquo;t renew, why two antivirus programs at once is bad, and how to remove one properly.',
    'ogTitle': 'McAfee or Norton expired? Do you need to renew?',
    'crumbName': 'McAfee or Norton Expired?',
    'eyebrow': '// ANTIVIRUS RENEWAL',
    'h1': 'McAfee or Norton <em class="grad grad--cyan">expired</em>: do you need to renew?',
    'lede': 'A pop-up says your McAfee or Norton protection has expired, or a renewal is about to come off your card. Do you need it? Here&rsquo;s what Windows does when it runs out, the one thing never to do (run two at once), how to remove one properly, and how to spot the fake renewal emails.',
    'chips': ['No scare tactics', 'Free programs check app', 'Antivirus and scam specialists'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Is the renewal email real?', '#s5'],
    'ctaHead': 'Not sure what to keep?', 'ctaSub': 'We check what&rsquo;s protecting your PC, remove what isn&rsquo;t needed properly, and make sure it&rsquo;s protected, while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('If it runs out', 'Windows&rsquo; own antivirus, Microsoft Defender, can switch itself back on when another antivirus expires or is removed.'),
        ('Do you have to pay?', 'No. Defender is a decent baseline; a paid product adds extra layers. It&rsquo;s a choice, not something a pop-up should rush.'),
        ('Never run two', 'Two antivirus programs protecting at once slow the PC and can clash. Keep one.'),
        ('Removing one', 'Turn off auto-renewal, uninstall it in Settings, then run the maker&rsquo;s own removal tool.'),
        ('Watch the price', 'Which? has found second-year prices far above the first-year deal. Check before it renews.'),
        ('Renewal email?', 'Fake McAfee and Norton invoices are common. Never ring the number in the email.'),
        ('Free check', 'Programs check in our free 365 PC Manager app shows what&rsquo;s protecting your PC and anything it doesn&rsquo;t need.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'What happens if you don&rsquo;t renew',
         'html': '<p>Many new laptops come with a McAfee or Norton trial already installed. When the trial or a subscription ends, it stops updating and the pop-ups start, and it&rsquo;s easy to feel the PC is about to be left unprotected.</p>'
                 '<p>Windows has its own antivirus built in: <strong>Microsoft Defender</strong>. It steps aside while another antivirus is in charge, and Microsoft says it can switch itself back on automatically when that product expires, is uninstalled, or stops protecting the PC (<a href="https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility" rel="noopener" target="_blank">Microsoft Learn</a>). So letting McAfee or Norton lapse doesn&rsquo;t leave you with nothing &mdash; as long as you then remove the expired one, so it isn&rsquo;t still sitting in charge while out of date.</p>'
                 '<p><strong>Is Defender enough?</strong> For a careful user it&rsquo;s a decent baseline; paid products add extra web and scam protection, and someone to ask. It&rsquo;s a genuine choice &mdash; our guide on <a href="/how-to-choose-antivirus/">how to choose antivirus</a> goes through it. What it shouldn&rsquo;t be is a decision a countdown pop-up makes for you.</p>'},
        {'eyebrow': '/02 &mdash; NEVER TWO', 'h2': 'Never run two antivirus programs at once',
         'html': '<p>It&rsquo;s common to find the McAfee that came with the laptop and the Norton bought later both running. Two programs checking everything at once slow the PC and can get in each other&rsquo;s way &mdash; and they don&rsquo;t add up to double protection. Keep the one you pay for or prefer, and remove the other.</p>'
                 '<p>To see what&rsquo;s protecting your PC: open Windows Security, then Virus &amp; threat protection, and under <em>Who&rsquo;s protecting me?</em> choose <strong>Manage providers</strong> (<a href="https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility" rel="noopener" target="_blank">Microsoft Learn</a>).</p>'},
        {'eyebrow': '/03 &mdash; REMOVE IT PROPERLY', 'h2': 'How to remove McAfee or Norton properly',
         'html': '<ol>'
                 '<li><strong>Turn off auto-renewal first</strong>, in your McAfee or Norton account online, if you&rsquo;ve paid for it and don&rsquo;t want it again. Uninstalling the program doesn&rsquo;t cancel a subscription.</li>'
                 '<li><strong>Uninstall it</strong>: Settings, then Apps, then Installed apps. Find McAfee or Norton, choose Uninstall, then restart.</li>'
                 '<li><strong>Clear what&rsquo;s left with the maker&rsquo;s own removal tool</strong>: the <em>McAfee Consumer Product Removal tool</em> (MCPR) or the <em>Norton Remove and Reinstall tool</em>, which has a remove-only option. Download them only from mcafee.com or norton.com.</li>'
                 '<li><strong>Check Defender is back on</strong>: Windows Security, then Virus &amp; threat protection, should say Microsoft Defender is protecting the PC.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; BEFORE IT RENEWS', 'h2': 'Check the renewal price first',
         'html': '<p>Antivirus subscriptions usually renew automatically, and the renewal price can be far higher than the first-year deal: Which? found second-year prices several times the introductory price (<a href="https://www.which.co.uk/news/article/revealed-the-traps-antivirus-companies-use-to-get-you-to-overpay-aX6PA5f1922s" rel="noopener" target="_blank">Which?</a>).</p>'
                 '<p>Whatever you decide, look up the renewal date and price in your account before it renews &mdash; so it&rsquo;s your choice, not the card&rsquo;s.</p>'},
        {'eyebrow': '/05 &mdash; FAKE RENEWAL EMAILS', 'h2': 'The fake McAfee and Norton renewal emails',
         'html': '<p>One of the commonest scam emails is an &ldquo;invoice&rdquo; saying your McAfee, Norton or Geek Squad subscription has renewed for hundreds of pounds or dollars, with a number to ring within 24 hours to cancel. The US Federal Trade Commission explains how it plays out: the &ldquo;refund&rdquo; call ends with someone asking to connect to your computer and for your bank details (<a href="https://consumer.ftc.gov/consumer-alerts/2022/10/how-recognize-fake-geek-squad-renewal-scam" rel="noopener" target="_blank">FTC</a>).</p>'
                 '<ul><li><strong>Never ring the number in the email.</strong> Check your bank statement, or log in to your McAfee or Norton account by typing the address yourself.</li>'
                 '<li><strong>No charge on your statement? It&rsquo;s a scam.</strong> Delete it &mdash; in the UK, forward it to report@phishing.gov.uk first.</li>'
                 '<li><strong>Already rang them and let them on the PC?</strong> See <a href="/gave-a-scammer-remote-access/">gave a scammer remote access</a> and act today.</li></ul>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app check it for you',
         'html': '__APP_BOX_PROGRAMS__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If you&rsquo;re not sure which program to keep, a removal won&rsquo;t finish, or a renewal email has you worried, we&rsquo;ll check it with you.')},
    ],
    'howToName': 'What to do when McAfee or Norton expires',
    'howToSteps': [
        {'name': 'See what&rsquo;s protecting your PC', 'text': 'Open Windows Security, Virus &amp; threat protection, and choose Manage providers under Who&rsquo;s protecting me.'},
        {'name': 'Turn off auto-renewal if you don&rsquo;t want it', 'text': 'Do it in your McAfee or Norton account online. Uninstalling does not cancel a subscription.'},
        {'name': 'Uninstall the one you don&rsquo;t want', 'text': 'Open Settings, Apps, Installed apps, choose Uninstall on McAfee or Norton, then restart.'},
        {'name': 'Run the maker&rsquo;s removal tool', 'text': 'Use the McAfee Consumer Product Removal tool or the Norton Remove and Reinstall tool, downloaded only from the maker&rsquo;s own website.'},
        {'name': 'Check Defender is protecting', 'text': 'Windows Security should now say Microsoft Defender is protecting the PC.'},
    ],
    'faqs': [
        {'q': 'Do I need McAfee if I have Windows Defender?', 'a': '<p>You don&rsquo;t have to have it. Defender is built into Windows and is a decent baseline; a paid product adds extra layers. Whichever you choose, run only one.</p>'},
        {'q': 'What happens if I don&rsquo;t renew Norton or McAfee?', 'a': '<p>It stops updating and keeps reminding you. Uninstall it properly, and Microsoft Defender can take over by itself.</p>'},
        {'q': 'Is it bad to have two antivirus programs?', 'a': '<p>Yes. Two protecting at once slow the PC and can clash, without adding real protection. Keep one and remove the other.</p>'},
        {'q': 'Is my McAfee or Norton renewal email real?', 'a': '<p>Maybe not &mdash; fake renewal invoices are one of the commonest scams. Never ring the number in the email; check your bank statement or log in to your account by typing the address yourself.</p>'},
        {'q': 'Does uninstalling cancel my subscription?', 'a': '<p>No. Turn off auto-renewal in your McAfee or Norton account online as well, or the next payment can still be taken.</p>'},
        {'q': 'Can you remove it for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, remove what isn&rsquo;t needed properly and check the PC is protected, while you watch. Remote help, usually &pound;60, no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/how-to-choose-antivirus/">how to choose antivirus</a>, <a href="/virus-threat-protection-managed-by-your-organization/">Windows Security says it&rsquo;s managed</a>, <a href="/gave-a-scammer-remote-access/">gave a scammer remote access</a>, <a href="/how-to-know-if-computer-has-virus/">how to know if your computer has a virus</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}

# ============================================================ 15. Why does my PC keep crashing?
# Sources (read 11 Oct 2026): Microsoft Learn 'Review reliability with Reliability Monitor' (stability index 1-10);
# Microsoft Support 'Troubleshooting Windows unexpected restarts and stop code errors' (black screen from Windows 11 24H2;
# remove new hardware, safe mode, Device Manager warnings, 10-15% free space, updates, restore point).
CR = {
    'slug': 'why-does-my-pc-keep-crashing',
    'title': 'Why Does My PC Keep Crashing? See What Windows Recorded',
    'metaDesc': 'Programs crashing, freezing or a blue screen? Windows records every crash. How to see which program or driver is to blame, and what to do about each one.',
    'ogTitle': 'Why does your PC keep crashing? Windows already knows',
    'crumbName': 'Why Does My PC Keep Crashing?',
    'eyebrow': '// CRASHES, FREEZES, BLUE SCREENS',
    'h1': 'Why does your PC <em class="grad grad--cyan">keep crashing</em>?',
    'lede': 'Programs close on their own, the PC freezes, or it restarts with a blue (or now black) screen. Before you guess, look at what Windows has already written down: it keeps a record of every crash, freeze and failed update. Here&rsquo;s how to read it, and what to do about what it shows.',
    'chips': ['Windows already knows', 'Free crash history app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Read Windows&rsquo; record', '#s2'],
    'ctaHead': 'Still crashing?', 'ctaSub': 'We read the crash record with you, fix the program or driver behind it, and tell you straight if it&rsquo;s hardware. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Windows&rsquo; own record', 'Reliability Monitor. Type reliability in the Start menu and choose View reliability history.'),
        ('The score', 'A stability index from 1 to 10, where 10 is the most stable.'),
        ('One program keeps crashing', 'Update it, or uninstall it and install it fresh. The fault is usually in that program, not Windows.'),
        ('Blue or black screen', 'Usually a driver or hardware fault. One is nothing to worry about; several in a few weeks is worth a look.'),
        ('Switched off by itself', 'A power cut, the power button held down, a flat battery, overheating, or a fault.'),
        ('Free check', 'What keeps going wrong in our free 365 PC Manager app reads the same record in plain words.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'Windows already knows what crashed',
         'html': '<p>Every time a program crashes or stops responding, Windows stops with a blue screen, or an update fails to install, Windows writes it down. The record is called <strong>Reliability Monitor</strong>. It has been part of Windows for years, but very few people know it&rsquo;s there.</p>'
                 '<p>It turns that history into a <strong>stability index</strong> from 1 to 10, where 1 is the least stable and 10 the most (<a href="https://learn.microsoft.com/en-us/training/modules/monitor-windows-server-performance/4-review-reliability-with-reliability-monitor" rel="noopener" target="_blank">Microsoft Learn</a>). The number itself matters less than what&rsquo;s behind it: which program, how often, and since when.</p>'},
        {'eyebrow': '/02 &mdash; READ THE RECORD', 'h2': 'How to read Windows&rsquo; crash record',
         'html': '<ol>'
                 '<li><strong>Open it:</strong> click Start, type <strong>reliability</strong>, and choose <strong>View reliability history</strong>.</li>'
                 '<li><strong>Look along the graph:</strong> each column is a day. A red circle with a cross is a crash or failure, a yellow triangle is a warning, and a blue <em>i</em> is information, such as an update that installed.</li>'
                 '<li><strong>Click a day with a red cross</strong> and read the list underneath: the program&rsquo;s name and what happened &mdash; &ldquo;Stopped working&rdquo;, &ldquo;Stopped responding&rdquo;, or &ldquo;Windows was not properly shut down&rdquo;.</li>'
                 '<li><strong>Look for the pattern.</strong> One program appearing again and again is your answer. Problems that started on one day often line up with an update or a new program installed that day.</li>'
                 '</ol>'
                 '<p>Every row, icon and number explained, and how to read a blue screen&rsquo;s stop code: <a href="/reliability-monitor/">how to open and read Reliability Monitor</a>.</p>'},
        {'eyebrow': '/03 &mdash; WHAT IT MEANS', 'h2': 'What each kind of problem usually means',
         'html': '<ul>'
                 '<li><strong>One program keeps crashing or freezing.</strong> The fault is almost always in that program. Update it, or uninstall it and install it fresh. For Outlook or another Office app, Office&rsquo;s own Repair (Settings, Apps, Microsoft 365, Modify) often sorts it.</li>'
                 '<li><strong>Lots of different programs crashing.</strong> That points at something underneath them all: a driver, a nearly full drive, memory, or overheating.</li>'
                 '<li><strong>Blue or black screens.</strong> Windows stops to protect itself, usually because of a driver or a hardware fault. One on its own is nothing to worry about; several in a few weeks is worth a look. From Windows 11 version 24H2 the screen is black rather than blue (<a href="https://support.microsoft.com/en-gb/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6" rel="noopener" target="_blank">Microsoft</a>).</li>'
                 '<li><strong>&ldquo;Windows was not properly shut down&rdquo;.</strong> A power cut, someone holding the power button, a laptop battery running flat &mdash; or the PC switching itself off, which can mean overheating or a power fault.</li>'
                 '<li><strong>Failed updates.</strong> Most install at the next try. One failing again and again is worth sorting, because it holds back security fixes.</li>'
                 '</ul>'},
        {'eyebrow': '/04 &mdash; WHAT TO TRY', 'h2': 'What to try, in order',
         'html': '<ol>'
                 '<li><strong>Install Windows updates</strong> and restart properly (Restart, not Shut down).</li>'
                 '<li><strong>Unplug anything new</strong> &mdash; a printer, dock, USB device or part added just before the trouble started. Microsoft suggests this first for blue screens.</li>'
                 '<li><strong>Check Device Manager</strong> (right-click Start) for anything with a yellow warning sign, and update, roll back or uninstall that driver.</li>'
                 '<li><strong>Keep 10 to 15% of the drive free</strong>, as Microsoft advises.</li>'
                 '<li><strong>Undo a recent change</strong>: uninstall a program installed the day the trouble began, or use System Restore to go back to a restore point.</li>'
                 '</ol>'
                 '<p>Microsoft&rsquo;s full list is on its page about <a href="https://support.microsoft.com/en-gb/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6" rel="noopener" target="_blank">unexpected restarts and stop code errors</a>.</p>'},
        {'eyebrow': '/05 &mdash; WHEN IT&rsquo;S HARDWARE', 'h2': 'When it&rsquo;s the hardware',
         'html': '<p>If blue screens keep coming with every driver up to date, or the PC switches off under load &mdash; games, video calls &mdash; or gets very hot, it&rsquo;s more likely to be hardware: a failing drive, memory, a worn power supply, or dust choking the fans. Software won&rsquo;t fix those, but knowing it&rsquo;s hardware saves a weekend of trying.</p>'
                 '<p>Gaming PC? See <a href="/gaming-pc-slow-wont-load-games/">gaming PC slow or won&rsquo;t load games</a>.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app read it for you',
         'html': '__APP_BOX_CRASHES__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the same crash keeps coming back, or blue screens are getting more frequent, it&rsquo;s worth having it checked before a fault becomes a failure.')},
    ],
    'howToName': 'How to find out why your Windows PC keeps crashing',
    'howToSteps': [
        {'name': 'Open Reliability Monitor', 'text': 'Click Start, type reliability and choose View reliability history.'},
        {'name': 'Find the pattern', 'text': 'Click the days with red crosses and look for one program appearing again and again, or problems starting on one day.'},
        {'name': 'Fix the crashing program', 'text': 'Update it, or uninstall it and install it fresh.'},
        {'name': 'Unplug new hardware and check drivers', 'text': 'Remove anything added just before the trouble started and check Device Manager for warning signs.'},
        {'name': 'Undo a recent change', 'text': 'Uninstall a recently installed program, or use System Restore to go back to a restore point.'},
    ],
    'faqs': [
        {'q': 'Why does my computer keep crashing?', 'a': '<p>Usually one program with a fault, a driver, a nearly full drive, overheating or failing hardware. Windows&rsquo; Reliability Monitor shows which programs crashed and when, which points to the cause.</p>'},
        {'q': 'How do I find out why my PC crashed?', 'a': '<p>Click Start, type reliability and choose View reliability history. Click a day with a red cross to see what crashed and what happened.</p>'},
        {'q': 'Is a blue screen serious?', 'a': '<p>One on its own usually isn&rsquo;t. Several in a few weeks are worth looking into, as they usually point to a driver or a hardware fault.</p>'},
        {'q': 'Why is my blue screen black now?', 'a': '<p>From Windows 11 version 24H2, Microsoft shows the stop screen in black rather than blue. It means the same thing.</p>'},
        {'q': 'Can you fix it remotely?', 'a': '<p>Software causes, yes: with your permission we connect to your Windows PC and sort it while you watch. If it turns out to be hardware, we collect it free across Bournemouth, Christchurch, Poole and Dorset, repair it and bring it back.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/how-to-speed-up-a-slow-computer/">speeding up a slow computer</a>, <a href="/gaming-pc-slow-wont-load-games/">gaming PC slow or won&rsquo;t load games</a>, <a href="/is-my-windows-still-supported/">is my Windows still supported?</a>, <a href="/free-pc-health-check/">the free 365 PC Manager app</a>, <a href="/reliability-monitor/">how to read Reliability Monitor</a>, <a href="/laptop-overheating/">laptop overheating</a> and <a href="/windows-update-stuck/">Windows Update stuck or failing</a>.</p>',
}

# ============================================================ 16. A dementia clock: the page's own clock + v36's Day and date screensaver
# The clock runs in the browser: the day, the part of the day (the app's own hours: morning from 5, afternoon from 12, evening
# from 17, night from 21), the date and the time. Year off unless ticked (Alzheimer's Society leaves it off its calendar clock).
# Full screen + Screen Wake Lock where the browser has them; choices kept in localStorage ('dck1') on that device only.
# Talking clock (12 Oct 2026, Bing "talking clock" 580, the UK the top country): Say the time + Say the time every hour, by the
# browser's speechSynthesis; the controls hide where the browser has no voice.
# /dementia-clock/#clock opens it straight away (a bookmark or home-screen link for the relative's tablet or laptop).
_DCK_FACE = ('<div class="dck__face"><span class="dck__day" data-w="2.3"></span><span class="dck__part" data-w="1.45"></span>'
             '<span class="dck__date" data-w="1.05"></span><span class="dck__time" data-w="1.05"></span></div>')
_DCLOCK = ('<div class="dck" id="clock">'
           '<div class="dck__screen dck--dark" id="dck-prev" role="img" aria-label="The clock">' + _DCK_FACE + '</div>'
           '<p class="dck__go"><button type="button" class="button primary" id="dck-open">Open the clock full screen</button></p>'
           '<fieldset class="dck__opts"><legend>What it shows</legend>'
           '<label><input type="checkbox" id="dck-date" checked> The date</label>'
           '<label><input type="checkbox" id="dck-year"> The year</label>'
           '<label><input type="checkbox" id="dck-time" checked> The time</label>'
           '<label><input type="checkbox" id="dck-24"> 24-hour clock</label></fieldset>'
           '<fieldset class="dck__opts"><legend>Colours</legend>'
           '<label><input type="radio" name="dck-col" value="dark" checked> White on black</label>'
           '<label><input type="radio" name="dck-col" value="light"> Black on cream</label>'
           '<label><input type="radio" name="dck-col" value="auto"> Cream by day, black at night</label></fieldset>'
           '<fieldset class="dck__opts" id="dck-talk"><legend>Talking clock</legend>'
           '<button type="button" class="dck__say" id="dck-say1">&#128264; Say the time</button>'
           '<label><input type="checkbox" id="dck-say"> Say the time every hour</label></fieldset>'
           '<p class="dck__note">Works in any up-to-date web browser on a computer, laptop or tablet. To open the clock straight away next time, bookmark this link or add it to the home screen: '
           '<a href="#clock">365techies.co.uk/dementia-clock/#clock</a>. Nothing is sent anywhere: your choices are remembered on this device only. '
           'For a screen in a care home, hospice or reception, see <a href="#screens">setting it up on a wall screen or signage display</a>.</p>'
           '</div>'
           '<div class="dck-full dck--dark" id="dck-full" role="dialog" aria-modal="true" aria-label="Day and date clock" tabindex="-1" hidden>' + _DCK_FACE +
           '<div class="dck-bar"><span id="dck-hint"></span><span id="dck-wl"></span><button type="button" id="dck-say2">Say the time</button><button type="button" id="dck-fs">Full screen</button><button type="button" id="dck-x">Close</button></div></div>'
           '<style>.dck{margin:1rem 0 0;padding:1.2rem 1.25rem;border-radius:18px;border:1px solid rgba(29,151,227,.42);background:linear-gradient(135deg,rgba(29,151,227,.10),rgba(255,255,255,.02))}'
           '.dck__screen{position:relative;height:0;padding-top:56%;border-radius:14px;overflow:hidden;border:8px solid #0b1019;box-shadow:0 22px 50px -26px rgba(0,0,0,.8)}'
           '.dck__face{position:absolute;top:0;right:0;bottom:0;left:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:var(--font-body);transition:transform 30s linear}'
           '.dck__face span{display:inline-block;white-space:nowrap;line-height:1.12}.dck__day,.dck__part{font-weight:700}.dck__date{font-weight:600}.dck__time{font-weight:500}'
           '.dck--dark{background:#000;color:#fff}.dck--dark .dck__part{color:#ffb066}.dck--dark .dck__time{color:#c4d0e0}'
           '.dck--light{background:#fbf6ea;color:#15181d}.dck--light .dck__part{color:#0a55a3}.dck--light .dck__time{color:#3a4555}'
           '.dck__go{margin:1rem 0 0;text-align:center}.dck__go .button{font-size:1.1rem;min-height:52px}'
           '.dck__say{display:inline-flex;align-items:center;gap:.45rem;min-height:44px;padding:.45rem 1rem;border-radius:999px;border:1px solid rgba(79,216,196,.6);background:rgba(79,216,196,.12);color:inherit;font:600 .95rem var(--font-body);cursor:pointer}'
           '.dck__opts{margin:1rem 0 0;padding:0;border:0;min-width:0;display:flex;flex-wrap:wrap;gap:.5rem .6rem}'
           '.dck__opts legend{float:left;width:100%;margin:0 0 .45rem;padding:0;font-size:.86rem;color:var(--muted)}'
           '.dck__opts label{display:inline-flex;align-items:center;gap:.5rem;min-height:44px;padding:.45rem .85rem;border-radius:999px;border:1px solid rgba(125,170,220,.35);background:rgba(0,0,0,.25);font-size:.95rem;cursor:pointer}'
           '.dck__opts input{width:20px;height:20px;margin:0;accent-color:#4fd8c4;flex:none}.dck__opts label:has(input:disabled){opacity:.5;cursor:default}'
           '.dck__note{margin:.9rem 0 0;font-size:.82rem;line-height:1.5;color:var(--muted)}.dck__note a{color:var(--cyan-soft);overflow-wrap:anywhere}'
           '.dck-full{position:fixed;top:0;right:0;bottom:0;left:0;z-index:2147483000;overflow:hidden}.dck-full[hidden]{display:none!important}.dck-full:focus{outline:none}.dck-full.is-idle{cursor:none}'
           '.dck-bar{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:.6rem;width:max-content;max-width:calc(100% - 24px);padding:.6rem;border-radius:16px;background:rgba(128,128,128,.22);transition:opacity .4s}'
           '.dck--dark .dck-bar{background:rgba(28,30,34,.94)}.dck--light .dck-bar{background:rgba(228,223,210,.96)}'   # solid enough to read over the words for its 5 seconds
           '.dck-full.is-idle .dck-bar{opacity:0;pointer-events:none}.dck-full.is-kiosk{cursor:none}.dck-full.is-kiosk .dck-bar{display:none}'
           '.dck-bar button{min-height:52px;padding:.5rem 1.2rem;border-radius:12px;border:1px solid rgba(128,128,128,.55);background:rgba(128,128,128,.18);color:inherit;font:600 1.05rem var(--font-body);cursor:pointer}'
           '.dck-bar span{font-size:.92rem;opacity:.85;text-align:center}.dck-bar span:empty{display:none}'
           '@media (prefers-reduced-motion:reduce){.dck__face,.dck-bar{transition:none}}'
           '@media (max-width:520px){.dck{padding:1rem .8rem}.dck__screen{padding-top:75%;border-width:6px}.dck__opts label{font-size:.9rem}}</style>'
           '<script>(function(){var P=document.getElementById("dck-prev"),F=document.getElementById("dck-full");if(!P||!F||!document.body)return;'
           'document.body.appendChild(F);'   # out of any transformed section, so position:fixed means the whole window
           'function $(i){return document.getElementById(i);}'
           'var DAYS=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],MON=["January","February","March","April","May","June","July","August","September","October","November","December"];'
           'var o={date:1,year:0,time:1,h24:0,col:"dark",say:0},k,hr=-1;'
           'try{var s=JSON.parse(localStorage.getItem("dck1")||"null");if(s)for(k in o)if(s.hasOwnProperty(k))o[k]=s[k];}catch(e){}'
           # 6 Nov 2026 (care home and signage screens): settings in the address, for screens nobody can tick boxes on, and
           # kiosk browsers that forget them (Edge kiosk runs InPrivate). ?clock opens the clock like #clock (some signage
           # systems drop the #); &time=24|12|off &date=off &year=on &colours=cream|auto|dark &buttons=off. Used for this
           # visit only: nothing is saved unless someone then changes a box on the page.
           'var Q={};try{var qs=location.search.replace(/^\\?/,"").split("&");for(var qi=0;qi<qs.length;qi++){if(!qs[qi])continue;var kv=qs[qi].split("=");'
           'Q[decodeURIComponent(kv[0]).toLowerCase()]=kv.length>1?decodeURIComponent(kv.slice(1).join("=")).toLowerCase():"";}}catch(e){}'
           'function qOn(v){return v===""||v==="on"||v==="1"||v==="yes"||v==="true";}function qOff(v){return v==="off"||v==="0"||v==="no"||v==="false";}'
           'if(Q.hasOwnProperty("time")){if(Q.time==="24")o.h24=1;else if(Q.time==="12")o.h24=0;else if(qOff(Q.time))o.time=0;}'
           'if(Q.hasOwnProperty("date")){if(qOff(Q.date))o.date=0;else if(qOn(Q.date))o.date=1;}'
           'if(Q.hasOwnProperty("year")){if(qOn(Q.year))o.year=1;else if(qOff(Q.year))o.year=0;}'
           'var qc=Q.colours||Q.colors||Q.colour||Q.color;if(qc==="cream"||qc==="light")o.col="light";else if(qc==="auto")o.col="auto";else if(qc==="dark"||qc==="black")o.col="dark";'
           'var kiosk=Q.hasOwnProperty("buttons")&&qOff(Q.buttons);'   # no bar, and a touch does nothing (residents can't close it)
           'function save(){try{localStorage.setItem("dck1",JSON.stringify(o));}catch(e){}}'
           'var cb={date:$("dck-date"),year:$("dck-year"),time:$("dck-time"),h24:$("dck-24"),say:$("dck-say")},cols=document.getElementsByName("dck-col");'
           'function sync(){for(var k in cb)cb[k].checked=!!o[k];cb.year.disabled=!o.date;for(var i=0;i<cols.length;i++)cols[i].checked=cols[i].value===o.col;}'
           'function part(h){return h>=5&&h<12?"Morning":h>=12&&h<17?"Afternoon":h>=17&&h<21?"Evening":"Night";}'   # DayDate.cs's own hours
           'function txt(n){var h=n.getHours(),m=n.getMinutes(),mm=(m<10?"0":"")+m;'
           'return{day:DAYS[n.getDay()],part:part(h),date:n.getDate()+" "+MON[n.getMonth()]+(o.year?" "+n.getFullYear():""),'
           'time:o.h24?(h<10?"0":"")+h+":"+mm:(h%12||12)+":"+mm+(h<12?"am":"pm"),dark:o.col==="dark"||(o.col==="auto"&&(h<7||h>=21))};}'
           # each visible line gets its share of 80% of the height; if any would be wider than 88% of the screen, ALL shrink
           # together, so the day stays the biggest word on a narrow phone too
           'function fit(b){var W=b.clientWidth,H=b.clientHeight;if(!W||!H)return;var c=b.querySelector(".dck__face").children,v=[],f=[],t=0,sc=1,i;'
           'for(i=0;i<c.length;i++)if(c[i].style.display!=="none"){v.push(c[i]);t+=+c[i].getAttribute("data-w");}'
           'for(i=0;i<v.length;i++){f[i]=H*.8*v[i].getAttribute("data-w")/t/1.12;v[i].style.fontSize=f[i]+"px";sc=Math.min(sc,W*.88/v[i].offsetWidth);}'
           'if(sc<1)for(i=0;i<v.length;i++)v[i].style.fontSize=f[i]*sc+"px";}'
           'function paint(b,t){var c=b.querySelector(".dck__face").children;c[0].textContent=t.day;c[1].textContent=t.part;c[2].textContent=t.date;c[3].textContent=t.time;'
           'c[2].style.display=o.date?"":"none";c[3].style.display=o.time?"":"none";b.classList.remove(t.dark?"dck--light":"dck--dark");b.classList.add(t.dark?"dck--dark":"dck--light");fit(b);}'
           # the words drift slowly (30 s glides; with reduced motion, a still move every 10 minutes) so no spot shows the same thing for long
           'var rm=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches,last=0;'
           'function drift(now){if(now-last<(rm?600000:30000))return;last=now;var bs=[P,F];'
           'for(var i=0;i<2;i++){var b=bs[i],x=(Math.random()*2-1)*b.clientWidth*.035,y=(Math.random()*2-1)*b.clientHeight*.035;b.querySelector(".dck__face").style.transform="translate("+x.toFixed(1)+"px,"+y.toFixed(1)+"px)";}}'
           'var key="",tm;'
           'function tick(){var n=new Date(),t=txt(n),kk=JSON.stringify(t)+JSON.stringify(o)+(F.hidden?0:1);'
           'if(kk!==key){key=kk;paint(P,t);if(!F.hidden)paint(F,t);P.setAttribute("aria-label","The clock: "+t.day+" "+t.part.toLowerCase()+(o.date?", "+t.date:"")+(o.time?", "+t.time:""));}'
           'if(o.say&&n.getMinutes()===0&&n.getHours()!==hr){hr=n.getHours();speak(t);}'   # on the hour, once
           'drift(n.getTime());clearTimeout(tm);tm=setTimeout(tick,1030-n.getMilliseconds());}'
           'function again(){key="";tick();}'
           # the talking clock: the browser's own voice (a British one when the device has it), e.g. "It's Monday afternoon. 12 October. The time is 4:52 pm."
           'var canSay=!!(window.speechSynthesis&&window.SpeechSynthesisUtterance);'
           'function speak(t){if(!canSay)return;try{var u=new SpeechSynthesisUtterance("It\u2019s "+t.day+" "+t.part.toLowerCase()+". "+(o.date?t.date+". ":"")+"The time is "+t.time.replace(/(am|pm)$/," $1")+".");'
           'u.lang="en-GB";u.rate=.9;var vs=speechSynthesis.getVoices();for(var i=0;i<vs.length;i++)if(vs[i].lang==="en-GB"){u.voice=vs[i];break;}speechSynthesis.cancel();speechSynthesis.speak(u);}catch(e){}}'
           'var lock=null,fsOn=false,idle;'
           'function fsEl(){return document.fullscreenElement||document.webkitFullscreenElement||null;}'
           'function canFs(){return!!(F.requestFullscreen||F.webkitRequestFullscreen);}'
           'function goFs(){var r=F.requestFullscreen||F.webkitRequestFullscreen;if(!r||fsEl())return;try{var p=r.call(F);if(p&&p.then)p.then(null,function(){});}catch(e){}}'
           'function hint(){$("dck-hint").textContent=!fsEl()&&canFs()?"Tap the screen to fill it.":"";$("dck-fs").style.display=!fsEl()&&canFs()?"":"none";}'
           'function wake(){var w=$("dck-wl");if(F.hidden)return;if(!("wakeLock" in navigator)){w.textContent="This browser can\\u2019t keep the screen on by itself: see step 3 on the page.";return;}'
           'try{navigator.wakeLock.request("screen").then(function(l){lock=l;w.textContent="Keeping the screen on.";l.addEventListener("release",function(){lock=null;});},function(){w.textContent="Couldn\\u2019t keep the screen on: see step 3 on the page.";});}catch(e){}}'
           'function bar(){F.classList.remove("is-idle");clearTimeout(idle);idle=setTimeout(function(){F.classList.add("is-idle");},5000);}'
           'function show(full){F.hidden=false;document.documentElement.style.overflow="hidden";last=0;hint();again();if(full)goFs();wake();bar();try{F.focus();}catch(e){}}'
           'function hide(){if(fsEl()){var x=document.exitFullscreen||document.webkitExitFullscreen;try{if(x)x.call(document);}catch(e){}}'
           'F.hidden=true;document.documentElement.style.overflow="";if(lock){try{lock.release();}catch(e){}lock=null;}'
           'if(location.hash==="#clock"&&history.replaceState)history.replaceState(null,"",location.pathname+location.search);again();}'
           # leaving full screen (Esc, or Back on a tablet) closes the clock too
           'function fsc(){var on=!!fsEl();if(fsOn&&!on&&!F.hidden)hide();fsOn=on;hint();again();}'
           'document.addEventListener("fullscreenchange",fsc);document.addEventListener("webkitfullscreenchange",fsc);'
           'F.addEventListener("mousemove",bar);F.addEventListener("touchstart",bar,{passive:true});'
           'if(kiosk)F.classList.add("is-kiosk");'
           'F.addEventListener("click",function(e){if(kiosk)return;if(e.target.tagName!=="BUTTON")goFs();bar();});'
           '$("dck-fs").addEventListener("click",function(e){e.stopPropagation();goFs();bar();});'
           '$("dck-x").addEventListener("click",function(e){e.stopPropagation();hide();});'
           '$("dck-open").addEventListener("click",function(){show(true);});'
           'if(!canSay){$("dck-talk").style.display="none";$("dck-say2").style.display="none";}'
           '$("dck-say1").addEventListener("click",function(){speak(txt(new Date()));});'
           '$("dck-say2").addEventListener("click",function(e){e.stopPropagation();speak(txt(new Date()));bar();});'
           'cb.say.addEventListener("change",function(){if(cb.say.checked)speak(txt(new Date()));});'   # ticking it says the time once, so you know it works
           'document.addEventListener("keydown",function(e){if(F.hidden)return;if(e.key==="Escape"||e.keyCode===27)hide();else bar();});'
           'document.addEventListener("click",function(e){var a=e.target;while(a&&a.tagName!=="A")a=a.parentNode;if(a&&a.getAttribute("href")==="#clock"){e.preventDefault();show(true);}});'
           'window.addEventListener("hashchange",function(){if(location.hash==="#clock"&&F.hidden)show(false);});'
           'for(k in cb)(function(k){cb[k].addEventListener("change",function(){o[k]=cb[k].checked?1:0;sync();save();again();});})(k);'
           'for(var j=0;j<cols.length;j++)cols[j].addEventListener("change",function(){if(this.checked){o.col=this.value;save();again();}});'
           'window.addEventListener("resize",again);'
           'document.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible"){again();wake();}});'
           'sync();if(location.hash==="#clock"||Q.hasOwnProperty("clock"))show(false);else tick();})();</script>')

_UHS = '<a href="https://www.uhs.nhs.uk/departments/medicine-for-older-people/services/dementia/enhanced-dementia-care-ward/why-is-it-important-to-have-clocks" rel="noopener" target="_blank">University Hospital Southampton</a>'
_ALZ_CLOCK = '<a href="https://shop.alzheimers.org.uk/products/large-square-calendar-clock-white" rel="noopener" target="_blank">Alzheimer&rsquo;s Society</a>'

# 6 Nov 2026 (owner: "build it ... the more people we can get using it, the better"): care homes, hospices and receptions.
# Why: a hospice IT manager asked how to run /dementia-clock/#clock on an iiyama TF3239AS-B1AG through iiSignage2, and the page
# only spoke to families with a laptop. Sources (read 6 Nov 2026): iiSignage2 User Manual v4.0 (27 May 2026) - Web Page
# Widget, right-click "Fill up", device "Touch" on/off; Microsoft Learn "Configure Microsoft Edge kiosk mode" (Settings > search
# kiosk > Set up a kiosk > Microsoft Edge > digital sign; msedge.exe --kiosk URL --edge-kiosk-type=fullscreen --no-first-run;
# kiosk sessions run InPrivate, so the page's saved choices don't survive - hence settings in the address). .htaccess lets
# /dementia-clock/ be framed (82d379ea). #screens is the address to send to whoever looks after the screen.
_DCK_MAKER = ('<div class="dkb" id="dck-make">'
              '<fieldset class="dck__opts"><legend>What the screen shows</legend>'
              '<label><input type="checkbox" id="dkb-btn" checked> No buttons: touching it does nothing</label>'
              '<label><input type="checkbox" id="dkb-24"> 24-hour clock</label>'
              '<label><input type="checkbox" id="dkb-year"> The year</label>'
              '<label><input type="checkbox" id="dkb-nodate"> Leave the date off</label></fieldset>'
              '<fieldset class="dck__opts"><legend>Colours</legend>'
              '<label><input type="radio" name="dkb-col" value="" checked> White on black</label>'
              '<label><input type="radio" name="dkb-col" value="cream"> Black on cream</label>'
              '<label><input type="radio" name="dkb-col" value="auto"> Cream by day, black at night</label></fieldset>'
              '<p class="dkb__lbl">The address for the screen</p>'
              '<p class="dkb__out"><code id="dkb-url">https://365techies.co.uk/dementia-clock/?clock&amp;buttons=off</code></p>'
              '<p class="dkb__btns"><button type="button" class="dck__say" id="dkb-copy">Copy the address</button>'
              '<a class="dck__say" id="dkb-try" href="/dementia-clock/?clock&amp;buttons=off" target="_blank" rel="noopener">Try it in a new tab</a>'
              '<span id="dkb-msg" role="status"></span></p></div>'
              '<style>.dkb{margin:1rem 0 1.3rem;padding:1.1rem 1.25rem;border-radius:18px;border:1px solid rgba(29,151,227,.42);background:linear-gradient(135deg,rgba(29,151,227,.10),rgba(255,255,255,.02))}'
              # p.-prefixed so they beat .prose p (its font size and bottom margin)
              '.dkb .dck__opts:first-child{margin-top:0}.dkb p.dkb__lbl{margin:1.1rem 0 .4rem;font-size:.86rem;color:var(--muted)}'
              '.dkb p.dkb__out{margin:0}.dkb__out code{display:block;padding:.75rem .9rem;border-radius:10px;background:rgba(0,0,0,.35);border:1px solid rgba(125,170,220,.25);color:#e8f0fa;font-size:.92rem;line-height:1.5;overflow-wrap:anywhere;word-break:break-word}'
              '.dkb p.dkb__btns{margin:.8rem 0 0;display:flex;flex-wrap:wrap;align-items:center;gap:.6rem}.dkb__btns a.dck__say{text-decoration:none}'
              '#dkb-msg{font-size:.9rem;color:var(--muted)}.dks code{overflow-wrap:anywhere;word-break:break-word}'
              '@media (max-width:520px){.dkb{padding:1rem .8rem}}</style>'
              '<script>(function(){var b=document.getElementById("dck-make");if(!b)return;function $(i){return document.getElementById(i);}'
              'var base="https://365techies.co.uk/dementia-clock/?clock",u=$("dkb-url"),t=$("dkb-try"),m=$("dkb-msg"),cs=document.getElementsByName("dkb-col");'
              'function make(){var s=base;if($("dkb-btn").checked)s+="&buttons=off";if($("dkb-24").checked)s+="&time=24";'
              '$("dkb-year").disabled=$("dkb-nodate").checked;if($("dkb-nodate").checked)s+="&date=off";else if($("dkb-year").checked)s+="&year=on";'
              'for(var i=0;i<cs.length;i++)if(cs[i].checked&&cs[i].value)s+="&colours="+cs[i].value;'
              'u.textContent=s;t.href=s.replace("https://365techies.co.uk","");return s;}'
              'b.addEventListener("change",function(){make();m.textContent="";});'
              '$("dkb-copy").addEventListener("click",function(){var s=make();function ok(){m.textContent="Copied.";}'
              'function fb(){try{var r=document.createRange();r.selectNodeContents(u);var g=window.getSelection();g.removeAllRanges();g.addRange(r);'
              'm.textContent=document.execCommand("copy")?"Copied.":"Select the address above and copy it.";}catch(e){m.textContent="Select the address above and copy it.";}}'
              'if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(s).then(ok,fb);else fb();});'
              'make();})();</script>')

_DCK_SCREENS = ('<div class="dks">'
                '<p>The same clock works on a wall screen, a TV or a digital signage display, so everyone in a lounge, a ward or a reception can see the day. '
                'It&rsquo;s free for care homes, hospices, hospitals and surgeries too: no sign-up, no licence and no adverts. '
                'This part is for whoever looks after the screen, such as your IT team or the company that supplied it. '
                'To send them straight here, use <strong>365techies.co.uk/dementia-clock/#screens</strong>.</p>'
                '<h3>1. Make the screen&rsquo;s address</h3>'
                '<p>The settings go in the address, so nobody has to touch the screen. Tick what you want and copy the address it makes.</p>'
                + _DCK_MAKER +
                '<p>Or write it by hand. Start with <code>https://365techies.co.uk/dementia-clock/?clock</code> and add any of these:</p>'
                '<ul>'
                '<li><code>&amp;buttons=off</code>: no buttons, and touching the screen does nothing. Best for touch screens where residents or visitors can reach.</li>'
                '<li><code>&amp;time=24</code>: a 24-hour clock, so 14:30 rather than 2:30pm.</li>'
                '<li><code>&amp;year=on</code>: adds the year to the date.</li>'
                '<li><code>&amp;date=off</code>: leaves the date off.</li>'
                '<li><code>&amp;colours=cream</code>: black on cream instead of white on black. <code>&amp;colours=auto</code> is cream by day and white on black from 9pm to 7am.</li>'
                '</ul>'
                '<p>The address opens straight to the clock, which fills whatever space it&rsquo;s given. <code>#clock</code> on the end does the same, but some signage systems drop everything after a <code>#</code>, so <code>?clock</code> is the safer choice for a screen.</p>'
                '<h3>2. Put it on the screen</h3>'
                '<ul>'
                '<li><strong>Digital signage.</strong> Most signage systems have a web page or website widget: paste in the address, make it fill the whole screen and publish it. '
                'On iiyama&rsquo;s iiSignage2 it&rsquo;s the <strong>Web Page</strong> widget; right-click it and choose <strong>Fill up</strong>. '
                'This page is allowed to show inside a signage system&rsquo;s own window, so it appears in the system&rsquo;s preview as well as on the screen.</li>'
                '<li><strong>A TV or monitor with a Windows PC.</strong> Windows can lock a PC to one web page: open Settings, search for <strong>kiosk</strong>, choose <strong>Set up a kiosk</strong>, '
                'pick <strong>Microsoft Edge</strong> as a digital sign and enter the address (<a href="https://learn.microsoft.com/en-us/deployedge/microsoft-edge-configure-kiosk-mode" rel="noopener" target="_blank">Microsoft&rsquo;s steps</a>). '
                'Or start Edge in kiosk mode from a shortcut: <code>msedge.exe --kiosk "https://365techies.co.uk/dementia-clock/?clock&amp;buttons=off" --edge-kiosk-type=fullscreen --no-first-run</code>. '
                'Edge&rsquo;s kiosk mode forgets settings each time it starts, which is why they go in the address. Set the PC&rsquo;s screen and sleep times to Never.</li>'
                '<li><strong>An Android tablet or screen.</strong> Open the address in Chrome and pin it with app pinning (Samsung calls it <strong>Pin windows</strong>), so it stays on the clock. '
                'Set the screen timeout to the longest time, or use the device&rsquo;s own always-on or kiosk setting if it has one.</li>'
                '<li><strong>A smart TV&rsquo;s own web browser</strong> is usually the hardest to keep on one page all day. A small PC or a signage player plugged into the TV is more reliable.</li>'
                '</ul>'
                '<h3>3. Check these before you leave it</h3>'
                '<ul>'
                '<li><strong>The time comes from the screen.</strong> Set it to get the time automatically, with the time zone on London, so it changes for British Summer Time by itself.</li>'
                '<li><strong>Touch.</strong> Use <code>&amp;buttons=off</code>, and turn the screen&rsquo;s touch off as well if your signage system can.</li>'
                '<li><strong>Internet.</strong> It needs the internet to open, then keeps going from the screen&rsquo;s own clock if the connection drops. If the screen restarts while the internet is down, the clock comes back once it&rsquo;s connected again. Only <strong>365techies.co.uk</strong> needs to be allowed through a firewall.</li>'
                '<li><strong>No account.</strong> There&rsquo;s nothing to sign in to, and nothing you choose is sent anywhere. The page&rsquo;s cookie banner sits behind the clock, so it never appears on the screen.</li>'
                '<li><strong>Overnight.</strong> If the screen stays on all night, <code>&amp;colours=auto</code> and a lower brightness make it gentler. The words drift slowly, so nothing stays in one place for long.</li>'
                '<li><strong>The talking clock</strong> needs someone to press its button, because web browsers only let a page speak after a person has pressed something on it. Leave it for screens with someone nearby.</li>'
                '</ul></div>')

DC = {
    'slug': 'dementia-clock',
    # 6 Nov 2026 keyword read (seo-research/dementia-clock-2026-11-06): the searches are shoppers; ours is the free, online
    # one - Google UK suggests "free dementia clock app", "online dementia clock". Owner: "add the wording changes"
    'title': 'Free Online Dementia Clock: Day, Date and Time on Any Screen',
    'metaDesc': 'A free dementia clock: the day, morning or afternoon, the date and the time in big, clear words. On a laptop, tablet, TV or care home screen. No sign-up.',
    'ogTitle': 'A free online dementia clock for any laptop, tablet or wall screen',
    'crumbName': 'Dementia Clock',
    'eyebrow': '// A FREE DAY AND DATE CLOCK',
    'h1': 'A free online <em class="grad grad--cyan">dementia clock</em> for any screen',
    'lede': 'The day, whether it&rsquo;s morning, afternoon, evening or night, the date and the time, in big, clear words. Open it full screen on a spare laptop or tablet and it becomes a day clock for someone living with dementia. Free, no sign-up, and nothing is sent anywhere. Care home, hospice or reception screen? <a href="#screens" style="color:var(--cyan-soft);text-decoration:underline;text-underline-offset:2px">Here&rsquo;s how to set it up</a>.',
    'chips': ['Free, no sign-up', 'Big, clear words', 'Laptop, tablet or wall screen'],
    'webApp': '365 Techies Dementia Clock',
    'primaryCta': ['Open the clock', '#clock'], 'secondaryCta': ['Call 01202 775566', 'tel:+441202775566'],
    'ctaHead': 'Want it set up for you?', 'ctaSub': 'We can turn an old Windows laptop into a day clock for a relative, put the Day and date screensaver on their PC, or set the clock up on a care home&rsquo;s screens. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it shows', 'The day, morning, afternoon, evening or night, the date and the time, in big, clear words.'),
        ('What it costs', 'Nothing. No sign-up, no adverts, and nothing you choose is sent anywhere.'),
        ('What you need', 'Any computer, laptop, tablet or screen with an up-to-date web browser, left plugged in.'),
        ('Care homes and receptions', 'Works on wall screens, TVs and digital signage. The settings go in the address, and the buttons can be turned off.'),
        ('Clocks going forward or back', 'Handled, as long as the device sets its own time and is on UK time.'),
        ('The year', 'Left off unless you tick it: Alzheimer&rsquo;s Society notes the year can confuse some people.'),
        ('Talking clock', 'Press Say the time, or tick Say the time every hour. It uses the voice built into the device.'),
        ('On a Windows PC', 'Our free 365 PC Manager app adds a Day and date screensaver that appears by itself.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE CLOCK', 'h2': 'A free day and date clock, right here',
         'html': '<p>It shows the day, whether it&rsquo;s morning, afternoon, evening or night, the date and the time, in words big enough to read across a room. Press the button and it fills the screen. It can say the time out loud too, like a talking clock. Choose what it shows underneath; it remembers your choices on this device.</p>' + _DCLOCK},
        {'eyebrow': '/02 &mdash; WHY IT HELPS', 'h2': 'Why a day clock helps someone with dementia',
         'html': f'<p>We use the time to plan our day: meals, going out, going to bed. {_UHS}&rsquo;s dementia team explains that losing track of it can leave someone disorientated, anxious and confused, and that many people with dementia lose the meaning of an ordinary clock face. A day clock spells it out in words instead.</p>'
                 '<p>That&rsquo;s why the day and the part of the day are the biggest words here, and the time is smaller. '
                 f'{_ALZ_CLOCK} leaves the year off one of its calendar clocks because it may confuse some people, so this clock leaves it off too, unless you tick <strong>The year</strong>.</p>'
                 '<p>It won&rsquo;t suit everyone: some people find a screen confusing, or stop noticing it. Try it for a week or two. For advice on what else might help, ask the memory service or GP, or see <a href="https://www.alzheimers.org.uk/" rel="noopener" target="_blank">Alzheimer&rsquo;s Society</a>.</p>'},
        {'eyebrow': '/03 &mdash; SET IT UP', 'h2': 'Turn an old laptop or tablet into a day clock',
         'html': '<ol>'
                 '<li><strong>Plug it in for good.</strong> A clock on battery goes flat. An old laptop or tablet that&rsquo;s too slow for anything else is ideal.</li>'
                 '<li><strong>Open the clock.</strong> Press <strong>Open the clock full screen</strong> above, or go straight to <strong>365techies.co.uk/dementia-clock/#clock</strong>. Bookmark it, or on an Android tablet use Chrome&rsquo;s menu and <strong>Add to Home screen</strong>, so it&rsquo;s one tap next time.</li>'
                 '<li><strong>Keep the screen on.</strong> In Chrome and Edge the clock asks the device to keep the screen on while it&rsquo;s showing, and says if it can&rsquo;t. To be sure, on Windows go to Settings, System, then Power (Power &amp; battery on a laptop) and set the screen and sleep times for when it&rsquo;s plugged in to <strong>Never</strong>. On an Android tablet: Settings, Display, Screen timeout, the longest time.</li>'
                 '<li><strong>Let it set its own time.</strong> Check the device sets the time automatically, in UK time, so it changes for British Summer Time by itself.</li>'
                 '<li><strong>Quiet it down.</strong> Turn off notifications and sounds so nothing pops up over the clock: on Windows, Settings, System, Notifications; on Android, Do not disturb.</li>'
                 '<li><strong>Put it where it&rsquo;s seen.</strong> Facing their chair or bed, at eye level, out of bright sunlight. White on black is gentler at night; black on cream is easiest to read in a bright room.</li>'
                 '<li><strong>Check it when you visit.</strong> Windows sometimes restarts overnight to finish updates, and then the clock needs opening again.</li>'
                 '</ol>'},
        {'eyebrow': '/04 &mdash; CARE HOMES &amp; RECEPTIONS', 'h2': 'On a screen in a care home, hospice or reception', 'id': 'screens',
         'html': _DCK_SCREENS},
        {'eyebrow': '/05 &mdash; ON A WINDOWS PC', 'h2': 'On a Windows PC: a Day and date screensaver',
         'html': '<p>If they still use their Windows PC, a screensaver can be the clock: it appears by itself whenever the PC is left alone, and goes at a touch of the mouse, so the PC still works for everything else.</p>__APP_BOX_DAYDATE__'
                 '<ol style="margin-top:1.2rem">'
                 '<li>In the app, open <strong>Photos &amp; files</strong>, then <strong>Screensaver &amp; photos</strong>, and pick <strong>Day and date</strong>.</li>'
                 '<li>Choose <strong>Start after 5 min</strong>. If the PC is only theirs, leave <strong>Ask for my password</strong> unticked. Press <strong>Use this</strong>. <strong>Its settings</strong> adds their photos behind the words, or a 24-hour clock.</li>'
                 '<li>Under <strong>Turn the screen off after</strong>, choose <strong>Never</strong>, and set Windows&rsquo; sleep time to Never when plugged in (step 3 above).</li>'
                 '</ol>'},
        {'eyebrow': '/06 &mdash; SCREEN OR SHOP CLOCK?', 'h2': 'A screen, or a clock from a shop?',
         'html': '<p>A plug-in day clock from a shop &mdash; also sold as a calendar clock, an orientation clock or a day and date clock for the elderly &mdash; does one job, needs no setting up, and radio-controlled ones change for British Summer Time by themselves. Alzheimer&rsquo;s Society sells several. '
                 'This clock is free if you have a spare screen, shows bigger words than most, and lets you choose exactly what it shows.</p>'
                 '<p>A laptop or tablet left on all day uses some electricity; our <a href="/how-much-does-it-cost-to-run-a-pc-uk/">running cost calculator</a> works out what.</p>'},
        {'eyebrow': '/07 &mdash; WANT A HAND?', 'h2': 'We can set it up for you',
         'html': _call_us('We can set up an old Windows laptop as a day clock for a relative, or put the Day and date screensaver on their PC.')
                 + '<p>Care homes, hospices and surgeries: we can set the clock up on your screens, or talk your IT supplier through it. See our <a href="/it-support-for-care-homes/">IT support for care homes</a>.</p>'},
    ],
    'howToName': 'How to turn an old laptop or tablet into a dementia clock',
    'howToSteps': [
        {'name': 'Plug it in', 'text': 'Use a spare laptop or tablet and leave it plugged in.'},
        {'name': 'Open the clock full screen', 'text': 'Go to 365techies.co.uk/dementia-clock/#clock and choose full screen.'},
        {'name': 'Keep the screen on', 'text': 'Set the screen and sleep times for when it is plugged in to Never.'},
        {'name': 'Let it set its own time', 'text': 'Check the device sets the time automatically in UK time, so it changes for British Summer Time.'},
        {'name': 'Turn off notifications', 'text': 'Switch off notifications and sounds so nothing appears over the clock.'},
        {'name': 'Put it where it is seen', 'text': 'Face it towards their chair or bed, at eye level, out of bright sunlight.'},
    ],
    'faqs': [
        {'q': 'What is a dementia clock?', 'a': '<p>A clock that spells out the day, the part of the day and often the date in words, for people who find an ordinary clock face hard to follow. Many show &ldquo;Tuesday morning&rdquo; as well as the time. You&rsquo;ll also see them called day clocks, calendar clocks, orientation clocks or day and date clocks.</p>'},
        {'q': 'Is there a free dementia clock app?', 'a': '<p>You don&rsquo;t need an app. This clock runs in the web browser on any tablet, phone, laptop, computer or smart screen, and it&rsquo;s free. On an Android tablet or phone, open it in Chrome and choose <strong>Add to Home screen</strong> from the menu: it then opens with one tap, like an app.</p>'},
        {'q': 'Is this dementia clock really free?', 'a': '<p>Yes. No sign-up, no adverts, and nothing you choose is sent anywhere. It runs in your web browser.</p>'},
        {'q': 'Will it change when the clocks go forward or back?', 'a': '<p>Yes, as long as the device sets its own time automatically and is on UK time. The clock reads the device&rsquo;s own time.</p>'},
        {'q': 'Does it need the internet?', 'a': '<p>Only to open it. Once it&rsquo;s showing, it keeps going from the device&rsquo;s own clock if the internet drops. If the page is closed or the device restarts, it needs the internet to open again.</p>'},
        {'q': 'Why doesn&rsquo;t it show the year?', 'a': '<p>Alzheimer&rsquo;s Society leaves the year off one of its calendar clocks because it may confuse some people, so we leave it off unless you tick The year.</p>'},
        {'q': 'Will leaving it on mark the screen?', 'a': '<p>The words drift slowly round the screen, so no part of it shows the same thing for long. Turning the brightness down a little helps too.</p>'},
        {'q': 'Can it say the time out loud, like a talking clock?', 'a': '<p>Yes. Press <strong>Say the time</strong> and it says the day, the part of the day, the date and the time. Tick <strong>Say the time every hour</strong> and it says it on the hour while this page is open. It uses the voice built into the device&rsquo;s web browser, so the sound needs to be on.</p>'},
        {'q': 'Can a Windows PC show it as a screensaver?', 'a': '<p>Yes. Our free 365 PC Manager app adds a Day and date screensaver: Photos &amp; files, then Screensaver &amp; photos. It can show your own photos behind the words.</p>'},
        {'q': 'Can a care home or hospice use this dementia clock?', 'a': '<p>Yes, and it&rsquo;s free for care homes, hospices, hospitals and surgeries too, with no sign-up or licence. It works on a wall screen, a TV or a digital signage display. <a href="#screens">Setting it up on a screen</a> has the steps for whoever looks after it.</p>'},
        {'q': 'Will it work on digital signage?', 'a': '<p>Yes. Add a web page widget in your signage system, use the address <strong>https://365techies.co.uk/dementia-clock/?clock</strong> and make it fill the screen. Our website lets signage systems show this page inside their own window, so it appears in their preview too.</p>'},
        {'q': 'Can we choose the settings without touching the screen?', 'a': '<p>Yes. They go in the address: add <strong>&amp;time=24</strong> for a 24-hour clock, <strong>&amp;year=on</strong> for the year, <strong>&amp;date=off</strong> to leave the date off, <strong>&amp;colours=cream</strong> or <strong>&amp;colours=auto</strong> for the colours, and <strong>&amp;buttons=off</strong> so that touching the screen does nothing. The address maker on this page builds it for you.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/setting-up-a-computer-for-an-older-relative/">setting up a computer for an older relative</a>, <a href="/laptop-set-up-for-elderly-parent/">a laptop set up for an elderly parent</a>, <a href="/assistive-technology-at-home/">assistive technology at home</a>, <a href="/it-support-for-care-homes/">IT support for care homes</a>, <a href="/how-to-set-an-alarm-on-your-computer/">set an alarm on your computer</a>, <a href="/how-to-listen-to-the-radio-on-your-computer/">the radio on your computer</a>, <a href="/worried-about-a-parent-being-scammed/">worried about a parent being scammed?</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}



# ============================================================ 17. How to check laptop battery health (13 Oct 2026)
# Owner, 13 Oct 2026: "do them all ... add the new pages now rather than wait". Why: Bing Keyword Research, 13 Jul - 10 Oct
# 2026 (seo-research/pcm-problems-2026-10-13): "how to check laptop battery health" 11,411 UK / 176,651 worldwide, "battery
# health" 10,980 UK; the site had no page for it (the battery FAULT pages mention the report in passing). Sources (read 13
# Oct 2026): Microsoft Learn 'Powercfg command-line options' (/batteryreport writes an HTML report to the current path; it is
# not among the options Microsoft marks as needing an elevated prompt). The app: v37 Ui.cs/Program.cs Battery.Read (Windows'
# own WMI capacity figures, laptops only, cycle count where reported) and its own charging-habits text (charge caps: Lenovo
# Conservation Mode, Dell and HP in BIOS or their power apps). No pass mark is quoted: there isn't an official one.
BH = {
    'slug': 'how-to-check-laptop-battery-health',
    'title': 'How to Check Laptop Battery Health on Windows 11 and 10',
    'metaDesc': 'Check your laptop battery\'s health and charge cycles free: our app shows them with nothing to type, or use Windows\' own report. When to replace it.',
    'ogTitle': 'How to check your laptop battery\'s health, in a minute',
    'crumbName': 'How to Check Laptop Battery Health',
    'eyebrow': '// LAPTOP BATTERY HEALTH',
    'h1': 'How to check your <em class="grad grad--cyan">laptop battery&rsquo;s health</em>',
    'lede': 'Windows already measures how much charge your battery holds compared with when it was new. Our free <strong>365 PC Manager</strong> app reads it for you, with nothing to type: the battery&rsquo;s <strong>health</strong> and its <strong>charge cycles</strong>. Rather not install anything? Windows&rsquo; own battery report shows the same, and you can drop it on this page to have it read. Here&rsquo;s how, what the numbers mean, and when a new battery is worth it.',
    'chips': ['Free app: nothing to type', 'Windows&rsquo; own figures', 'Nothing uploaded'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Check it with our free app', '#s1'],
    'ctaHead': 'Battery not lasting, or shutting off?', 'ctaSub': 'We check the battery with you, tell you straight whether a new one is worth it, and fit it. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('The easy way', 'Our free 365 PC Manager app shows the battery&rsquo;s health and charge cycles on its This PC page, and how it has worn over time on its Power page. Nothing to type.'),
        ('Without installing anything', 'Right-click Start, open Terminal, type powercfg /batteryreport and press Enter, then open the battery-report.html file it saves.'),
        ('Read it for you', 'Drop the report on this page: it shows the health, charge cycles and how fast it&rsquo;s wearing. It&rsquo;s read in your browser and never uploaded.'),
        ('The two numbers', 'Design capacity is what the battery held when new. Full charge capacity is what it holds today.'),
        ('Battery health', 'Full charge capacity divided by design capacity. 39,000 out of 52,000 mWh is 75%.'),
        ('Cycle count', 'How many charge cycles it has been through, on laptops that report it.'),
        ('A new battery?', 'When it no longer lasts long enough for you, or the laptop shuts off with charge still showing.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE EASY WAY', 'h2': 'Check it with our free app, nothing to type',
         'html': '<p>The easiest way: our free <strong>365 PC Manager</strong> app reads the battery straight from Windows and shows its <strong>health</strong> (how much of its original charge it still holds) and how many <strong>charge cycles</strong> it has done, on its <strong>This PC</strong> page. From version 36.6 it also shows <strong>how the battery has worn over time</strong>, from Windows&rsquo; own battery records, on its <strong>Power</strong> page. There&rsquo;s no command to type and nothing to upload.</p><span id="battery-app"></span>__APP_BOX_BATTERY__'},
        {'eyebrow': '/02 &mdash; NOTHING TO INSTALL', 'h2': 'Or use Windows&rsquo; own battery report',
         'html': '<p>Rather not install anything? Windows has a battery report built in. It takes about a minute, and it&rsquo;s the one time you type a command: Microsoft&rsquo;s own, below. Never type or paste a command someone else sends you or a website asks for out of the blue.</p>'
                 '<ol>'
                 '<li><strong>Right-click the Start button</strong> and choose <strong>Terminal</strong> (on Windows 10, <strong>Windows PowerShell</strong>).</li>'
                 '<li>Type <strong>powercfg /batteryreport</strong> and press <strong>Enter</strong>.</li>'
                 '<li>Windows replies with where it saved <strong>battery-report.html</strong> &mdash; usually your own user folder, such as <em>C:\\Users\\YourName</em>.</li>'
                 '<li><strong>Open that file</strong> (it opens in your web browser) and scroll to <strong>Installed batteries</strong>.</li>'
                 '</ol>'
                 '<p>If Windows says it can&rsquo;t write the report, right-click Start, choose <strong>Terminal (Admin)</strong> and try again. '
                 'The command comes from Microsoft&rsquo;s own <a href="https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options" rel="noopener" target="_blank">powercfg documentation</a>.</p>'},
        battery_report_tool.SECTION,
        {'eyebrow': '/04 &mdash; READ THE NUMBERS', 'h2': 'What design capacity and full charge capacity mean',
         'html': '<ul>'
                 '<li><strong>Design capacity</strong> is how much energy the battery held when it was new, in milliwatt-hours (mWh).</li>'
                 '<li><strong>Full charge capacity</strong> is how much it holds now, when Windows says it&rsquo;s at 100%.</li>'
                 '<li><strong>Cycle count</strong>, where your laptop reports it, is how many full charge cycles the battery has done. Some laptops leave it blank.</li>'
                 '</ul>'
                 '<p><strong>Battery health = full charge capacity &divide; design capacity &times; 100.</strong> A battery designed for 52,000 mWh that now holds 39,000 mWh is at 75%: it runs for roughly three-quarters as long as it did new.</p>'
                 '<p>Further down, <strong>Battery capacity history</strong> shows how the full charge capacity has fallen over the months, and <strong>Battery life estimates</strong> compares how long it lasted when new with how long it lasts now.</p>'},
        {'eyebrow': '/05 &mdash; WHAT IT MEANS', 'h2': 'Is your battery&rsquo;s health good enough?',
         'html': '<p>Every battery wears a little with each charge, so a laptop a few years old won&rsquo;t show 100%. There&rsquo;s no official pass mark: what matters is whether it still lasts long enough for you.</p>'
                 '<p>Two signs a new battery is worth it:</p>'
                 '<ul>'
                 '<li><strong>It no longer gets you through</strong> what you need it for &mdash; a morning, a train journey, a meeting.</li>'
                 '<li><strong>The laptop switches off with charge still showing</strong>, at 20 or 30%, when you move it, or the moment you unplug it. A worn battery can&rsquo;t deliver what the laptop asks of it. See <a href="/laptop-shuts-down-at-30-percent-battery/">laptop shuts down at 30%</a> and <a href="/laptop-turns-off-when-unplugged/">laptop turns off when unplugged</a>.</li>'
                 '</ul>'
                 '<p><strong>Stop straight away if the case is bulging</strong>, the trackpad lifts or the keyboard rises: that&rsquo;s a swollen battery. Don&rsquo;t charge it; ring us (<a href="/dell-xps-swollen-battery/">what a swollen battery looks like</a>).</p>'},
        {'eyebrow': '/06 &mdash; THE MAKER&rsquo;S CHECK', 'h2': 'Your laptop maker&rsquo;s own battery check',
         'html': '<p>Most makers have their own app that shows the battery&rsquo;s condition: <strong>Lenovo Vantage</strong>, <strong>HP Support Assistant</strong> and Dell&rsquo;s power app, and many laptops have a battery test in the BIOS start-up screen too. They read the same chip as Windows&rsquo; report.</p>'
                 '<p>To slow the wear down on a laptop that lives plugged in, many can stop charging at about 80%: Lenovo calls it Conservation Mode, and Dell and HP put the setting in the BIOS or their power apps. More in <a href="/how-to-make-your-laptop-battery-last-longer/">how to make your laptop battery last longer</a>.</p>'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the battery no longer lasts or the laptop keeps switching itself off, we can check it with you and fit a new one. The price depends on your model and the battery it takes, and you get a clear price before we start.')},
    ],
    'howToName': 'How to check a Windows laptop&rsquo;s battery health',
    'howToSteps': [
        {'name': 'Open Terminal', 'text': 'Right-click the Start button and choose Terminal (on Windows 10, Windows PowerShell).'},
        {'name': 'Make the battery report', 'text': 'Type powercfg /batteryreport and press Enter. Windows saves battery-report.html, usually in your user folder.'},
        {'name': 'Open the report', 'text': 'Open battery-report.html and scroll to Installed batteries.'},
        {'name': 'Work out the health', 'text': 'Divide the full charge capacity by the design capacity and multiply by 100. That is how much of its original charge the battery still holds.'},
    ],
    'faqs': [
        {'q': 'How do I check my laptop battery health on Windows?', 'a': '<p>The easiest way is our free 365 PC Manager app: it shows the battery&rsquo;s health and charge cycles on its This PC page, with nothing to type. Without installing anything, right-click Start, open Terminal, type <strong>powercfg /batteryreport</strong> and press Enter, then drop the battery-report.html file it saves on this page, or divide its full charge capacity by its design capacity.</p>'},
        {'q': 'What is a good battery health percentage?', 'a': '<p>There&rsquo;s no official pass mark. The figure is simply how much of its original charge the battery still holds, so at 70% it runs for roughly 70% as long as it did new. If that still gets you through your day, it&rsquo;s fine. If it doesn&rsquo;t, or the laptop shuts off with charge left, a new battery is worth it.</p>'},
        {'q': 'Where is the battery report saved?', 'a': '<p>In the folder Terminal was in when you ran the command, which is usually your own user folder (C:\\Users\\YourName). Windows tells you the exact path when it finishes.</p>'},
        {'q': 'Is it safe to drop my battery report on this page?', 'a': '<p>Yes. The checker on this page reads it with your own browser, on your own computer: the file is never uploaded or sent to us or anyone else. That matters, because the report also holds your PC&rsquo;s name and model and how it has been used.</p>'},
        {'q': 'What does design capacity mean?', 'a': '<p>How much energy the battery held when it was new, in milliwatt-hours. Full charge capacity is how much it holds today.</p>'},
        {'q': 'Why does my laptop shut off when the battery says 30%?', 'a': '<p>A worn battery can&rsquo;t deliver the power the laptop needs, so the voltage drops and the laptop switches off even though the gauge shows charge left. Check the battery&rsquo;s health first; see <a href="/laptop-shuts-down-at-30-percent-battery/">laptop shuts down at 30%</a>.</p>'},
        {'q': 'Can you replace my laptop battery?', 'a': '<p>Yes. We check the battery and fit the right replacement for your model, with a clear price before we start. Call 01202 775566 or text 07520 615332.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/laptop-turns-off-when-unplugged/">laptop turns off when unplugged</a>, <a href="/laptop-shuts-down-at-30-percent-battery/">laptop shuts down at 30% battery</a>, <a href="/laptop-shuts-off-when-moved/">laptop shuts off when moved</a>, <a href="/how-to-make-your-laptop-battery-last-longer/">making your laptop battery last longer</a>, <a href="/dell-laptop-battery-replacement-dorset/">Dell laptop battery replacement</a>, <a href="/laptop-overheating/">laptop overheating</a> (heat wears a battery faster) and our <a href="/free-pc-health-check/">free PC health check app</a>.</p>',
}

# ============================================================ 18. Stop programs starting with Windows (13 Oct 2026)
# Why: Bing 13 Jul - 10 Oct 2026: "startup programs" 2,313 UK / 38,632 worldwide (26,080 US); no page on the site. Sources (read
# 13 Oct 2026): Microsoft Support 'Configure startup applications in Windows' (Settings > Apps > Startup; Task Manager Startup
# apps with Startup impact - Low under 300 ms CPU and 292 KB disk; shell:startup; some apps live in the registry Run keys).
# The app: v37 Nav.cs - Startup lists what starts with Windows for everyone; switching off from the app is Pro (IsPro);
# machine-wide entries are list-only on purpose (Ui.cs).
SU = {
    'slug': 'stop-programs-starting-with-windows',
    'title': 'Startup Programs: Stop Apps Opening With Windows 11 and 10',
    'metaDesc': 'Too many programs starting with Windows? How to see them all, switch off the ones you don\'t need in Settings or Task Manager, and which to leave on.',
    'ogTitle': 'Stop programs starting with Windows, and which to leave on',
    'crumbName': 'Stop Programs Starting With Windows',
    'eyebrow': '// STARTUP PROGRAMS',
    'h1': 'Stop programs <em class="grad grad--cyan">starting with Windows</em>',
    'lede': 'Every program that starts with Windows makes the PC slower to be ready and keeps running in the background. Switching off the ones you don&rsquo;t need is free, safe and easy to undo. Here&rsquo;s where to find them in Windows 11 and 10, and which to leave alone.',
    'chips': ['Free and reversible', 'Free startup check app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Switch them off in Settings', '#s1'],
    'ctaHead': 'PC still slow to start?', 'ctaSub': 'We look at what starts with your PC and why it&rsquo;s slow, and sort it while you watch. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Windows 11', 'Settings, then Apps, then Startup. Switch off what you don&rsquo;t need.'),
        ('Windows 10 (and 11)', 'Task Manager (Ctrl + Shift + Esc), the Startup apps tab, then Disable.'),
        ('Startup impact', 'Windows rates each one High, Medium or Low by how much it slows the start.'),
        ('Leave on', 'Your antivirus, drivers for the touchpad, sound and graphics, and OneDrive if it backs up your files.'),
        ('Undo it', 'Switching one off doesn&rsquo;t uninstall it. Switch it back on any time.'),
        ('Free check', 'Our free 365 PC Manager app lists everything that starts with Windows by its real name.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WINDOWS 11', 'h2': 'Turn off startup apps in Settings',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong> (Start, then the gear), then <strong>Apps</strong>, then <strong>Startup</strong>.</li>'
                 '<li>Use <strong>Sort by</strong> to put the ones with the biggest <strong>Startup impact</strong> at the top.</li>'
                 '<li><strong>Switch off</strong> the ones you don&rsquo;t need starting by themselves. You can still open them whenever you want.</li>'
                 '<li><strong>Restart</strong> to feel the difference.</li>'
                 '</ol>'
                 '<p>These are Microsoft&rsquo;s own steps: <a href="https://support.microsoft.com/en-us/windows/configure-startup-applications-in-windows-115a420a-0bff-4a6f-90e0-1934c844e473" rel="noopener" target="_blank">Configure startup applications in Windows</a>.</p>'},
        {'eyebrow': '/02 &mdash; TASK MANAGER', 'h2': 'Or use Task Manager (Windows 11 and 10)',
         'html': '<ol>'
                 '<li>Press <strong>Ctrl + Shift + Esc</strong>, or right-click Start and choose <strong>Task Manager</strong>. If it opens small, click <strong>More details</strong>.</li>'
                 '<li>Open <strong>Startup apps</strong> (on Windows 10, the <strong>Startup</strong> tab).</li>'
                 '<li>Click a program, then <strong>Disable</strong>.</li>'
                 '</ol>'
                 '<p>The <strong>Startup impact</strong> column rates each one. Microsoft counts <strong>Low</strong> as under 300 milliseconds of processor time and under 292 KB read from the drive at start-up; <strong>High</strong> ones are the ones worth switching off first.</p>'},
        {'eyebrow': '/03 &mdash; WHICH ONES?', 'h2': 'Which ones can you switch off?',
         'html': '<p><strong>Usually fine to switch off:</strong></p>'
                 '<ul>'
                 '<li>Game launchers, such as Steam and Epic Games Launcher.</li>'
                 '<li>Music, chat and meeting apps you open yourself when you need them.</li>'
                 '<li>Update helpers for programs you rarely use; the program still checks for updates when you open it.</li>'
                 '</ul>'
                 '<p><strong>Leave these on:</strong></p>'
                 '<ul>'
                 '<li>Your <strong>antivirus</strong> or security program.</li>'
                 '<li>Drivers and helpers for the <strong>touchpad, sound and graphics</strong> (names such as Realtek, Synaptics, Intel, AMD or NVIDIA).</li>'
                 '<li><strong>OneDrive</strong>, if it backs up your Desktop, Documents or photos.</li>'
                 '<li>Printer or scanner software you use.</li>'
                 '<li>Anything you don&rsquo;t recognise: look it up first, or ask us.</li>'
                 '</ul>'
                 '<p>Switching a program off doesn&rsquo;t uninstall it or delete anything. If something stops working, switch it back on.</p>'},
        {'eyebrow': '/04 &mdash; NOT IN THE LIST?', 'h2': 'Programs that aren&rsquo;t in the list',
         'html': '<ul>'
                 '<li><strong>The Startup folder:</strong> press <strong>Windows + R</strong>, type <strong>shell:startup</strong> and press Enter. Deleting a shortcut from that folder stops the program starting; it doesn&rsquo;t remove the program.</li>'
                 '<li><strong>Programs that switch themselves back on:</strong> some turn their own &ldquo;start with Windows&rdquo; option on again after an update. Look in that program&rsquo;s own settings for an option such as <em>Open at login</em> and untick it.</li>'
                 '<li>Some start from the Windows registry. Leave those to us: a wrong change there can stop Windows starting properly.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; WILL IT HELP?', 'h2': 'Will it make my PC faster?',
         'html': '<p>It makes the PC quicker to be ready after you switch it on, and frees memory that background programs were holding. It won&rsquo;t fix a PC that&rsquo;s slow because of an old hard drive, a drive that&rsquo;s nearly full or too little memory: see <a href="/why-is-my-computer-slow/">why is my computer slow?</a> and <a href="/how-to-speed-up-a-slow-computer/">how to speed up a slow computer</a>.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'See everything that starts with your PC',
         'html': '__APP_BOX_STARTUP__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the PC is still slow to start, or something you don&rsquo;t recognise keeps starting by itself, we&rsquo;ll find out what it is.')},
    ],
    'howToName': 'How to stop programs starting with Windows',
    'howToSteps': [
        {'name': 'Open the startup list', 'text': 'On Windows 11: Settings, then Apps, then Startup. On Windows 10: press Ctrl + Shift + Esc and open the Startup tab.'},
        {'name': 'Sort by impact', 'text': 'Put the ones with the highest Startup impact at the top.'},
        {'name': 'Switch off what you don&rsquo;t need', 'text': 'Switch off game launchers and apps you open yourself. Leave your antivirus, drivers and OneDrive on.'},
        {'name': 'Restart', 'text': 'Restart the PC. Switch anything back on if it stops working the way you expect.'},
    ],
    'faqs': [
        {'q': 'How do I stop programs starting with Windows 11?', 'a': '<p>Open Settings, then Apps, then Startup, and switch off the ones you don&rsquo;t need. Task Manager&rsquo;s Startup apps tab (Ctrl + Shift + Esc) does the same.</p>'},
        {'q': 'Is it safe to disable startup programs?', 'a': '<p>Yes, for programs you open yourself: switching one off doesn&rsquo;t uninstall it, and you can switch it back on. Leave your antivirus, drivers for the touchpad, sound and graphics, and OneDrive (if it backs up your files) switched on.</p>'},
        {'q': 'What does Startup impact mean?', 'a': '<p>Windows&rsquo; rating of how much a program slows the start. Microsoft counts Low as under 300 milliseconds of processor time and under 292 KB read from the drive; High ones are worth switching off first.</p>'},
        {'q': 'Will disabling startup programs speed up my PC?', 'a': '<p>It makes the PC quicker to be ready and frees memory. It won&rsquo;t fix slowness caused by an old hard drive, a full drive or too little memory.</p>'},
        {'q': 'A program keeps starting even though I switched it off. Why?', 'a': '<p>Some programs turn their own &ldquo;start with Windows&rdquo; option back on after an update. Untick it in the program&rsquo;s own settings, or check the Startup folder (Windows + R, then shell:startup).</p>'},
        {'q': 'Can you sort it out for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, go through what starts with it and why it&rsquo;s slow, and sort it while you watch: remote help, usually &pound;60, and no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/why-is-my-computer-slow/">why is my computer slow?</a>, <a href="/how-to-speed-up-a-slow-computer/">speeding up a slow computer</a>, <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a> and our <a href="/free-pc-health-check/">free PC health check app</a>.</p>',
}


# ============================================================ 19-21. 36.4 keyword wave (17 Oct 2026; owner: "do them all now, all three pages
# and the extras ... AI SEO ... in the sitemap ... what groups you're gonna link them into"). Bing 17 Jul - 14 Oct 2026, exact
# match (seo-research/pcm-364-keywords-2026-10-17/FINDINGS.md): "reliability monitor" 41.9K world / 3.5K UK, "perfmon /rel" 2.4K;
# "ssd health check" 20.3K / 491 UK; laptop overheating phrases ~6.4K together. None had a page (sitemap + H2s checked).
# Sources, read 17 Oct 2026: Microsoft Learn (Reliability Monitor: stability index 1-10, weighted, recent failures count more);
# Microsoft's archived Reliability Monitor guide (up to a year of history); Microsoft Learn Get-PhysicalDisk /
# Get-StorageReliabilityCounter; Windows 11 Settings > System > Storage > Advanced storage settings > Disks & volumes > Properties
# > Drive health (NVMe only: estimated remaining life, available spare, temperature; warns when a drive may be at risk).
# The app, 36.4 source (D:\claude\365-pc-manager-v41\src): Reliability.cs + Ui.cs (What keeps going wrong, Start a fresh list -
# only the app's list, Windows' record untouched, "Show everything again"); Temps.cs (each internal drive against its maker's own
# warning level, else 70 C SSD / 55 C hard drive; laptops: Windows' thermal zones and % passive limit = Windows slowing the
# processor; the processor's own temperature is NOT read); GpuWatch.cs (every card each minute, 90 days, its own slow-down point
# on NVIDIA desktops, flags 2+ close days in a fortnight); Program.cs PcInfo (Windows' drive self-check; exact wear and hours
# from the health report's admin read). Pictures: the signed 36.4 exe's renders (scratchpad sp433 make_feat.py).
RM = {
    'slug': 'reliability-monitor',
    'title': 'Reliability Monitor: How to Open and Read It in Windows 11',
    'metaDesc': 'Open Windows&rsquo; Reliability Monitor in seconds with perfmon /rel, read the 1-10 stability score and every red cross, and find what keeps crashing your PC.',
    'ogTitle': 'Reliability Monitor: what Windows has written down about your PC',
    'crumbName': 'Reliability Monitor',
    'eyebrow': '// WINDOWS RELIABILITY MONITOR',
    'h1': 'Reliability Monitor: <em class="grad grad--cyan">how to open and read it</em>',
    'lede': 'Reliability Monitor is the record Windows keeps of every crash, freeze, blue screen and failed update, day by day, with a stability score from 1 to 10. It has been part of Windows since Vista, it&rsquo;s free, and most people have never opened it. Here&rsquo;s how to open it, what every icon and number means, and what to do about what it shows.',
    'chips': ['Built into Windows 11 and 10', 'Free crash history app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Open it now', '#s1'],
    'ctaHead': 'Can&rsquo;t make sense of it?', 'ctaSub': 'We read the record with you, fix what&rsquo;s behind the red crosses, and tell you straight if it&rsquo;s hardware. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Open it', 'Press Windows + R, type perfmon /rel and press Enter. Or type reliability in the Start menu and choose View reliability history.'),
        ('The score', 'A stability index from 1 (least stable) to 10 (most stable). Recent problems count more than older ones.'),
        ('The icons', 'A red circle with a cross is a failure, a yellow triangle a warning, and a blue i information, such as an update that installed.'),
        ('The rows', 'Application failures, Windows failures, Miscellaneous failures, Warnings and Information.'),
        ('How far back', 'Up to a year of history, by day or by week.'),
        ('Clear it?', 'There&rsquo;s no clear button, and you don&rsquo;t need one: fix the cause and the score climbs back by itself.'),
        ('Free check', 'What keeps going wrong in our free 365 PC Manager app reads the same record in plain words.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; OPEN IT', 'h2': 'Three ways to open Reliability Monitor',
         'html': '<ol>'
                 '<li><strong>The quickest:</strong> press <strong>Windows + R</strong>, type <strong>perfmon /rel</strong> and press <strong>Enter</strong>.</li>'
                 '<li><strong>From Start:</strong> click Start, type <strong>reliability</strong> and choose <strong>View reliability history</strong>.</li>'
                 '<li><strong>From Control Panel:</strong> System and Security, then <strong>Security and Maintenance</strong>, open <strong>Maintenance</strong> and choose <strong>View reliability history</strong>.</li>'
                 '</ol>'
                 '<p>It works the same way on Windows 11 and Windows 10, needs no administrator password, and changes nothing: it only shows what Windows has already written down. It can take a few seconds to open while it gathers the record.</p>'},
        {'eyebrow': '/02 &mdash; THE GRAPH', 'h2': 'What the graph and the stability index mean',
         'html': '<p>Across the top is a graph. Each column is a day (choose <strong>Weeks</strong> at the top left to see further back, up to a year), and the blue line is Windows&rsquo; <strong>stability index</strong>, from 1, the least stable, to 10, the most stable.</p>'
                 '<p>The index is worked out from the failures Windows has seen recently, and recent ones count more than older ones (<a href="https://learn.microsoft.com/en-us/training/modules/monitor-windows-server-performance/4-review-reliability-with-reliability-monitor" rel="noopener" target="_blank">Microsoft Learn</a>). So a crash yesterday pulls it down further than one three weeks ago, and once the cause is fixed the line climbs back up by itself, a little each day without problems.</p>'
                 '<p>Under the line are five rows of icons:</p>'
                 '<ul>'
                 '<li><strong>Application failures:</strong> a program crashed (&ldquo;Stopped working&rdquo;) or froze (&ldquo;Stopped responding&rdquo;).</li>'
                 '<li><strong>Windows failures:</strong> Windows itself stopped, such as a blue (now black) screen, or a part of Windows failed.</li>'
                 '<li><strong>Miscellaneous failures:</strong> usually &ldquo;Windows was not properly shut down&rdquo;: a power cut, the power button held in, or the PC switching itself off.</li>'
                 '<li><strong>Warnings:</strong> something that didn&rsquo;t go to plan, most often an update or program that failed to install.</li>'
                 '<li><strong>Information:</strong> things that went right, such as updates and programs that installed. Handy for spotting what changed on the day the trouble began.</li>'
                 '</ul>'
                 '<p>A <strong>red circle with a cross</strong> is a failure, a <strong>yellow triangle</strong> is a warning, and a <strong>blue <em>i</em></strong> is information.</p>'},
        {'eyebrow': '/03 &mdash; THE DETAIL', 'h2': 'Find out exactly what happened',
         'html': '<ol>'
                 '<li><strong>Click a column</strong> with a red cross. The list underneath shows everything recorded that day: the program or part of Windows (the <em>Source</em>), a <em>Summary</em> such as &ldquo;Stopped working&rdquo;, and the time.</li>'
                 '<li><strong>Double-click an entry</strong>, or choose <strong>View technical details</strong>, for Windows&rsquo; full report.</li>'
                 '<li>In a program crash, look for <strong>Fault Module Name</strong>: the file that actually failed. If it&rsquo;s the program&rsquo;s own file, the fault is in that program. If the same driver or Windows file turns up under several different programs, that file is the one to look at.</li>'
                 '<li>In a blue screen (&ldquo;Shut down unexpectedly&rdquo;, problem event name BlueScreen), the <strong>BCCode</strong> is the stop code. Searching for it with your PC&rsquo;s make and model often points to the driver involved.</li>'
                 '</ol>'
                 '<p>At the bottom, <strong>View all problem reports</strong> lists every report in one place, and <strong>Save reliability history</strong> saves the lot as a file you can send to whoever is helping you.</p>'},
        {'eyebrow': '/04 &mdash; WHAT IT MEANS', 'h2': 'What the pattern usually tells you',
         'html': '<ul>'
                 '<li><strong>One program, again and again:</strong> the fault is in that program. Update it, or uninstall it and install it fresh; for Outlook and other Office apps, Office&rsquo;s own Repair often sorts it. More in <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a></li>'
                 '<li><strong>Lots of different programs:</strong> something underneath them all, such as a driver, a nearly full drive, memory or heat.</li>'
                 '<li><strong>Trouble that starts on one day:</strong> click that day&rsquo;s blue <em>i</em> icons to see what was installed, then update it or undo it.</li>'
                 '<li><strong>Several blue screens in a few weeks:</strong> usually a driver or a hardware fault, and worth sorting before it becomes a failure.</li>'
                 '<li><strong>&ldquo;Windows was not properly shut down&rdquo; when nobody switched it off:</strong> it can mean overheating or a power fault. See <a href="/laptop-overheating/">laptop overheating</a>.</li>'
                 '<li><strong>The same update failing over and over:</strong> see <a href="/windows-update-stuck/">Windows Update stuck or failing</a>.</li>'
                 '</ul>'
                 '<p>A single red cross is nothing to worry about. Every PC has the odd crash; it&rsquo;s the pattern that matters.</p>'},
        {'eyebrow': '/05 &mdash; CLEAR IT?', 'h2': 'Can you clear or reset Reliability Monitor?',
         'html': '<p>There&rsquo;s no button to clear it, and you don&rsquo;t need one. Once you&rsquo;ve fixed the cause, the stability index climbs back by itself, because recent days count the most, and old entries drop off the record over time.</p>'
                 '<p>Guides that tell you to delete Windows&rsquo; record files to &ldquo;reset&rdquo; it only throw away the history you would need if the problem comes back. Leave them alone. To see whether something has come back since you fixed it, our free app&rsquo;s <strong>Start a fresh list</strong>, below, does exactly that without deleting anything.</p>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'Let our free app read it for you',
         'html': '__APP_BOX_RELIABILITY__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the red crosses keep coming, or blue screens are getting more frequent, we&rsquo;ll go through the record with you and fix what&rsquo;s behind it.')},
    ],
    'howToName': 'How to open and read Reliability Monitor in Windows',
    'howToSteps': [
        {'name': 'Open Reliability Monitor', 'text': 'Press Windows + R, type perfmon /rel and press Enter, or type reliability in the Start menu and choose View reliability history.'},
        {'name': 'Read the stability index', 'text': 'The blue line runs from 1 to 10. Dips show the days things went wrong.'},
        {'name': 'Click a day with a red cross', 'text': 'The list underneath shows which program or part of Windows failed, and what happened.'},
        {'name': 'Open the technical details', 'text': 'Double-click an entry to see the Fault Module Name or, for a blue screen, the BCCode stop code.'},
        {'name': 'Look for the pattern', 'text': 'One program again and again points to that program; trouble starting on one day points to what was installed that day.'},
    ],
    'faqs': [
        {'q': 'What is Reliability Monitor?', 'a': '<p>A part of Windows 11 and 10 that records every program crash, freeze, blue screen, unexpected shutdown and failed update, day by day, and turns them into a stability index from 1 to 10.</p>'},
        {'q': 'How do I open Reliability Monitor?', 'a': '<p>Press Windows + R, type <strong>perfmon /rel</strong> and press Enter. Or click Start, type reliability and choose View reliability history.</p>'},
        {'q': 'Is Reliability Monitor in Windows 11?', 'a': '<p>Yes. It&rsquo;s in Windows 11 and Windows 10 and works the same way in both. Nothing needs installing.</p>'},
        {'q': 'What is a good stability index?', 'a': '<p>10 is the most stable. There&rsquo;s no official pass mark, and a busy PC often sits below 10. What matters is the trend and what&rsquo;s behind the dips: a falling line with the same program crashing again and again is worth fixing.</p>'},
        {'q': 'How do I clear Reliability Monitor?', 'a': '<p>There&rsquo;s no clear button. Fix the cause and the index climbs back by itself, because recent problems count the most. Deleting Windows&rsquo; record files only throws away history you may need later.</p>'},
        {'q': 'What does BCCode mean in Reliability Monitor?', 'a': '<p>It&rsquo;s the stop code of a blue (or black) screen, shown in the technical details. It points to the kind of fault, and searching for it with your PC&rsquo;s make often points to the driver involved.</p>'},
        {'q': 'Can you read it for me?', 'a': '<p>Yes. With your permission we connect to your Windows PC, go through the record with you and fix what&rsquo;s behind it: remote help, usually &pound;60, and no fix, no fee.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a>, <a href="/windows-update-stuck/">Windows Update stuck or failing</a>, <a href="/windows-update-error-codes/">what Windows update error codes mean</a>, <a href="/laptop-overheating/">laptop overheating</a>, <a href="/how-to-check-ssd-health/">how to check SSD health</a>, <a href="/stop-programs-starting-with-windows/">stop programs starting with Windows</a> and our <a href="/free-pc-health-check/">free PC health check app</a>.</p>',
}

LO = {
    'slug': 'laptop-overheating',
    'title': 'Laptop Overheating? Why It Gets Hot and How to Cool It Down',
    'metaDesc': 'Laptop hot, fan roaring or slowing down? Why laptops overheat, the free fixes in order, how to clean the vents safely, and when it needs a proper clean.',
    'ogTitle': 'Laptop overheating? How to cool it down, free fixes first',
    'crumbName': 'Laptop Overheating',
    'eyebrow': '// LAPTOP OVERHEATING',
    'h1': 'Laptop <em class="grad grad--cyan">overheating</em>? How to cool it down',
    'lede': 'The fan roars, the underside is too hot for your lap, it slows to a crawl or switches itself off. Laptops are built to run warm, and most overheating comes down to air that can&rsquo;t get through: where it sits, dust in the vents, or a program working it flat out. Here are the free fixes in order, and when it needs opening up.',
    'chips': ['Free fixes first', 'Free temperature check app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['The free fixes', '#s2'],
    'ctaHead': 'Still running hot?', 'ctaSub': 'We clean it out properly, replace the dried-out thermal paste and check the fan, with a clear price first, and collect free across Bournemouth, Christchurch, Poole and Dorset. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Normal or too hot?', 'Warm under load and a busy fan are normal. Too hot to touch, a fan that never quietens, slowing down or switching off are not.'),
        ('Fix 1: the surface', 'Use it on a hard, flat surface. Beds, sofas, cushions and laps block the vents underneath.'),
        ('Fix 2: what&rsquo;s working it', 'Task Manager (Ctrl + Shift + Esc), Processes, sort by CPU. Close or update anything stuck near the top.'),
        ('Fix 3: the power mode', 'Settings, System, Power &amp; battery: Balanced or Best power efficiency runs cooler.'),
        ('Fix 4: the vents', 'Switched off and unplugged, short bursts of compressed air through the vents, holding the fan still.'),
        ('When it needs opening', 'Still hot after all that, usually after two to four years: dust packed on the heatsink and dried-out thermal paste.'),
        ('Free check', 'Our free 365 PC Manager app shows whether Windows is slowing the processor to cool it, and how hot the drives and graphics chip run.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; IS IT TOO HOT?', 'h2': 'How hot is too hot for a laptop?',
         'html': '<p>Laptops run warm. Under a heavy load, such as a game, a video call or a big update, the processor can run in the 80s or 90s &deg;C and the fan spins up: that&rsquo;s what it&rsquo;s designed to do. Processors protect themselves. As they near their limit, around 100&deg;C for most laptop chips, they slow down, and if that isn&rsquo;t enough the laptop switches off.</p>'
                 '<p>Signs it&rsquo;s running hotter than it should:</p>'
                 '<ul>'
                 '<li>The <strong>fan is loud all the time</strong>, even when you&rsquo;re only reading email.</li>'
                 '<li>It&rsquo;s <strong>too hot to touch</strong> near the vents or underneath.</li>'
                 '<li>It <strong>slows down</strong> or stutters after a few minutes of work, then speeds up again once it cools: that&rsquo;s the processor slowing itself down.</li>'
                 '<li>It <strong>switches off by itself</strong> under load, with no warning. Windows records it as &ldquo;Windows was not properly shut down&rdquo; in <a href="/reliability-monitor/">Reliability Monitor</a>.</li>'
                 '</ul>'
                 '<p>Windows doesn&rsquo;t show the processor&rsquo;s own temperature. Your laptop maker&rsquo;s app sometimes does, or a free monitoring tool such as HWiNFO.</p>'},
        {'eyebrow': '/02 &mdash; THE FREE FIXES', 'h2': 'The free fixes, in order',
         'html': '<ol>'
                 '<li><strong>Give it air.</strong> Use it on a table, a desk or a laptop stand. Most laptops breathe in through the underside, so a bed, sofa, cushion or your lap smothers them. A cooling pad helps a little; a hard surface helps most.</li>'
                 '<li><strong>See what&rsquo;s working it hard.</strong> Press <strong>Ctrl + Shift + Esc</strong> for Task Manager, choose <strong>Processes</strong> and click the <strong>CPU</strong> column. A program near the top that you aren&rsquo;t using, such as a browser tab, a game launcher or a stuck update, keeps the fan going. Close it, update it, or restart.</li>'
                 '<li><strong>Choose a cooler power mode.</strong> On Windows 11: Settings, System, <strong>Power &amp; battery</strong>, Power mode, then <strong>Balanced</strong> or <strong>Best power efficiency</strong>. On Windows 10, click the battery icon and move the slider left. Your laptop maker&rsquo;s own app may have a quiet or cool mode too.</li>'
                 '<li><strong>Update it.</strong> Install Windows updates, then your laptop maker&rsquo;s BIOS and driver updates from its support app or website. Makers often improve fan control in BIOS updates. Keep it plugged in while a BIOS update runs.</li>'
                 '<li><strong>Clear the vents</strong>, as below.</li>'
                 '<li><strong>Keep it out of the sun</strong> and away from radiators, and never leave it running in a bag with the lid shut.</li>'
                 '</ol>'},
        {'eyebrow': '/03 &mdash; CLEAN THE VENTS', 'h2': 'How to clean the vents safely',
         'html': '<ol>'
                 '<li><strong>Shut it down</strong> (not sleep) and <strong>unplug the charger</strong>.</li>'
                 '<li>Find the vents: usually underneath, and at the side or back where the warm air comes out.</li>'
                 '<li>Use a can of <strong>compressed air</strong> in <strong>short bursts</strong>, held upright, from a few centimetres away. Blow in through the outlet vents at an angle, so the dust comes out rather than going further in.</li>'
                 '<li>If you can see the fan through a vent, <strong>hold it still</strong> with a cotton bud, so the air doesn&rsquo;t spin it faster than it&rsquo;s made to go.</li>'
                 '</ol>'
                 '<p>Don&rsquo;t use a vacuum cleaner on the vents, or poke anything inside. If it still runs hot afterwards, the dust is usually packed between the fan and the heatsink, where air from outside can&rsquo;t shift it.</p>'},
        {'eyebrow': '/04 &mdash; WHEN IT NEEDS OPENING', 'h2': 'When a laptop needs opening up',
         'html': '<p>After two to four years, most laptops that run hot have the same two problems inside:</p>'
                 '<ul>'
                 '<li><strong>Dust packed on the heatsink</strong>, the metal fins the fan blows through. A felt-like layer forms there that blowing through the vents won&rsquo;t move.</li>'
                 '<li><strong>Dried-out thermal paste</strong> between the processor and its heatsink. It carries the heat away from the chip; once it dries, the chip runs hotter for the same work.</li>'
                 '</ul>'
                 '<p>The fix is to open the laptop, clean the fan and heatsink properly, and replace the thermal paste (and the thermal pads, where it has them). A fan that rattles or whines gets replaced. It&rsquo;s fiddly on most laptops, the clips and ribbon cables break easily, and opening it can affect a warranty, so unless you&rsquo;ve done it before, it&rsquo;s worth having done.</p>'
                 '<p>Gaming laptops need it soonest, because they push the most heat through the smallest space: see <a href="/dell-g15-overheating/">Dell G15 overheating</a> for one we see a lot.</p>'},
        {'eyebrow': '/05 &mdash; WHAT HEAT DOES', 'h2': 'What heat does to the rest of the laptop',
         'html': '<ul>'
                 '<li><strong>The battery</strong> wears faster when it&rsquo;s kept hot. If the case bulges or the touchpad lifts, stop using it straight away. <a href="/how-to-check-laptop-battery-health/">How to check your battery&rsquo;s health</a>.</li>'
                 '<li><strong>The drive:</strong> solid-state drives slow themselves down when they get too hot, and an old spinning hard drive wears out sooner. <a href="/how-to-check-ssd-health/">How to check your drive&rsquo;s health</a>.</li>'
                 '<li><strong>Crashes:</strong> a laptop that freezes or switches off only when it&rsquo;s working hard often has a heat problem rather than a software one. See <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a></li>'
                 '</ul>'},
        {'eyebrow': '/06 &mdash; THE QUICK WAY', 'h2': 'See what&rsquo;s running hot with our free app',
         'html': '__APP_BOX_LAPTOPHEAT__'},
        {'eyebrow': '/07 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': '<p>Still running hot after the free fixes? It needs opening up. We clean the fan and heatsink, replace the thermal paste, fit a new fan if the old one is worn, and check the BIOS and power settings, with a clear price before we start. We collect free across Bournemouth, Christchurch, Poole and Dorset, and bring it back. Not sure it&rsquo;s heat? With your permission we can look remotely first at what&rsquo;s working it hard.</p>'
                 '<p>Ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5. More on our <a href="/laptop-repair/">laptop repair</a> page.</p>'},
    ],
    'howToName': 'How to stop a laptop overheating',
    'howToSteps': [
        {'name': 'Put it on a hard surface', 'text': 'Use it on a table, desk or laptop stand so the vents underneath can breathe.'},
        {'name': 'Find what&rsquo;s working it hard', 'text': 'Open Task Manager (Ctrl + Shift + Esc), sort Processes by CPU, and close or update anything stuck near the top.'},
        {'name': 'Choose a cooler power mode', 'text': 'Settings, System, Power &amp; battery, Power mode: Balanced or Best power efficiency.'},
        {'name': 'Update Windows, the BIOS and drivers', 'text': 'Install Windows updates, then the laptop maker&rsquo;s BIOS and driver updates.'},
        {'name': 'Clean the vents', 'text': 'Shut it down and unplug it, then use short bursts of compressed air through the vents, holding the fan still.'},
        {'name': 'Have it cleaned inside', 'text': 'If it still runs hot, the heatsink needs cleaning and the thermal paste replacing.'},
    ],
    'faqs': [
        {'q': 'Why is my laptop overheating?', 'a': '<p>Usually because air can&rsquo;t get through: a soft surface under it, dust in the vents and on the heatsink, or a program keeping the processor busy. After a few years, dried-out thermal paste adds to it.</p>'},
        {'q': 'How do I cool down my laptop quickly?', 'a': '<p>Move it to a hard, flat surface, close programs you aren&rsquo;t using, and switch the power mode to Balanced or Best power efficiency. If it&rsquo;s too hot to touch, shut it down and let it cool.</p>'},
        {'q': 'How hot is too hot for a laptop?', 'a': '<p>Processors can run in the 80s and 90s &deg;C under heavy load, and slow themselves down at their limit, around 100&deg;C on most laptop chips. Too hot to touch, a fan that never quietens, slowing down or switching off are the signs it&rsquo;s running hotter than it should.</p>'},
        {'q': 'Can overheating damage a laptop?', 'a': '<p>Processors protect themselves by slowing down and switching off, so sudden damage is rare. Running hot for months does wear the battery faster and shortens the life of the fan and the drive.</p>'},
        {'q': 'Why is my laptop fan so loud?', 'a': '<p>It&rsquo;s working hard to move heat: a busy program, a warm room or dust slowing the air. If it&rsquo;s loud even when the laptop is doing very little, clean the vents, and if that doesn&rsquo;t help, it needs cleaning inside.</p>'},
        {'q': 'Does a laptop cooling pad work?', 'a': '<p>It helps a little, mostly by lifting the laptop off soft surfaces and moving more air underneath. It won&rsquo;t fix a heatsink packed with dust.</p>'},
        {'q': 'Can you clean my laptop for me?', 'a': '<p>Yes. We clean the fan and heatsink, replace the thermal paste and check the fan, with a clear price first, and collect free across Bournemouth, Christchurch, Poole and Dorset. Call 01202 775566 or text 07520 615332.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/dell-g15-overheating/">Dell G15 overheating</a>, <a href="/how-to-check-laptop-battery-health/">how to check laptop battery health</a>, <a href="/how-to-check-ssd-health/">how to check SSD health</a>, <a href="/why-does-my-pc-keep-crashing/">why does my PC keep crashing?</a>, <a href="/gaming-pc-slow-wont-load-games/">gaming PC slow or won&rsquo;t load games</a>, <a href="/laptop-repair/">laptop repair</a> and our <a href="/free-pc-health-check/">free PC health check app</a>.</p>',
}

_PRE_SH = ('<pre style="white-space:pre-wrap;overflow-wrap:anywhere;overflow-x:auto;padding:.9rem 1rem;border-radius:10px;background:rgba(0,0,0,.35);'
           'border:1px solid rgba(125,170,220,.22)"><code>')
SH = {
    'slug': 'how-to-check-ssd-health',
    'title': 'How to Check SSD Health on Windows 11 and 10',
    'metaDesc': 'Check your SSD&rsquo;s health with Windows&rsquo; own tools: Drive health in Settings, two PowerShell commands, what each number means and when to replace it.',
    'ogTitle': 'How to check your SSD&rsquo;s health with what&rsquo;s already in Windows',
    'crumbName': 'How to Check SSD Health',
    'eyebrow': '// SSD AND HARD DRIVE HEALTH',
    'h1': 'How to check your <em class="grad grad--cyan">SSD&rsquo;s health</em>',
    'lede': 'Windows keeps an eye on your drive already. Windows 11 shows an NVMe SSD&rsquo;s estimated remaining life in Settings, and one PowerShell command shows the health of every drive, SSD or hard drive, on Windows 11 and 10. Here&rsquo;s where to look, what the numbers mean, and when it&rsquo;s time to back up and replace it.',
    'chips': ['Windows&rsquo; own tools', 'Free drive check app', 'Windows specialists since 1995'],
    'primaryCta': ['Call 01202 775566', 'tel:+441202775566'], 'secondaryCta': ['Check it in Settings', '#s1'],
    'ctaHead': 'Drive showing a warning?', 'ctaSub': 'Back up first. Then we fit a new SSD, copy everything across and get you running again. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Windows 11, NVMe SSDs', 'Settings, System, Storage, Advanced storage settings, Disks &amp; volumes, then Properties on the drive: Drive health.'),
        ('Any drive, Windows 11 and 10', 'In Terminal, Get-PhysicalDisk shows each drive&rsquo;s HealthStatus: Healthy, Warning or Unhealthy.'),
        ('Wear and hours', 'In Terminal (Admin), Get-PhysicalDisk | Get-StorageReliabilityCounter shows wear, temperature and power-on hours.'),
        ('Wear', '0% is new. 100% means the SSD has used its rated life; most keep working past it, but plan a replacement.'),
        ('Warning or Unhealthy', 'Back up today, then replace the drive. Don&rsquo;t wait for it to fail.'),
        ('Clicking or grinding', 'A hard drive making noises: switch it off and leave it off. Don&rsquo;t keep trying it.'),
        ('Free check', 'Our free 365 PC Manager app shows the drive&rsquo;s health and temperature, and its health report adds wear and hours.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WINDOWS 11', 'h2': 'Check SSD health in Windows 11 Settings',
         'html': '<ol>'
                 '<li>Open <strong>Settings</strong>, then <strong>System</strong>, then <strong>Storage</strong>.</li>'
                 '<li>Scroll down to <strong>Advanced storage settings</strong> and choose <strong>Disks &amp; volumes</strong>.</li>'
                 '<li>Choose the drive (usually <em>Disk 0</em>) and click <strong>Properties</strong>.</li>'
                 '<li>Look at <strong>Drive health</strong>: the estimated remaining life, the available spare and the temperature.</li>'
                 '</ol>'
                 '<p><strong>Estimated remaining life</strong> counts down from 100% as the SSD wears. <strong>Available spare</strong> is the drive&rsquo;s reserve of fresh memory, swapped in for worn-out cells; it should stay high. If the drive reports a problem, Windows shows a warning there, and can pop up a notification that a drive may be at risk of failing.</p>'
                 '<p>Drive health only appears for <strong>NVMe SSDs</strong>, the small stick-shaped drives in most PCs and laptops from the last several years. An older SATA SSD or a hard drive won&rsquo;t show it: use the next step instead.</p>'},
        {'eyebrow': '/02 &mdash; ANY DRIVE', 'h2': 'Check any drive with PowerShell (Windows 11 and 10)',
         'html': '<p>Right-click <strong>Start</strong> and choose <strong>Terminal</strong> (on Windows 10, <strong>Windows PowerShell</strong>), then paste this line and press Enter:</p>'
                 + _PRE_SH + 'Get-PhysicalDisk | Select-Object FriendlyName, MediaType, HealthStatus, OperationalStatus, Size</code></pre>'
                 '<p>Each drive is listed with its name, whether it&rsquo;s an <strong>SSD</strong> or an <strong>HDD</strong>, and its <strong>HealthStatus</strong>: <strong>Healthy</strong>, <strong>Warning</strong> or <strong>Unhealthy</strong>, the drive&rsquo;s own self-check as Windows reads it (<a href="https://learn.microsoft.com/en-us/powershell/module/storage/get-physicaldisk" rel="noopener" target="_blank">Microsoft</a>).</p>'
                 '<p>For the detail, right-click Start, choose <strong>Terminal (Admin)</strong>, say Yes, and paste:</p>'
                 + _PRE_SH + 'Get-PhysicalDisk | Get-StorageReliabilityCounter | Select-Object DeviceId, Wear, Temperature, PowerOnHours, ReadErrorsUncorrected</code></pre>'
                 '<p>Not every drive fills in every column. A blank means the drive doesn&rsquo;t report it, not that it&rsquo;s zero (<a href="https://learn.microsoft.com/en-us/powershell/module/storage/get-storagereliabilitycounter" rel="noopener" target="_blank">Microsoft</a>).</p>'},
        {'eyebrow': '/03 &mdash; WHAT THE NUMBERS MEAN', 'h2': 'What each number means',
         'html': '<ul>'
                 '<li><strong>HealthStatus:</strong> Healthy is what you want. <strong>Warning</strong> or <strong>Unhealthy</strong> means the drive itself is reporting a problem: back up today.</li>'
                 '<li><strong>Wear</strong> (SSDs): how much of its rated life the SSD has used, from 0% when new. At 100% it has done what its maker promised; most keep working past it, but plan the replacement. Windows 11&rsquo;s <em>estimated remaining life</em> is the same figure the other way round.</li>'
                 '<li><strong>PowerOnHours:</strong> how long the drive has been switched on in total. 8,760 hours is a year running day and night; a home PC used a few hours a day takes several years to get there.</li>'
                 '<li><strong>Temperature</strong>, in &deg;C. NVMe SSDs often run at 40 to 60&deg;C when busy and slow themselves down when they reach their limit; an old spinning hard drive is happiest below about 50&deg;C.</li>'
                 '<li><strong>ReadErrorsUncorrected:</strong> data the drive couldn&rsquo;t read back. Anything above zero is a reason to back up and have it checked.</li>'
                 '</ul>'},
        {'eyebrow': '/04 &mdash; WARNING SIGNS', 'h2': 'Signs a drive is failing, whatever the numbers say',
         'html': '<ul>'
                 '<li><strong>Clicking, grinding or buzzing</strong> from a hard drive. <strong>Switch it off and leave it off</strong>: every restart can scrape away more of the data. See <a href="/laptop-clicking-noise-wont-turn-on/">laptop clicking noise</a> and <a href="/data-recovery/">data recovery</a>.</li>'
                 '<li>Files or folders that <strong>won&rsquo;t open</strong>, copy very slowly or come back damaged.</li>'
                 '<li>The PC <strong>freezing for seconds at a time</strong> while the drive light stays on.</li>'
                 '<li>Windows offering to <strong>scan and repair</strong> the drive at start-up, again and again.</li>'
                 '<li>Blue screens that point at the drive, such as <em>KERNEL_DATA_INPAGE_ERROR</em> or <em>UNMOUNTABLE_BOOT_VOLUME</em>.</li>'
                 '</ul>'},
        {'eyebrow': '/05 &mdash; WHAT TO DO', 'h2': 'Health warning? What to do, in order',
         'html': '<ol>'
                 '<li><strong>Back up today:</strong> photos, documents and anything you can&rsquo;t replace, to an external drive or OneDrive. A drive giving warnings can stop without notice. <a href="/how-to-back-up-your-photos/">How to back up your photos</a>.</li>'
                 '<li><strong>Don&rsquo;t run repair tools or &ldquo;drive booster&rdquo; programs</strong> on a drive that&rsquo;s failing: they work it hard at the worst moment.</li>'
                 '<li><strong>Replace it.</strong> A new SSD with everything copied from the old drive, Windows and programs included, gets you back exactly as you were. On a PC that still has a spinning hard drive, it&rsquo;s also the biggest speed-up there is: see <a href="/hard-drive-upgrade/">hard drive upgrade</a> and <a href="/laptop-ssd-upgrade-bournemouth/">laptop SSD upgrade</a>.</li>'
                 '</ol>'},
        {'eyebrow': '/06 &mdash; THE MAKER&rsquo;S TOOL', 'h2': 'Your drive maker&rsquo;s own tool',
         'html': '<p>Most SSD makers have a free app that reads the same figures and updates the drive&rsquo;s own software (its firmware): <strong>Samsung Magician</strong>, <strong>Crucial Storage Executive</strong>, <strong>WD Dashboard</strong> and <strong>Kingston SSD Manager</strong>, for example. <strong>CrystalDiskInfo</strong> is a popular free tool that shows the full self-check table for any drive. They all read the same self-check as Windows, so use whichever you find clearest.</p>'},
        {'eyebrow': '/07 &mdash; THE QUICK WAY', 'h2': 'Let our free app keep an eye on it',
         'html': '__APP_BOX_DRIVEHEALTH__'},
        {'eyebrow': '/08 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': '<p>Drive showing a warning, or making noises? Back up first if it still works. Then ring <strong>01202 775566</strong> or text 07520 615332, Monday to Friday, 9 to 5. We fit a new SSD and copy everything across, and if the drive has already stopped, we can try to get your files back. We collect free across Bournemouth, Christchurch, Poole and Dorset.</p>'},
    ],
    'howToName': 'How to check SSD health on Windows',
    'howToSteps': [
        {'name': 'Open Disks &amp; volumes', 'text': 'On Windows 11: Settings, System, Storage, Advanced storage settings, Disks &amp; volumes.'},
        {'name': 'Open the drive&rsquo;s properties', 'text': 'Choose the drive and click Properties. Drive health shows the estimated remaining life, available spare and temperature of an NVMe SSD.'},
        {'name': 'Check any drive in Terminal', 'text': 'Right-click Start, open Terminal and run Get-PhysicalDisk. HealthStatus should say Healthy.'},
        {'name': 'See wear and hours', 'text': 'In Terminal (Admin), run Get-PhysicalDisk | Get-StorageReliabilityCounter to see wear, temperature and power-on hours.'},
        {'name': 'Back up if it warns', 'text': 'If anything says Warning or Unhealthy, back up your files today and replace the drive.'},
    ],
    'faqs': [
        {'q': 'How do I check my SSD health in Windows 11?', 'a': '<p>Open Settings, System, Storage, Advanced storage settings, Disks &amp; volumes, choose the drive and click Properties. Drive health shows the estimated remaining life, available spare and temperature of an NVMe SSD.</p>'},
        {'q': 'How do I check SSD health without installing anything?', 'a': '<p>Right-click Start, open Terminal and run <strong>Get-PhysicalDisk</strong>. HealthStatus shows Healthy, Warning or Unhealthy for every drive. In Terminal (Admin), <strong>Get-PhysicalDisk | Get-StorageReliabilityCounter</strong> adds wear, temperature and power-on hours.</p>'},
        {'q': 'What is a good SSD health percentage?', 'a': '<p>There&rsquo;s no official pass mark. The figure counts down from 100% as the SSD wears, and everyday home use usually takes only a few percent a year. A warning matters more than the number: if Windows says Warning or Unhealthy, or tells you to back up, act on it whatever the percentage.</p>'},
        {'q': 'How long do SSDs last?', 'a': '<p>Usually many years in a home PC. SSDs are rated by how much data can be written to them, and everyday use rarely comes close. They&rsquo;re more often replaced for space or speed than worn out, but any drive can fail without warning, so keep a backup.</p>'},
        {'q': 'Can I check a hard drive the same way?', 'a': '<p>Yes. Get-PhysicalDisk shows the health of hard drives too, and Get-StorageReliabilityCounter their hours and temperature. Hard drives don&rsquo;t report wear like SSDs, and one that&rsquo;s clicking should be switched off, not tested.</p>'},
        {'q': 'Does Windows warn me if my SSD is failing?', 'a': '<p>Windows 11 can show a notification when an NVMe SSD reports a problem, and Drive health in Settings shows the warning. Older SSDs and hard drives may give no warning at all, which is why a backup matters.</p>'},
        {'q': 'My drive says Warning. What now?', 'a': '<p>Back up your photos and documents today, then have the drive replaced. We fit a new SSD and copy everything across: call 01202 775566 or text 07520 615332.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/laptop-clicking-noise-wont-turn-on/">laptop clicking noise</a>, <a href="/data-recovery/">data recovery</a>, <a href="/hard-drive-upgrade/">hard drive upgrade</a>, <a href="/laptop-ssd-upgrade-bournemouth/">laptop SSD upgrade</a>, <a href="/how-to-back-up-your-photos/">how to back up your photos</a>, <a href="/laptop-overheating/">laptop overheating</a>, <a href="/reliability-monitor/">Reliability Monitor</a> and our <a href="/free-pc-health-check/">free PC health check app</a>.</p>',
}


# ============================================================ 22. A free music visualiser for Windows (17 Oct 2026; owner: "do the music
# visualiser page as well"). Bing 17 Jul - 14 Oct 2026, exact match (seo-research/pcm-364-keywords-2026-10-17/FINDINGS.md): "audio
# visualizer" 4K world / 291 UK, "music visualizer" 2.6K / 194, "sound visualizer" 467, "music visualizer free" 456, "spotify
# visualizer" 270; no page on the site (sitemap checked). Results are brand-heavy, so the page answers the questions round them:
# does Windows have one, why Spotify/YouTube don't, then ours.
# Sources, read 17 Oct 2026: Spotify for Developers blog 27 Nov 2024 (Audio Features + Audio Analysis closed to new apps);
# Windows Media Player Legacy's visualisations (Alchemy, Bars and Waves, Battery: Now Playing, right-click; Optional features on
# Windows 11); VLC Audio > Visualizations; WCAG 2.3.1; Epilepsy Society (photosensitive epilepsy).
# The app, 36.4 source: Loopback.cs (listens to what goes OUT to the default speakers - not the microphone, nothing recorded,
# kept or sent; only while the light show is on screen), GlVisual.cs + VizScenes1-3.cs + GlFluid.cs (12 scenes offered - Coral
# and Scope are Built = false; Mix changes on a new song, a drop, a phrase or a quiet passage; quality steps on a slow PC; Remote
# Desktop / basic display driver -> the simple Aurora), VizContract.cs (moods: Follow the music, Calm, Classical, Late night,
# Rock, 80s, Party), VizControls.cs (Adjust: colours, Speed, Bounce, Trails, Detail, the scene's own settings, Flashing Gentle /
# None / Bigger, Surprise me, Put back as it was), VizBrain.cs (the flash guard: Gentle caps every pulse well under WCAG's 10%
# general-flash swing; Bigger = edges >= 0.36 s apart and a 2 s rest after 5 s; Windows' Animation effects off -> None),
# VizFullScreen.cs (the bar, the keys; another app's song and play/pause through Windows' media controls - Elsewhere.cs).
# Path: Music & games > Music > Big view > Now playing. Free: no IsPro gate anywhere in the music window or the light show.
# Pictures: the SIGNED 36.4 exe's own render (PCM_SNAPSHOT, PCM_SNAPTABS=music, PCM_SNAPMODES=manager, PCM_SNAPVIZONLY=1), cropped
# to the light show and its Adjust panel (no sample song title, no app logos); the twelve scenes = docs\lightshow-2026-10-16\
# twelve-scenes-qa27.jpg (the app's own QA stills from a made-up tune) at 1600 px.
_SPOTIFY_API = '<a href="https://developer.spotify.com/blog/2024-11-27-changes-to-the-web-api" rel="noopener" target="_blank">Spotify for Developers</a>'
_SCENES_FIG = ('<figure style="margin:1.2rem 0 0"><img src="/images/pcm-lightshow-scenes-v41.webp" width="1600" height="747" '
               'alt="The twelve light show scenes in 365 PC Manager: Dream, Spectrum, Ridgelines, Sunset Drive, Hyperspace, Liquid, Aurora, Orbits, Silk, Mandala, Moonlit Sea and Neon Tunnel" '
               'loading="lazy" decoding="async" style="display:block;width:100%;height:auto;border-radius:12px;border:1px solid rgba(125,170,220,.3);box-shadow:0 22px 50px -26px rgba(0,0,0,.8)">'
               '<figcaption style="font-size:.78rem;color:var(--muted);margin-top:.45rem">All twelve scenes as the app draws them: stills the app made itself from a sample tune.</figcaption></figure>')
MV = {
    'slug': 'music-visualiser-for-windows',
    'title': 'Free Music Visualiser for Windows: Works With Any Music',
    'metaDesc': 'Free music visualiser for Windows 11 and 10 that moves to anything your PC plays, Spotify and YouTube too. Twelve scenes, full screen, gentle on flashing.',
    'ogTitle': 'A free music visualiser for Windows that follows any music',
    'crumbName': 'Music Visualiser for Windows',
    'eyebrow': '// MUSIC VISUALISER FOR WINDOWS',
    'h1': 'A free <em class="grad grad--cyan">music visualiser</em> for your Windows PC',
    'lede': 'Want lights that move to your music on a Windows PC? Windows&rsquo; newer apps dropped their visualisers, and Spotify and YouTube never had one. Here&rsquo;s what Windows still has, why most visualisers can&rsquo;t see Spotify, and our free one that follows anything your PC plays, with twelve scenes, full screen and the TV.',
    'chips': ['Free, no sign-up', 'Follows any app', 'Gentle on flashing'],
    'primaryCta': ['Download it free', '__PCM_SETUP__'], 'secondaryCta': ['See the twelve scenes', '#s5'],
    'ctaHead': 'Want it on the big screen?', 'ctaSub': 'We can set it up with you over a remote connection and help get the PC showing on your TV. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('What it is', 'Moving pictures that follow the beat, the bass and the build of whatever is playing.'),
        ('Windows&rsquo; own', 'Windows Media Player Legacy still has a few old ones, but only for songs it plays itself.'),
        ('Spotify and YouTube', 'Neither has one. A visualiser that listens to the PC&rsquo;s sound follows both, and everything else.'),
        ('Ours', 'The free 365 PC Manager app: twelve scenes and a Mix that changes with the music, for anything the PC plays.'),
        ('Full screen and TV', 'Full screen fills the monitor. Press Windows + P and choose Duplicate to show it on a TV as well.'),
        ('Flashing', 'Gentle is the default, and None turns flashing off completely.'),
        ('Cost', 'Free on Windows 11 and 10, with nothing to sign up for.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; WHAT IT IS', 'h2': 'What a music visualiser does',
         'html': '<p>A music visualiser turns sound into moving pictures. It listens to the music, splits it into bass, middle and treble, finds the beat, and moves light, shapes and colour in time with it. The good ones notice the shape of a song too: building before a chorus, landing on the drop, settling in a quiet passage.</p>'
                 '<p>They were everywhere in the days of Winamp and Windows Media Player. Most of today&rsquo;s music apps dropped them, which is why so many people go looking for one.</p>'},
        {'eyebrow': '/02 &mdash; WINDOWS&rsquo; OWN', 'h2': 'Does Windows have a music visualiser?',
         'html': '<ul>'
                 '<li><strong>Windows Media Player Legacy</strong> still has its old visualisations, Alchemy, Bars and Waves and Battery: play a song, switch to the <strong>Now Playing</strong> view and right-click it. On Windows 11 you may need to add it first: Settings, System, <strong>Optional features</strong>, then Windows Media Player Legacy. They only follow songs Windows Media Player itself is playing.</li>'
                 '<li><strong>The newer Media Player</strong> that comes with Windows 11 shows the album cover rather than a visualiser.</li>'
                 '<li><strong>VLC</strong>, the free video player, has a handful (Audio, then Visualizations), again only for what VLC itself plays.</li>'
                 '</ul>'},
        {'eyebrow': '/03 &mdash; SPOTIFY AND YOUTUBE', 'h2': 'Spotify, YouTube and the radio: why most visualisers can&rsquo;t see them',
         'html': '<p>Spotify&rsquo;s app has no visualiser, and nor do YouTube or the radio station players. Visualiser websites that show Spotify relied on Spotify&rsquo;s own analysis of each song &mdash; its beats and loudness &mdash; and Spotify stopped giving that to new apps in November 2024 (' + _SPOTIFY_API + ').</p>'
                 '<p>The way round it is a visualiser that listens to the sound itself on its way to your speakers or headphones. Windows lets a program do that without using the microphone, so it can follow anything the PC plays: Spotify, YouTube in the browser, iPlayer, the radio, even a game.</p>'},
        {'eyebrow': '/04 &mdash; THE FREE ONE', 'h2': 'A free visualiser that follows anything your PC plays',
         'html': '__APP_BOX_LIGHTSHOW__'},
        {'eyebrow': '/05 &mdash; THE SCENES', 'h2': 'Twelve scenes, and a Mix that follows the song',
         'html': '<ul>'
                 '<li><strong>Dream:</strong> light swirling round a shape made of the music.</li>'
                 '<li><strong>Spectrum:</strong> a hi-fi graphic equaliser.</li>'
                 '<li><strong>Ridgelines:</strong> lines of music rolling away like hills.</li>'
                 '<li><strong>Sunset Drive:</strong> a neon drive into the sunset.</li>'
                 '<li><strong>Hyperspace:</strong> flying through stars and coloured clouds.</li>'
                 '<li><strong>Liquid:</strong> ink in water &mdash; stir it with the mouse.</li>'
                 '<li><strong>Aurora:</strong> northern lights over a still lake.</li>'
                 '<li><strong>Orbits:</strong> thousands of glowing motes round bright cores.</li>'
                 '<li><strong>Silk:</strong> threads of light flowing like silk.</li>'
                 '<li><strong>Mandala:</strong> a living kaleidoscope, turning to the beat.</li>'
                 '<li><strong>Moonlit Sea:</strong> a calm night sea under a big moon.</li>'
                 '<li><strong>Neon Tunnel:</strong> flying down an endless neon tunnel.</li>'
                 '</ul>'
                 '<p><strong>Mix</strong> moves between them on the music&rsquo;s big moments &mdash; a new song, a drop, the start of a phrase, a quiet passage &mdash; choosing a scene whose energy suits what&rsquo;s playing. The scenes are drawn by your graphics card at the screen&rsquo;s own pace, and there&rsquo;s nothing else to install.</p>'
                 + _SCENES_FIG},
        {'eyebrow': '/06 &mdash; MAKE IT YOURS', 'h2': 'Moods, colours and settings',
         'html': '<ul>'
                 '<li><strong>Mood</strong> sets the colours, speed and liveliness for every scene: <em>Follow the music</em> (it changes with what&rsquo;s playing), Calm, Classical, Late night, Rock, 80s or Party.</li>'
                 '<li><strong>Adjust</strong> changes the colours, how fast it moves, how strongly it bounces to the beat, the trails it leaves and the detail, plus each scene&rsquo;s own settings. Changes show straight away and save themselves.</li>'
                 '<li><strong>Surprise me</strong> picks a new look, and <strong>Put back as it was</strong> undoes the lot.</li>'
                 '<li>On talk radio and podcasts it notices the speech, calms down and stops changing scene.</li>'
                 '</ul>'},
        {'eyebrow': '/07 &mdash; FULL SCREEN', 'h2': 'Full screen, and on the TV',
         'html': '<ul>'
                 '<li><strong>Full screen</strong> fills the monitor. Move the mouse or press a key for the bar along the bottom: the scene, play and pause, Mood, Colours and Adjust. It hides itself again after a few seconds.</li>'
                 '<li><strong>Keys:</strong> Space plays and pauses, Left and Right change the scene, Up and Down make it faster or slower, C changes the colours, M the mood, 1 to 9 picks a scene and 0 is Mix. Esc comes back.</li>'
                 '<li><strong>Whatever is playing:</strong> the song&rsquo;s name comes up as each new song starts, and Space pauses it, even in Spotify or a YouTube tab, through Windows&rsquo; own media controls.</li>'
                 '<li><strong>On the TV:</strong> connect the PC with an HDMI lead, press <strong>Windows + P</strong>, choose <strong>Duplicate</strong>, then click Full screen.</li>'
                 '</ul>'},
        {'eyebrow': '/08 &mdash; FLASHING LIGHT', 'h2': 'Gentle on flashing light, from the start',
         'html': '<p>Flashing light can trigger seizures in people with photosensitive epilepsy, and plenty of visualisers strobe on every beat. This one starts on <strong>Gentle</strong>: every pulse of light is kept small and soft, designed to stay well below the size the web accessibility guidelines count as a flash (<a href="https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html" rel="noopener" target="_blank">WCAG</a>).</p>'
                 '<ul>'
                 '<li><strong>None</strong> turns the pulses off completely, while the scenes still move with the music. If Windows&rsquo; <em>Animation effects</em> setting is off, None is what it uses unless you choose otherwise.</li>'
                 '<li><strong>Bigger</strong> has to be chosen on purpose in Adjust, and even then flashes are kept to about three a second, with a rest after five seconds of them.</li>'
                 '</ul>'
                 '<p>If flashing light affects you or anyone watching, keep Gentle or None, and see the <a href="https://epilepsysociety.org.uk/about-epilepsy/epileptic-seizures/seizure-triggers/photosensitive-epilepsy" rel="noopener" target="_blank">Epilepsy Society&rsquo;s advice on screens</a>.</p>'},
        {'eyebrow': '/09 &mdash; NOT MOVING?', 'h2': 'If it doesn&rsquo;t move with the music',
         'html': '<ul>'
                 '<li><strong>Check the sound comes out of Windows&rsquo; default speakers or headphones</strong> (Settings, System, Sound, Output). The light show listens to the default output, so a program sending its sound somewhere else can&rsquo;t be heard.</li>'
                 '<li><strong>Nothing playing?</strong> The scenes drift slowly and wait. In Adjust, a made-up tune plays so you can see your changes.</li>'
                 '<li><strong>A plain light show instead of the scenes?</strong> Over Remote Desktop, or on a PC with only Windows&rsquo; basic display driver, the graphics card isn&rsquo;t available, so it shows a simple Aurora. Install the graphics driver from your PC&rsquo;s maker.</li>'
                 '<li><strong>Jerky on an older PC?</strong> It lowers its own detail to keep up. Closing other programs helps, and so does a lower Detail in Adjust. On a laptop, plug it in for a long session.</li>'
                 '</ul>'},
    ],
    'howToName': 'How to get a free music visualiser on a Windows PC',
    'howToSteps': [
        {'name': 'Download 365 PC Manager', 'text': 'Download the free app from 365techies.co.uk and install it on Windows 11 or 10.'},
        {'name': 'Open the music window', 'text': 'In the app, choose Music &amp; games, then Music, then Big view.'},
        {'name': 'Choose Now playing', 'text': 'Click Now playing, then a scene, or Mix to let it change with the music.'},
        {'name': 'Play some music anywhere', 'text': 'Play a song in the app, Spotify, YouTube or any other app. The light show follows whatever the PC plays.'},
        {'name': 'Go full screen', 'text': 'Click Full screen. Press Esc to come back.'},
    ],
    'faqs': [
        {'q': 'Is there a free music visualiser for Windows 11?', 'a': '<p>Yes. Our free 365 PC Manager app has a light show with twelve scenes that move to anything the PC plays. Windows Media Player Legacy also still has a few old visualisations, but only for songs it plays itself.</p>'},
        {'q': 'Is there a music visualizer for Spotify on Windows?', 'a': '<p>Spotify&rsquo;s app has none. A visualiser that listens to the PC&rsquo;s sound, like the light show in our free app, follows Spotify along with everything else, and in full screen it shows the song&rsquo;s name and Space pauses it.</p>'},
        {'q': 'Does it use my microphone?', 'a': '<p>No. It listens to the sound going out to your speakers or headphones, which Windows allows without the microphone, so the microphone light stays off. Nothing is recorded, kept or sent anywhere.</p>'},
        {'q': 'Can I show it on my TV?', 'a': '<p>Yes. Connect the PC to the TV with an HDMI lead, press Windows + P, choose Duplicate, then click Full screen in the app.</p>'},
        {'q': 'What if flashing light affects me?', 'a': '<p>It starts on Gentle, which keeps every pulse of light soft and small, and None turns flashing off completely. Bigger flashes have to be chosen on purpose. If flashing light affects you or anyone watching, keep Gentle or None.</p>'},
        {'q': 'Will it slow my PC down?', 'a': '<p>It uses the graphics card and only runs while it&rsquo;s on screen. On a slower PC it lowers its own detail to stay smooth. On a laptop, plug it in for a long session.</p>'},
        {'q': 'Does it cost anything?', 'a': '<p>No. The light show is part of the free app, on Windows 11 and 10, with nothing to sign up for.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/how-to-listen-to-the-radio-on-your-computer/">listening to the radio on your computer</a>, <a href="/how-to-play-a-cd-on-windows-11/">playing CDs on Windows 11</a>, <a href="/how-to-set-an-alarm-on-your-computer/">waking up to music on your computer</a>, <a href="/bluetooth-headphones-sound-muffled-on-pc/">muffled headphones</a>, <a href="/graphics-card-benchmark/">graphics card benchmark</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}


# ============================================================ 23-25. Bing wave (18 Oct 2026; owner: "do all of them, ignore the
# 25th of October new page pause ... get all the pages done"). Bing Keyword Research, 18 Jul - 15 Oct 2026, exact match, UK /
# world (seo-research/bing-vs-gsc-2026-10-18/FINDINGS.md): "wifi analyzer" 526 / 7,763, "network scanner" 445 / 3,102, "who is on
# my wifi" 11 / 148; "free audiobooks" 361 / 2,661; "live webcams" 1,077 / 3,071 (UK broad 4,820). No page on the site for any
# (sitemap checked 18 Oct). Each answers the search first (what Windows or the free sources already give you), then the app.
# What the app does is pinned to the 36.5 source (365-pc-manager-v41/src): NetCheck.cs + Ui.cs (Wi-Fi name, signal %, 2.4/5 GHz,
# Wi-Fi 4-7, link speed, the 2.4 GHz and old-standard advice, lag test), NetDevices.cs (Scan: ping + ARP, SSDP/WS-Discovery/mDNS/
# NetBIOS names, shared folders; never on a Public network, no port scan, no log-ins), Audiobooks.cs (LibriVox via the Internet
# Archive, Popular + Find by title or author, streamed, chapters in order, where you got to; Clear speech + sleep timer),
# Webcams.cs + MusicMedia.cs (Windy's free plan: an updated picture every few minutes, never called live; favourites on the PC;
# "See it in daylight"; live video and timelapses on Windy; the windy.com credit). All free (no paid gate in Nav/Panes).
WA = {
    'slug': 'wifi-analyzer-for-windows',
    'title': 'Free WiFi Analyzer for Windows: Signal, Band and Devices',
    'metaDesc': 'See your Wi-Fi signal, 2.4 or 5 GHz band, Wi-Fi 5, 6 or 7 and every device on your network, free on Windows 11 and 10. What the numbers mean, too.',
    'ogTitle': 'A free WiFi analyzer for Windows: signal, band and who is connected',
    'crumbName': 'WiFi Analyzer for Windows',
    'eyebrow': '// WIFI ANALYZER FOR WINDOWS',
    'h1': 'A free <em class="grad grad--cyan">WiFi analyzer</em> for Windows, and who&rsquo;s on your Wi-Fi',
    'lede': 'Want to know how good your Wi-Fi really is on your PC &mdash; the signal, whether you&rsquo;re on 2.4 or 5 GHz, which Wi-Fi standard &mdash; and which devices are connected? Windows can tell you most of it without installing anything. Here&rsquo;s where to look, what the numbers mean, and our free app that shows it all on one page.',
    'chips': ['Free, no adverts', 'Windows 11 and 10', 'It only reads'],
    'primaryCta': ['Download it free', '__PCM_SETUP__'], 'secondaryCta': ['Test your Wi-Fi in the browser', '/wifi-signal-test/'],
    'ctaHead': 'Wi-Fi still poor?', 'ctaSub': 'We can check your PC and Wi-Fi over a remote connection and tell you honestly whether it&rsquo;s the PC, the router or the house. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Signal, band and standard', 'Windows 11: Settings, Network &amp; internet, Wi-Fi, then your network&rsquo;s properties.'),
        ('All of it at once', 'Type <strong>netsh wlan show interfaces</strong> in Command Prompt or Terminal.'),
        ('A weak signal', 'Under about 50% is weak: video calls and films can start to stutter.'),
        ('2.4 or 5 GHz', '5 GHz is faster but reaches less far; 2.4 GHz reaches further but is slower and more crowded.'),
        ('Who&rsquo;s connected', 'Your router&rsquo;s app or settings page lists every device; our free app finds them from your PC.'),
        ('Easiest of all', 'Our free 365 PC Manager shows the signal, band, standard and every device in plain English.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; NOTHING TO INSTALL', 'h2': 'Where Windows shows your Wi-Fi&rsquo;s details',
         'html': '<p><strong>Windows 11:</strong> open <strong>Settings</strong>, choose <strong>Network &amp; internet</strong>, then <strong>Wi-Fi</strong>, and click your network&rsquo;s properties (or <strong>Hardware properties</strong>). You&rsquo;ll see the <strong>Protocol</strong> (for example Wi-Fi 6 (802.11ax)), the <strong>Network band</strong> (2.4 GHz or 5 GHz) and the <strong>Network channel</strong>.</p>'
                 '<p><strong>Windows 10:</strong> open <strong>Settings</strong>, <strong>Network &amp; Internet</strong>, <strong>Wi-Fi</strong>, click the network you&rsquo;re connected to, and scroll to <strong>Properties</strong> for the protocol, band and channel.</p>'
                 '<p>The signal itself is the bars on the Wi-Fi symbol by the clock: four bars is strong, one is weak.</p>'},
        {'eyebrow': '/02 &mdash; THE ONE COMMAND', 'h2': 'Everything at once: netsh wlan show interfaces',
         'html': '<p>Press the <strong>Windows key</strong>, type <strong>cmd</strong> and press Enter (or open <strong>Terminal</strong>), then type <strong>netsh wlan show interfaces</strong> and press Enter. It lists, for the Wi-Fi you&rsquo;re on:</p>'
                 '<ul><li><strong>SSID</strong>: your Wi-Fi&rsquo;s name.</li>'
                 '<li><strong>Radio type</strong>: the Wi-Fi standard. 802.11be is Wi-Fi 7, 802.11ax Wi-Fi 6, 802.11ac Wi-Fi 5 and 802.11n Wi-Fi 4; anything older (802.11a, b or g) is very old.</li>'
                 '<li><strong>Band</strong> (on Windows 11) and <strong>Channel</strong>: on most home Wi-Fi, channels 1 to 13 are 2.4 GHz and 36 and above are 5 GHz. Newer Wi-Fi 6E and 7 routers can also use a 6 GHz band, which Windows 11 names.</li>'
                 '<li><strong>Receive rate</strong> and <strong>Transmit rate</strong>: the speed between your PC and the router, in Mbps.</li>'
                 '<li><strong>Signal</strong>: the strength, as a percentage.</li></ul>'
                 '<p>It only reads: nothing is changed.</p>'},
        {'eyebrow': '/03 &mdash; WHAT IT MEANS', 'h2': 'What the numbers mean, and what to do',
         'html': '<ul><li><strong>Signal under about 50%:</strong> move the PC closer to the router, or the router somewhere more open and higher up; thick walls, mirrors and fish tanks all get in the way. If it&rsquo;s weak in whole rooms, a <a href="/mesh-wifi-systems-uk/">mesh Wi-Fi system</a> is usually the answer.</li>'
                 '<li><strong>On 2.4 GHz:</strong> it&rsquo;s the slower, more crowded band. If your router offers a separate 5 GHz network, connect to that when you&rsquo;re near the router.</li>'
                 '<li><strong>Wi-Fi 4 or older:</strong> an older standard caps the speed. It can be the router or the PC&rsquo;s own Wi-Fi: a newer router, or a USB Wi-Fi adapter for an old PC, can lift it.</li>'
                 '<li><strong>Receive rate is not your broadband speed.</strong> It&rsquo;s the speed between your PC and the router. Your broadband can still be slower than that; the <a href="/wifi-signal-test/">Wi-Fi signal test</a> measures what you actually get.</li></ul>'},
        {'eyebrow': '/04 &mdash; WHO&rsquo;S CONNECTED', 'h2': 'How to see who&rsquo;s on your Wi-Fi',
         'html': '<p>Your router keeps the full list. Open your broadband provider&rsquo;s app, or the router&rsquo;s settings page (the address and admin password are usually on a sticker on the router), and look for a list called something like <strong>connected devices</strong> or <strong>my devices</strong>.</p>'
                 '<p>From a Windows PC, the command <strong>arp -a</strong> lists the devices your PC has heard from recently, by address only. It&rsquo;s rarely the whole list, because devices that haven&rsquo;t talked to your PC don&rsquo;t appear.</p>'
                 '<p>Don&rsquo;t be alarmed by a device with a strange name or no name: phones, tablets and laptops now hide behind a <strong>private Wi-Fi address</strong> that changes, so they rarely show a maker. Count your own devices first. If there&rsquo;s still one you can&rsquo;t place, change your Wi-Fi password on the router, then reconnect your own devices with the new one.</p>'},
        {'eyebrow': '/05 &mdash; THE EASY WAY', 'h2': 'Or let our free app show it all',
         'html': '__APP_BOX_NETCHECK____APP_BOX_DEVICES__'},
        {'eyebrow': '/06 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If the Wi-Fi is poor all over the house, a device on the list worries you, or you&rsquo;d just like it looked at properly, we&rsquo;re happy to help.')},
    ],
    'howToName': 'How to check your Wi-Fi signal, band and standard on Windows',
    'howToSteps': [
        {'name': 'Open the network properties', 'text': 'Windows 11: Settings, Network and internet, Wi-Fi, then your network properties. Windows 10: Settings, Network and Internet, Wi-Fi, then the network you are connected to.'},
        {'name': 'Read the protocol, band and channel', 'text': 'Protocol is the Wi-Fi standard, Network band is 2.4 GHz or 5 GHz, and Network channel is the channel the router uses.'},
        {'name': 'Or run one command', 'text': 'Open Command Prompt or Terminal, type netsh wlan show interfaces and press Enter: it lists the name, radio type, band, channel, speed and signal.'},
        {'name': 'Act on what it shows', 'text': 'Under about 50% signal, move closer or move the router; on 2.4 GHz, join the 5 GHz network if your router has one near the router.'},
    ],
    'faqs': [
        {'q': 'Is there a free WiFi analyzer for Windows?', 'a': '<p>Yes. Windows itself shows the signal, band, standard and channel, in Settings or with the command netsh wlan show interfaces. Our free 365 PC Manager shows the same in plain English, adds a lag test and lists every device on your network.</p>'},
        {'q': 'Why can&rsquo;t a website show my Wi-Fi&rsquo;s name or band?', 'a': '<p>Browsers deliberately keep a web page from seeing your network name, band or standard, because your network name can help identify where you live. Only a program on the PC, such as Windows&rsquo; own settings or our app, can read them. A website can still measure how well your connection works, as our <a href="/wifi-signal-test/">Wi-Fi signal test</a> does.</p>'},
        {'q': 'What is a good Wi-Fi signal strength?', 'a': '<p>On the percentage Windows shows, above about 70% is good and under about 50% is weak, where video calls and films can stutter. The bars by the clock tell the same story more roughly.</p>'},
        {'q': 'Should I use 2.4 GHz or 5 GHz?', 'a': '<p>5 GHz when you&rsquo;re reasonably near the router: it&rsquo;s faster and less crowded. 2.4 GHz reaches further through walls, so it can be better at the far end of the house. Many routers give both the same name and choose for you.</p>'},
        {'q': 'How do I see who is on my Wi-Fi?', 'a': '<p>Your router&rsquo;s app or settings page lists every connected device. From a Windows PC, our free app&rsquo;s Devices on your network finds them for you, by name and maker where the device says.</p>'},
        {'q': 'There&rsquo;s a device I don&rsquo;t recognise. What should I do?', 'a': '<p>Count your own first: phones, tablets, TVs, speakers, the printer and smart plugs all count, and phones often hide behind a private address with no name. If one is still unexplained, change the Wi-Fi password on the router and reconnect your own devices with the new password.</p>'},
        {'q': 'Is the app safe to use on my network?', 'a': '<p>Yes. It only looks when you tap Scan, never on a public network such as a caf&eacute;&rsquo;s, never logs in to anything and never changes a setting. It&rsquo;s digitally signed by 365 Techies Ltd, a family IT firm in Bournemouth since 1995.</p>'},
        {'q': 'Does it work on Windows 10?', 'a': '<p>Yes, on Windows 10 and 11. The Band line in netsh appears on Windows 11; on Windows 10 the channel usually tells you (on most home Wi-Fi, 1 to 13 is 2.4 GHz and 36 and above is 5 GHz).</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/wifi-signal-test/">Wi-Fi signal test</a>, <a href="/wifi-keeps-dropping/">Wi-Fi keeps dropping</a>, <a href="/wifi-troubleshooting/">Wi-Fi troubleshooting</a>, <a href="/mesh-wifi-systems-uk/">mesh Wi-Fi systems</a>, <a href="/wifi-heatmap-online/">online Wi-Fi heatmaps</a>, <a href="/windows-11-cant-see-network-computers/">Windows 11 can&rsquo;t see network computers</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}

AB = {
    'slug': 'free-audiobooks',
    'title': 'Free Audiobooks: Listen on Your Computer, UK Guide',
    'metaDesc': 'Free audiobooks on your Windows PC or laptop in the UK: classics read by LibriVox volunteers, new books from your library, and our free app.',
    'ogTitle': 'Free audiobooks on your computer: where to find them in the UK',
    'crumbName': 'Free Audiobooks',
    'eyebrow': '// FREE AUDIOBOOKS',
    'h1': 'Free <em class="grad grad--cyan">audiobooks</em> on your computer',
    'lede': 'You don&rsquo;t need a subscription to listen to books on a PC or laptop. Thousands of classics are free for good, read aloud by volunteers; most UK libraries lend newer audiobooks free with a library card; and our free app plays the classics with big, simple buttons. Here&rsquo;s where to find each.',
    'chips': ['Free, no subscription', 'Classics and new books', 'Windows PC or laptop'],
    'primaryCta': ['Download it free', '__PCM_SETUP__'], 'secondaryCta': ['Where to find them', '#s1'],
    'ctaHead': 'Want it set up for you?', 'ctaSub': 'We connect to your Windows PC and set up the library app or ours with you, so a book is one click away. Usually the same day. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Classics, free for good', 'LibriVox: Austen, Dickens, Conan Doyle and thousands more, read by volunteers. No account needed.'),
        ('Newer books, free', 'Your library: most UK library services lend audiobooks through apps such as BorrowBox or Libby, with your library card.'),
        ('Sight loss', 'RNIB&rsquo;s Talking Books service is free for people with sight loss in the UK.'),
        ('What it costs', 'Nothing. It uses some broadband: roughly 30 to 60 MB an hour.'),
        ('Easiest of all', 'Our free 365 PC Manager plays the LibriVox classics and remembers where you got to.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; THE CLASSICS', 'h2': 'Classic books, free for good: LibriVox',
         'html': '<p><strong>LibriVox</strong> is a project of volunteers who read books whose copyright has run out and give the recordings away. There are thousands: Jane Austen, Charles Dickens, Arthur Conan Doyle, Mark Twain, Lewis Carroll and many more, from novels to poetry and history.</p>'
                 '<p>Go to <strong>librivox.org</strong>, search for a title or an author, and play a chapter in your browser, or download the files to keep. There&rsquo;s nothing to pay and no account to make. Readers vary &mdash; some books have more than one version, so if a voice doesn&rsquo;t suit you, look for another.</p>'},
        {'eyebrow': '/02 &mdash; NEWER BOOKS', 'h2': 'New and popular books, free from your library',
         'html': '<p>Most UK library services lend <strong>eAudiobooks</strong> free with your library card, through apps such as <strong>BorrowBox</strong> or <strong>Libby</strong>; your council library&rsquo;s website says which it uses. You borrow a book for a few weeks and it returns itself, so there are no fines. Popular titles can have a waiting list, just like the shelves.</p>'
                 '<p>No library card? Most councils let you join online. The apps are made for phones and tablets; on a Windows PC, the library&rsquo;s website or the app&rsquo;s own website usually plays the book in your browser.</p>'
                 '<p>If you have sight loss, <strong>RNIB&rsquo;s Talking Books</strong> service lends audiobooks free in the UK.</p>'},
        {'eyebrow': '/03 &mdash; THE EASY WAY', 'h2': 'Or play the classics in our free app',
         'html': '__APP_BOX_BOOKS__'},
        {'eyebrow': '/04 &mdash; LISTENING TIPS', 'h2': 'Making it easy to listen',
         'html': '<ul><li><strong>Clear voices:</strong> recordings by volunteers vary in loudness and tone. Our app&rsquo;s <strong>Clear speech</strong> brings voices forward, and good headphones help in a busy room.</li>'
                 '<li><strong>Falling asleep to a book?</strong> Use a sleep timer, so it stops by itself and you can find your place in the morning.</li>'
                 '<li><strong>On a TV or a speaker:</strong> plug the PC into the TV or a speaker, or use Bluetooth. If Bluetooth headphones sound muffled, see our <a href="/bluetooth-headphones-sound-muffled-on-pc/">muffled headphones fix</a>.</li>'
                 '<li><strong>Stops and starts?</strong> That&rsquo;s the internet connection. Move nearer the router, or download the book first if the site lets you.</li></ul>'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If you&rsquo;d like the library app or ours set up so a book is one click away, or there&rsquo;s no sound at all, we&rsquo;re happy to help.')},
    ],
    'howToName': 'How to listen to free audiobooks on a Windows computer',
    'howToSteps': [
        {'name': 'Choose where the book comes from', 'text': 'Classics: LibriVox at librivox.org, free with no account. Newer books: your library, through BorrowBox or Libby, with a library card.'},
        {'name': 'Find the book', 'text': 'Search for a title or an author. On LibriVox, try another version if a reader does not suit you.'},
        {'name': 'Press play', 'text': 'Play a chapter in your browser, or in the library app. Our free 365 PC Manager plays LibriVox books and remembers where you got to.'},
        {'name': 'Set a sleep timer if you need one', 'text': 'So it stops by itself if you fall asleep, and you can find your place next time.'},
    ],
    'faqs': [
        {'q': 'Are LibriVox audiobooks really free and legal?', 'a': '<p>Yes. LibriVox records books whose copyright has run out, and puts its recordings in the public domain, so anyone can listen free. LibriVox goes by copyright in the USA; the classics most people look for, such as Austen, Dickens and Conan Doyle, are out of copyright in the UK too.</p>'},
        {'q': 'Can I get new books free, not just old ones?', 'a': '<p>Yes, from your library. Most UK library services lend eAudiobooks free through apps such as BorrowBox or Libby with your library card. Popular new titles can have a waiting list.</p>'},
        {'q': 'Do I need an account?', 'a': '<p>Not for LibriVox, or for our app. The library apps need your library card number and PIN.</p>'},
        {'q': 'How much internet does it use?', 'a': '<p>Roughly 30 to 60 MB an hour, depending on the recording&rsquo;s sound quality, which home broadband handles easily. On a phone&rsquo;s mobile data, download over Wi-Fi first.</p>'},
        {'q': 'Will it remember where I stopped?', 'a': '<p>Our free app does: it keeps your place in each book you start, on your PC. In a browser, note the chapter number, or download the files and play them in order.</p>'},
        {'q': 'Is there help for people with sight loss?', 'a': '<p>Yes. RNIB&rsquo;s Talking Books service lends audiobooks free in the UK to people with sight loss, and Windows&rsquo; own accessibility settings can make everything on screen bigger and clearer: see our <a href="/windows-accessibility-features-guide/">guide to Windows accessibility features</a>.</p>'},
        {'q': 'Is your app safe to install?', 'a': '<p>Yes. 365 PC Manager is digitally signed by 365 Techies Ltd, a family IT firm in Bournemouth since 1995, and has no adverts. The books stream from the Internet Archive; nothing but small covers is saved on your PC.</p>'},
    ],
    'crossLinksHtml': '<p>Related help: <a href="/how-to-listen-to-the-radio-on-your-computer/">listening to the radio on your computer</a>, <a href="/how-to-play-a-cd-on-windows-11/">playing CDs on Windows 11</a>, <a href="/bluetooth-headphones-sound-muffled-on-pc/">muffled headphones</a>, <a href="/windows-accessibility-features-guide/">Windows accessibility features</a>, <a href="/computer-help-for-seniors/">computer help for seniors</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}

WC = {
    'slug': 'live-webcams',
    'title': 'Live Webcams: Watch Beaches and Harbours Free on Your PC',
    'metaDesc': 'Watch webcams of beaches, harbours and cities free on your computer, from Poole, Swanage and the Needles to the world. Where to find them, and our app.',
    'ogTitle': 'Live webcams on your computer: the coast near us and the world, free',
    'crumbName': 'Live Webcams',
    'eyebrow': '// LIVE WEBCAMS',
    'h1': 'Watch <em class="grad grad--cyan">live webcams</em> on your computer, free',
    'lede': 'Cameras on beaches, harbours, piers, cities and mountains send their view online, free to watch. Here&rsquo;s where to find them, how to see the ones near you, and our free app that keeps your favourites one click away.',
    'chips': ['Free, no sign-up', 'The coast near us, and the world', 'Windows PC or laptop'],
    'primaryCta': ['Download it free', '__PCM_SETUP__'], 'secondaryCta': ['Webcams near us', '#s2'],
    'ctaHead': 'Want it on the big screen?', 'ctaSub': 'We can set it up with you over a remote connection, favourites and all, and help get the PC showing on your TV. Call 01202 775566 or text 07520 615332.',
    'schemaKind': 'howto',
    'atAGlance': [
        ('Where to find them', 'Windy, at windy.com/webcams: cameras from round the world, on a map.'),
        ('Near us', 'Salterns Marina in Poole, Swanage Bay, the Swanage lifeboat station and the Needles, among others.'),
        ('Live video or a picture?', 'Many cameras play live video or a timelapse on Windy&rsquo;s site; others send a fresh picture every few minutes.'),
        ('What it costs', 'Nothing. Live video uses some broadband; pictures very little.'),
        ('Easiest of all', 'Our free 365 PC Manager keeps your favourite cameras one click away.'),
    ],
    'sections': [
        {'eyebrow': '/01 &mdash; START HERE', 'h2': 'The quickest way: in your web browser',
         'html': '<p>Open your browser and go to <strong>windy.com/webcams</strong>. Windy gathers webcams from round the world: search for a place, or move the map and click a camera to see its view. Many play <strong>live video</strong> or a <strong>timelapse</strong> of the day; others show the latest picture the camera has sent.</p>'
                 '<p>Many harbours, piers, beaches, ski resorts and lifeboat stations also run cameras on their own websites: search for the place&rsquo;s name and &ldquo;webcam&rdquo;, and check you&rsquo;ve landed on the place&rsquo;s own site.</p>'},
        {'eyebrow': '/02 &mdash; NEAR US', 'h2': 'Webcams around Poole, Swanage and the Isle of Wight',
         'html': '<p>On Windy&rsquo;s list near us there are cameras at <strong>Salterns Marina in Poole</strong>, on <strong>Swanage Bay</strong>, at the <strong>Swanage lifeboat station</strong> and looking at <strong>the Needles</strong> off the Isle of Wight, among others. Cameras come and go as their owners change them, so if one has gone, look on the map for another nearby.</p>'
                 '<p>They&rsquo;re a lovely way to check the sea and the weather before a walk, or to see home from somewhere else.</p>'},
        {'eyebrow': '/03 &mdash; THE EASY WAY', 'h2': 'Or keep your favourites in our free app',
         'html': '__APP_BOX_WEBCAMS__'},
        {'eyebrow': '/04 &mdash; TIPS', 'h2': 'Getting the best from webcams',
         'html': '<ul><li><strong>Black at night?</strong> Most cameras can&rsquo;t see in the dark. Our app&rsquo;s <strong>See it in daylight</strong> shows the camera&rsquo;s daytime view instead.</li>'
                 '<li><strong>On the TV:</strong> connect the PC to the TV with an HDMI lead, or cast the browser tab, for a big window on the coast.</li>'
                 '<li><strong>Stuck on an old picture?</strong> The camera may be switched off for a while. Look at the time it last sent a picture.</li>'
                 '<li><strong>Video stops and starts?</strong> That&rsquo;s the internet connection. Move nearer the router, or our <a href="/wifi-signal-test/">Wi-Fi signal test</a> shows how good the signal is.</li></ul>'},
        {'eyebrow': '/05 &mdash; WHEN TO CALL US', 'h2': 'When to call us',
         'html': _call_us('If you&rsquo;d like webcams on the TV, favourites set up, or the PC just won&rsquo;t play video smoothly, we&rsquo;re happy to help.')},
    ],
    'howToName': 'How to watch live webcams on a Windows computer',
    'howToSteps': [
        {'name': 'Open the webcam map', 'text': 'Go to windy.com/webcams in your web browser.'},
        {'name': 'Find a place', 'text': 'Search for a town or beach, or move the map and click a camera.'},
        {'name': 'Watch', 'text': 'Many cameras play live video or a timelapse; others show the latest picture they have sent.'},
        {'name': 'Keep your favourites', 'text': 'Bookmark the page, or keep the cameras in our free 365 PC Manager, one click each.'},
    ],
    'faqs': [
        {'q': 'Are the webcams really live?', 'a': '<p>Many are: on Windy&rsquo;s site they play live video or a timelapse. Others send a fresh picture every few minutes. Our app shows the latest picture, says when it was sent, and opens the live video on Windy with one click.</p>'},
        {'q': 'Is it free?', 'a': '<p>Yes. Watching costs nothing and needs no account. Live video uses some broadband; pictures use very little.</p>'},
        {'q': 'Why is a camera black?', 'a': '<p>It&rsquo;s probably night there, or the camera is off for a while. In our app, See it in daylight shows its daytime view.</p>'},
        {'q': 'Can I watch them on my TV?', 'a': '<p>Yes: connect the PC to the TV with an HDMI lead, or cast the browser tab. We can set it up with you.</p>'},
        {'q': 'Can I keep my favourite cameras?', 'a': '<p>In a browser, bookmark them. In our app, keep them as favourites: the list stays on your PC and isn&rsquo;t sent anywhere.</p>'},
        {'q': 'Where do your app&rsquo;s webcams come from?', 'a': '<p>From Windy&rsquo;s webcam list. Webcams provided by <a href="https://www.windy.com/" rel="noopener" target="_blank">windy.com</a>; camera owners can add theirs at <a href="https://www.windy.com/webcams/add" rel="noopener" target="_blank">windy.com/webcams/add</a>.</p>'},
        {'q': 'Is your app safe to install?', 'a': '<p>Yes. 365 PC Manager is digitally signed by 365 Techies Ltd, a family IT firm in Bournemouth since 1995, and has no adverts. Webcam pictures are kept in memory while the window is open and never saved to your PC.</p>'},
    ],
    'crossLinksHtml': '<p>Related: <a href="/bournemouth/sea-today/">the sea today</a>, <a href="/how-to-listen-to-the-radio-on-your-computer/">the radio on your computer</a>, <a href="/free-audiobooks/">free audiobooks</a>, <a href="/music-visualiser-for-windows/">a free music visualiser</a>, <a href="/wifi-signal-test/">Wi-Fi signal test</a> and <a href="/free-pc-health-check/">the free 365 PC Manager app</a>.</p>',
}


FLOWS = {
    BT['slug']: {'h2': 'Get proper sound back, step by step', 'ask': 'Do they sound right now?', 'tip': 'Play some music, then join a test call to be sure it stays right.',
                 'h3s': 'Still muffled after every step? That is a remote job.'},
    HZ['slug']: {'h2': 'Get it off 60Hz, step by step', 'ask': 'Is the higher refresh rate there now?', 'tip': 'Choose it in Advanced display, then restart once to be sure it sticks.',
                 'h3s': 'Still stuck at 60Hz after every step? That is a remote job.'},
    RA['slug']: {'h2': 'Check and cut them off, step by step', 'ask': 'Is that step done?', 'tip': 'Keep the internet off until the program is uninstalled.',
                 'h3s': 'Not sure it&rsquo;s gone? That is a job for us.'},
    CM['slug']: {'h2': 'Get Chrome back to normal, step by step', 'ask': 'Has the managed message gone?', 'tip': 'Press Reload policies on chrome://policy after each step.',
                 'h3s': 'Still says managed? That is a remote job.'},
    BL['slug']: {'h2': 'Find the key, step by step', 'ask': 'Is that step done?', 'tip': 'Write the Key ID down before you start looking.',
                 'h3s': 'Still no key? Ring us before you reset anything.'},
    VT['slug']: {'h2': 'Put Windows Security back to normal, step by step', 'ask': 'Has the managed message gone?', 'tip': 'Restart and open Windows Security again after each step.',
                 'h3s': 'Still says managed? That is a remote job.'},
    PH['slug']: {'h2': 'Get HEIC photos opening, step by step', 'ask': 'Do they open now?', 'tip': 'Close and reopen the Photos app after each add-on.',
                 'h3s': 'Still won&rsquo;t open? That is a remote job.'},
    AV['slug']: {'h2': 'Sort out the expired antivirus, step by step', 'ask': 'Is that step done?', 'tip': 'Restart after uninstalling, then check Windows Security.',
                 'h3s': 'Removal won&rsquo;t finish? That is a remote job.'},
    CR['slug']: {'h2': 'Track down the crash, step by step', 'ask': 'Has it stopped crashing?', 'tip': 'Give it a few days, then look at Reliability Monitor again.',
                 'h3s': 'Still crashing? That is a remote job.'},
    PQ['slug']: {'h2': 'Clear the queue, step by step', 'ask': 'Is it printing now?', 'tip': 'Print a test page from the program you were using.',
                 'h3s': 'Still stuck after every step? That is a remote job.'},
    AL['slug']: {'h2': 'Get your alarm going off, step by step', 'ask': 'Did it go off?', 'tip': 'Test it with an alarm two minutes ahead before you rely on it.',
                 'h3s': 'Still silent after every step? That is a remote job.'},
    BH['slug']: {'h2': 'Check your battery, step by step', 'ask': 'Is that step done?', 'tip': 'Run the report with the laptop plugged in or on battery: the capacity figures are the same.',
                 'h3s': 'Battery worn, or the laptop keeps switching off? That is a job for us.'},
    SU['slug']: {'h2': 'Switch them off, step by step', 'ask': 'Is that step done?', 'tip': 'Switch off one or two at a time, restart, and see how it feels.',
                 'h3s': 'Still slow to start after every step? That is a remote job.'},
    CD['slug']: {'h2': 'Get your CD playing, step by step', 'ask': 'Is it playing now?', 'tip': 'Set Audio CD to play in AutoPlay, so next time it starts by itself.',
                 'h3s': 'Still won&rsquo;t play after every step? That is a remote job.'},
    RM['slug']: {'h2': 'Read the record, step by step', 'ask': 'Is that step done?', 'tip': 'Fix one thing at a time, then look at the record again in a few days.',
                 'h3s': 'Can&rsquo;t make sense of it? That is a remote job.'},
    LO['slug']: {'h2': 'Cool it down, step by step', 'ask': 'Is it running cooler?', 'tip': 'Give it ten minutes of normal use after each step, then feel the underside again.',
                 'h3s': 'Still hot after every step? That is a job for us.'},
    SH['slug']: {'h2': 'Check your drive, step by step', 'ask': 'Is that step done?', 'tip': 'Write down the wear and the hours, so you can compare them in six months.',
                 'h3s': 'Drive showing a warning? Back up, then that is a job for us.'},
    MV['slug']: {'h2': 'Get the light show going, step by step', 'ask': 'Is it moving with the music?', 'tip': 'Play a song you know well: it catches the beat within a few seconds.',
                 'h3s': 'Still not moving after every step? That is a remote job.'},
}


def pages(setup_url):
    """The four pages, ready for build_extra.build_new_page, with the download link and the app boxes filled in."""
    boxes = {
        '__APP_BOX_SOUND__': _app_box('sound', 'Sound check: what Windows is really doing with your sound',
            '<p style="margin:0">It shows where your sound is going &mdash; laptop speakers, headphones, a TV &mdash; whether it&rsquo;s muted, the volume and a live level bar, with a test sound and a microphone test. '
            'If Bluetooth headphones are stuck in phone-call mode, it says so by name. It never changes anything itself: it opens Windows&rsquo; Sound settings so you choose.</p>', setup_url),
        '__APP_BOX_SCREEN__': _app_box('screen', 'Screen check: is your screen at its sharpest and smoothest?',
            '<p style="margin:0">For every screen it shows the name and year it was made, the size and refresh rate it&rsquo;s running at, its own best size, and a better setting when Windows offers one. '
            'It never changes the setting itself &mdash; it opens Display settings, and Windows puts the old setting back if the screen goes blank.</p>', setup_url),
        '__APP_BOX_PRINTER__': _app_box('printer', 'Printers: what&rsquo;s stuck, and one button to clear it',
            '<p style="margin:0">It lists every printer as Windows sees it, shows any documents stuck in the queue with a button that cancels only those, and tells you if Windows&rsquo; printing service has stopped. '
            'It only reads, until you press a button.</p>', setup_url, clip='printers'),
        '__APP_BOX_RADIO__': _app_box('radio', 'Radio: the stations near you, one click each',
            '<p style="margin:0">It lists the stations for the country your PC is in, with the ones <strong>near you</strong> first and a heart to keep your favourites, and plays them in one click. '
            'BBC and Global stations open in BBC Sounds and Global Player, because those broadcasters keep them to their own apps. The equaliser and Volume boost work on the music and stations it plays itself, and it can wake you with the radio.</p>', setup_url),
        '__APP_BOX_CDS__': _app_box('cds', 'CDs: play them, and copy them to MP3',
            '<p style="margin:0">Put a CD in and it plays. It can also copy the CD, saving every song as an MP3 in your Music folder, with the album, artist and song names looked up for you on MusicBrainz (only the disc&rsquo;s ID is sent, and you can correct the names). '
            'No CD drive? It says so, and tells you what to plug in.</p>', setup_url),
        '__APP_BOX_HOMETIMER__': _app_box('hometimer', 'Someone&rsquo;s home: the radio on a timer, from your PC',
            '<p style="margin:0">Choose the times and days, the radio station or your own songs, and the volume. It plays between those times, and with <strong>Shift the times a little each day</strong> on, they move by up to 20 minutes each day so it never looks automatic. '
            'The PC can be asleep: it wakes itself a minute or so early (a laptop must be plugged in), but it can&rsquo;t if it&rsquo;s switched off. It never interrupts music someone is playing. BBC and Global stations can&rsquo;t be used, as they only play in their own apps.</p>', setup_url),
        '__APP_BOX_ALARM__': _app_box('alarm', 'A wake-up alarm that wakes the PC too',
            '<p style="margin:0">Choose the time and the days (or just once), then what plays: a <strong>radio station</strong>, your favourite songs, all your music shuffled, or a playlist. It starts <strong>almost silent and rises</strong> to the volume you choose over 3 to 30 minutes, and a Good morning window has <strong>Stop</strong> and <strong>Snooze</strong> (10 minutes). '
            'It won&rsquo;t fail silently: it turns Windows&rsquo; sound up if it&rsquo;s muted or very low, plays your songs if the station won&rsquo;t start, and Windows&rsquo; alarm sound if there are none. The PC can be asleep &mdash; it wakes itself a minute early (leave a laptop plugged in) &mdash; but not switched off. BBC and Global stations can&rsquo;t be alarms.</p>', setup_url, clip='alarm'),   # 13 Oct 2026: the 9-second clip (the real 36.3 alarm editor) - its searchers ask "will it go off?"
        '__APP_BOX_REMOTE__': _app_box('remote', 'Remote access: is anyone connected right now?',
            '<p style="margin:0">It tells you for certain when Windows&rsquo; own remote tools are in use &mdash; a Remote Desktop session, Quick Assist or Remote Assistance &mdash; and lists the remote-control programs on the PC, such as AnyDesk and TeamViewer, saying which are running. '
            'It never calls a running program a connection. When you tap, it reads AnyDesk&rsquo;s and TeamViewer&rsquo;s own lists of who connected, and its Cut them off button closes those programs or disconnects the Wi-Fi.</p>', setup_url, clip='remote'),
        '__APP_BOX_BROWSER__': _app_box('browser', 'Browser safety: what has been forced on your browsers',
            '<p style="margin:0">It reads every add-on in Chrome, Edge, Brave and Firefox, and the policies Windows holds for them, and says in plain words what is worth a look: an add-on a policy forces in, a policy that locks the search engine or home page, an add-on put there by another program, and anything the browser itself has flagged. '
            'It changes nothing on its own &mdash; you remove things in the browser, or we can do it for you.</p>', setup_url),
        '__APP_BOX_BITLOCKER__': _app_box('bitlocker', 'Drive encryption: is your drive locked, and is its key safe?',
            '<p style="margin:0">It shows whether this PC&rsquo;s drive is encrypted, and reads Windows&rsquo; own record of when its recovery key was saved &mdash; to your Microsoft account or a work or school account &mdash; or failed to be. '
            'If it can&rsquo;t see a record, it says so plainly and walks you through checking your keys, with a button that opens your Microsoft account&rsquo;s recovery keys page. The key itself is never read, kept or sent anywhere.</p>', setup_url,
            ' It runs in Windows, so check now, while the PC starts normally.'),
        '__APP_BOX_WINSAFETY__': _app_box('winsafety', 'Safety settings: is your PC actually protected?',
            '<p style="margin:0">It says in plain words which antivirus is on duty &mdash; Microsoft Defender or another &mdash; and warns you if Windows can&rsquo;t name one. When Defender is the one working, it shows whether <strong>tamper protection</strong> is on. '
            'It checks Windows&rsquo; other built-in protections too: the &ldquo;allow this app to make changes?&rdquo; question, SmartScreen&rsquo;s check on downloads (and whether a policy switched it off) and memory integrity. '
            'It doesn&rsquo;t list Defender&rsquo;s policies &mdash; the steps above do that. Each button opens the right Windows setting; the only thing it changes itself is showing file name endings, when you press it.</p>', setup_url),
        '__APP_BOX_PHOTOTOOLS__': _app_box('phototools', 'Photo tools: done on your PC, nothing uploaded',
            '<p style="margin:0"><strong>Change phone photos (.HEIC) to JPG</strong> &mdash; pick as many as you like and JPG copies go into Pictures, in a <em>Converted from HEIC</em> folder, turned the right way up. <strong>Shrink photos to email them</strong> makes smaller copies for email, and <strong>Turn photos into a PDF</strong> makes one PDF, a page per photo. Your originals are never touched. '
            'It uses Windows&rsquo; own picture support, so for HEIC it needs the same two Microsoft add-ons, and it tells you if they&rsquo;re missing.</p>', setup_url),
        '__APP_BOX_PROGRAMS__': _app_box('programs', 'Programs check: what&rsquo;s really protecting your PC',
            '<p style="margin:0">It reads Windows&rsquo; own register of security programs and says which one is protecting the PC, warns when <strong>two are protecting at once</strong>, and when one is switched on but says its protection is <strong>out of date</strong> &mdash; often a subscription that has ended. '
            'It also looks through your installed programs for ones the PC doesn&rsquo;t need &mdash; tune-up tools, driver updaters, adware and programs that no longer get security fixes &mdash; each with the reason. It only reads: you remove things in Settings, or we can do it with you.</p>', setup_url),
        '__APP_BOX_CRASHES__': _app_box('crashes', 'What keeps going wrong: Windows&rsquo; crash record, in plain words',
            '<p style="margin:0">It reads the same record as Reliability Monitor and puts it in plain words: Windows&rsquo; stability score, which programs crashed or froze in the last 30 days and how often, blue screens and unexpected shutdowns in the last 90 days, and Windows updates that failed to install. '
            'It names what happened without guessing, and never calls a single event a problem. It only reads; a button opens Windows&rsquo; own Reliability Monitor.</p>', setup_url),
        '__APP_BOX_POWER__': _app_box('power', 'Power &amp; running cost: what yours really uses',
            '<p style="margin:0">It records the power as it goes, hour by hour, and shows what it cost at your own price a unit, with Eco, Everyday and Full speed modes to cut it. '
            'On a laptop running on battery it reads the whole laptop; on a desktop, the processor and an NVIDIA graphics card &mdash; not the screen or disks, and it says so.</p>', setup_url),
        '__APP_BOX_DAYDATE__': _app_box('daydate', 'Day and date: a clock screensaver for Windows',
            '<p style="margin:0">Pick <strong>Day and date</strong> and it fills the screen whenever the PC is resting: the day, the date, morning, afternoon, evening or night, and the time, in big, clear words. '
            'It can show your own photos behind the words, dimmed so they stay readable, and use a 24-hour clock. The words drift slowly round the screen. '
            'The same page sets when the screen switches off &mdash; choose <strong>Never</strong> for a clock that stays on.</p>', setup_url,
            ' A touch of the mouse or keyboard brings the desktop back.'),
    }
    boxes['__APP_BOX_BATTERY__'] = _app_box('battery', 'Battery health: let your laptop tell you',
        '<p style="margin:0">On a laptop, our free app reads Windows&rsquo; own measurement of the battery and shows its <strong>health</strong> &mdash; how much of its original charge it still holds &mdash; and how many <strong>charge cycles</strong> it has done, on its <strong>This PC</strong> page, with no command to type. '
        'A desktop never sees it, and nothing is estimated. It also explains how many laptops can stop charging at about 80% to slow the wear down.</p>', setup_url, clip='battery')
    boxes['__APP_BOX_STARTUP__'] = _app_box('startup', 'Startup: everything that starts with your PC, by its real name',
        '<p style="margin:0">Our free app lists every program that starts with Windows, including the ones set up for every user of the PC, by a name you&rsquo;ll recognise. '
        'In the free version the list is to look at, and you switch things off in Settings as above, which is free. Switching them off from inside the app comes with the paid version.</p>', setup_url, clip='startup')
    boxes['__APP_BOX_RELIABILITY__'] = _app_box('reliability', 'What keeps going wrong: Reliability Monitor, in plain words',
        '<p style="margin:0">It reads the same record as Reliability Monitor and puts it in plain words: Windows&rsquo; stability score, which programs crashed or froze in the last 30 days and how often, blue screens and unexpected shutdowns in the last 90 days, and updates that failed to install. '
        'Fixed something? <strong>Start a fresh list</strong> counts from now, so you can see whether it comes back. Nothing is deleted: Windows keeps its full record, and <strong>Show everything again</strong> brings the old list back. A button opens Windows&rsquo; own Reliability Monitor.</p>', setup_url)
    boxes['__APP_BOX_LAPTOPHEAT__'] = _app_box('laptopheat', 'Temperatures: is anything running hot?',
        '<p style="margin:0">Its <strong>Temperatures</strong> page shows, on most laptops, whether <strong>Windows is slowing the processor down to cool it</strong>, each internal drive&rsquo;s temperature against <strong>its maker&rsquo;s own warning level</strong>, and a graphics chip&rsquo;s temperature where Windows reports one, with tips for a laptop or a desktop, whichever yours is. '
        'It doesn&rsquo;t show the processor&rsquo;s own temperature, because Windows doesn&rsquo;t share it without extra driver software, and it never guesses. It only reads: it never touches the fan or a setting.</p>', setup_url)
    boxes['__APP_BOX_DRIVEHEALTH__'] = _app_box('drivehealth', 'Drive health and temperature, in plain words',
        '<p style="margin:0">Its <strong>This PC</strong> page shows Windows&rsquo; own drive self-check in plain words &mdash; <strong>healthy</strong>, or worth a look &mdash; and its health report adds the SSD&rsquo;s <strong>wear</strong> and the drive&rsquo;s <strong>hours of use</strong> (Windows asks your permission for those, as in the steps above). Its <strong>Temperatures</strong> page shows each internal drive against its maker&rsquo;s own warning level. '
        'If Windows ever says a drive may be failing, the app&rsquo;s Home page tells you to copy your photos and documents somewhere safe that day. It only reads what the drive reports.</p>', setup_url)
    boxes['__APP_BOX_LIGHTSHOW__'] = _app_box('lightshow', 'A light show that moves with anything your PC plays',
        '<p style="margin:0">Its music window has a <strong>light show</strong> drawn by your graphics card: twelve scenes, from northern lights over a lake to a neon drive into the sunset, and <strong>Mix</strong>, which changes scene on the music&rsquo;s big moments. It listens to the sound going to your speakers, so it follows Spotify, YouTube, iPlayer and the radio as well as the app&rsquo;s own music, and finds the beat, the bass and the build. '
        'Moods, colours, speed and each scene&rsquo;s own settings are in <strong>Adjust</strong>, and <strong>Full screen</strong> fills the monitor or the TV. It isn&rsquo;t the microphone: nothing is recorded, kept or sent.</p>', setup_url)
    # 18 Oct 2026: the Bing wave's three pages (WA, AB, WC)
    boxes['__APP_BOX_NETCHECK__'] = _app_box('netcheck', 'Network check: your Wi-Fi from the inside',
        '<p style="margin:0">It reads from Windows itself the Wi-Fi&rsquo;s name, the signal, <strong>2.4 or 5&nbsp;GHz</strong>, <strong>Wi-Fi 4, 5, 6 or 7</strong> and the link speed, and says plainly when the slower 2.4&nbsp;GHz band or an older standard is holding it back. '
        'Its lag test shows whether games and video calls will stutter when the line is busy. It only reads.</p>', setup_url)
    boxes['__APP_BOX_DEVICES__'] = '<div style="height:1rem"></div>' + _app_box('devices', 'Devices on your network: everything connected, and what it shares',
        '<p style="margin:0">Tap <strong>Scan</strong> and it lists everything on your home network &mdash; the router, PCs, phones, TVs, printers, network drives and cameras &mdash; by name and maker where the device says so, and the folders PCs and network drives share. A phone hiding behind a private Wi-Fi address is named as one. '
        'It only looks when you tap, never on a public network such as a caf&eacute;&rsquo;s, and it never logs in to anything or changes a setting.</p>', setup_url)
    boxes['__APP_BOX_BOOKS__'] = _app_box('books', 'Audiobooks: classic books read aloud, free',
        '<p style="margin:0">Its <strong>Audiobooks</strong> place lists the LibriVox books people listen to most, and finds any other by title or author. A book plays like a radio programme: each chapter follows the last, it remembers where you got to, and <strong>Clear speech</strong> and the <strong>sleep timer</strong> work on it. '
        'The books stream from the Internet Archive: nothing but small covers is saved, and the books you start stay on your PC.</p>', setup_url)
    boxes['__APP_BOX_WEBCAMS__'] = _app_box('webcams', 'World webcams: a fresh picture from cameras round the world',
        '<p style="margin:0">Its <strong>World webcams</strong> place shows beaches, harbours, cities and mountains, with a new picture from each camera every few minutes, labelled as an updated picture rather than live. Keep your favourites one click away, use <strong>See it in daylight</strong> on a camera that&rsquo;s dark, and open any camera&rsquo;s live video and timelapses on Windy. '
        'Webcams provided by <a href="https://www.windy.com/" rel="noopener" target="_blank">windy.com</a>.</p>', setup_url)
    out = []
    for d in (BT, HZ, PQ, PC, RD, CD, LV, AL, RA, CM, BL, VT, PH, AV, CR, DC, BH, SU, RM, LO, SH, MV, WA, AB, WC):
        d = dict(d, sections=[dict(s) for s in d['sections']])
        for k in ('title', 'metaDesc', 'ogTitle'):   # plain apostrophes: these also go into JSON-LD and meta tags
            d[k] = d[k].replace('&rsquo;', "'")
        for s in d['sections']:
            for k, v in boxes.items(): s['html'] = s['html'].replace(k, v)
        d['primaryCta'] = [d['primaryCta'][0], d['primaryCta'][1].replace('__PCM_SETUP__', setup_url)]
        out.append(d)
    return out


# ---- the Gaming check box on the existing gaming page (11 Oct 2026; 835 impressions at position 9 in Sep): put in by
# build_extra just before that page's "When to get help" section, rather than a new page competing with it
GAMING_SLUG = 'gaming-pc-slow-wont-load-games'


def gaming_section(setup_url):
    return {'eyebrow': '// THE QUICK WAY', 'h2': 'Let our free app check the graphics side',
            'html': _app_box('gaming', 'Gaming check: what&rsquo;s really costing you frames',
                '<p style="margin:0">It reads each graphics card and how old its driver is. On NVIDIA cards it also shows the temperature, the point where the card slows itself down, the fan, and whether it&rsquo;s running at the full speed its slot allows. '
                '<strong>Watch while I play</strong> keeps an eye on things for up to an hour while you game, then tells you how hot the card got and whether it slowed itself down (on cards that don&rsquo;t report their temperature, it watches the processor instead). '
                'It checks Game Mode, the power mode, a screen running below its refresh rate, a laptop with two graphics chips, and the memory. Nothing changes unless you click a button.</p>', setup_url, clip='gaming')}


# ---- the Camera & microphone box on the existing "you've been hacked" email page (11 Oct 2026): the app's own button links
# there; put in by build_extra before that page's "When to worry" section
BITCOIN_SLUG = 'youve-been-hacked-email-bitcoin-scam'


def _cammic_box(setup_url, head):
    return _app_box('cammic', head,
        '<p style="margin:0">It lists the programs Windows says used your camera and microphone, and when each one last did &mdash; and what&rsquo;s using them right now. '
        'Windows keeps this record for programs that ask its permission, which almost all do, so the app says &ldquo;Windows has no record&rdquo;, never &ldquo;never used&rdquo;. It changes nothing: its buttons open Windows&rsquo; camera and microphone settings.</p>', setup_url)


def cammic_section(setup_url):
    return {'eyebrow': '// CHECK FOR YOURSELF', 'h2': 'See what your webcam has actually done',
            'html': '<p>You don&rsquo;t have to take anyone&rsquo;s word for it. Windows keeps its own record of the programs that use your camera and microphone: on Windows 11, Settings, then Privacy &amp; security, then Camera (or Microphone) lists the desktop apps it has detected using them (<a href="https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857" rel="noopener" target="_blank">Microsoft</a>). Our free app shows the same record with dates, in one place.</p>'
                    + _cammic_box(setup_url, 'Camera &amp; microphone: what Windows actually recorded')}


# ---- the Office licence box on the existing "Unlicensed Product" page (11 Oct 2026; 2,821 impressions at position 8 in
# Sep): put in by build_extra after its home branch, before 'Branch two'
OFFICE_SLUG = 'microsoft-office-unlicensed-product-error'


def office_section(setup_url):
    return {'eyebrow': 'The quick check', 'h2': 'Let our free app read your Office licence',
            'html': '<p>Not sure which of these you&rsquo;re in? On a Windows PC, our free app reads Office&rsquo;s own licence record and says it in plain words, in a few seconds.</p>'
                    + _app_box('officelicence', 'Is your Office licence OK?',
                        '<p style="margin:0">Its <strong>This PC</strong> page shows which Office is installed and what Office&rsquo;s own licence record says: <strong>licensed</strong> (with the date Microsoft last confirmed the subscription), <strong>subscription ended</strong> (still working until a date it names), <strong>not licensed</strong> &mdash; the &ldquo;Unlicensed Product&rdquo; state &mdash; or <strong>not signed in</strong> with the account that has the subscription. '
                        'For an Office bought once, it says when its security fixes end. Where it can&rsquo;t tell, it says so rather than guess, and it keeps nothing personal: no email address, no account.</p>', setup_url, clip='officelicence')}


# ---- the Shared folders box on our five shared-folder pages (11 Oct 2026; owner: "go ahead with 1 and 4", then "do
# everything for this release"). Ships WITH 365 PC Manager 36.1 - its Shared folders check (ShareCheck.cs) is new in 36.1, so
# these go live only with that release. What the app does, from ShareCheck.cs: it tries each mapped drive and each shared
# folder File Explorer has opened (at most 10), or one the person types, with ONE look at \\server\share and reads Windows'
# own error number - 1272 guest logon blocked (the 24H2 change), 1326 username or password turned down, 53 computer not
# found, 67 no such folder, 5 no permission; it says whether the PC has 24H2 and whether the network is set to Public, and
# links the page for that cause. It changes no setting and never reads saved passwords. FREE (no Unlock gate).
# Each page gets it right after the part that asks "which fault is it?" - the question the app answers.
SHARES_AT = {   # slug -> the h2 of the section the box follows
    'shared-folders-not-working-after-windows-11-24h2-update': 'The errors that confirm it&rsquo;s 24H2',
    'windows-11-network-credentials-shared-folder': 'What the Enter network credentials box is actually asking for',
    'windows-11-cant-access-windows-10-shared-folder': 'Work out which of the two faults you actually have',
    'fix-shared-folder-error-0x80004005': 'Four questions to answer before you change anything',
    'nas-drive-not-showing-after-windows-11-update': 'Reach it by address, and the answer tells you which fault you have',
}
_SHARES_LEAD = {
    'shared-folders-not-working-after-windows-11-24h2-update': 'Not sure it&rsquo;s the 24H2 change? On the PC that can&rsquo;t get in, our free app tries the folder and reads the reason Windows gives.',
    'windows-11-network-credentials-shared-folder': 'Want to know whether it&rsquo;s the login or something else? Our free app tries the folder and reads the reason Windows gives.',
    'windows-11-cant-access-windows-10-shared-folder': 'Rather not work it out by hand? On the new PC, our free app tries the folder and reads the reason Windows gives.',
    'fix-shared-folder-error-0x80004005': '0x80004005 hides the reason. Our free app asks Windows for the real one by trying the folder itself.',
    'nas-drive-not-showing-after-windows-11-update': 'Our free app does the one-minute test for you: it tries the NAS and reads the reason Windows gives.',
}


def shares_section(slug, setup_url):
    return {'eyebrow': '// THE QUICK CHECK', 'h2': 'Let our free app tell you which fault it is',
            'html': '<p>' + _SHARES_LEAD[slug] + '</p>'
                    + _app_box('shares', 'Why won&rsquo;t that shared folder open?',
                        '<p style="margin:0">Its <strong>Shared folders</strong> page tries each mapped drive and each shared folder this PC has opened before &mdash; or one you type in &mdash; and says, in plain words, what Windows answered: <strong>opens fine</strong>, '
                        '<strong>blocked because the folder lets anyone in without a password</strong> (the 24H2 change), <strong>username or password turned down</strong>, <strong>computer not found</strong>, <strong>no such folder</strong> or <strong>no permission</strong>. '
                        'It tells you whether this PC has the 24H2 update and whether your network is set to Public, and links the fix for that cause. It changes nothing on your PC and never reads your saved passwords.</p>', setup_url, clip='shares')}


# ---- the free tool pages


# ---- the free tool pages


# 28 Oct 2026 (installs plan W2, seo-research/pcm-installs-2026-10-28/03-plan.md): the app box on the scam page and the four
# parent pages, which talked about the app only in the menus. Each goes after the section named here (matched on how the h2
# STARTS - some carry a long dash). The scam page keeps the bank and Report Fraud steps first: the box follows them.
OUTREACH_AT = {   # slug -> (start of the h2 the box follows, which box)
    'gave-a-scammer-remote-access': ('Six steps to take right now', 'scam'),
    'worried-about-a-parent-being-scammed': ('What to do today, step by step', 'parentscam'),
    'computer-help-for-elderly-parents': ('Set it all up from anywhere', 'parent'),
    'computer-support-gift-for-parents': ('How it works', 'parent'),
    'laptop-set-up-for-elderly-parent': ('Large text, email, video calls', 'parent'),
}
_REMOTE_WHAT = ('<p style="margin:0">It lists the remote-control programs on the PC, such as AnyDesk and TeamViewer, and says which are running. '
                'It reads AnyDesk&rsquo;s and TeamViewer&rsquo;s own lists of who has connected, and its Cut them off button closes those programs or disconnects the Wi-Fi. '
                'It also tells you for certain when Windows&rsquo; own remote tools are in use.</p>')


def outreach_section(slug, setup_url):
    kind = OUTREACH_AT[slug][1]
    if kind == 'scam':
        return {'eyebrow': '// THEN CHECK THE PC', 'h2': 'Is the scammer&rsquo;s program still on the computer?',
                'html': '<p>Once the bank and Report Fraud know, check what was left behind. Scammers install a remote-control program, and it can stay after the call ends.</p>'
                        + _app_box('remote', 'Remote access: is anyone connected right now?', _REMOTE_WHAT, setup_url, clip='remote')}
    if kind == 'parentscam':
        return {'eyebrow': '// A FREE CHECK FOR THEIR PC', 'h2': 'Check their PC for a scammer&rsquo;s remote-control program',
                'html': '<p>Next time you are with them, or while you talk them through it on the phone, put our free app on their PC. It shows whether a remote-control program is there and whether anyone is connected.</p>'
                        + _app_box('remote', 'Remote access: is anyone connected right now?', _REMOTE_WHAT, setup_url, clip='remote')}
    return {'eyebrow': '// A FREE CHECK FOR THEIR PC', 'h2': 'Before you next see Mum or Dad, put this free check on their PC',
            'html': '<p>Our free app keeps an eye on their computer between your visits, and explains what it finds in plain English, so they can read it out to you on the phone.</p>'
                    + _app_box('winsafety', 'Is their PC safe and up to date?',
                        '<p style="margin:0">It checks Windows updates, backups and security, says whether Windows&rsquo; own protections are switched on, and spots the remote-control programs scammers use. '
                        'It changes nothing without asking.</p>', setup_url)}


# ---- the free tool pages whose job the app also does: an app box after "What next" (wave 5, 8 Oct 2026)
def tool_boxes(setup_url):
    """slug -> the section to insert on that tool page."""
    pw_tail = ('<p style="margin:.6rem 0 0">Everything happens on your PC: nothing typed or made there is sent anywhere or kept, and a password you copy is kept out of Windows&rsquo; clipboard history.</p>')
    boxes = {
        'password-generator': _app_box('passwords', 'Make strong passwords on your PC',
            '<p style="margin:0">Our free app makes the same kind of password &mdash; three random words, a number and a symbol, following the UK National Cyber Security Centre&rsquo;s advice &mdash; with one click, and four words if you want it even stronger. It also checks whether a password has leaked, and rates how strong one is as you type.</p>' + pw_tail, setup_url),
        'password-strength-checker': _app_box('passwords', 'Check and make passwords on your PC',
            '<p style="margin:0">Our free app rates a password as you type it into its leak check: an honest estimate that looks for the most-used passwords, common words and patterns first, then length &mdash; and it checks the password against known data breaches too. And when one isn&rsquo;t strong enough, it makes a new one &mdash; three random words, a number and a symbol &mdash; with one click.</p>' + pw_tail, setup_url),
        'password-breach-checker': _app_box('passwords', 'Check for leaked passwords from your PC',
            '<p style="margin:0">Our free app runs the same private check: it scrambles your password on your PC and sends only the first five characters of the scramble to the Have I Been Pwned database, so the password itself never leaves the computer. If one has leaked, it makes you a strong new one with one click.</p>' + pw_tail, setup_url),
        'qr-code-generator': _app_box('qr', 'Make QR codes on your PC',
            '<p style="margin:0">Our free app has a QR code maker for a web address, a phone number or a short note &mdash; for a poster, a letter or the club newsletter. It&rsquo;s made on your PC with nothing fetched from anywhere, and you can save it as a picture, copy it or print it straight away.</p>', setup_url),
        'wifi-qr-code-generator': _app_box('wificard', 'Print a guest Wi-Fi card from your PC',
            '<p style="margin:0">Type your Wi-Fi name and password into our free app and it makes a card with the QR code, the network name and the password on it, ready to print or save as a picture. Visitors point their phone&rsquo;s camera at it and they&rsquo;re on. Your password isn&rsquo;t kept or sent anywhere.</p>', setup_url),
        'webcam-mic-test': _cammic_box(setup_url, 'See which programs have used your camera and mic'),   # 11 Oct 2026
        'repair-or-replace-advisor': _app_box('keepreplace', 'Keep it, upgrade it or replace it?',   # 11 Oct 2026
            '<p style="margin:0">Instead of four questions, our free app reads the facts from Windows: whether the PC runs Windows 11 or its processor can take it, whether the drive is an SSD or an old hard drive and what Windows&rsquo; own drive check says, the memory, the battery&rsquo;s wear and roughly how old the processor is. '
            'Then it gives a plain verdict &mdash; keep it, upgrade a part or replace it &mdash; and a drive that&rsquo;s failing always comes first: back up. No prices and no pressure.</p>', setup_url),
        # 17 Oct 2026 (36.4 keyword wave: "gpu temp" 3.8K, "normal gpu temp" 426 a quarter on Bing): how hot a card should get,
        # then the app. 18 Oct 2026 (owner: "fix the benchmark page"): 36.4's minute-by-minute GpuWatch is paused since 36.4.1
        # (Temps.Paused), so the box is the Gaming check (NVML, since v35 - not paused) until the watch comes back
        'graphics-card-benchmark': '<div class="prose" style="margin:0 0 1.4rem"><p>Under a heavy load, such as a game or the benchmark above, most graphics cards run at about 60 to 85&deg;C, and 30 to 50&deg;C when the PC is idle. Each card has its own limit, where it starts slowing itself down to protect itself: NVIDIA lists it as the <strong>maximum GPU temperature</strong> on each card&rsquo;s specification page &mdash; 93&deg;C for an RTX 3090, for example. AMD cards also report a &ldquo;hotspot&rdquo; reading, which normally runs well above the main one.</p>'
            '<p><strong>Check yours while it works:</strong> press <strong>Ctrl + Shift + Esc</strong>, choose <strong>Performance</strong> and click <strong>GPU</strong>. Windows shows a separate graphics card&rsquo;s temperature there (built-in graphics usually has none). Run the benchmark in another window and watch it climb.</p>'
            '<p><strong>Running close to its limit</strong>, fans loud and the frame rate dipping after a few minutes? The usual causes are dust in the card&rsquo;s fans and heatsink, poor airflow through the case, or old thermal paste and pads on a card a few years old. Clear the dust first (PC off and unplugged, short bursts of compressed air, holding the fans still); the rest is in <a href="/gaming-pc-slow-wont-load-games/">gaming PC slow or won&rsquo;t load games</a>, and for a laptop, <a href="/laptop-overheating/">laptop overheating</a>.</p></div>'
            + _app_box('gaming', 'Watch an NVIDIA card while you play',
            '<p style="margin:0">A card can be fine the day you check it and too hot every evening you play. On an NVIDIA card, our free app&rsquo;s <strong>Gaming check</strong> reads its temperature with NVIDIA&rsquo;s own software, along with the point where that card starts slowing itself down and its fan, and says how old its driver is. <strong>Watch while I play</strong> keeps an eye on it for up to an hour while you game, then tells you how hot the card got and whether it slowed itself down. '
            'It only reads: it never touches a fan, a speed or a setting. For other cards, Task Manager&rsquo;s reading above is the one to watch.</p>', setup_url),
    }
    heads = {'webcam-mic-test': 'Who has used your camera?', 'repair-or-replace-advisor': 'Let your PC answer for itself', 'graphics-card-benchmark': 'How hot should your graphics card get?'}
    eyebrows = {'graphics-card-benchmark': '// GRAPHICS CARD TEMPERATURES'}
    return {slug: ('    <section class="section" aria-label="In our free app" id="in-the-app">\n      <div class="wrap">\n'
                   '        <p class="eyebrow mono">' + eyebrows.get(slug, '// ALSO IN OUR FREE WINDOWS APP') + '</p>\n'
                   '        <h2 class="section-title" data-title>' + heads.get(slug, 'Prefer it on your PC?') + '<span class="title-underline"></span></h2>\n'
                   '        ' + box + '\n      </div>\n    </section>\n') for slug, box in boxes.items()}


def tool_insert(content, section):
    """Put the app section straight after the tool's What next cards (before its FAQs); else at the end."""
    for mark in ('    <section class="faq-section', '<section class="faq-section'):
        i = content.find(mark)
        if i >= 0:
            return content[:i] + section + content[i:]
    return content + '\n' + section
