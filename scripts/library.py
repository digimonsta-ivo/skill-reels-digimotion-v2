"""Pustaka adegan + brand: bundel, katalog, pemeriksaan, promote, update.
Dipakai oleh reel.py; tidak butuh venv (hanya pustaka standar Python)."""
import base64
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
ENGINE = os.path.join(SKILL, 'engine')
LIB = os.path.join(SKILL, 'scenes')                 # pustaka bersama (ikut git / GitHub)
LOCAL = os.path.join(SKILL, 'scenes-local')         # adegan hasil promote di komputer ini (tidak ikut git)
ENGINE_FILES = ['index.html', 'engine.js', 'base.css', 'player.js']


def die(msg):
    sys.exit('GAGAL: ' + msg)


# ------------------------------------------------------------------ warna
def _rgb(h):
    h = h.strip().lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(c):
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(x))) for x in c)


def mix(a, b, t):
    """t = porsi a (0-1)"""
    A, B = _rgb(a), _rgb(b)
    return _hex([A[i] * t + B[i] * (1 - t) for i in range(3)])


def lum(h):
    r, g, b = [x / 255 for x in _rgb(h)]
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def palette(B):
    C = B.get('colors', {})
    o = C.get('primary') or '#2f6bff'
    n = C.get('dark') or mix(o, '#000000', .18)
    sec = [x for x in (C.get('secondary') or []) if x.startswith('#')]
    soft = [x for x in (C.get('soft') or []) if x.startswith('#')]
    b = sec[0] if sec else mix(o, n, .55)
    s = sec[1] if len(sec) > 1 else mix(b, '#ffffff', .7)
    hi = C.get('highlight') or (soft[-1] if soft else mix(o, '#ffffff', .35))
    defaults = [mix(b, '#ffffff', .25), mix(s, '#ffffff', .3), mix(o, '#ffffff', .18), mix(o, '#ffffff', .45), hi]
    soft = (soft + defaults)[:5] if soft else defaults
    lb, g, p, po, y = soft[0], soft[1 % len(soft)], soft[2 % len(soft)], soft[3 % len(soft)], hi
    return dict(o=o, n=n, b=b, s=s, lb=lb, g=g, p=p, po=po, y=y)


# ------------------------------------------------------------------ logo
def text_logo(name, ink, accent, font_file, weight=800):
    """Lockup sementara (tanpa logo resmi): nama brand dengan Rethink Sans tertanam di SVG."""
    f64 = base64.b64encode(open(font_file, 'rb').read()).decode()
    w = max(300, int(len(name) * 36 + 90))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 110" width="{w}" height="110"><style>@font-face{{font-family:L;src:url(data:font/ttf;base64,{f64})}}</style>'
            f'<rect x="0" y="22" width="66" height="66" rx="20" fill="{accent}"/><text x="88" y="78" font-family="L" font-weight="{weight}" font-size="62" letter-spacing="-1.5" fill="{ink}">{name}</text></svg>')


def brand_assets(proj, B):
    """Path logo (relatif ke proyek) untuk light/color/dark; buat lockup teks bila tidak ada."""
    pal = palette(B)
    L = dict(B.get('logo') or {})
    d = os.path.join(proj, 'assets', 'brand')
    os.makedirs(d, exist_ok=True)
    font = font_path(proj, B)
    out = {}
    for key, ink, acc in (('light', '#ffffff', pal['y']), ('color', pal['n'], pal['o']), ('dark', pal['n'], pal['o'])):
        v = L.get(key) or (L.get('color') if key == 'dark' else None)
        if v and os.path.exists(os.path.join(proj, v)):
            out[key] = v
        else:
            f = os.path.join(d, f'logo_{key}_auto.svg')
            open(f, 'w').write(text_logo(B.get('short_name') or B.get('name', 'Brand'), ink, acc, os.path.join(proj, font), font_roles(B)['heading']['weight']))
            out[key] = os.path.relpath(f, proj)
    return out


DEF_FONT = 'Rethink Sans'
DEF_W = dict(heading=800, body=500)


def font_roles(B):
    """Normalisasi brand.json "font" menjadi dua peran: heading (judul, angka, tombol) dan body (isi).
    Bentuk yang diterima:
      "font": "Poppins"                                   -> keduanya Poppins
      "font": {"name": "Poppins", "file": "x.ttf"}        -> keduanya (format lama)
      "font": {"heading": "Bebas Neue", "body": {"name": "Inter", "weight": 400}}
    Tiap peran: name, file (TTF/OTF/WOFF2, variable atau satu ketebalan), files {"700": "a.ttf", ...},
    weight (heading 800, body 500), tracking (heading, em; default -.02)."""
    F = B.get('font') or {}
    if isinstance(F, str):
        F = dict(name=F)
    out = {}
    for r in ('heading', 'body'):
        v = F.get(r, F if not ('heading' in F or 'body' in F) else (F.get('heading') or F.get('body') or {}))
        if isinstance(v, str):
            v = dict(name=v)
        v = {k: x for k, x in dict(v).items() if k in ('name', 'file', 'files', 'weight', 'tracking')}
        v.setdefault('name', DEF_FONT)
        v['weight'] = int(v.get('weight') or DEF_W[r])
        out[r] = v
    return out


def _bundled(proj):
    dst = os.path.join(proj, 'assets', 'RethinkSans.ttf')
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(ENGINE, 'assets', 'RethinkSans.ttf'), dst)
    return 'assets/RethinkSans.ttf'


def google_font(proj, name, weights):
    """Unduh Google Font (lisensi OFL/Apache, bebas komersial) ke assets/fonts/. Hasil {berat: path} atau {} bila gagal.
    User-Agent polos membuat Google mengirim TTF utuh (bukan woff2 per subset)."""
    import urllib.request, urllib.parse
    slug = re.sub(r'\W+', '', name)
    d = os.path.join(proj, 'assets', 'fonts'); os.makedirs(d, exist_ok=True)
    got = {}
    for w in sorted(set(weights)):
        f = os.path.join(d, f'{slug}-{w}.ttf')
        if os.path.exists(f):
            got[w] = os.path.relpath(f, proj); continue
        q = urllib.parse.quote(name)
        for url in (f'https://fonts.googleapis.com/css2?family={q}:wght@{w}', f'https://fonts.googleapis.com/css2?family={q}' if w == max(weights) else None):
            if not url:
                continue
            try:
                css = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'reels-digimotion'}), timeout=20).read().decode()
                src = re.search(r'url\((https://[^)]+)\)', css).group(1)
                open(f, 'wb').write(urllib.request.urlopen(src, timeout=30).read())
                got[w] = os.path.relpath(f, proj); break
            except Exception:
                continue
    return got


def font_files(proj, B):
    """Per peran: daftar (path, rentang-berat CSS) yang siap ditulis jadi @font-face, plus nama yang akhirnya dipakai."""
    R = font_roles(B); res = {}
    for r, v in R.items():
        faces = []
        if v.get('files'):
            faces = [(f, f'{int(w)}') for w, f in v['files'].items() if os.path.exists(os.path.join(proj, f))]
        if not faces and v.get('file') and os.path.exists(os.path.join(proj, v['file'])):
            faces = [(v['file'], '100 900')]
        if not faces and v['name'].lower() != DEF_FONT.lower():
            ws = [v['weight']] if r == 'heading' else [v['weight'], min(900, v['weight'] + 200)]
            g = google_font(proj, v['name'], ws)
            faces = [(f, str(w)) for w, f in g.items()]
            if len(faces) == 1:
                faces = [(faces[0][0], '100 900')]
            if not faces:
                print(f'Peringatan: font "{v["name"]}" ({r}) tidak ditemukan sebagai file atau Google Font; pakai {DEF_FONT}.', file=sys.stderr)
        used = v['name'] if faces else DEF_FONT
        if not faces:
            faces = [(_bundled(proj), '100 900')]
        res[r] = dict(faces=faces, name=used, weight=v['weight'], tracking=v.get('tracking'))
    return res


def font_path(proj, B):
    """File font untuk lockup logo teks: font headline."""
    return font_files(proj, B)['heading']['faces'][-1][0]


def font_css(FF):
    """RH = font headline, RS = font isi (nama RS dipertahankan supaya adegan lama tetap jalan)."""
    css = ''
    for fam, r in (('RH', 'heading'), ('RS', 'body')):
        for f, w in FF[r]['faces']:
            css += f'@font-face{{font-family:{fam};src:url(../{f});font-weight:{w}}}\n'
    tr = FF['heading']['tracking']
    css += (f':root{{--fh:RH,RS,sans-serif;--fb:RS,sans-serif;--wh:{FF["heading"]["weight"]};--wb:{FF["body"]["weight"]}'
            + (f';--th:{tr}em' if tr is not None else '') + '}\n')
    return css


HEAVY = re.compile(r'font-weight:\s*(700|800|900)\b')
MED = re.compile(r'font-weight:\s*500\b')


def font_roles_css(txt):
    """Adegan cukup menulis berat biasa: 700-900 = font headline, 500 = font isi. Diterjemahkan saat bundle."""
    return MED.sub('font-weight:var(--wb)', HEAVY.sub('font-family:var(--fh);font-weight:var(--wh)', txt))


def blobs(kind, c1, c2, pal, acc, strength=1.0):
    """Mesh gradient berlapis (gaya SAMA): 4-5 cahaya besar berwarna kontras yang bergerak pelan.
    kind: dark | light | bright | cover. strength: 1 = kaya (default), .6 = lembut, 0 = datar."""
    o, n, b, s, y = pal['o'], pal['n'], pal['b'], pal['s'], pal['y']
    lb, g, p, po = pal['lb'], pal['g'], pal['p'], pal['po']
    R = {
        'dark': [[1000, 1900, 1100, b, .75], [0, 1500, 800, b if lum(b) < .35 else s, .45], [900, 200, 700, mix(c1, b, .55), .8], [60, 260, 560, o, .32], [540, 1000, 480, s, .14]],
        'light': [[980, 200, 800, g], [0, 900, 700, mix(s, '#ffffff', .55)], [1000, 1800, 900, y, .9], [60, 1750, 600, p, .7], [540, 1100, 520, lb, .5]],
        'bright': [[1000, 1750, 1000, po, .85], [60, 100, 700, mix(o, '#000000', .78), .8], [100, 1900, 650, b, .55], [1000, 200, 620, mix(o, '#ffffff', .75), .6], [500, 1000, 460, y, .18]],
        'cover': [[1050, 1850, 600, po], [40, 1850, 900, b], [420, 1900, 520, mix(s, '#ffffff', .6), .9], [0, 60, 700, mix(o, '#000000', .8), .7], [1000, 100, 700, mix(o, '#ffffff', .82)]],
    }[kind]
    return [[x, yy, r, c, round((a[0] if a else 1) * strength, 3)] for x, yy, r, c, *a in R]


def themes(B, pal, logos):
    o, n, b, s, y = pal['o'], pal['n'], pal['b'], pal['s'], pal['y']
    dark_ink_on_o = lum(o) > .45
    st = {'rich': 1.0, 'soft': .6, 'flat': 0}.get(B.get('background', 'rich'), 1.0)
    base = {
        'dark': dict(bg=[n, n], ink='#ffffff', accent=y if lum(y) > .3 else mix(o, '#ffffff', .6), logo='light', kind='dark'),
        'light': dict(bg=[mix(pal['lb'], '#ffffff', .55), mix(pal['g'], '#ffffff', .4), mix(y, '#ffffff', .35)], ink=n, accent=o, logo='color', kind='light'),
        'bright': dict(bg=[o, mix(o, '#ffffff', .85)], ink=n if dark_ink_on_o else '#ffffff', accent=n if dark_ink_on_o else (y if lum(y) > .5 else '#ffffff'), logo='dark' if dark_ink_on_o else 'light', kind='bright'),
    }
    base['cover'] = dict(base['bright'], bg=[mix(o, '#ff0000', .93), o, mix(o, '#ffffff', .78)], logo=None, kind='cover')
    user = B.get('themes') or {}
    T = {}
    for k, v in list(base.items()) + list(user.items()):
        v = dict(v)
        bg = v.get('bg') or [n, n]
        stops = bg if len(bg) > 1 else bg * 2
        kind = v.get('kind') or ('light' if lum(stops[0]) > .5 else 'dark')
        acc = v.get('accent', o)
        bl = v.get('blobs') or blobs(kind, stops[0], stops[-1], pal, acc, st)
        grad = f'linear-gradient(170deg,{stops[0]},{stops[1]})' if len(stops) == 2 else 'linear-gradient(170deg,' + ','.join(f'{c} {round(i * 100 / (len(stops) - 1))}%' for i, c in enumerate(stops)) + ')'
        lg = v.get('logo', 'light')
        T[k] = dict(ink=v.get('ink', '#ffffff'), acc=acc, logo=logos.get(lg) if lg else None, kind=kind, bg=[grad, bl])
    return T


def motif_cfg(proj, B):
    """Motif latar: "squares" (kotak membulat berputar, default), "logo" (elemen/simbol logo brand), "none".
    brand.json: "motif": "squares" | "logo" | "none" (true/false juga diterima), "motif_image" (simbol/elemen logo,
    PNG transparan atau SVG; default logo.mark), "motif_spin" (putar pelan; default false karena banyak guideline
    melarang logo diputar), "motif_opacity" (default .05 gelap / .035 terang; jangan lebih dari .1 agar tidak mengganggu),
    "motif_layout": "auto" (bergantian per adegan) | "flock" | "giant" | "echo" | "pattern" | "trio",
    "motif_mask": "alpha" (bentuk dari transparansi PNG/SVG) | "luminance" (bagian terang saja; untuk simbol putih di dalam kotak berwarna)."""
    m = B.get('motif', 'squares')
    if m is True:
        m = 'squares'
    if m is False or m == 'none' or B.get('background', 'rich') == 'flat':
        return dict(type='none')
    if m == 'logo':
        img = B.get('motif_image') or (B.get('logo') or {}).get('mark')
        if img and os.path.exists(os.path.join(proj, img)):
            ext = os.path.splitext(img)[1].lower().lstrip('.')
            mime = {'svg': 'image/svg+xml', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'webp': 'image/webp'}.get(ext, 'image/png')
            # ditanam sebagai data URI: mask CSS butuh sumber satu origin, dan render membuka halaman lewat file://
            uri = f'data:{mime};base64,' + base64.b64encode(open(os.path.join(proj, img), 'rb').read()).decode()
            return dict(type='logo', image=uri, spin=bool(B.get('motif_spin')), opacity=B.get('motif_opacity'), layout=B.get('motif_layout', 'auto'), mask=B.get('motif_mask', 'alpha'))
        print('PERINGATAN: motif "logo" butuh "motif_image" atau logo.mark (simbol logo, PNG transparan/SVG); memakai motif kotak.')
    return dict(type='squares')


# ------------------------------------------------------------------ bundel
def copy_fonts(B, bdir, proj, rel):
    """Salin file font brand (format lama, per peran, atau files per berat) ke proyek; path di B ikut diganti."""
    F = B.get('font')
    if not isinstance(F, dict):
        return
    def cp(f):
        if f and os.path.exists(os.path.join(bdir, f)):
            os.makedirs(os.path.join(proj, rel), exist_ok=True)
            shutil.copy(os.path.join(bdir, f), os.path.join(proj, rel, os.path.basename(f)))
            return rel + '/' + os.path.basename(f)
        return None
    for v in [F] + [F[r] for r in ('heading', 'body') if isinstance(F.get(r), dict)]:
        if v.get('file'):
            v['file'] = cp(v['file'])
        if isinstance(v.get('files'), dict):
            v['files'] = {w: x for w, x in ((w, cp(f)) for w, f in v['files'].items()) if x}


def scene_dirs(proj=None):
    """Pustaka skill, lalu adegan proyek (scenes/<nama>/) yang menimpa nama sama."""
    D = {}
    for root in (LIB, LOCAL):
        for d in sorted(glob.glob(os.path.join(root, '*', 'scene.js'))):
            D.setdefault(os.path.basename(os.path.dirname(d)), os.path.dirname(d))
    if proj:
        for d in sorted(glob.glob(os.path.join(proj, 'scenes', '*', 'scene.js'))):
            D[os.path.basename(os.path.dirname(d))] = os.path.dirname(d)
    return D


def bundle(proj):
    bf = os.path.join(proj, 'brand.json')
    if not os.path.exists(bf):
        die('brand.json tidak ada di proyek. Buat dengan "new FOLDER --brand path/brand.json".')
    B = json.load(open(bf))
    for f in ENGINE_FILES:
        shutil.copy(os.path.join(ENGINE, f), os.path.join(proj, f))
    os.makedirs(os.path.join(proj, 'build'), exist_ok=True)
    pal = palette(B)
    FF = font_files(proj, B)
    logos = brand_assets(proj, B)
    css = font_css(FF) + ':root{' + ';'.join(f'--{k}:{v}' for k, v in pal.items()) + '}\n'
    if B.get('logo_width'):
        css += f':root{{--logo-w:{int(B["logo_width"])}px}}\n'
    open(os.path.join(proj, 'build', 'brand.css'), 'w').write(css)
    BR = dict(name=B.get('name', ''), fonts=dict(heading=FF['heading']['name'], body=FF['body']['name'], wh=FF['heading']['weight'], wb=FF['body']['weight']), motif=motif_cfg(proj, B), grain=B.get('grain', True) is not False, logo=logos, themes=themes(B, pal, logos), palette=pal)
    open(os.path.join(proj, 'build', 'brand.js'), 'w').write('window.BRAND=' + json.dumps(BR, ensure_ascii=False) + ';')
    D = scene_dirs(proj)
    js = [open(os.path.join(LIB, '_core.js')).read()]
    cs = []
    for name, d in D.items():
        js.append(open(os.path.join(d, 'scene.js')).read())
        if os.path.exists(os.path.join(d, 'scene.css')):
            cs.append(open(os.path.join(d, 'scene.css')).read())
    open(os.path.join(proj, 'build', 'scenes.js'), 'w').write(font_roles_css('\n'.join(js)))
    open(os.path.join(proj, 'build', 'scenes.css'), 'w').write(font_roles_css('\n'.join(cs)))
    local = [n for n, d in D.items() if d.startswith(os.path.join(proj, 'scenes'))]
    return dict(scenes=len(D), local=local)


# ------------------------------------------------------------------ katalog
def catalog():
    """CATALOG.md (pustaka bersama, deterministik supaya git pull tidak bentrok) + scenes-local/CATALOG.local.md."""
    loc = []
    if os.path.isdir(LOCAL):
        loc = sorted(os.path.basename(os.path.dirname(d)) for d in glob.glob(os.path.join(LOCAL, '*', 'scene.js')))
        open(os.path.join(LOCAL, 'CATALOG.local.md'), 'w').write('# Adegan lokal (belum di pustaka bersama)\n\n' + '\n'.join(
            f"- `{n}`: {json.load(open(os.path.join(LOCAL, n, 'meta.json'))).get('use', '')}" for n in loc) + '\n')
    rows, data = [], []
    for name in sorted(os.path.basename(os.path.dirname(d)) for d in glob.glob(os.path.join(LIB, '*', 'scene.js'))):
        m = json.load(open(os.path.join(LIB, name, 'meta.json')))
        data.append(m)
        rows.append(f"| `{name}` | {m.get('title', '')} | {m.get('use', '')} | {m.get('variants', '-')} | {m.get('theme_hint', '')} | {m.get('origin', '')} |")
    md = ('# Katalog adegan\n\nDibuat otomatis oleh `reel.py catalog` dari `scenes/*/meta.json`. Jangan diedit manual.\n\n'
          f'Total: **{len(data)} adegan**.\n\n| Tipe | Nama | Kapan dipakai | Varian | Tema saran | Asal |\n|---|---|---|---|---|---|\n' + '\n'.join(rows) +
          '\n\nIsian tiap tipe: lihat `fields` dan contoh `sample` di `scenes/<tipe>/meta.json`.\n')
    open(os.path.join(LIB, 'CATALOG.md'), 'w').write(md)
    json.dump([dict(name=m['name'], title=m.get('title'), use=m.get('use'), fields=m.get('fields'), variants=m.get('variants'), theme_hint=m.get('theme_hint')) for m in data],
              open(os.path.join(LIB, 'catalog.json'), 'w'), ensure_ascii=False, indent=1)
    return len(data) + len(loc)


# ------------------------------------------------------------------ pemeriksaan
ALLOWED_HEX = {'#fff', '#ffffff', '#000', '#000000', '#ffb13d'}
FORBIDDEN = [r'\bfetch\s*\(', r'XMLHttpRequest', r'\beval\s*\(', r'new\s+Function', r'\bimport\s*\(', r'<script', r'document\.cookie', r'localStorage', r'sessionStorage',
             r'Math\.random', r'Date\.now', r'new Date', r'setTimeout', r'setInterval', r'https?://', r'WebSocket', r'navigator\.', r'window\.open', r'postMessage', r'\batob\s*\(', r'\\x[0-9a-f]{2}']


def check(d):
    """Daftar masalah (kosong = lolos)."""
    P = []
    name = os.path.basename(os.path.normpath(d))
    if not re.fullmatch(r'[a-z][a-z0-9]{1,23}', name):
        P.append(f'nama folder "{name}" harus huruf kecil/angka, 2-24 karakter, diawali huruf')
    files = os.listdir(d)
    for f in files:
        if f not in ('scene.js', 'scene.css', 'meta.json', 'preview.png'):
            P.append(f'file "{f}" tidak boleh ada (hanya scene.js, scene.css, meta.json); gambar/logo klien jangan ikut')
    js = open(os.path.join(d, 'scene.js')).read() if 'scene.js' in files else ''
    cs = open(os.path.join(d, 'scene.css')).read() if 'scene.css' in files else ''
    if not js:
        P.append('scene.js tidak ada')
    if f'Object.assign(SCENES' not in js or not re.search(rf'\b{name}\s*\(c,', js):
        P.append(f'scene.js harus berisi Object.assign(SCENES, {{ {name}(c, {{at, T}}) {{...}} }})')
    for pat in FORBIDDEN:
        if re.search(pat, js + cs, re.I):
            P.append(f'pola terlarang: {pat} (adegan harus fungsi waktu murni, tanpa jaringan/penyimpanan/acak)')
    for h in set(x.lower() for x in re.findall(r'#[0-9a-fA-F]{3,6}\b', js + cs)):
        if h not in ALLOWED_HEX:
            P.append(f'warna langsung {h}: pakai var(--o/--n/--b/--s/--lb/--g/--p/--po/--y/--t1..t4/--mut/--ink/--acc)')
    if len(js) + len(cs) > 24000:
        P.append('adegan terlalu besar (>24 KB); pecah atau sederhanakan')
    try:
        m = json.load(open(os.path.join(d, 'meta.json')))
        for k in ('name', 'title', 'use', 'fields', 'sample'):
            if not m.get(k):
                P.append(f'meta.json: "{k}" wajib diisi')
        if m.get('name') != name:
            P.append('meta.json: "name" harus sama dengan nama folder')
        s = json.dumps(m.get('sample', {}))
        if re.search(r'"(at|start|[a-zA-Z]+At)":\s*"(?!@)', s):
            P.append('meta.json sample: semua cue memakai format "@detik" (mis. "@1.2"), bukan kata VO')
        imgs = re.findall(r'"([^"]+\.(?:png|jpe?g|webp|svg))"', s)
        bad = [i for i in imgs if not i.startswith('sample/')]
        if bad:
            P.append(f'meta.json sample: gambar hanya dari sample/ (ditemukan {bad})')
    except FileNotFoundError:
        P.append('meta.json tidak ada')
    except json.JSONDecodeError as e:
        P.append(f'meta.json tidak valid: {e}')
    return P


# ------------------------------------------------------------------ galeri
def gallery(proj, brand=None, only=None, D=5.0):
    """Proyek uji: semua (atau sebagian) adegan pustaka dengan isian contoh, tanpa VO."""
    os.makedirs(os.path.join(proj, 'build'), exist_ok=True)
    src = brand or os.path.join(SKILL, 'assets', 'brand.default.json')
    bdir = os.path.dirname(os.path.abspath(src))
    B = json.load(open(src))
    mi = B.get('motif_image')
    if mi and os.path.exists(os.path.join(bdir, mi)):
        os.makedirs(os.path.join(proj, 'assets', 'brand'), exist_ok=True)
        shutil.copy(os.path.join(bdir, mi), os.path.join(proj, 'assets', 'brand', os.path.basename(mi)))
        B['motif_image'] = 'assets/brand/' + os.path.basename(mi)
    for k in ('light', 'color', 'dark', 'mark'):   # salin logo brand ke proyek
        v = (B.get('logo') or {}).get(k)
        if v and os.path.exists(os.path.join(bdir, v)):
            dst = os.path.join('assets', 'brand', os.path.basename(v))
            os.makedirs(os.path.join(proj, 'assets', 'brand'), exist_ok=True)
            shutil.copy(os.path.join(bdir, v), os.path.join(proj, dst))
            B['logo'][k] = dst
    copy_fonts(B, bdir, proj, 'assets/brand')
    json.dump(B, open(os.path.join(proj, 'brand.json'), 'w'), ensure_ascii=False, indent=1)
    shutil.copytree(os.path.join(ENGINE, 'sample'), os.path.join(proj, 'sample'), dirs_exist_ok=True)
    info = bundle(proj)
    names = [n for n in scene_dirs(proj) if not only or n in only]
    names = [n for n in names if n != 'end'] + (['end'] if 'end' in names else [])
    sc = []
    for i, n in enumerate(names):
        d = scene_dirs(proj)[n]
        m = json.load(open(os.path.join(d, 'meta.json')))
        th = m.get('theme_hint', 'dark')
        s = dict(m['sample'], type=n, name=n, theme=th if th in themes(B, palette(B), {}) else 'dark')
        if i:
            s['start'] = round(i * D, 2)
        sc.append(s)
    total = round(len(sc) * D + 1, 2)
    R = dict(title='Galeri adegan', scenes=sc)
    TL = dict(tempo=1, lead=0, gaps=[], words=[], total=total, end_bar=0, vo_end=total)
    open(os.path.join(proj, 'build', 'reel.js'), 'w').write('window.REEL=' + json.dumps(R, ensure_ascii=False) + ';\nwindow.TL=' + json.dumps(TL) + ';')
    json.dump(TL, open(os.path.join(proj, 'build', 'timeline.json'), 'w'))
    json.dump(R, open(os.path.join(proj, 'reel.json'), 'w'), ensure_ascii=False, indent=1)
    return names, D


# ------------------------------------------------------------------ promote / update
def repo_cfg():
    f = os.path.join(SKILL, 'repo.json')
    return json.load(open(f)) if os.path.exists(f) else {}


def promote(proj, name, share=False, yes=False):
    src = os.path.join(proj, 'scenes', name)
    if not os.path.exists(os.path.join(src, 'scene.js')):
        die(f'adegan khusus "{name}" tidak ada di {proj}/scenes/{name}/')
    P = check(src)
    if P:
        die('adegan belum siap masuk pustaka:\n- ' + '\n- '.join(P))
    dst = os.path.join(LOCAL, name)
    if os.path.exists(os.path.join(LIB, name)):
        die(f'nama "{name}" sudah dipakai di pustaka bersama. Ganti nama folder + nama fungsi + meta.json (mis. "{name}2"), atau jadikan varian adegan yang ada.')
    if os.path.exists(dst):
        same = all(os.path.exists(os.path.join(dst, f)) and open(os.path.join(dst, f)).read() == open(os.path.join(src, f)).read() for f in ('scene.js', 'scene.css', 'meta.json') if os.path.exists(os.path.join(src, f)))
        if not same:
            die(f'nama "{name}" sudah dipakai di pustaka. Ganti nama folder + nama fungsi + meta.json (mis. "{name}2"), atau jadikan varian adegan yang ada.')
    else:
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns('preview.png'))
        n = catalog()
        print(f'Masuk pustaka lokal: scenes-local/{name} (total {n} adegan). Dipakai di semua proyek di komputer ini.')
    if not share:
        return
    cfg = repo_cfg()
    repo = cfg.get('repo')
    if not repo:
        die('repo.json belum berisi {"repo": "pemilik/nama-repo"}; adegan hanya masuk pustaka lokal.')
    files = [os.path.join('scenes', name, f) for f in sorted(os.listdir(dst))]
    print(f'Akan dikirim sebagai Pull Request ke {repo}:\n  ' + '\n  '.join(files) + '\nIsi: kode adegan + contoh umum (tanpa gambar/teks klien).')
    if not yes:
        die('belum dikirim. Tanyakan persetujuan user dulu, lalu ulangi dengan --yes.')
    if not shutil.which('gh'):
        die('GitHub CLI (gh) belum terpasang: brew install gh, lalu gh auth login.')
    if subprocess.run(['gh', 'auth', 'status'], capture_output=True).returncode:
        die('gh belum login. Jalankan: gh auth login')
    tmp = tempfile.mkdtemp(prefix='scene-pr-')
    run = lambda *a, **k: subprocess.run(list(a), check=True, cwd=k.get('cwd', tmp), capture_output=True, text=True).stdout.strip()
    run('gh', 'repo', 'fork', repo, '--clone', '--default-branch-only', '--', '--depth', '1', 'r')
    w = os.path.join(tmp, 'r')
    br = f'scene/{name}'
    run('git', 'checkout', '-b', br, cwd=w)
    shutil.copytree(dst, os.path.join(w, 'scenes', name), dirs_exist_ok=True)
    run('git', 'add', os.path.join('scenes', name), cwd=w)
    m = json.load(open(os.path.join(dst, 'meta.json')))
    run('git', 'commit', '-m', f'Adegan baru: {name} - {m.get("title", "")}', cwd=w)
    run('git', 'push', '-u', 'origin', br, cwd=w)
    body = f"Adegan baru **{name}**: {m.get('use', '')}\n\nIsian: `{m.get('fields', '')}`\nVarian: {m.get('variants', '-')}\n\nDikirim lewat `reel.py promote --share`. Pemeriksaan otomatis + pratinjau berjalan di GitHub Actions."
    url = run('gh', 'pr', 'create', '--repo', repo, '--title', f'Adegan baru: {name}', '--body', body, cwd=w)
    print('Pull Request dibuat:', url)


def update(quiet=False):
    before = set(scene_dirs())
    if not os.path.isdir(os.path.join(SKILL, '.git')):
        if not quiet:
            print('Skill ini bukan hasil git clone, jadi tidak bisa update otomatis. Pasang ulang dengan:\n  git clone https://github.com/digimonsta-ivo/skill-reels-digimotion-v2 ~/.claude/skills/skill-reels-digimotion')
        return []
    r = subprocess.run(['git', '-C', SKILL, 'pull', '--ff-only', '-q'], capture_output=True, text=True, timeout=60)
    if r.returncode:
        print('Update dilewati (offline atau ada perubahan lokal):', (r.stderr or r.stdout).strip()[:200])
        return []
    new = sorted(set(scene_dirs()) - before)
    for n in list(os.listdir(LOCAL)) if os.path.isdir(LOCAL) else []:      # adegan lokal yang sudah di-merge ke pustaka bersama
        if os.path.exists(os.path.join(LIB, n, 'scene.js')):
            shutil.rmtree(os.path.join(LOCAL, n))
            print(f'  {n}: sudah ada di pustaka bersama, salinan lokal dihapus.')
    catalog()
    print(f'Pustaka: {len(scene_dirs())} adegan' + (f'; baru: {", ".join(new)}' if new else '; tidak ada adegan baru.'))
    return new
