// Inti pustaka adegan: dimuat pertama oleh build. Berisi ikon dan helper yang boleh dipakai semua adegan.
// Adegan baru: buat scenes/<nama>/scene.js berisi Object.assign(SCENES, { nama(c, {at, T, end, exit}) {...} }).
// Ikon baru: Object.assign(ICON, { nama: '<path .../>' }) di scene.js adegan itu (viewBox 24, stroke).
const CKSVG = '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5.5 5.5L20 7"/></svg>';
const STAR = '<svg width="40" height="40" viewBox="0 0 24 24"><path fill="#ffb13d" d="M12 1.8l3.1 6.6 7.1.9-5.2 5 1.3 7.1L12 17.9l-6.3 3.5L7 14.3l-5.2-5 7.1-.9z"/></svg>';
const MAG = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" style="stroke:var(--o);flex:none" stroke-width="2.8" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5.5 5.5"/></svg>';
const ICON = {
  alert: '<path d="M12 3l9.500 17h-19z"/><path d="M12 10v4.500M12 17.500h.01"/>',
  bag: '<path d="M5 8h14l1 12H4z"/><path d="M9 10V7a3 3 0 0 1 6 0v3"/>',
  bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.500 2h-15z"/><path d="M10 20.500a2 2 0 0 0 4 0"/>',
  book: '<path d="M4 5a2 2 0 0 1 2-2h13v15H6a2 2 0 0 0-2 2z"/><path d="M4 20a2 2 0 0 0 2 2h13v-4"/>',
  box: '<path d="M12 3l8.500 4.500v9L12 21l-8.500-4.500v-9zM3.500 7.500L12 12l8.500-4.500M12 12v9"/>',
  broom: '<path d="M19 3l-7 7"/><path d="M12 10l2 2-2 7H5l-1-3 4-4z"/><path d="M8 19l1-3M5 16l2-1"/>',
  bulb: '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.500 10.900c.6.500 1 1.200 1 2.100h5c0-.9.400-1.600 1-2.100A6 6 0 0 0 12 3z"/>',
  cap: '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.500 2.700 3 6 3s6-1.500 6-3v-5M22 9v6"/>',
  chart: '<path d="M4 20V4M4 20h16M8 16v-4M12.500 16V8M17 16v-6"/>',
  chat: '<path d="M21 12a8 8 0 0 1-8 7.5c-1.5 0-3-.3-4.2-1L4 20l1.3-4A7.5 7.5 0 1 1 21 12z"/><path d="M9 12h.01M13 12h.01M17 12h.01" stroke-width="3"/>',
  check: '<path d="M4.500 12.500l5 5L20 7"/>',
  city: '<path d="M3 21h18M5 21V9l5-3v15M10 21V4h6v17M16 21v-9h3v9"/><path d="M12.500 8h1M12.500 11h1M12.500 14h1"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/>',
  code: '<path d="M8.500 7L3.500 12l5 5M15.500 7l5 5-5 5M13.500 5l-3 14"/>',
  coin: '<ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v5c0 1.700 3.100 3 7 3s7-1.300 7-3V7M5 12v5c0 1.700 3.100 3 7 3s7-1.300 7-3v-5"/>',
  down: '<path d="M12 4v15M5 13l7 7 7-7"/>',
  drop: '<path d="M12 3c3.500 4.500 6 7.800 6 11a6 6 0 0 1-12 0c0-3.200 2.500-6.500 6-11z"/>',
  eye: '<path d="M2.500 12c2.400-4.300 5.600-6.500 9.500-6.500s7.100 2.200 9.500 6.500c-2.400 4.300-5.600 6.500-9.500 6.500S4.900 16.300 2.500 12z"/><circle cx="12" cy="12" r="3"/>',
  flask: '<path d="M9 3h6M10 3v6l-5.500 9.500A1.500 1.500 0 0 0 5.800 21h12.400a1.500 1.500 0 0 0 1.300-2.500L14 9V3"/><path d="M7.500 15h9"/>',
  gauge: '<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-5"/><circle cx="12" cy="17" r="1.200"/>',
  globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3.4 3 3.4 15 0 18M12 3c-3.4 3-3.4 15 0 18"/>',
  hands: '<path d="M3 13l4-4 3 2 3-3 4 1 4 4"/><path d="M7 9l5 6a1.400 1.400 0 0 0 2-2M10 12l3 3a1.400 1.400 0 0 0 2-2l-2-2M3 13l5 5 2-1"/>',
  heart: '<path d="M12 20s-7.500-4.600-7.500-10A4.300 4.300 0 0 1 12 7.300 4.300 4.300 0 0 1 19.500 10c0 5.400-7.500 10-7.500 10z"/>',
  lab: '<rect x="3" y="10" width="18" height="11" rx="2"/><path d="M7 10V5h4v5M15 10V3h3v7M7 15h3M14 15h3"/>',
  layers: '<path d="M12 3l9 5-9 5-9-5zM3 12.500l9 5 9-5M3 16.800l9 5 9-5"/>',
  mail: '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7.500l8 6 8-6"/>',
  music: '<path d="M9 18V5l11-2v13"/><circle cx="6.500" cy="18" r="2.500"/><circle cx="17.500" cy="16" r="2.500"/>',
  news: '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M7 9h5M7 13h10M7 16.5h10M16 8.5h1"/>',
  page: '<path d="M6 3h8l5 5v13H6zM14 3v5h5M9 13h7M9 17h5"/>',
  pin: '<path d="M12 21s-7-6.200-7-11.500a7 7 0 0 1 14 0C19 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>',
  rig: '<path d="M12 2l-5 19M12 2l5 19M8.500 15h7M9.800 10h4.400M4 21h16"/>',
  road: '<path d="M8 3L5 21M16 3l3 18M12 4v3M12 10.500v3M12 17v3"/>',
  route: '<circle cx="5.500" cy="6" r="2.500"/><circle cx="18.500" cy="18" r="2.500"/><path d="M8 6h7a3.500 3.500 0 0 1 0 7H9a3.500 3.500 0 0 0 0 7h7"/>',
  search: '<circle cx="10.500" cy="10.500" r="7"/><path d="M16 16l5 5"/>',
  shield: '<path d="M12 3l7.500 3v5.500c0 4.500-3 8-7.500 9.500-4.500-1.500-7.500-5-7.500-9.500V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>',
  spark: '<path d="M12 2.500c.8 5.600 3.400 8.400 9 9.500-5.600 1.100-8.200 3.900-9 9.500-.8-5.600-3.400-8.400-9-9.500 5.600-1.100 8.200-3.900 9-9.500z"/>',
  star: '<path d="M12 3l2.7 5.8 6.3.8-4.6 4.4 1.2 6.3L12 17.2 6.4 20.3 7.6 14 3 9.6l6.3-.8z"/>',
  tag: '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.500" cy="8.500" r="1.500"/>',
  truck: '<path d="M2 16V7h11v9M13 10h4.500l3.500 3.500V16h-8"/><circle cx="6.500" cy="17.500" r="2"/><circle cx="17" cy="17.500" r="2"/>',
  up: '<path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/>',
  upload: '<path d="M12 16V4M6.500 9.500L12 4l5.500 5.500M4 15v3.500A1.500 1.500 0 0 0 5.500 20h13a1.500 1.500 0 0 0 1.500-1.500V15"/>',
  users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 19.500c.5-3.500 3-5.500 6.500-5.500s6 2 6.500 5.500M16 4.800a3.500 3.500 0 0 1 0 6.400M18 14.300c2 .7 3.200 2.500 3.500 5.200"/>',
  video: '<rect x="3" y="5" width="18" height="14" rx="4"/><path d="M10 9l5 3-5 3z"/>',
  wave: '<path d="M7 11V6.500a1.500 1.500 0 0 1 3 0V11M10 10V4.500a1.500 1.500 0 0 1 3 0V10M13 10V5.500a1.500 1.500 0 0 1 3 0V12M7 11l-1.500-1.500a1.600 1.600 0 0 0-2.300 2.300L8 17c1.300 1.600 3 2.500 5 2.500 3.300 0 5-2.500 5-5.500V9a1.500 1.500 0 0 0-3 0"/>',
  wifi: '<path d="M2.500 9a14 14 0 0 1 19 0M5.500 12.500a9.500 9.500 0 0 1 13 0M8.700 16a5 5 0 0 1 6.600 0"/><path d="M12 19.500h.01" stroke-width="3.500"/>',
};
const svgIcon = (k, s = 56) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${ICON[k] || ICON.globe}</svg>`;
/** ikon dengan warna garis; col boleh var(--o) */
const ico = (k, s, col) => svgIcon(k, s).replace('stroke="#fff"', `style="stroke:${col || '#fff'}"`);
/** gambar (path .png/.jpg/.webp/.svg) atau nama ikon -> ubin ikon bergradasi sekunder */
const isImg = x => /\.(png|jpe?g|webp|svg)(\?.*)?$/i.test(x || '');
const media = (x, cls, style = '', size = 120) => isImg(x) ? `<img class="${cls}" src="${x}" style="${style};object-fit:contain">`
  : `<div class="${cls} ict" style="${style};background:linear-gradient(145deg,var(--s),var(--b));box-shadow:inset 0 0 40px rgba(255,255,255,.45)">${svgIcon(x, size)}</div>`;
const spread = (n, a, b) => Array.from({ length: n }, (_, i) => a + (b - a) * (i + .5) / n);
const hideLogo = el => { const l = $('.logo', el); if (l) l.style.display = 'none'; };
const SCENES = {};
