"""Builds the booth's own page (index.html) from the Apps Script Index.html: same page, plus what a real web app needs
(phone layout, title, icons, home-screen manifest) and config.js, which holds the link to Code.gs.
Usage: python3 tools/build_site.py path/to/Index.html   (writes index.html next to this folder)"""
import os, sys
src = open(sys.argv[1], encoding='utf8').read()
head = '''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Mass Maestro Chamber</title>
<meta name="description" content="The Mass Maestro Chamber voting booth: share songs, grade them, argue about them.">
<meta name="theme-color" content="#4636F0">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Maestro">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="icon" type="image/svg+xml" href="icons/icon.svg">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<script src="config.js"></script>'''
if src.count('<meta charset="utf-8">') != 1: sys.exit('Index.html changed: no single <meta charset="utf-8">')
out = src.replace('<meta charset="utf-8">', head)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
open(os.path.join(root, 'index.html'), 'w', encoding='utf8').write(out)
print('wrote index.html')
