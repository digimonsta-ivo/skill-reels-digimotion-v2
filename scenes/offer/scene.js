// Adegan pustaka: offer (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Kartu paket: kuota menghitung naik, masa aktif, harga, stiker
  offer(c, { at, T }) {
    const tg = at(c.tagAt) - .1, ga = at(c.gbAt) - .1, da = at(c.daysAt) - .1, pa = at(c.priceAt) - .1, ba = at(c.badgeAt) - .05;
    ev('pop', tg, .5, 760); ev('chime', ga + .9, .45, [86, 91]); ev('pop', da, .45, 820); ev('impact', pa, .35); ev('chime', pa + .1, .4, [91, 95]); ev('pop', ba, .55, 980);
    const html = `<div class="a pill otag">${c.tag}</div>` + head(c.lines, 104, 400, 'h1') +
      `<div class="a glow ocard"><small>${ico(c.icon || 'tag', 40, 'var(--o)')}${c.amountLabel || 'Kuota'}</small><div class="gb"><span class="gn">0</span><em>${c.unit === undefined ? 'GB' : c.unit}</em></div>` +
      `<div class="orow"><div class="ob od"><small>${ico('clock', 34, 'var(--n)')}${(c.labels || [])[0] || 'Masa aktif'}</small><b>${c.days}</b></div><div class="ob op"><small>${ico('tag', 34, '#fff')}${(c.labels || [])[1] || 'Harga'}</small><b>${c.price}</b></div></div></div>` +
      `<div class="a obadge"><b>${c.badge[0]}</b><span>${c.badge[1]}</span></div>` +
      (c.source ? `<div class="a osrc">${c.source}</div>` : '');
    return { html, setup: el => t => {
      const g = pop(t, tg, .5); tf($('.otag', el), `scale(${g})`, g ? 1 : 0);
      lines($('.h1', el), t, T + .15);
      const p = ez(t, T + .2, .8); tf($('.ocard', el), `translateY(${(1 - p) * 300}px) rotate(${(1 - p) * 4}deg)`, p);
      $('.gn', el).textContent = Math.round(c.gb * out(pr(t, ga, 1.1)));
      const n = pop(t, ga + .9, .5); $('.gb', el).style.transform = `scale(${1 + .06 * Math.sin(Math.PI * cl((t - ga - .9) / .5))})`;
      const a = pop(t, da, .5); tf($('.od', el), `scale(${a})`, a ? 1 : 0);
      const b = pop(t, pa, .55); tf($('.op', el), `scale(${b})`, b ? 1 : 0);
      const s = pop(t, ba, .6); tf($('.obadge', el), `scale(${s}) rotate(${-10 + 3 * Math.sin(t * 2.5)}deg)`, s ? 1 : 0);
      if (c.source) $('.osrc', el).style.opacity = ez(t, pa + .3, .6);
    } };
  },
});
