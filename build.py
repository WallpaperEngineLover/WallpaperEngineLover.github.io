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

with open('sitemap.xml', 'w') as out:
    out.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
              f'<url><loc>{SITE}</loc></url>\n<url><loc>{SITE}compare.html</loc></url>\n</urlset>\n')
with open('robots.txt', 'w') as out:
    out.write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
