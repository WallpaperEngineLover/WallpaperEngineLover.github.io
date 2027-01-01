#!/usr/bin/env python3
"""Tells the IndexNow search engines (Bing, Yandex, Naver, Seznam, Yep) about every page in the sitemap. Run it after a push is live."""
import glob
import json
import re
import urllib.request

HOST = 'wallpaperenginelover.github.io'
key = next(name[:-4] for name in glob.glob('*.txt') if re.fullmatch(r'[0-9a-f]{32}\.txt', name))
pages = re.findall(r'<loc>(.*?)</loc>', open('sitemap.xml').read())
body = json.dumps({'host': HOST, 'key': key, 'urlList': pages}).encode()
request = urllib.request.Request('https://api.indexnow.org/indexnow', body, {'Content-Type': 'application/json; charset=utf-8'})
with urllib.request.urlopen(request, timeout=20) as answer:
    print(len(pages), 'pages sent, answer', answer.status)
