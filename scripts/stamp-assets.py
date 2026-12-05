#!/usr/bin/env python3
"""Stamp ?v=<sha256 prefix> on our own CSS/JS/images in public/**/*.html (the server caches ?v= assets for a year).
Run after editing public/app.css, app.js, site.js or images: python3 scripts/stamp-assets.py"""
import glob, hashlib, os, re
pub = os.path.join(os.path.dirname(__file__), '..', 'public')
h = lambda p: hashlib.sha256(open(pub + p, 'rb').read()).hexdigest()[:10]
for f in glob.glob(pub + '/**/*.html', recursive=True):
    s = open(f).read()
    s2 = re.sub(r'(["\'])(/[\w./-]+\.(?:css|js|webp|png|jpg|svg))\?v=\w+', lambda m: f'{m.group(1)}{m.group(2)}?v={h(m.group(2))}', s)
    if s2 != s: open(f, 'w').write(s2); print('stamped', os.path.relpath(f, pub))
