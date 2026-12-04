// Adegan pustaka: product (baru). Produk lepasan di tengah + keterangan fitur di kiri/kanan + label harga.
Object.assign(SCENES, {
  product(c, { at, T }) {
    const ia = c.imageAt ? at(c.imageAt) - .2 : T + .1, F = c.features.map(x => at(x.at) - .1), pa = c.price ? at(c.price.at) - .1 : 0;
    ev('impact', ia + .4, .35); F.forEach((a, i) => ev('pop', a, .45, 820 + 60 * i)); if (c.price) { ev('chime', pa, .45, [86, 91, 96]); }
    const [ix, iy, iw] = c.imagePos || [240, 660, 600];
    const P = [[84, 700], [560, 860], [84, 1060], [560, 1220]];
    const html = head(c.lines, 100, 290, 'h1') + `<div class="a prhalo" style="left:${ix + iw * .1}px;top:${iy + iw * .1}px;width:${iw * .8}px;height:${iw * .8}px"></div>` +
      `<img class="a prim" src="${c.image}" style="left:${ix}px;top:${iy}px;width:${iw}px">` +
      c.features.map((x, i) => `<div class="a glow prf" data-i="${i}" style="left:${P[i % 4][0]}px;top:${P[i % 4][1]}px;transform-origin:${i % 2 ? '100%' : '0'} 50%"><span>${ico(x.icon || 'check', 36)}</span>${x.text}</div>`).join('') +
      (c.price ? `<div class="a prp"><small>${c.price.label || ''}</small><b>${c.price.text}</b></div>` : '');
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      const p = pop(t, ia, .8); tf($('.prim', el), `translateY(${(1 - p) * 200 + Math.sin(t * 1.8) * 10}px) scale(${.7 + .3 * p})`, cl(p * 2));
      tf($('.prhalo', el), `rotate(${t * 6}deg) scale(${ez(t, ia, .9)})`);
      $$('.prf', el).forEach(e => { const k = pop(t, F[+e.dataset.i], .5); tf(e, `scale(${k})`, k ? 1 : 0); });
      if (c.price) { const k = pop(t, pa, .55); tf($('.prp', el), `scale(${k}) rotate(${-4 + 2 * Math.sin(t * 2.5)}deg)`, k ? 1 : 0); }
    } };
  },
});
