// Adegan pustaka: rank (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Daftar rekomendasi, brand penonton di baris terakhir dengan "?"
  rank(c, { at, T, exit }) {
    const y0 = at(c.youAt) - .1, sh = c.shakeAt ? at(c.shakeAt) : y0 + 1.1, its = spread(c.items.length, T + .5, Math.min(y0, T + 1.8));
    its.forEach((x, k) => ev('pop', x, .4, 700 + 60 * k)); ev('error', sh, .4);
    const html = head(c.lines, 92) + `<div class="a glow rank"><div class="hd"><span class="bl">AI</span>${c.title}</div>${c.items.map(x => `<div class="rw"><span style="flex:1">${x}</span><span style="display:flex;gap:4px">${STAR.repeat(5)}</span></div>`).join('')}<div class="rw you"><span style="flex:1">${c.you}</span><span class="qm" style="font-size:88px;line-height:1">?</span></div></div>`;
    return { html, setup: el => t => {
      lines($('.hd0', el), t, T + .15, exit ? exit - .25 : null);
      const a = pop(t, T + .1, .6), o = exit ? io(pr(t, exit - .2, .5)) : 0; tf($('.rank', el), `scale(${a * (1 - o * .9)}) translateY(${(1 - a) * 200}px)`, o >= 1 ? 0 : cl(a * 2) * (1 - o));
      $$('.rw', el).forEach((e, i) => { const me = i === its.length, p = pop(t, me ? y0 : its[i], .48), s = me ? Math.sin(t * 38) * 9 * (pr(t, sh, .1) - pr(t, sh + .7, .3)) : 0; tf(e, `translateX(${s}px) scale(${.7 + .3 * p})`, p ? 1 : 0); });
      $('.qm', el).style.transform = `rotate(${Math.sin(t * 7) * 14}deg) scale(${1 + .12 * Math.sin(t * 7)})`;
    } };
  },
});
