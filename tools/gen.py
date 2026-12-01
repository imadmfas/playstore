#!/usr/bin/env python3
"""يولّد مشروع أندرويد (TWA) لتطبيق واحد من apps/<slug>/app.json داخل build/<slug>."""
import json, shutil, sys, os
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parent.parent
slug = sys.argv[1]
cfg = json.loads((root / 'apps' / slug / 'app.json').read_text(encoding='utf8'))
out = root / 'build' / slug
if out.exists():
    shutil.rmtree(out)
shutil.copytree(root / 'template', out)

host = cfg['host']
url = f"https://{host}{cfg.get('startPath', '/')}"
for f in [out / 'app/build.gradle', out / 'app/src/main/AndroidManifest.xml']:
    s = f.read_text(encoding='utf8').replace('__PACKAGE__', cfg['package']).replace('__HOST__', host)
    f.write_text(s, encoding='utf8')

res = out / 'app/src/main/res'
for sub in ('values', 'drawable', 'xml'):
    (res / sub).mkdir(parents=True, exist_ok=True)
statements = json.dumps([{"relation": ["delegate_permission/common.handle_all_urls"],
                          "target": {"namespace": "web", "site": f"https://{host}"}}])
(res / 'values/strings.xml').write_text(f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">{escape(cfg['shortName'])}</string>
    <string name="launch_url">{escape(url)}</string>
    <string name="asset_statements" translatable="false">{escape(statements)}</string>
</resources>
''', encoding='utf8')
(res / 'values/colors.xml').write_text(f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="primary">{cfg['themeColor']}</color>
    <color name="nav">{cfg.get('navColor', cfg['themeColor'])}</color>
    <color name="bg">{cfg['bgColor']}</color>
</resources>
''', encoding='utf8')

icon = Image.open(root / 'apps' / slug / 'icon-512.png').convert('RGBA')
for d, s in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    p = res / f'mipmap-{d}'
    p.mkdir(parents=True, exist_ok=True)
    im = icon.resize((s, s), Image.LANCZOS)
    im.save(p / 'ic_launcher.png')
    m = Image.new('L', (s * 4, s * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, s * 4 - 1, s * 4 - 1), fill=255)
    r = im.copy()
    r.putalpha(Image.composite(im.getchannel('A'), Image.new('L', (s, s), 0), m.resize((s, s), Image.LANCZOS)))
    r.save(p / 'ic_launcher_round.png')
icon.resize((288, 288), Image.LANCZOS).save(res / 'drawable/splash.png')
print(f'generated {slug} -> {out} ({url})')
