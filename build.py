#!/usr/bin/env python3
"""Puts the texts in pages/<language>/ into the site's frame. Line 1 of a text is its title, line 2 its description."""
import html
import json
import os
import re

SITE = 'https://wallpaperenginelover.github.io/'
LINKS = {'{APP}': 'https://github.com/WallpaperEngineLover/we_manager',
         '{ENGINE}': 'https://github.com/WallpaperEngineLover/linux-wallpaperengine-kde',
         '{ALMAMU}': 'https://github.com/Almamu/linux-wallpaperengine'}
PAGES = ['index', 'kde', 'steam-deck', 'compare']

# language: folder, own name, menu (install, faq, compare), footer
LANGS = {
    'en': ('', 'English', ('Install', 'FAQ', 'Compare'),
           'Open source: <a href="{APP}">WE Manager</a> (MIT) and <a href="{ENGINE}">linux-wallpaperengine-kde</a> (GPL-3.0), a fork of '
           '<a href="{ALMAMU}">Almamu/linux-wallpaperengine</a>. Not affiliated with Wallpaper Engine or Valve.'),
    'de': ('de/', 'Deutsch', ('Installation', 'Fragen', 'Vergleich'),
           'Open Source: <a href="{APP}">WE Manager</a> (MIT) und <a href="{ENGINE}">linux-wallpaperengine-kde</a> (GPL-3.0), ein Fork von '
           '<a href="{ALMAMU}">Almamu/linux-wallpaperengine</a>. Keine Verbindung zu Wallpaper Engine oder Valve.'),
    'ru': ('ru/', 'Русский', ('Установка', 'Вопросы', 'Сравнение'),
           'Открытый исходный код: <a href="{APP}">WE Manager</a> (MIT) и <a href="{ENGINE}">linux-wallpaperengine-kde</a> (GPL-3.0), форк '
           '<a href="{ALMAMU}">Almamu/linux-wallpaperengine</a>. Проект не связан с Wallpaper Engine и Valve.'),
    'zh-CN': ('zh/', '简体中文', ('安装', '常见问题', '对比'),
              '开源项目：<a href="{APP}">WE Manager</a>（MIT）和 <a href="{ENGINE}">linux-wallpaperengine-kde</a>（GPL-3.0，'
              '<a href="{ALMAMU}">Almamu/linux-wallpaperengine</a> 的分支）。与 Wallpaper Engine 和 Valve 无关。'),
    'ja': ('ja/', '日本語', ('インストール', '質問', '比較'),
           'オープンソース：<a href="{APP}">WE Manager</a>（MIT）と <a href="{ENGINE}">linux-wallpaperengine-kde</a>（GPL-3.0、'
           '<a href="{ALMAMU}">Almamu/linux-wallpaperengine</a> のフォーク）。Wallpaper Engine および Valve とは関係ありません。'),
    'ko': ('ko/', '한국어', ('설치', '질문', '비교'),
           '오픈 소스: <a href="{APP}">WE Manager</a>(MIT), <a href="{ENGINE}">linux-wallpaperengine-kde</a>(GPL-3.0, '
           '<a href="{ALMAMU}">Almamu/linux-wallpaperengine</a>의 포크). Wallpaper Engine 및 Valve와 관련이 없습니다.'),
}


def address(lang, name):
    return LANGS[lang][0] + ('' if name == 'index' else name + '.html')


def structured_data(body, url):
    plain = lambda text: html.unescape(re.sub(r'<[^>]+>', '', text)).replace('\n', ' ')
    faq = re.findall(r'(?s)<h3>(.*?)</h3>\n<p>(.*?)</p>', body.split('<h2 id="faq">')[1])
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'SoftwareApplication', 'name': 'WE Manager', 'operatingSystem': 'Linux',
         'applicationCategory': 'UtilitiesApplication', 'url': url, 'downloadUrl': LINKS['{APP}'] + '/releases/latest',
         'sameAs': LINKS['{APP}'], 'license': 'https://opensource.org/license/mit', 'image': SITE + 'img/social.jpg',
         'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}},
        {'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in faq]}]}


def build(lang, name):
    folder, _, (install, questions, compare), footer = LANGS[lang]
    title, description, body = open(f'pages/{lang}/{name}.html').read().split('\n', 2)
    root = '../' if folder else ''
    url = SITE + address(lang, name)
    ld = ''
    if name == 'index':
        data = json.dumps(structured_data(body, url), ensure_ascii=False)
        ld = f'<script type="application/ld+json">{data}</script>\n'
    alternates = ''.join(f'<link rel="alternate" hreflang="{other}" href="{SITE}{address(other, name)}">\n' for other in LANGS)
    languages = ' '.join(f'<b>{info[1]}</b>' if other == lang else
                         f'<a href="{root}{address(other, name) or "./"}" lang="{other}" hreflang="{other}">{info[1]}</a>'
                         for other, info in LANGS.items())
    text = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
{alternates}<link rel="alternate" hreflang="x-default" href="{SITE}{address('en', name)}">
<link rel="icon" href="{root}img/icon.png">
<link rel="stylesheet" href="{root}style.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/social.jpg">
<meta name="twitter:card" content="summary_large_image">
{ld}</head>
<body>
<header>
<a class="name" href="./"><img src="{root}img/icon.png" width="32" height="32" alt="">WE Manager</a>
<a href="./#install">{install}</a>
<a href="./#faq">{questions}</a>
<a href="kde.html">KDE</a>
<a href="steam-deck.html">Steam Deck</a>
<a href="compare.html">{compare}</a>
<a href="{{APP}}">GitHub</a>
<nav class="languages">{languages}</nav>
</header>
<main>
{body.strip().replace('{ROOT}', root)}
</main>
<footer>
{footer}
</footer>
</body>
</html>
'''
    for key, link in LINKS.items():
        text = text.replace(key, link)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(folder + name + '.html', 'w') as out:
        out.write(text)


for lang in LANGS:
    for name in PAGES:
        build(lang, name)
with open('sitemap.xml', 'w') as out:
    out.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
              + ''.join(f'<url><loc>{SITE}{address(lang, name)}</loc></url>\n' for lang in LANGS for name in PAGES) + '</urlset>\n')
with open('robots.txt', 'w') as out:
    out.write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
