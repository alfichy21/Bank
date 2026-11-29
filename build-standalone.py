"""Build a single-file copy of the v22 prototype with every local image embedded.

Usage: python3 build-standalone.py
Writes ncc-neo-home-v22-standalone.html next to this script.
"""
import base64, mimetypes, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = 'mtb-neo-home-v22.html', 'ncc-neo-home-v22-standalone.html'


def data_uri(rel):
    path = os.path.join(ROOT, rel)
    mime = 'image/svg+xml' if rel.endswith('.svg') else mimetypes.guess_type(path)[0]
    with open(path, 'rb') as f:
        return f'data:{mime};base64,' + base64.b64encode(f.read()).decode()


html = open(os.path.join(ROOT, SRC), encoding='utf-8').read()

# Bill logos are picked in JS by key (assets/bill/${b[3]}.png): swap for an embedded lookup.
bill = sorted(os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, 'assets/bill')) if f.endswith('.png'))
tpl = 'assets/bill/${b[3]}.png'
assert tpl in html, 'bill logo template not found'
html = html.replace(tpl, '${BILLOGO[b[3]]}')
table = 'const BILLOGO={' + ','.join(f"{k}:'{data_uri(f'assets/bill/{k}.png')}'" for k in bill) + '};'
mark = '/* ===== v22 Bill payment: biller'
assert html.count(mark) == 1, 'bill script marker not found'
html = html.replace(mark, table + '\n' + mark)

# Every other literal asset path.
refs = sorted(set(re.findall(r'assets/(?:home|bill)/[A-Za-z0-9_.-]+\.(?:svg|png|jpe?g|webp)', html)))
for r in refs:
    html = html.replace(r, data_uri(r))

left = re.findall(r'assets/(?:home|bill)/', html)
assert not left, f'{len(left)} asset paths were not embedded'
html = html.replace('<title>NCC Neo home v22</title>', '<title>NCC Neo home v22 (standalone)</title>', 1)
open(os.path.join(ROOT, OUT), 'w', encoding='utf-8').write(html)
print(f'{OUT}: {len(refs)} images + {len(bill)} bill logos embedded, {os.path.getsize(os.path.join(ROOT, OUT)) / 1e6:.1f} MB')
