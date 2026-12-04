// Adegan pustaka: grid (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // [pustaka] Kisi 2x2 dengan ikon
  grid(c, { at, T }) {
    const A = c.items.map(x => at(x.at) - .1); A.forEach(a => ev('pop', a, .45, 820));
    const html = head(c.lines, 108, 290, 'h1') + c.items.map((x, i) =>
      `<div class="a glow gtile" data-i="${i}" style="left:${84 + (i % 2) * 472}px;top:${640 + Math.floor(i / 2) * 380}px"><span>${ico(x.icon, 56)}</span><b>${x.title}</b><small>${x.sub}</small></div>`).join('');
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      $$('.gtile', el).forEach(e => { const k = pop(t, A[+e.dataset.i], .55); tf(e, `translateY(${(1 - k) * 60}px) scale(${.8 + .2 * k})`, k ? 1 : 0); });
    } };
  },
});
