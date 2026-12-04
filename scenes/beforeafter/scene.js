// Adegan pustaka: beforeafter (baru). Dua kolom Sebelum vs Sesudah; kolom sesudah masuk dari kanan, kolom sebelum meredup.
Object.assign(ICON, {
  x: '<path d="M6 6l12 12M18 6L6 18"/>',
  arrow: '<path d="M4 12h15M13 6l6 6-6 6"/>',
});
Object.assign(SCENES, {
  beforeafter(c, { at, T }) {
    const b = c.before, a = c.after, B = b.items.map(x => at(x.at) - .1), aa = at(a.at) - .1, A = a.items.map(x => at(x.at) - .1);
    B.forEach(x => ev('click', x, .35)); ev('whoosh', aa - .1, .45); A.forEach((x, k) => ev('chime', x, .4, [84 + 3 * k, 91 + 3 * k]));
    const col = (s, cls, icon, colr) => `<div class="a bac ${cls}"><div class="bah">${s.label}</div>${s.items.map(x => `<div class="bai">${ico(icon, 38, colr)}<span>${x.text}</span></div>`).join('')}</div>`;
    const html = head(c.lines, 104, 290, 'h1') + col({ ...b, label: b.label || 'Sebelum' }, 'bab', 'x', 'var(--mut)') + col({ ...a, label: a.label || 'Sesudah' }, 'baa glow', 'check', 'var(--o)') +
      `<div class="a baar og">${svgIcon('arrow', 56)}</div>`;
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      const p = ez(t, T + .2, .6), d = ez(t, aa, .5); tf($('.bab', el), `translateY(${(1 - p) * 60}px) scale(${1 - .04 * d})`, p * (1 - .45 * d));
      $$('.bab .bai', el).forEach((e, i) => { const k = ez(t, B[i], .45); tf(e, `translateX(${(1 - k) * -40}px)`, k); });
      const q = ez(t, aa, .6); tf($('.baa', el), `translateX(${(1 - q) * 700}px)`, 1);
      const r = pop(t, aa + .25, .5); tf($('.baar', el), `scale(${r})`, r ? 1 : 0);
      $$('.baa .bai', el).forEach((e, i) => { const k = pop(t, A[i], .45); tf(e, `scale(${.85 + .15 * k})`, k ? 1 : 0); });
    } };
  },
});
