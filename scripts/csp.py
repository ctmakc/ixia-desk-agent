#!/usr/bin/env python3
"""Write deploy/csp.conf (nginx include for desk.ixia.online): inline scripts of public/**/*.html are allowed by sha256.
Run after editing an inline script, copy the file to the server, then nginx -t and reload. --check: exit 1 if a hash is missing."""
import base64, glob, hashlib, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
H = sorted({"'sha256-%s'" % base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
            for f in glob.glob('public/**/*.html', recursive=True)
            for a, s in re.findall(r'<script([^>]*)>(.*?)</script>', open(f, encoding='utf-8', newline='').read(), re.S) if 'src=' not in a and 'ld+json' not in a})
F = 'deploy/csp.conf'
if '--check' in sys.argv:
    miss = [h for h in H if h not in open(F).read()]; print('missing', miss) if miss else print('ok'); sys.exit(bool(miss))
G = 'https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com'
P = ["default-src 'self'", f"script-src 'self' {' '.join(H)} https://*.googletagmanager.com", "style-src 'self' 'unsafe-inline'",
     "img-src 'self' data: https://*.google-analytics.com https://*.googletagmanager.com", "font-src 'self'", f"connect-src 'self' {G}",
     "object-src 'none'", "base-uri 'self'", "form-action 'self'", "frame-ancestors 'none'", "require-trusted-types-for 'script'"]
open(F, 'w').write('# written by scripts/csp.py\nadd_header Content-Security-Policy "%s" always;\n' % '; '.join(P))
