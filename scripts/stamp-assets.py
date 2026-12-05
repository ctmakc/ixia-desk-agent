#!/usr/bin/env python3
"""Stamp ?v=<sha256 prefix> on our own fonts/CSS/JS/images in public/**/*.css, then public/**/*.html
(the server caches ?v= assets for a year). Run after editing anything in public/: python3 scripts/stamp-assets.py"""
import glob, hashlib, os, re
pub = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
h = lambda p: hashlib.sha256(open(pub + p, 'rb').read()).hexdigest()[:10]
REF = re.compile(r'(["\'(])(/[\w./-]+\.(?:css|js|webp|png|jpg|svg|woff2))\?v=\w+')
for pattern in ('/**/*.css', '/**/*.html'):  # CSS first: its hash changes when a font hash changes
    for f in glob.glob(pub + pattern, recursive=True):
        s = open(f).read()
        s2 = REF.sub(lambda m: f'{m.group(1)}{m.group(2)}?v={h(m.group(2))}', s)
        if s2 != s: open(f, 'w').write(s2); print('stamped', os.path.relpath(f, pub))
