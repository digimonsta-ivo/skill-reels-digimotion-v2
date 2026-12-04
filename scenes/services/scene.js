// Adegan pustaka: services (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // [pustaka] Daftar poin + gambar lepasan. Varian imageFrom: "right" (alat/objek, masuk menyamping) atau "bottom" (orang, naik dari bawah, menempel tepi bawah).
  services(c, { at, T }) {
    const A = c.items.map(x => at(x.at) - .1), da = at(c.imageAt) - .2, bottom = c.imageFrom === 'bottom';
    A.forEach(a => ev('whoosh', a - .1, .3)); ev(bottom ? 'pop' : 'impact', da + .5, .35, 700);
    const [ix, iy, iw] = c.imagePos;
    const html = head(c.lines, 104, 290, 'h1') + (bottom ? `<div class="a sblob" style="left:${ix + iw * .1}px;top:${iy + iw * .15}px;width:${iw * .8}px;height:${iw * .8}px"></div>` : '') +
      (bottom ? `<img class="a dz" src="${c.image}" style="left:${ix}px;top:${iy}px;width:${iw}px">` : '') +
      c.items.map((x, i) => `<div class="a glow srv" data-i="${i}" style="top:${620 + i * 196}px${c.itemWidth ? `;width:${c.itemWidth}px` : ''}"><span>${ico(x.icon, 56)}</span><div><b>${x.title}</b><small>${x.sub}</small></div></div>`).join('') +
      (bottom ? '' : `<div class="a shad" style="left:${ix + iw * .08}px;top:${iy + iw * .62}px;width:${iw * .9}px"></div><img class="a dz" src="${c.image}" style="left:${ix}px;top:${iy}px;width:${iw}px">`);
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      $$('.srv', el).forEach(e => { const k = ez(t, A[+e.dataset.i] - .1, .6); tf(e, `translateX(${(1 - k) * -1000}px)`, 1); });
      const d = out(pr(t, da, 1)), dz = $('.dz', el);
      if (bottom) { tf(dz, `translateY(${(1 - d) * 700}px) scale(${1 + .01 * Math.max(0, t - da)})`, 1); dz.style.transformOrigin = '50% 100%'; tf($('.sblob', el), `rotate(${-6 + t * 2}deg) scale(${d})`, 1); }
      else { tf(dz, `translateX(${(1 - d) * 900}px) translateY(${d >= 1 ? Math.sin(t * 9) * 1.5 : 0}px)`, 1); $('.shad', el).style.opacity = d * .6; }
    } };
  },
});
