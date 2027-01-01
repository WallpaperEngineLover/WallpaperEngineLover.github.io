#!/usr/bin/env python3
"""Writes index.html and compare.html. The FAQ is kept here once, for the page and its structured data."""
import html
import json
import re

SITE = 'https://wallpaperenginelover.github.io/'
APP = 'https://github.com/WallpaperEngineLover/we_manager'
ENGINE = 'https://github.com/WallpaperEngineLover/linux-wallpaperengine-kde'

FAQ = [
    ('Does Wallpaper Engine work on Linux?',
     'Wallpaper Engine has no official Linux version. Its wallpapers can be played by open source engines instead. WE Manager is a desktop app that browses the Workshop and plays them with linux-wallpaperengine-kde.'),
    ('Do I need to buy Wallpaper Engine?',
     'Yes. The wallpapers come from its Steam Workshop and the engine needs the assets that ship with it, so it has to be installed through Steam. Use the normal version, not a beta branch.'),
    ('Does it work on KDE Plasma with Wayland?',
     'Yes, on Plasma 6. The wallpaper is a real desktop surface, so it stays out of the taskbar and the task switcher, and mouse-reactive wallpapers work. On Plasma 5 with Wayland it does not pause behind windows.'),
    ('Does it work on GNOME?',
     'Yes. GNOME on Wayland needs a GNOME Shell extension, which WE Manager installs for you. Log out and back in once afterwards.'),
    ('Does it work on the Steam Deck or Bazzite?',
     'Yes, in desktop mode. Take the Flatpak, it has the engine inside and does not touch the read-only system. SteamOS was tested in a virtual machine shaped like the Deck.'),
    ('Which wallpaper types work?',
     f'Scene, video and web wallpapers. The scene renderer follows Wallpaper Engine 2.9 and was compared with it on close to 300 Workshop wallpapers. What is missing is listed under <a href="{ENGINE}#limitations">Limitations</a>.'),
    ('Does it pause while I play games?',
     'Yes, behind fullscreen windows by default. It can also pause behind maximized or focused windows, on battery and when the PC is idle.'),
    ('Why does the right click menu of my desktop not open?',
     'On Wayland, web wallpapers and scenes you can click take all mouse clicks on the desktop. Other wallpapers leave the clicks to the desktop on KDE Plasma, Hyprland and GNOME.'),
]


def page(name, title, description, body, data=None):
    url = SITE + ('' if name == 'index.html' else name)
    ld = f'<script type="application/ld+json">{json.dumps(data)}</script>\n' if data else ''
    with open(name, 'w') as out:
        out.write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="style.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/social.jpg">
<meta name="twitter:card" content="summary_large_image">
{ld}</head>
<body>
<header>
<a class="name" href="./"><img src="img/icon.png" width="32" height="32" alt="">WE Manager</a>
<a href="./#install">Install</a>
<a href="./#faq">FAQ</a>
<a href="kde.html">KDE</a>
<a href="steam-deck.html">Steam Deck</a>
<a href="compare.html">Compare</a>
<a href="{APP}">GitHub</a>
</header>
<main>
{body.strip()}
</main>
<footer>
Open source: <a href="{APP}">WE Manager</a> (MIT) and <a href="{ENGINE}">linux-wallpaperengine-kde</a> (GPL-3.0), a fork of
<a href="https://github.com/Almamu/linux-wallpaperengine">Almamu/linux-wallpaperengine</a>.
Not affiliated with Wallpaper Engine or Valve.
</footer>
</body>
</html>
''')


questions = '\n'.join(f'<h3>{html.escape(q)}</h3>\n<p>{a}</p>' for q, a in FAQ)
index = f'''
<h1>Wallpaper Engine wallpapers on Linux</h1>
<p class="lead">WE Manager browses the Steam Workshop, keeps your library and plays scene, video and web wallpapers on
your desktop. KDE Plasma, GNOME, Hyprland, COSMIC, XFCE and Cinnamon, on Wayland and X11.</p>
<div class="buttons">
<a class="main" href="{APP}/releases/latest">Download</a>
<a href="{APP}">Source on GitHub</a>
</div>
<img src="img/desktop.webp" width="1920" height="1080" alt="WE Manager on KDE Plasma with a Wallpaper Engine wallpaper running behind it">

<h2>What it does</h2>
<ul>
<li><b>Workshop:</b> search with filters, subscribe, like and favorite from the app.</li>
<li><b>Library:</b> folders, tags, backups, and extra libraries on other disks.</li>
<li><b>Several monitors:</b> one wallpaper per screen, one across all of them, or several on one screen.</li>
<li><b>Playlists:</b> per screen, with timers, day and night lists and schedules.</li>
<li><b>Wallpaper settings:</b> the wallpaper's own properties change live, plus scaling, FPS limit, volume and image filters.</li>
<li><b>HDR:</b> output through the Wayland color management protocol, checked on a real HDR monitor on KDE Plasma.</li>
<li><b>Editor:</b> lwe-editor opens and writes the same projects as Wallpaper Engine's own editor.</li>
</ul>
<div class="shots">
<figure><img src="img/library.webp" width="1280" height="800" loading="lazy" alt="The wallpaper library with folders and filters"><figcaption>Library</figcaption></figure>
<figure><img src="img/details.webp" width="1280" height="800" loading="lazy" alt="Settings of one wallpaper"><figcaption>Wallpaper settings</figcaption></figure>
<figure><img src="img/playlists.webp" width="1280" height="800" loading="lazy" alt="A playlist"><figcaption>Playlists</figcaption></figure>
<figure><img src="img/editor.webp" width="1920" height="1032" loading="lazy" alt="A scene wallpaper opened in lwe-editor"><figcaption>Editor</figcaption></figure>
</div>

<h2 id="install">Install</h2>
<ol>
<li>Install Wallpaper Engine through Steam. The wallpapers and assets come from there.</li>
<li>Get WE Manager from the <a href="{APP}/releases/latest">latest release</a>:
<ul>
<li><b>Debian, Ubuntu, Mint, Zorin, Pop!_OS:</b> the .deb</li>
<li><b>Fedora:</b> the .rpm</li>
<li><b>Arch and others:</b> the AppImage</li>
<li><b>Bazzite, Silverblue, SteamOS:</b> the Flatpak, which has the engine inside</li>
</ul></li>
<li>Start it. The first start helps you set up the engine, then pick a wallpaper.</li>
</ol>
<p>The Flatpak from a terminal (needs Flathub for the runtime):</p>
<pre>curl -LO {APP}/releases/latest/download/we-manager.flatpak
flatpak install --user we-manager.flatpak</pre>
<p>Step by step: <a href="kde.html">KDE Plasma</a>, <a href="steam-deck.html">Steam Deck and Bazzite</a>.</p>
<p>Only want the command line engine? Its <a href="{ENGINE}#quick-start">quick start</a> has a portable build.</p>

<h2>Supported desktops</h2>
<div class="scroll"><table>
<tr><th>Desktop</th><th>Session</th><th>Status</th></tr>
<tr><td>KDE Plasma 6</td><td>Wayland</td><td>Supported</td></tr>
<tr><td>GNOME</td><td>Wayland</td><td>Supported, with the included Shell extension</td></tr>
<tr><td>Hyprland, COSMIC</td><td>Wayland</td><td>Supported</td></tr>
<tr><td>XFCE, Cinnamon</td><td>X11</td><td>Supported</td></tr>
<tr><td>Pantheon (elementary OS)</td><td>XWayland</td><td>Supported, the wallpaper takes the clicks on the desktop</td></tr>
<tr><td>sway, niri, KDE Plasma on X11</td><td></td><td>Automated headless tests only</td></tr>
</table></div>
<p>The <a href="{ENGINE}#tested-distributions">tested distributions</a> include Fedora, Ubuntu, Debian, openSUSE, Arch,
Manjaro, CachyOS, Linux Mint, Bazzite and SteamOS.</p>

<h2 id="faq">Questions</h2>
{questions}
<p>Undecided between the projects? See the <a href="compare.html">comparison</a>.</p>
'''
strip = lambda text: html.unescape(re.sub(r'<[^>]+>', '', text))
page('index.html', 'WE Manager - Wallpaper Engine on Linux',
     'Play Wallpaper Engine scene, video and web wallpapers on Linux. Workshop browser, library and playlists for KDE Plasma, GNOME, Hyprland and more.',
     index, {'@context': 'https://schema.org', '@graph': [
         {'@type': 'SoftwareApplication', 'name': 'WE Manager', 'operatingSystem': 'Linux',
          'applicationCategory': 'UtilitiesApplication', 'url': SITE, 'downloadUrl': APP + '/releases/latest',
          'sameAs': APP, 'license': 'https://opensource.org/license/mit', 'image': SITE + 'img/social.jpg',
          'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}},
         {'@type': 'FAQPage', 'mainEntity': [
             {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in FAQ]}]})

compare = f'''
<h1>Ways to run Wallpaper Engine on Linux</h1>
<p class="lead">Four open source options and what each is good at. All of them need Wallpaper Engine from Steam.</p>
<p class="note">Written by the developer of WE Manager. What it says about the other projects comes from their own
READMEs on January 1, 2027, they were not benchmarked against each other. Something wrong or outdated?
<a href="{APP}/issues">Open an issue</a>.</p>

<h2>Which one fits</h2>
<ul>
<li><b>An app with everything in it, on most desktops:</b> <a href="{APP}">WE Manager</a> with linux-wallpaperengine-kde.</li>
<li><b>Wallpapers picked in Plasma's own wallpaper settings:</b> the <a href="https://github.com/RainyPixel/wallpaper-engine-kde-plugin">Wallpaper Engine for KDE</a> plugin.</li>
<li><b>The original command line engine, with by far the most GitHub stars of the four:</b> <a href="https://github.com/Almamu/linux-wallpaperengine">Almamu/linux-wallpaperengine</a>.</li>
<li><b>Packages in the AUR today, or a GUI in Qt:</b> <a href="https://github.com/AzPepoze/linux-wallpaperengine">AzPepoze/linux-wallpaperengine</a> with its <a href="https://github.com/AzPepoze/linux-wallpaperengine-gui">GUI</a>.</li>
</ul>

<h2>Side by side</h2>
<div class="scroll"><table class="wide">
<tr><th></th><th>WE Manager + linux-wallpaperengine-kde</th><th>Almamu</th><th>AzPepoze engine + GUI</th><th>Wallpaper Engine for KDE (RainyPixel)</th></tr>
<tr><th>What it is</th><td>Desktop app and engine</td><td>Command line engine, several GUIs by others</td><td>Engine and a separate GUI</td><td>Plasma wallpaper plugin</td></tr>
<tr><th>Wallpapers</th><td>Scene, video, web</td><td>Scene, video, web</td><td>Scene, video, web</td><td>Scene, video, web</td></tr>
<tr><th>KDE Plasma</th><td>Supported on Wayland, X11 in headless tests only</td><td>Wayland through layer shell. X11 not where the desktop draws the background</td><td>"Should work, not tested yet" on Wayland, "may work" on X11</td><td>Plasma 6, its main target</td></tr>
<tr><th>GNOME</th><td>Yes, with an extension</td><td>Not listed</td><td>Yes, with an extension (48-51)</td><td>No</td></tr>
<tr><th>Hyprland</th><td>Yes</td><td>Yes, through layer shell</td><td>Yes, tested</td><td>Web wallpapers only, separate host</td></tr>
<tr><th>Workshop browser</th><td>Yes</td><td>No</td><td>Yes, in the GUI</td><td>Not listed</td></tr>
<tr><th>Playlists</th><td>Yes, with schedules and day and night lists</td><td>Not listed</td><td>Yes, random order only</td><td>Randomization settings</td></tr>
<tr><th>Wallpaper editor</th><td>Yes</td><td>No</td><td>Not listed</td><td>Not listed</td></tr>
<tr><th>Packages</th><td>.deb, .rpm, AppImage, Flatpak. Not in the AUR yet</td><td>AUR, source</td><td>AUR, .deb, AppImage, tar, .rpm for the GUI</td><td>AUR, source, older RPM</td></tr>
</table></div>

<h2>Where WE Manager is not the best choice</h2>
<ul>
<li>You want an AUR package: it is planned, but not there yet.</li>
<li>You want no Electron app: use linux-wallpaperengine-kde on the command line, or one of the others.</li>
<li>You want the wallpaper inside Plasma's own wallpaper settings: that is what the KDE plugin does.</li>
</ul>
<p>The older catsout/wallpaper-engine-kde-plugin is archived and points to <a href="https://github.com/waywallen/waywallen">waywallen</a>, which is not part of this comparison.</p>
'''
page('compare.html', 'Wallpaper Engine on Linux: the options compared',
     'WE Manager, Almamu linux-wallpaperengine, AzPepoze linux-wallpaperengine and the KDE plugin compared by desktop, features and packages.', compare)

STEAM = '''<li><b>Install Wallpaper Engine in Steam.</b> You have to own it. If Steam does not let you install it, pick a Proton
version under Properties, Compatibility. You do not have to run it, only its files are needed. Under Betas it has to say "None".</li>'''
FLATPAK = f'''<pre>flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
curl -LO {APP}/releases/latest/download/we-manager.flatpak
flatpak install --user we-manager.flatpak</pre>'''

kde = f'''
<h1>Wallpaper Engine on KDE Plasma</h1>
<p class="lead">How to get Wallpaper Engine wallpapers on Plasma 6, with WE Manager. Works on Wayland, including mouse-reactive
wallpapers, several monitors and HDR.</p>
<img src="img/desktop.webp" width="1920" height="1080" alt="A Wallpaper Engine wallpaper on KDE Plasma behind the WE Manager window">

<h2>Setup</h2>
<ol>
{STEAM}
<li><b>Install WE Manager</b> from the <a href="{APP}/releases/latest">latest release</a>: the .rpm on Fedora, the .deb on
Debian and Ubuntu based systems, the AppImage on Arch, openSUSE and others. On Bazzite and other image-based systems take the
<a href="steam-deck.html">Flatpak</a>.</li>
<li><b>Start it and set up the engine.</b> It downloads linux-wallpaperengine-kde and installs missing system libraries after
asking for your password. The Flatpak has the engine inside.</li>
<li><b>Subscribe to a wallpaper</b> in the Workshop view while Steam is running, then play it from the library.</li>
<li><b>Turn on autostart</b> in Settings, so the wallpaper is back after the next login.</li>
</ol>
<p>Nothing has to be added to Plasma itself, there is no widget or wallpaper plugin to install.</p>

<h2>What works on Plasma</h2>
<ul>
<li>The wallpaper is a real desktop surface: not in the taskbar or the task switcher, and Show Desktop leaves it alone.</li>
<li>Wallpapers follow the mouse on Wayland, the position comes from KWin.</li>
<li>It pauses behind fullscreen windows, per screen. Maximized and focused windows can be added in Settings.</li>
<li>HDR, checked on a real HDR monitor.</li>
</ul>

<h2>Common problems</h2>
<h3>My desktop icons are gone</h3>
<p>The wallpaper is drawn above Plasma's own desktop. Turn on "Desktop Icons" in WE Manager's Settings to
show your Folder View icons above it. They are only shown, clicks pass through them. It needs Wayland and a few system packages
(python3, GTK4, gtk4-layer-shell, pycairo), Settings shows the command when something is missing.</p>
<h3>The right click menu of the desktop does not open</h3>
<p>Web wallpapers and scenes you can click take all clicks on Wayland. With any other wallpaper the menu opens as usual.</p>
<h3>It does not pause behind windows</h3>
<p>On Plasma 5 with Wayland it cannot, KWin 5 does not give scripts the window list it needs. Plasma 6 is fine.</p>
<h3>Plasma on X11</h3>
<p>Only covered by automated headless tests so far. Wayland is the tested way.</p>

<h2>Another way: a Plasma plugin</h2>
<p>If you would rather pick wallpapers in Plasma's own wallpaper settings, look at the
<a href="https://github.com/RainyPixel/wallpaper-engine-kde-plugin">Wallpaper Engine for KDE</a> plugin. The
<a href="compare.html">comparison</a> shows the differences.</p>
'''
page('kde.html', 'Wallpaper Engine on KDE Plasma 6 (Wayland): setup',
     'Set up Wallpaper Engine wallpapers on KDE Plasma 6 and Wayland, step by step, with fixes for desktop icons, right click and pausing.', kde)

deck = f'''
<h1>Wallpaper Engine on Steam Deck and Bazzite</h1>
<p class="lead">SteamOS, Bazzite and Silverblue have a read-only system. The Flatpak of WE Manager has the wallpaper engine
inside, so nothing has to be unlocked or layered.</p>
<p class="note">Tested in virtual machines, for the Steam Deck in one shaped like it (1280x800, with a battery), not on a real Deck.
If yours behaves differently, please <a href="{APP}/issues">open an issue</a>.</p>

<h2>Setup</h2>
<ol>
<li><b>Switch to desktop mode.</b> On the Deck: Steam button, Power, Switch to Desktop. Game mode has no desktop, so there is no
place for a wallpaper in it.</li>
{STEAM}
<li><b>Install the Flatpak</b> in a terminal (Konsole on the Deck):
{FLATPAK}</li>
<li><b>Start WE Manager</b> from the menu, or with <code>flatpak run io.github.WallpaperEngineLover.we_manager</code>.</li>
<li><b>Subscribe to a wallpaper</b> in the Workshop view while Steam is running, then play it from the library.</li>
</ol>

<h2>Save battery</h2>
<ul>
<li>Settings, Performance has a <b>Steam Deck</b> and a <b>Battery saver</b> preset.</li>
<li>A lower FPS limit can apply only on battery, or the wallpaper can pause on battery altogether.</li>
<li>Wallpapers pause behind fullscreen windows by default, so they stay out of the way of a game in desktop mode.</li>
</ul>

<h2>Common problems</h2>
<h3>NVIDIA on Bazzite</h3>
<p>The Flatpak needs the NVIDIA graphics extension that matches your driver. WE Manager can install it, and warns when the
engine draws on the CPU.</p>
<h3>Desktop icons or the right click menu are missing</h3>
<p>Both are explained in the <a href="kde.html">KDE Plasma guide</a>.</p>
<h3>Updates</h3>
<p>WE Manager tells you about a new version. Download the new .flatpak and install it the same way, the engine is updated with it.</p>
'''
page('steam-deck.html', 'Wallpaper Engine on Steam Deck, SteamOS and Bazzite',
     'Run Wallpaper Engine wallpapers on the Steam Deck desktop, SteamOS and Bazzite with a Flatpak, without unlocking the read-only system.', deck)

with open('sitemap.xml', 'w') as out:
    out.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
              + ''.join(f'<url><loc>{SITE}{name}</loc></url>\n' for name in ('', 'kde.html', 'steam-deck.html', 'compare.html')) + '</urlset>\n')
with open('robots.txt', 'w') as out:
    out.write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
