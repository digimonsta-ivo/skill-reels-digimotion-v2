// Adegan pustaka: uses (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Tiga kartu horizontal: foto stok + ikon + label
  uses(c, { at, T }) {
    c.items.forEach(x => ev('whoosh', at(x.at) - .25, .3));
    const html = head(c.lines, 108, 290, 'h1') + c.items.map((x, i) =>
      `<div class="a glow ucard" data-i="${i}" style="top:${620 + i * 320}px"><img src="${x.image}"><div class="ut"><span>${ico(x.icon, 50)}</span><b>${x.text}</b></div></div>`).join('');
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      $$('.ucard', el).forEach(e => { const i = +e.dataset.i, k = ez(t, at(c.items[i].at) - .3, .7); tf(e, `translateX(${(1 - k) * 1100}px) rotate(${(1 - k) * 6}deg)`, 1); $('img', e).style.transform = `scale(${1.12 - .06 * k + .004 * (t - T)})`; });
    } };
  },
});
