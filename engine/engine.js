// Engine Reels Digimotion: waktu, easing, latar, transisi. Isi adegan di reel.json, tampilan di pustaka scenes/ (dibundel ke build/scenes.js),
// warna/tema/logo dari brand.json (dibundel ke build/brand.css + build/brand.js).
const $ = (q, e = document) => e.querySelector(q), $$ = (q, e = document) => [...e.querySelectorAll(q)];
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), pr = (t, a, d) => cl((t - a) / d);
const out = x => 1 - Math.pow(1 - x, 4), io = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const back = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 + 1.9 * Math.pow(x - 1, 3) + .9 * Math.pow(x - 1, 2);
const ez = (t, a, d = .6) => out(pr(t, a, d * 1.25)), pop = (t, a, d = .55) => back(pr(t, a, d * 1.2));
const tf = (e, s, o) => { e.style.transform = s; if (o !== undefined) e.style.opacity = o; };
const TR = .85;

// ---- waktu: cue = frasa VO -> detik di timeline akhir ----
const norm = s => s.toLowerCase().normalize('NFKD').replace(/[^\p{L}\p{N}\s-]/gu, '').split(/[\s-]+/).filter(Boolean);
const TOK = []; TL.words.forEach(w => norm(w.w).forEach(x => TOK.push({ x, s: w.s, e: w.e })));
function findPhrase(ph, from, nth) {
  const q = norm(ph); let n = 0;
  for (let i = 0; i + q.length <= TOK.length; i++) if (TOK[i].s >= from - .01 && q.every((x, k) => TOK[i + k].x === x) && ++n === nth) return i;
  return -1;
}
/** "frasa", "@1.2" (relatif ke awal adegan), "frasa#2" (kemunculan ke-2 dari awal), "frasa+0.3" / "frasa-0.1" (geser), angka = detik VO asli */
function cueAt(c, from = 0) {
  if (typeof c === 'string' && c[0] === '@') return from + .05 + parseFloat(c.slice(1));   // "@1.2" = 1,2 dtk setelah adegan mulai (galeri/uji)
  if (typeof c === 'number') return TL.lead + c / TL.tempo + TL.gaps.reduce((a, [b, g]) => a + (b <= c ? g : 0), 0);
  const m = /^(.*?)(?:#(\d+))?([+-]\d*\.?\d+)?$/.exec(c.trim());
  let i = m[2] ? findPhrase(m[1], 0, +m[2]) : findPhrase(m[1], from, 1);
  if (i < 0 && !m[2]) i = findPhrase(m[1], 0, 1);
  if (i < 0) throw new Error(`Cue "${c}" tidak ditemukan di VO.\nCek ejaan terhadap vo.txt (kata harus berurutan persis).`);
  return TOK[i].s + (m[3] ? +m[3] : 0);
}
function sceneStart(sc, i, from) {
  if (!i) return 0;
  const s = cueAt(sc.start, from), k = TOK.findIndex(w => w.s >= s - .01), prev = k > 0 ? TOK[k - 1].e : 0;
  return s - cl((s - prev) * .6, .1, .45);
}

// ---- tema ----
const TH = BRAND.themes;   // dibuat dari brand.json oleh build
const hx = (c, a) => `rgba(${parseInt(c.slice(1, 3), 16)},${parseInt(c.slice(3, 5), 16)},${parseInt(c.slice(5, 7), 16)},${a})`;
function mesh([base, bl], t) {
  return bl.map(([x, y, r, c, a = 1], i) => {
    const X = x + Math.sin(t * .7 + i * 2) * 70, Y = y + Math.cos(t * .6 + i * 1.7) * 70;
    return `radial-gradient(circle ${r}px at ${X}px ${Y}px,${hx(c, a)},${hx(c, a * .55)} 45%,${hx(c, 0)})`;
  }).join(',') + ',' + base;
}

// ---- teks ----
const acc = s => s.replace(/\*(.+?)\*/g, '<em>$1</em>');
const L = lines => lines.map(x => `<span class="l"><span>${acc(x)}</span></span>`).join('');
const head = (lines, size, top = 280, cls = 'hd0', extra = '') => `<div class="a h ${cls}" style="left:84px;top:${top}px;font-size:${size}px;${extra}">${L(lines)}</div>`;
function lines(root, t, a, outAt) {
  root.style.visibility = (t < a - .02 || (outAt && t > outAt + .6)) ? 'hidden' : 'visible';
  $$('.l>span', root).forEach((s, i) => {
    const p = ez(t, a + i * .09, .65), q = outAt ? io(pr(t, outAt + i * .04, .35)) : 0;
    s.style.transform = `translateY(${(1 - p) * 115 - q * 115}%)`;
  });
}
function type(e, txt, t, a, d) {
  const n = Math.round(pr(t, a, d) * txt.length), c = t >= a - .3 && t < a + d + .3 && Math.floor(t * 4) % 2 == 0;
  e.innerHTML = txt.slice(0, n) + (c ? '<span style="color:var(--o);font-weight:500;position:absolute">|</span>' : '') + `<span style="opacity:0">${txt.slice(n)}</span>`;
}

// ---- event efek suara (dibaca reel.py -> audio) ----
const EV = [];
const ev = (type, t, g = .5, arg = null) => EV.push({ type, t: +t.toFixed(3), g, arg });

// ---- penyusun adegan ----
const SC = [];
function clip(e, t0, [x, y], t) {
  const p = io(pr(t, t0, TR));
  if (p >= 1) { e.style.clipPath = 'none'; return; }
  const R = p * 1750; e.style.clipPath = `inset(${y - R}px ${1080 - x - R}px ${1920 - y - R}px ${x - R}px round ${R * .5 + 20}px)`;
}
let veil;
function build() {
  const st = $('#st');
  REEL.scenes.forEach((c, i) => SC.push({ c, i, T: sceneStart(c, i, i ? SC[i - 1].T + .05 : 0) }));
  SC.forEach((s, i) => {
    const { c } = s, th = TH[c.theme || Object.keys(TH)[0]];
    if (!th) throw new Error(`Tema "${c.theme}" tidak dikenal. Pilihan: ${Object.keys(TH).join(', ')}`);
    if (!SCENES[c.type]) throw new Error(`Tipe adegan "${c.type}" tidak dikenal. Pilihan: ${Object.keys(SCENES).join(', ')}`);
    s.th = th; s.end = SC[i + 1] ? SC[i + 1].T : TL.total; s.exit = SC[i + 1] && SC[i + 1].c.cut ? s.end : null;
    s.org = c.origin || [[540, 1000], [860, 1300], [200, 1500], [700, 1000]][i % 4];
    const el = s.el = document.createElement('section'); el.className = 'sc';
    el.style.setProperty('--ink', th.ink); el.style.setProperty('--acc', th.acc);
    const M = BRAND.motif || { type: 'none' }, lt = th.kind === 'light', mc = lt ? th.ink : '#fff';
    el.innerHTML = '<div class="bg"></div>' + (BRAND.grain ? '<div class="gr"></div>' : '') + '<div class="a dm"' + (M.type === 'none' ? ' style="display:none"' : '') + '></div>';
    if (M.type === 'logo') {        // elemen logo brand sebagai motif latar: siluet satu warna yang sangat tipis, tapi hidup
      // komposisi bergantian per adegan: kawanan melayang (parallax), raksasa di sudut, gema/riak, pola berulang, trio.
      // Semua bentuk diberi kilau (sheen) yang menyapu pelan dan muncul halus saat adegan mulai.
      const LAY = ['flock', 'giant', 'echo', 'pattern', 'trio'], lay = M.layout && M.layout !== 'auto' ? M.layout : LAY[i % LAY.length];
      const op = M.opacity || (lt ? .055 : .08), mm = M.mask === 'luminance' ? 'luminance' : 'alpha';
      const sheen = `background:linear-gradient(115deg,color-mix(in srgb,${mc} 45%,transparent) 38%,${mc} 50%,color-mix(in srgb,${mc} 45%,transparent) 62%);background-size:300% 100%`;
      const msk = (sz, rep) => `-webkit-mask:url('${M.image}') ${rep ? '0 0/' + sz + 'px ' + sz + 'px repeat' : 'center/contain no-repeat'};mask:url('${M.image}') ${rep ? '0 0/' + sz + 'px ' + sz + 'px space' : 'center/contain no-repeat'};mask-mode:${mm};-webkit-mask-source-type:${mm};${sheen}`;
      const el2 = (z, x, y, k, j, d = '') => `<i class="lm" data-i="${j}" data-l="${lay}" data-o="${op * k}" data-z="${z}" ${d} style="position:absolute;left:${x - z / 2}px;top:${y - z / 2}px;width:${z}px;height:${z}px;opacity:0;${msk(z)}"></i>`;
      const R = n => { let x = Math.sin(n * 91.7 + i * 13.3) * 43758.5; return x - Math.floor(x); };   // acak tetap (deterministik per adegan)
      $('.dm', el).innerHTML = lay === 'giant' ? el2(2300, 420, 560, 1.15, 0)
        : lay === 'pattern' ? `<i class="lm" data-i="0" data-l="pattern" data-o="${op * .6}" style="position:absolute;left:-1100px;top:-1500px;width:2200px;height:3000px;opacity:0;${msk(170, 1)}"></i>`
        : lay === 'flock' ? Array.from({ length: 9 }, (_, j) => { const d = .35 + .65 * R(j), z = Math.round(110 + 330 * d);
            return el2(z, 0, 0, .45 + .75 * d, j, `data-x0="${Math.round(R(j + 20) * 2000)}" data-y0="${Math.round(-820 + 1640 * (j + R(j + 40) * .6) / 9.6)}" data-v="${(18 + 46 * d).toFixed(1)}"`); }).join('')
        : lay === 'echo' ? Array.from({ length: 4 }, (_, j) => el2(1000, 180, 330, 1.6, j)).join('')
        : [[1150, 280, 440, 1], [560, -500, -640, .75], [340, -300, 560, .55]].map(([z, x, y, k], j) => el2(z, x, y, k, j)).join('');
    } else {                        // motif kotak membulat berputar (gaya SAMA); di tema terang memakai warna teks tipis
      let q = '<svg width="10" height="10">';
      [1500, 1160, 860, 580].forEach((z, k) => q += `<rect class="dq" data-i="${k}" x="${-z / 2}" y="${-z / 2}" width="${z}" height="${z}" rx="${z * .24}" fill="${mc}" fill-opacity="${lt ? .025 : .045}" stroke="${mc}" stroke-opacity="${lt ? .07 : .10}" stroke-width="3"/>`);
      $('.dm', el).innerHTML = q + '</svg>';
    }
    const a = x => cueAt(x, s.T - .05);
    const r = SCENES[c.type](c, { s, at: a, T: s.T, end: s.end, exit: s.exit });
    el.insertAdjacentHTML('beforeend', r.html + (th.logo && !c.noLogo ? `<img class="a logo" src="${th.logo}">` : ''));
    st.appendChild(el);
    s.update = r.setup(el);
    if (i && !c.cut) ev('whoosh', s.T - .35, .75);
  });
  veil = document.createElement('div'); veil.className = 'a';
  veil.style.cssText = 'inset:0;background:linear-gradient(135deg,var(--y),var(--po) 40%,var(--o));display:none'; st.appendChild(veil);
}
function fitText() { // judul yang terlalu lebar diperkecil otomatis supaya tetap di area aman
  SC.forEach(s => { s.el.style.display = 'block'; s.el.style.visibility = 'hidden'; });
  $$('.h').forEach(h => { const w = Math.max(...$$('.l>span', h).map(x => x.offsetWidth), h.dataset.one ? h.scrollWidth : 0), mx = +(h.dataset.max || 912); if (w > mx) h.style.fontSize = parseFloat(h.style.fontSize) * mx / w + 'px'; });
  $$('.row,.url,.search .tx').forEach(h => { const mx = h.classList.contains('row') ? 608 : h.classList.contains('url') ? 912 : 430; if (h.scrollWidth > mx + 2) h.style.fontSize = parseFloat(getComputedStyle(h).fontSize) * mx / h.scrollWidth + 'px'; });
  SC.forEach(s => { s.el.style.visibility = 'visible'; });
}
function render(t) {
  SC.forEach((s, i) => {
    const cut = s.c.cut, nx = SC[i + 1];
    const a = s.T - (i && !cut ? TR * .5 : 0), end = nx ? (nx.c.cut ? nx.T + .45 : nx.T + TR * .6) : 1e9, on = t >= a && t < end;
    s.el.style.display = on ? 'block' : 'none'; if (!on) return;
    s.el.style.zIndex = i * 2 + 1;
    const keep = cut && t < s.T + .45;                 // adegan "cut" menumpuk transparan di atas adegan sebelumnya
    $('.bg', s.el).style.background = keep ? 'none' : mesh(s.th.bg, t);
    $('.dm', s.el).style.opacity = keep ? 0 : 1;
    const gr = $('.gr', s.el); if (gr) gr.style.display = keep ? 'none' : 'block';
    const lt0 = t - s.T, fin = Math.min(1, Math.max(0, lt0 / .9)), ease = 1 - Math.pow(1 - fin, 3);   // motif muncul halus di awal adegan
    $$('.lm', s.el).forEach(q => { const j = +q.dataset.i, l = q.dataset.l, sp = BRAND.motif.spin, o = +q.dataset.o, z = +q.dataset.z || 0;
      q.style.backgroundPosition = `${(((t * .07 + j * .23) % 1.4) - .2) * -100 + 100}% 0`;       // kilau menyapu pelan
      let tr, k = 1;
      if (l === 'pattern') tr = `rotate(-14deg) translate(${(t * 6) % 170}px,${(t * 4) % 170}px)`;
      else if (l === 'giant') tr = `translate(${Math.sin(t * .2) * 30}px,${Math.cos(t * .17) * 36}px) rotate(${sp ? t * 1.5 : -8 + Math.sin(t * .2) * 3}deg) scale(${(.92 + .08 * ease) * (1 + .03 * Math.sin(t * .4))})`;
      else if (l === 'flock') {        // kawanan: besar = dekat = cepat & lebih jelas; kecil = jauh = lambat & samar (parallax)
        const span = 1080 + 2 * z, x = ((+q.dataset.x0 + t * +q.dataset.v) % span + span) % span - 540 - z / 2;
        tr = `translate(${x}px,${+q.dataset.y0 - x * .12 + Math.sin(t * .7 + j * 1.9) * 14}px) rotate(${sp ? t * 4 : -6 + Math.sin(t * .5 + j) * 3}deg)`;
        k = Math.min(1, (540 + z - Math.abs(x)) / 260);                                                  // pudar di tepi layar
      } else if (l === 'echo') {       // gema/riak: salinan logo membesar dari satu titik lalu memudar, bergantian
        const ph = (t * .16 + j / 4) % 1;
        tr = `scale(${.25 + ph * 2.1}) rotate(${sp ? t * 3 : -6}deg)`; k = Math.sin(Math.PI * ph) * (1 - ph * .4);
      } else tr = `translate(${Math.sin(t * .3 + j * 2) * 24}px,${Math.cos(t * .25 + j * 1.6) * 30}px) rotate(${sp ? t * (j % 2 ? -3 : 3) : Math.sin(t * .25 + j) * 4}deg) scale(${(.9 + .1 * ease) * (1 + .025 * Math.sin(t * .6 + j))})`;
      q.style.transform = tr; q.style.opacity = o * ease * k; });
    $$('.dq', s.el).forEach(q => q.setAttribute('transform', `rotate(${45 + t * (q.dataset.i % 2 ? -2.5 : 2.5)}) scale(${1 + .03 * Math.sin(t * 1.2 + +q.dataset.i)})`));
    if (i && !cut) clip(s.el, a + .1, s.org, t); else s.el.style.clipPath = 'none';
    s.update(t);
  });
  const k = SC.findIndex((s, i) => i && !s.c.cut && t >= s.T - TR * .5 && t < s.T + TR * .7);
  veil.style.display = k > 0 ? 'block' : 'none';
  if (k > 0) { veil.style.zIndex = k * 2; clip(veil, SC[k].T - TR * .5, SC[k].org, t); }
}
const EXPORT = location.search.includes('export=1');
function start() {
  const fail = e => { window.REEL_ERROR = String(e.message || e); document.body.insertAdjacentHTML('beforeend', `<div id="err"></div>`); $('#err').textContent = 'Ada yang perlu diperbaiki di reel.json:\n\n' + window.REEL_ERROR; };
  try { build(); } catch (e) { return fail(e); }
  const img = $$('img').filter(i => i.getAttribute('src')).map(i => EXPORT ? i.decode().catch(() => { throw new Error('Gambar tidak ditemukan: ' + i.getAttribute('src')); }) : (i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; })));
  Promise.all([document.fonts.load(`${(BRAND.fonts || {}).wh || 800} 20px RH`), document.fonts.load(`${(BRAND.fonts || {}).wb || 500} 20px RS`), ...img]).then(() => {
    fitText(); render(0); window.EVENTS = EV; window.SCENE_T = SC.map(s => ({ name: s.c.name || s.c.type, t: s.T, energy: s.c.energy === undefined ? 1.5 : s.c.energy })); window.READY = true; if (!EXPORT) player();
  }).catch(fail);
}
window.render = render;
