"""Foto stok dan hapus latar tanpa browser (dipakai reel.py: stock, removebg).

Sumber (berurutan):
  - Pexels / Pixabay / Unsplash bila kunci API ada di env (PEXELS_API_KEY, PIXABAY_API_KEY, UNSPLASH_ACCESS_KEY)
    atau di ~/.config/reels-digimotion/keys.json ({"pexels": "...", "pixabay": "...", "unsplash": "..."}).
  - Openverse (tanpa kunci): hanya CC0 / domain publik (PDM), supaya tidak ada kewajiban atribusi.
Setiap kandidat dicatat (sumber, lisensi, pembuat) supaya bisa ditulis ke build/sources.txt saat dipakai.
"""
import json
import os
import re
import urllib.parse
import urllib.request

UA = 'reels-digimotion/2 (+https://github.com/digimonsta-ivo/skill-reels-digimotion-v2)'


def _get(url, headers=None, timeout=25):
    h = {'User-Agent': UA}
    h.update(headers or {})
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout).read()


def _keys():
    k = {}
    f = os.path.expanduser('~/.config/reels-digimotion/keys.json')
    if os.path.exists(f):
        try:
            k.update(json.load(open(f)))
        except Exception:
            pass
    for name, env in (('pexels', 'PEXELS_API_KEY'), ('pixabay', 'PIXABAY_API_KEY'), ('unsplash', 'UNSPLASH_ACCESS_KEY')):
        if os.environ.get(env):
            k[name] = os.environ[env]
    return k


def _pexels(q, n, key):
    d = json.loads(_get(f'https://api.pexels.com/v1/search?query={urllib.parse.quote(q)}&per_page={n}', {'Authorization': key}))
    return [dict(provider='Pexels', url=p['src']['large2x'], page=p['url'], creator=p.get('photographer', ''), license='Pexels License',
                 w=p['width'], h=p['height']) for p in d.get('photos', [])]


def _pixabay(q, n, key):
    d = json.loads(_get(f'https://pixabay.com/api/?key={key}&q={urllib.parse.quote(q)}&image_type=photo&per_page={max(3, n)}&safesearch=true'))
    return [dict(provider='Pixabay', url=p.get('largeImageURL') or p['webformatURL'], page=p['pageURL'], creator=p.get('user', ''),
                 license='Pixabay Content License', w=p.get('imageWidth', 0), h=p.get('imageHeight', 0)) for p in d.get('hits', [])]


def _unsplash(q, n, key):
    d = json.loads(_get(f'https://api.unsplash.com/search/photos?query={urllib.parse.quote(q)}&per_page={n}', {'Authorization': 'Client-ID ' + key}))
    out = []
    for p in d.get('results', []):
        if p.get('premium') or p.get('plus'):
            continue
        out.append(dict(provider='Unsplash', url=p['urls']['raw'] + '&w=1600&q=85&fm=jpg', page=p['links']['html'],
                        creator=p['user']['name'], license='Unsplash License', w=p['width'], h=p['height'],
                        track=p['links'].get('download_location')))
    return out


def _openverse(q, n):
    rs = []
    for page in (1, 2):                   # tanpa kunci: maks. 20 per halaman
        u = ('https://api.openverse.org/v1/images/?q=' + urllib.parse.quote(q) + '&license=cc0,pdm'
             f'&page_size=20&page={page}&mature=false')
        d = json.loads(_get(u))
        rs += d.get('results', [])
        if len(rs) >= n * 2 or (d.get('page_count') or 1) <= page:
            break
    out = []
    for r in rs:
        if (r.get('width') or 0) < 800 and (r.get('height') or 0) < 800:
            continue   # terlalu kecil untuk layar 1080 px
        lic = (r.get('license') or '').upper()
        lic = ('CC ' + lic + ' ' + (r.get('license_version') or '')).strip() if lic not in ('CC0', 'PDM') else lic
        out.append(dict(provider='Openverse/' + (r.get('source') or ''), url=r['url'], page=r.get('foreign_landing_url') or r['url'],
                        creator=r.get('creator') or '', license=lic, w=r.get('width'), h=r.get('height')))
    return out


API_SITES = ('pexels', 'pixabay', 'unsplash')


def search(q, n=12, sources=None):
    """sources: daftar penyedia yang dipilih user (pexels, pixabay, unsplash, openverse). None = semua yang bisa."""
    k, res, errs = _keys(), [], []
    want = set(sources or (*API_SITES, 'openverse'))
    for s_ in want - set(API_SITES) - {'openverse'}:
        errs.append(f'{s_}: tidak punya API publik; cari lewat browser bawaan atau minta user mengunduh dan mengunggah fotonya')
    for name, fn in (('pexels', _pexels), ('pixabay', _pixabay), ('unsplash', _unsplash)):
        if sources and name in want and not k.get(name):   # hanya bila penyedia diminta eksplisit
            errs.append(f'{name}: belum ada kunci API (gratis). Simpan di ~/.config/reels-digimotion/keys.json, mis. {{"{name}": "KUNCI"}}')
        if name in want and k.get(name) and len(res) < n:
            try:
                res += fn(q, n, k[name])
            except Exception as e:
                errs.append(f'{name}: {e}')
    words = q.split() if 'openverse' in want else []
    while len(res) < n and words:          # sedikit hasil: ulangi dengan kata kunci lebih umum (buang kata terakhir)
        try:
            seen = {r['url'] for r in res}
            res += [r for r in _openverse(' '.join(words), n) if r['url'] not in seen]
        except Exception as e:
            errs.append(f'openverse: {e}')
            break
        words = words[:-1] if len(words) > 2 else []
    return res[:n], errs


def fetch(proj, q, n=12, sources=None):
    """Unduh kandidat ke stock/<slug>/01.jpg..; buat sheet.jpg bernomor dan candidates.json. Kembalikan (folder, jumlah, error)."""
    from PIL import Image, ImageDraw
    slug = re.sub(r'[^a-z0-9]+', '-', q.lower()).strip('-')[:40] or 'stok'
    d = os.path.join(proj, 'stock', slug)
    os.makedirs(d, exist_ok=True)
    items, errs = search(q, n, sources)
    keep = []
    for it in items:
        f = os.path.join(d, f'{len(keep) + 1:02d}.jpg')
        try:
            open(f, 'wb').write(_get(it['url'], timeout=40))
            im = Image.open(f).convert('RGB')
            im.thumbnail((2000, 2000))
            im.save(f, quality=90)
            if it.get('track'):
                try:
                    _get(it['track'] + ('&' if '?' in it['track'] else '?') + 'client_id=' + _keys()['unsplash'])   # syarat API Unsplash
                except Exception:
                    pass
            it['file'] = os.path.relpath(f, proj)
            keep.append(it)
        except Exception as e:
            errs.append(f'unduh {it["url"][:60]}: {e}')
    json.dump(dict(query=q, items=keep), open(os.path.join(d, 'candidates.json'), 'w'), ensure_ascii=False, indent=1)
    if keep:
        c, W, H = 4, 300, 300
        sheet = Image.new('RGB', (c * W, -(-len(keep) // c) * (H + 26)), (24, 24, 24))
        dr = ImageDraw.Draw(sheet)
        for i, it in enumerate(keep):
            im = Image.open(os.path.join(proj, it['file'])).convert('RGB')
            im.thumbnail((W - 8, H - 8))
            x, y = (i % c) * W, (i // c) * (H + 26)
            sheet.paste(im, (x + (W - im.width) // 2, y + (H - im.height) // 2))
            dr.text((x + 6, y + H + 6), f'{i + 1:02d}  {it["license"]}  {im.width}x{im.height}', fill=(230, 230, 230))
        sheet.save(os.path.join(d, 'sheet.jpg'), quality=85)
    return d, len(keep), errs


def log_source(proj, src, dst):
    """Catat sumber foto yang dipakai ke build/sources.txt (dicari dari candidates.json di folder foto)."""
    cj = os.path.join(os.path.dirname(os.path.abspath(src)), 'candidates.json')
    line = f'{os.path.relpath(dst, proj)} <- {os.path.relpath(os.path.abspath(src), proj)}'
    if os.path.exists(cj):
        for it in json.load(open(cj))['items']:
            if os.path.abspath(os.path.join(proj, it['file'])) == os.path.abspath(src):
                line += f' | {it["provider"]} | {it["license"]} | {it["creator"]} | {it["page"]}'
    os.makedirs(os.path.join(proj, 'build'), exist_ok=True)
    with open(os.path.join(proj, 'build', 'sources.txt'), 'a') as f:
        f.write(line + '\n')


def removebg(src, dst):
    """Hapus latar di komputer sendiri (rembg, model isnet; diunduh sekali ~170 MB). Paksa CPU: CoreML bisa macet di Mac."""
    from PIL import Image
    from rembg import new_session, remove
    try:
        s = new_session('isnet-general-use', providers=['CPUExecutionProvider'])
    except TypeError:
        s = new_session('isnet-general-use')
    remove(Image.open(src).convert('RGB'), session=s).save(dst)
