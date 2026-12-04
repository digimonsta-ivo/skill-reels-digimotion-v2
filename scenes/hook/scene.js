// Adegan pustaka: hook (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Pembuka: foto orang + judul, opsional kotak pencarian -> judul kedua + balon chat
  hook(c, { at, T, end }) {
    const sw = c.swap ? at(c.swap.at) - .15 : null, pa = c.swap && c.swap.pill ? at(c.swap.pillAt || c.swap.at) - .2 : null;
    const se = c.search, sk = se && se.strikeAt ? at(se.strikeAt) - .1 : null, so0 = sk ? sk + .55 : sw, bb = c.bubble, ba = bb ? at(bb.at) + .2 : 0, ch = c.chip, ca = ch ? at(ch.at) - .05 : 0;
    ev('pop', .25, .5, 800);
    if (se) for (let k = 0; k < 10; k++) ev('blip', .55 + k * .11, .16, 1500 + 40 * (k % 4));
    if (sw) ev('whoosh', sw - .1, .4);
    if (bb) { ev('pop', ba, .6, 900); for (let k = 0; k < 12; k++) ev('blip', ba + .15 + k * .09, .13, 1700 + 50 * (k % 3)); }
    if (ch) ev('chime', ca, .55, [88, 95]);
    const n2 = c.swap ? c.swap.lines.length : 0;
    const im = c.image || '', [ix, iy, iw] = c.imagePos || [215, 700, 930];
    const html = `<div class="a halo"></div><img class="a pic" src="${im}"${im ? '' : ' hidden'} style="left:${ix}px;top:${iy}px;width:${iw}px">` +
      (c.tag ? `<div class="a pill tag">${c.tag}</div>` : '') + head(c.lines, 112, 290, 'h1') +
      (c.swap ? head(c.swap.lines, 124, 290, 'h2') + (c.swap.pill ? `<div class="a pill og p1" style="left:84px;top:${290 + n2 * 124 + 17}px;height:158px;padding:0 60px;font-size:124px;color:#fff;letter-spacing:-.02em;transform-origin:0 50%;box-shadow:inset 0 0 34px rgba(255,255,255,.5),0 20px 60px color-mix(in srgb,var(--o) 50%,transparent)">${c.swap.pill}</div>` : '') : '') +
      (se ? `<div class="a search">${MAG}<span class="tx"><span class="ty"></span><span class="a strike"></span></span></div>` : '') +
      (bb ? '<div class="a bubble"><span></span></div>' : '') + (ch ? `<div class="a chip bl">${ch.text}</div>` : '');
    return { html, setup: el => t => {
      const pic = $('.pic', el); tf(pic, `translateY(${(1 - ez(t, -.35, .9)) * 260}px) scale(${1 + t * .012})`); pic.style.transformOrigin = '50% 100%';
      tf($('.halo', el), `rotate(${45 + t * 3}deg) scale(${.9 + .1 * ez(t, -.2, 1) + .015 * Math.sin(t * 3)})`);
      lines($('.h1', el), t, -.45, sw); if (sw) lines($('.h2', el), t, sw + .25);
      if (pa) { const p = pop(t, pa, .5); tf($('.p1', el), `scale(${p})`, p > 0 ? 1 : 0); }
      if (c.tag) tf($('.tag', el), `translateX(${(1 - ez(t, .15)) * 80}px)`, ez(t, .15));
      if (se) { const p = pop(t, .25, .5), o = so0 ? io(pr(t, so0, .35)) : 0; tf($('.search', el), `translate(${o * -700}px,${o * 60}px) rotate(${o * -12}deg) scale(${p})`, p && o < 1 ? 1 : 0); type($('.ty', el), se.text, t, .5, 1.1); if (sk) $('.strike', el).style.width = ez(t, sk, .4) * 100 + '%'; }
      if (bb) { const p = pop(t, ba, .5); tf($('.bubble', el), `scale(${p}) translateY(${Math.sin(t * 2) * 5}px)`, p ? 1 : 0); type($('.bubble span', el), bb.text, t, ba + .15, 1.1); }
      if (ch) { const p = pop(t, ca, .55); tf($('.chip', el), `scale(${p * (1 + .04 * Math.sin(t * 9))}) rotate(${(1 - p) * -40 + Math.sin(t * 2.4) * 4}deg)`, p ? 1 : 0); }
    } };
  },
});
