#!/usr/bin/env python3
"""Reels Digimotion CLI (skill-reels-digimotion). Jalankan dari folder proyek (atau --dir FOLDER).

  setup                      pasang venv (sekali per komputer)
  new FOLDER --brand B.json  buat proyek baru untuk brand (logo/font ikut disalin)
  bundle                     tulis build/brand.* + build/scenes.* dari brand.json + pustaka (otomatis saat build)
  gallery FOLDER [--brand B] [--only a,b]   proyek uji: adegan pustaka dengan isian contoh -> sheet
  catalog                    perbarui scenes/CATALOG.md dari meta.json
  check PATH                 periksa adegan (folder scenes/<nama>) sebelum masuk pustaka
  promote NAMA [--share --yes]  adegan khusus proyek -> pustaka lokal; --share = Pull Request ke repo bersama
  update                     ambil adegan terbaru dari GitHub (git pull) dan perbarui katalog
  draft                      VO draft gratis (edge-tts; reel.json "voice": "ardi" | "gadis") dari vo.txt, hanya untuk cek timing
  words VO.mp3 [--timings J] hitung waktu tiap kata (timings ElevenLabs, atau whisper bila tanpa --timings)
  stock "kata kunci" [--n 12] [--source pexels,pixabay,unsplash,openverse]  cari & unduh foto stok berlisensi komersial -> stock/<kata>/01.jpg.. + sheet.jpg (tanpa browser)
  removebg IN OUT            hapus latar foto di komputer sendiri lalu rapikan (--kind person|icon); sumber dicatat ke build/sources.txt
  cutout IN OUT              rapikan key visual transparan (--kind person|icon)
  build                      retime VO + musik + efek suara -> build/audio.*, siap preview
  launch                     tambah server preview ke .claude/launch.json
  stills 1.5,8,21            render beberapa frame -> build/stills/
  sheet                      lembar kontak semua adegan -> build/sheet.png
  render                     video final 1080x1920 (pilihan: --workers 4)
  mux                        pasang ulang audio saja, tanpa render gambar
  qa                         cek durasi, warna, loudness, transkrip file final
"""
import argparse
import asyncio
import json
import math
import os
import re
import shutil
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
VENV = os.path.expanduser('~/.cache/skill-reels-digimotion/venv')
if not os.path.exists(VENV) and os.path.exists(os.path.expanduser('~/.cache/skill-samaalliance-reels/venv/bin/python')):
    VENV = os.path.expanduser('~/.cache/skill-samaalliance-reels/venv')   # pakai ulang venv lama bila sudah ada
DEPS = ['numpy', 'pillow', 'playwright', 'edge-tts', 'faster-whisper', 'rembg', 'onnxruntime']
FPS, SR = 30, 48000
sys.path.insert(0, HERE)
import library as LIBR


def die(msg):
    sys.exit('GAGAL: ' + msg)


def sh(cmd, **k):
    return subprocess.run(cmd, check=True, **k)


def P(*a):
    return os.path.join(PROJ, *a)


def reel():
    try:
        return json.load(open(P('reel.json')))
    except FileNotFoundError:
        die(f'reel.json tidak ada di {PROJ}. Jalankan dari folder proyek atau pakai --dir.')
    except json.JSONDecodeError as e:
        die(f'reel.json tidak valid: {e}')


# ---------------------------------------------------------------- setup / new
def setup():
    for b in ('ffmpeg', 'ffprobe', 'node'):
        if not shutil.which(b):
            die(f'{b} belum terpasang (brew install {"ffmpeg" if b.startswith("ff") else b}).')
    if not os.path.exists(os.path.join(VENV, 'bin/python')):
        sh([sys.executable, '-m', 'venv', VENV])
    sh([os.path.join(VENV, 'bin/python'), '-m', 'pip', '-q', 'install', *DEPS])
    chrome = '/Applications/Google Chrome.app'
    if not (sys.platform == 'darwin' and os.path.exists(chrome)):   # tanpa Chrome (atau di Linux): pakai Chromium dari Playwright
        sh([os.path.join(VENV, 'bin/python'), '-m', 'playwright', 'install', 'chromium'])
    print('Siap. venv:', VENV)


def new(folder, brand):
    dst = os.path.abspath(folder)
    if os.path.exists(dst) and os.listdir(dst):
        die(f'{dst} sudah ada isinya; pakai nama folder lain.')
    if not brand or not os.path.exists(brand):
        die('sebutkan brand.json: new FOLDER --brand path/brand.json (lihat assets/brand.example.json).')
    os.makedirs(os.path.join(dst, 'build'), exist_ok=True)
    os.makedirs(os.path.join(dst, 'scenes'), exist_ok=True)
    os.makedirs(os.path.join(dst, 'assets', 'brand'), exist_ok=True)
    bdir = os.path.dirname(os.path.abspath(brand))
    B = json.load(open(brand))
    for k, v in list((B.get('logo') or {}).items()):
        if k in ('light', 'color', 'dark', 'mark') and v and os.path.exists(os.path.join(bdir, v)):
            shutil.copy(os.path.join(bdir, v), os.path.join(dst, 'assets', 'brand', os.path.basename(v)))
            B['logo'][k] = 'assets/brand/' + os.path.basename(v)
    mi = B.get('motif_image')
    if mi and os.path.exists(os.path.join(bdir, mi)):
        shutil.copy(os.path.join(bdir, mi), os.path.join(dst, 'assets', 'brand', os.path.basename(mi)))
        B['motif_image'] = 'assets/brand/' + os.path.basename(mi)
    LIBR.copy_fonts(B, bdir, dst, 'assets/brand')
    json.dump(B, open(os.path.join(dst, 'brand.json'), 'w'), ensure_ascii=False, indent=1)
    open(os.path.join(dst, 'vo.txt'), 'w').write('Tulis naskah VO di sini, persis seperti yang diucapkan.\n')
    end = dict(type='end', name='Penutup', theme='cover', start='Tulis', lines=['Ajakan', '*di sini.*'], cta=(B.get('cta') or {}).get('text', 'Hubungi kami'), ctaAt='Tulis', url=(B.get('cta') or {}).get('url', ''), urlAt='Tulis')
    json.dump(dict(title=B.get('name', ''), output=re.sub(r'\W+', '_', B.get('name', 'Brand')) + '_9x16.mp4', tempo='auto', lead=.4, music=dict(bpm=(B.get('music') or {}).get('bpm', 104), key=0),
                   scenes=[end]), open(os.path.join(dst, 'reel.json'), 'w'), ensure_ascii=False, indent=1)
    LIBR.bundle(dst)
    print('Proyek dibuat:', dst, '\nKatalog adegan:', os.path.join(SKILL, 'scenes', 'CATALOG.md'))


# ---------------------------------------------------------------- kata
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if c.isalnum() or c in ' -\t\n')
    return [w for w in re.split(r'[\s-]+', s) if w]


def script_tokens():
    txt = re.sub(r'\[[^\]]*\]', ' ', open(P('vo.txt'), encoding='utf8').read())
    return [w for w in txt.split() if norm(w)]


def align(toks, raw):
    """Pasangkan kata naskah dengan kata terukur; yang tak cocok (angka, salah dengar) diinterpolasi."""
    import difflib
    a = [norm(w)[0] for w in toks]
    b = [(norm(r['w']) or ['?'])[0] for r in raw]
    res = [None] * len(toks)
    for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(m.size):
            res[m.a + k] = (raw[m.b + k]['s'], raw[m.b + k]['e'])
    hit = sum(r is not None for r in res)
    i = 0
    while i < len(res):
        if res[i] is None:
            j = i
            while j < len(res) and res[j] is None:
                j += 1
            s = res[i - 1][1] if i else raw[0]['s']
            e = res[j][0] if j < len(res) else raw[-1]['e']
            d = max(e - s, .05 * (j - i)) / (j - i)
            for k in range(i, j):
                res[k] = (s + (k - i) * d, s + (k - i + 1) * d)
            i = j
        i += 1
    return [dict(w=w, s=round(s, 3), e=round(max(e, s + .02), 3)) for w, (s, e) in zip(toks, res)], hit


def words(mp3, timings=None, is_draft=False):
    os.makedirs(P('build'), exist_ok=True)
    dst = P('assets/vo' + os.path.splitext(mp3)[1])
    src = os.path.abspath(mp3)
    if src != dst:
        shutil.copy(src, dst)
    if timings:
        d = json.load(open(timings))
        d = d.get('wordTimings', d) if isinstance(d, dict) else d
        raw = [dict(w=x.get('text', x.get('w')), s=x.get('startSeconds', x.get('s')), e=x.get('endSeconds', x.get('e'))) for x in d]
    else:
        raw = whisper(dst)
    toks = script_tokens()
    out, hit = align(toks, raw)
    json.dump(dict(vo=os.path.basename(dst), words=out, draft=is_draft), open(P('build/words.json'), 'w'), ensure_ascii=False)
    print(f'{len(out)} kata naskah, {hit} cocok dengan suara ({hit / len(out):.0%}).')
    if hit / len(out) < .85:
        print('PERINGATAN: banyak kata tidak cocok. Pastikan vo.txt persis sama dengan yang diucapkan.')


def whisper(path):
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(path, language='id', word_timestamps=True, initial_prompt=(json.load(open(P('brand.json'))).get('name', '') if os.path.exists(P('brand.json')) else '') + ', brand, website, Instagram.')
    return [dict(w=w.word.strip(), s=float(w.start), e=float(w.end)) for s in segs for w in s.words]


def draft():
    import edge_tts

    async def go():
        c = edge_tts.Communicate(' '.join(script_tokens()), {'gadis': 'id-ID-GadisNeural'}.get(str(json.load(open(P('reel.json'))).get('voice', 'ardi')).lower(), 'id-ID-ArdiNeural'), rate='+4%', boundary='WordBoundary')
        au, ws = bytearray(), []
        async for ch in c.stream():
            if ch['type'] == 'audio':
                au += ch['data']
            elif ch['type'] == 'WordBoundary':
                ws.append(dict(w=ch['text'], s=ch['offset'] / 1e7, e=(ch['offset'] + ch['duration']) / 1e7))
        return bytes(au), ws
    au, ws = asyncio.run(go())
    os.makedirs(P('build'), exist_ok=True)
    open(P('build/draft.mp3'), 'wb').write(au)
    json.dump(ws, open(P('build/draft_words.json'), 'w'))
    words(P('build/draft.mp3'), P('build/draft_words.json'), True)
    print('VO DRAFT (robotik) - hanya untuk cek timing. Ganti dengan VO final sebelum render.')


# ---------------------------------------------------------------- audio
def ffloat(path, ch=1, af='anull'):
    import numpy as np
    r = sh(['ffmpeg', '-v', 'error', '-i', path, '-af', af, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, ch).astype(float)


def find(ws, phrase, frm=0):
    flat = [(x, i) for i, w in enumerate(ws) for x in norm(w['w'])]
    q = norm(re.sub(r'(#\d+)?([+-]\d*\.?\d+)?$', '', phrase.strip()))
    for k in range(len(flat) - len(q) + 1):
        if flat[k][1] >= frm and [f[0] for f in flat[k:k + len(q)]] == q:
            return flat[k][1]
    return -1


def retime(R):
    import numpy as np
    if not os.path.exists(P('build/words.json')):
        die('belum ada VO. Jalankan "words VO.mp3" (final) atau "draft" (cek timing).')
    W = json.load(open(P('build/words.json')))
    ws = W['words']
    tempo, lead = R.get('tempo', 'auto'), R.get('lead', .4)
    rate = len(ws) / max(1, ws[-1]['e'] - ws[0]['s'])
    if tempo == 'auto':      # target sekitar 2 kata/detik; rentang sempit supaya suara tetap alami
        tempo = round(min(1.06, max(.95, 1 + (2.02 - rate) * .19)), 3)
    slow = rate < 1.9
    gs, gc = R.get('gap_sentence', 0 if slow else .18), R.get('gap_scene', .12 if slow else .30)
    print(f'Gaya baca {rate:.2f} kata/detik -> tempo {tempo}, jeda kalimat {gs}s, jeda adegan {gc}s')
    x = ffloat(P('assets', W['vo']), 1, f'atempo={tempo},highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2')[:, 0]
    k = int(.03 * SR)
    c = np.cumsum(np.r_[0, x ** 2])
    e = (c[k:] - c[:-k]) / k
    starts, frm = set(), 0
    for s in R['scenes'][1:]:
        i = find(ws, str(s.get('start', '')), frm) if s.get('start') else -1
        if i < 0:
            die(f'"start": "{s.get("start")}" (adegan {s.get("name", s["type"])}) tidak ada di vo.txt setelah adegan sebelumnya.')
        starts.add(i)
        frm = i
    gaps, out, prev, fd = [], [], 0, int(.006 * SR)
    for i in range(1, len(ws)):
        g = gc if i in starts else gs if re.search(r'[.?!]["”’]?$', ws[i - 1]['w']) else 0
        if not g:
            continue
        a, b = (ws[i - 1]['e'] - .12) / tempo, (ws[i]['s'] + .05) / tempo
        lo, hi = int(a * SR), max(int(a * SR) + 10, min(int(b * SR), len(e) - 1))
        j = lo + int(np.argmin(e[lo:hi])) + k // 2
        if np.sqrt(e[j - k // 2]) > .012:      # tidak ada jeda nyata: jangan potong di tengah suara
            continue
        s = x[prev:j].copy()
        s[-fd:] *= np.linspace(1, 0, fd)
        if prev:
            s[:fd] *= np.linspace(0, 1, fd)
        out += [s, np.zeros(int(g * SR))]
        gaps.append([round(j / SR * tempo, 4), g, i])
        prev = j
    s = x[prev:].copy()
    s[:fd] *= np.linspace(0, 1, fd)
    y = np.concatenate([np.zeros(int(lead * SR))] + out + [s])
    nw = []
    for i, w in enumerate(ws):
        off = lead + sum(g for _, g, k2 in gaps if k2 <= i)
        nw.append(dict(w=w['w'], s=round(off + w['s'] / tempo, 3), e=round(off + w['e'] / tempo, 3)))
    idx = np.where(np.abs(y) > .01)[0]
    vo_end = idx[-1] / SR
    bar = 240 / R.get('music', {}).get('bpm', 104)
    end_bar = math.ceil((vo_end + .5) / bar)
    total = round(end_bar * bar + float(R.get('outro', 4)), 2)   # "outro": detik musik setelah bar terakhir VO (video pendek: 1.5-2)
    total = math.ceil(total * FPS) / FPS
    TL = dict(tempo=tempo, lead=lead, gaps=[g[:2] for g in gaps], words=nw, total=total, end_bar=end_bar, vo_end=round(float(vo_end), 2))
    json.dump(TL, open(P('build/timeline.json'), 'w'), ensure_ascii=False)
    open(P('build/reel.js'), 'w').write('window.REEL=' + json.dumps(R, ensure_ascii=False) + ';\nwindow.TL=' + json.dumps(TL, ensure_ascii=False) + ';')
    return y, TL


def build():
    smp = sorted({f"{sc.get('name') or sc.get('type')}" for sc in reel().get('scenes', []) if 'sample/' in json.dumps(sc)})
    if smp:
        print('PERINGATAN: adegan masih memakai gambar contoh sample/:', ', '.join(smp), '- ganti dengan foto asli (stock + removebg) atau adegan tanpa foto.')
    import numpy as np
    import sfx as fxlib
    import music as mus_mod
    R = reel()
    LIBR.bundle(PROJ)
    y, TL = retime(R)
    total = TL['total']
    N = int(total * SR)
    EV, scenes = page_info()
    m = np.zeros((N, 2))
    if R.get('music_file'):
        z = ffloat(P(R['music_file']), 2)
        if len(z) < N:
            z = np.concatenate([z] * math.ceil(N / len(z)))
        z = z[:N]
    else:
        mu = R.get('music', {})
        z = mus_mod.compose(total, scenes, TL['end_bar'], mu.get('bpm', 104), mu.get('key', 0))
    m[:len(z)] = z[:N]
    t = np.arange(N) / SR
    v = np.zeros(N)
    n = min(N, len(y))
    v[:n] = y[:n]
    act = np.abs(v) > .02
    v *= .14 / np.sqrt((v[act] ** 2).mean())

    def box(a, s):
        k = int(s * SR)
        c = np.cumsum(np.r_[np.zeros(k), a, np.zeros(k)])
        q = (c[k:] - c[:-k]) / k
        return q[k // 2:k // 2 + len(a)]
    env = box(np.clip(box(act.astype(float), .35) * 2.2, 0, 1), .2)
    m *= .11 * R.get('music_gain', 1) / np.sqrt((m[int(5 * SR):int(20 * SR)] ** 2).mean())
    m *= ((1 - .62 * env) * np.clip((total - t) / 1.0, 0, 1))[:, None]
    fx = np.zeros(N)
    mk = dict(whoosh=lambda a: fxlib.sfx_whoosh(.6 if a is None else a), pop=lambda a: fxlib.sfx_pop(a or 900), blip=lambda a: fxlib.sfx_blip(a or 1600),
              chime=lambda a: fxlib.sfx_chime(tuple(a or (88, 95)), .08), error=lambda a: fxlib.sfx_error(), click=lambda a: fxlib.sfx_click(), impact=lambda a: fxlib.sfx_impact())
    for e in EV:
        fxlib.add(fx, mk[e['type']](e['arg']), e['t'], e['g'])
    mix = m + (v + fx * .32 * R.get('sfx_gain', 1))[:, None]
    mix.astype(np.float32).tofile(P('build/mix.f32'))
    sh(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', P('build/mix.f32'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', str(SR), P('build/audio.wav')])
    sh(['ffmpeg', '-y', '-v', 'error', '-i', P('build/audio.wav'), '-b:a', '192k', P('build/audio.mp3')])
    print(f'Audio siap. VO selesai {TL["vo_end"]}s, total {total:.2f}s.')
    for s in scenes:
        print(f'  {s["t"]:6.2f}s  {s["name"]}')
    if total > 90:
        print('PERINGATAN: lebih dari 90 detik. Pendekkan naskah.')


# ---------------------------------------------------------------- browser
def open_page(p):
    from playwright._impl._errors import Error
    args = ['--disable-gpu-vsync', '--force-color-profile=srgb', '--hide-scrollbars']
    try:
        br = p.chromium.launch(channel='chrome', args=args)
    except Error:
        br = p.chromium.launch(args=args)
    pg = br.new_page(viewport=dict(width=1080, height=1920), device_scale_factor=1)
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    from urllib.request import pathname2url
    pg.goto('file://' + pathname2url(P('index.html')) + '?export=1')
    try:
        pg.wait_for_function('window.READY === true || window.REEL_ERROR', timeout=60000)
    except Error:
        die('halaman tidak siap. ' + ' | '.join(errs))
    er = pg.evaluate('window.REEL_ERROR || null')
    if er:
        br.close()
        die(er)
    return br, pg


def page_info():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br, pg = open_page(p)
        r = pg.evaluate('[window.EVENTS, window.SCENE_T]')
        br.close()
    return r


def stills(times, sub='stills'):
    from playwright.sync_api import sync_playwright
    os.makedirs(P('build', sub), exist_ok=True)
    out = []
    with sync_playwright() as p:
        br, pg = open_page(p)
        for t in times:
            pg.evaluate('t => render(t)', t)
            f = P('build', sub, f't{t:06.2f}.png')
            pg.screenshot(path=f)
            out.append(f)
        br.close()
    return out


def sheet():
    """Akhir tiap adegan (semua elemen sudah tampil) + tengah adegan"""
    from PIL import Image
    TL = json.load(open(P('build/timeline.json')))
    _, sc = page_info()
    ends = [s['t'] for s in sc[1:]] + [TL['total']]
    ts = []
    for s, e in zip(sc, ends):
        ts += [round((s['t'] + e) / 2, 2), round(e - .55, 2)]
    fs = stills(ts, 'sheet')
    c = 6
    im = Image.new('RGB', (c * 330, -(-len(fs) // c) * 590), (20, 20, 20))
    for i, f in enumerate(fs):
        im.paste(Image.open(f).resize((324, 576)), ((i % c) * 330, i // c * 590))
    im.save(P('build/sheet.png'))
    print('Lembar kontak:', P('build/sheet.png'))


def chunk(proj, idx, f0, f1):
    global PROJ
    PROJ = proj
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br, pg = open_page(p)
        # ffmpeg dibuka SETELAH playwright: kalau sebelumnya, pipe stdin diwarisi proses node dan ffmpeg tidak pernah selesai
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-vf', 'scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=full:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
                               '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', str(FPS), P('build', f'chunk_{idx:02d}.mp4')], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            pg.evaluate('t => render(t)', f / FPS)
            ff.stdin.write(pg.screenshot(type='jpeg', quality=95))
            if (f - f0) % 120 == 0:
                print(f'[bagian {idx + 1}] {f - f0}/{f1 - f0}', flush=True)
        ff.stdin.close()
        ff.wait()
        print(f'[bagian {idx + 1}] selesai', flush=True)
        os._exit(0)      # br.close() bisa menggantung di worker; keluar langsung ikut menutup Chrome


def render(workers):
    from multiprocessing import Process
    if not os.path.exists(P('build/audio.wav')):
        die('jalankan "build" dulu.')
    if json.load(open(P('build/words.json'))).get('draft'):
        print('PERINGATAN: masih memakai VO DRAFT, jangan diserahkan sebagai video final.')
    total = json.load(open(P('build/timeline.json')))['total']
    N = round(total * FPS)
    step = -(-N // workers)
    ps = [Process(target=chunk, args=(PROJ, i, i * step, min(N, (i + 1) * step))) for i in range(workers)]
    [p.start() for p in ps]
    [p.join() for p in ps]
    json.dump(workers, open(P('build/chunks.json'), 'w'))
    mux()


def mux():
    n = json.load(open(P('build/chunks.json')))
    with open(P('build/chunks.txt'), 'w') as f:
        for i in range(n):
            f.write(f"file 'chunk_{i:02d}.mp4'\n")
    out = P(reel()['output'])
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', P('build/chunks.txt'), '-i', P('build/audio.wav'), '-map', '0:v', '-map', '1:a',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', out])
    print('VIDEO:', out)


def qa():
    out = P(reel()['output'])
    sh(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,pix_fmt,color_space,color_range,duration,nb_frames', '-of', 'compact', out])
    sh(['ffmpeg', '-v', 'error', '-i', out, '-f', 'null', '-'])
    print('decode: OK')
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-vn', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True)
    print(' '.join(x.strip() for x in r.stderr.splitlines() if re.search(r'\bI:|Peak:', x)))
    heard = whisper(out)
    _, hit = align(script_tokens(), heard)
    print(f'transkrip cocok {hit}/{len(script_tokens())} kata naskah')
    print(' '.join(w['w'] for w in heard))


def cutout(src, dst, kind):
    from PIL import Image
    if not os.path.isabs(dst):
        dst = P(dst)
    im = Image.open(src).convert('RGBA')
    al = im.getchannel('A')
    if al.getextrema()[0] > 250:
        die('gambar tidak punya latar transparan. Generate dengan background transparent.')
    im.putalpha(al.point(lambda v: 0 if v < 14 else v))
    box = im.getchannel('A').point(lambda v: 255 if v > 60 else 0).getbbox()
    cut = im.getbbox()
    touches = [n for n, t in zip(('kiri', 'atas', 'kanan'), (cut[0] <= 1, cut[1] <= 1, cut[2] >= im.width - 1)) if t]
    m = 0 if kind == 'person' else 8
    im = im.crop((max(0, box[0] - m), max(0, box[1] - m), min(im.width, box[2] + m), min(im.height, box[3] + m)))
    lim = (1080, 1440) if kind == 'person' else (800, 800)
    im.thumbnail(lim, Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst)
    print(f'{dst}  {im.width}x{im.height}')
    if touches:
        print('PERHATIAN: subjek menyentuh tepi', ', '.join(touches), '- cek apakah terpotong.')
    if kind == 'person':
        for name, top, wmax, right in (('hook', 850, 720, 1060), ('statement', 900, 760, 1070)):
            w = min(wmax, round((1925 - top) * im.width / im.height))
            h = round(w * im.height / im.width)
            print(f'  {name} imagePos: [{right - w}, {1925 - h}, {w}]')


def launch():
    root = os.environ.get('CLAUDE_PROJECT_DIR') or os.path.dirname(PROJ)
    f = os.path.join(root, '.claude/launch.json')
    d = json.load(open(f)) if os.path.exists(f) else dict(version='0.0.1', configurations=[])
    name = 'reels-' + os.path.basename(PROJ)
    used = {c.get('port') for c in d['configurations']}
    port = next(p for p in range(5210, 5300) if p not in used)
    if not any(c['name'] == name for c in d['configurations']):
        d['configurations'].append(dict(name=name, runtimeExecutable='node', runtimeArgs=[os.path.join(HERE, 'serve.mjs'), PROJ], port=port))
        os.makedirs(os.path.dirname(f), exist_ok=True)
        json.dump(d, open(f, 'w'), indent=2)
    print(f'{f}\npreview_start name: {name}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd')
    ap.add_argument('arg', nargs='?')
    ap.add_argument('arg2', nargs='?')
    ap.add_argument('--kind', default='person', choices=['person', 'icon'])
    ap.add_argument('--dir', default=os.environ.get('PWD', '.'))
    ap.add_argument('--timings')
    ap.add_argument('--brand')
    ap.add_argument('--only')
    ap.add_argument('--share', action='store_true')
    ap.add_argument('--yes', action='store_true')
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--n', type=int, default=12)
    ap.add_argument('--source', help='pexels,pixabay,unsplash,openverse (default: semua yang bisa)')
    A = ap.parse_args()
    PROJ = os.path.abspath(A.dir)
    if A.cmd == 'setup':
        setup()
    elif A.cmd == 'new':
        new(A.arg or die('sebutkan nama folder.'), A.brand)
    elif A.cmd == 'bundle':
        r = LIBR.bundle(PROJ); print(f"Bundel: {r['scenes']} adegan" + (f" (khusus proyek: {', '.join(r['local'])})" if r['local'] else ''))
    elif A.cmd == 'catalog':
        print('Katalog:', LIBR.catalog(), 'adegan')
    elif A.cmd == 'check':
        pr_ = LIBR.check(os.path.abspath(A.arg or die('sebutkan folder adegan.')))
        print('LOLOS' if not pr_ else 'BELUM LOLOS:\n- ' + '\n- '.join(pr_)); sys.exit(1 if pr_ else 0)
    elif A.cmd == 'promote':
        LIBR.promote(PROJ, A.arg or die('sebutkan nama adegan.'), A.share, A.yes)
    elif A.cmd == 'update':
        LIBR.update()
    else:
        vp = os.path.join(VENV, 'bin/python')
        if not os.path.exists(vp):
            die('jalankan "reel.py setup" dulu.')
        if os.path.abspath(sys.prefix) != os.path.abspath(VENV):
            os.execv(vp, [vp, os.path.abspath(__file__), *sys.argv[1:]])
        if A.cmd == 'words':
            words(A.arg or die('sebutkan file VO.'), A.timings)
        elif A.cmd == 'stock':
            import stock as STK
            d, k, errs = STK.fetch(PROJ, A.arg or die('sebutkan kata kunci, mis. stock "indonesian woman smartphone"'), A.n, A.source.split(',') if A.source else None)
            for e in errs:
                print('  catatan:', e)
            if not k:
                die('tidak ada foto yang cocok/terunduh. Coba kata kunci lain (bahasa Inggris, tambah "isolated"/"studio").')
            print(f'{k} foto: {os.path.relpath(d, PROJ)}/01.jpg ...\nLembar pratinjau: {os.path.join(d, "sheet.jpg")}')
        elif A.cmd == 'removebg':
            import stock as STK
            src = os.path.abspath(A.arg or die('sebutkan foto, mis. stock/kata/03.jpg'))
            dst = A.arg2 or die('sebutkan nama hasil, mis. assets/cut_tokoh.png')
            dst = dst if os.path.isabs(dst) else P(dst)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            print('Menghapus latar (pertama kali mengunduh model ~170 MB)...')
            STK.removebg(src, dst)
            cutout(dst, dst, A.kind)
            STK.log_source(PROJ, src, dst)
        elif A.cmd == 'cutout':
            cutout(A.arg or die('sebutkan gambar.'), A.arg2 or die('sebutkan nama hasil, mis. assets/tokoh.png'), A.kind)
        elif A.cmd == 'stills':
            print('\n'.join(stills([float(x) for x in A.arg.split(',')])))
        elif A.cmd == 'gallery':
            PROJ = os.path.abspath(A.arg or die('sebutkan folder galeri.'))
            names, D = LIBR.gallery(PROJ, A.brand, A.only.split(',') if A.only else None)
            print(f'Galeri: {len(names)} adegan, {D:g} dtk per adegan')
            fs = stills([round(i * D + D - 1.3, 2) for i in range(len(names))], 'scenes')
            from PIL import Image, ImageDraw
            c = 8
            im = Image.new('RGB', (c * 276, -(-len(fs) // c) * 520), (24, 24, 24))
            dr = ImageDraw.Draw(im)
            for i, (f, n) in enumerate(zip(fs, names)):
                im.paste(Image.open(f).resize((270, 480)), ((i % c) * 276 + 3, i // c * 520 + 3))
                dr.text(((i % c) * 276 + 8, i // c * 520 + 490), n, fill=(230, 230, 230))
            im.save(P('build', 'gallery.png'))
            for f, n in zip(fs, names):
                os.replace(f, P('build', 'scenes', n + '.png'))
            print('Galeri:', P('build', 'gallery.png'))
        elif A.cmd == 'render':
            render(A.workers)
        elif A.cmd in ('draft', 'build', 'launch', 'sheet', 'mux', 'qa'):
            globals()[A.cmd]()
        else:
            die(f'perintah "{A.cmd}" tidak dikenal.\n{__doc__}')
