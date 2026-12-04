// Adegan pustaka: quote (baru). Testimoni/kutipan: tanda kutip besar, kalimat muncul per kata, orang lepasan, kartu nama.
Object.assign(SCENES, {
  quote(c, { at, T }) {
    const qa = c.at ? at(c.at) - .1 : T + .3, na = c.nameAt ? at(c.nameAt) - .1 : qa + 1.6, words = c.quote.split(' '), dur = c.quoteDur || Math.min(3, words.length * .2);
    ev('pop', qa, .5, 700); ev('chime', na, .4, [86, 91]);
    const [ix, iy, iw] = c.imagePos || [440, 980, 640];
    const html = `<div class="a qblob" style="left:${ix + iw * .08}px;top:${iy + iw * .12}px;width:${iw * .84}px;height:${iw * .84}px"></div>` + (c.image ? `<img class="a pic" src="${c.image}" style="left:${ix}px;top:${iy}px;width:${iw}px">` : '') +
      (c.lines ? head(c.lines, 64, 290, 'h1') : '') + `<div class="a qmark" style="top:${c.lines ? 360 : 250}px">“</div>` +
      `<div class="a qtxt" style="top:${c.lines ? 560 : 470}px">${words.map(w => `<span>${acc(w)} </span>`).join('')}</div>` +
      (c.stars ? `<div class="a qstar">${STAR.repeat(5)}</div>` : '') + `<div class="a glow qname"><b>${c.author}</b>${c.role ? `<small>${c.role}</small>` : ''}</div>`;
    return { html, setup: el => { const W = $$('.qtxt span', el); return t => {
      if (c.lines) lines($('.h1', el), t, T + .1);
      const m = pop(t, qa - .2, .5); tf($('.qmark', el), `scale(${m}) rotate(${(1 - m) * -20}deg)`, m ? 1 : 0);
      const k = pr(t, qa, dur) * W.length; W.forEach((w, i) => { const o = cl(k - i); w.style.opacity = .12 + .88 * o; });
      if (c.image) { const p = ez(t, T, 1); tf($('.pic', el), `translateY(${(1 - p) * 320}px) scale(${1 + .01 * (t - T)})`); $('.pic', el).style.transformOrigin = '50% 100%'; }
      tf($('.qblob', el), `rotate(${-8 + t * 2}deg) scale(${ez(t, T, 1)})`);
      const n = pop(t, na, .5); tf($('.qname', el), `scale(${n})`, n ? 1 : 0);
      if (c.stars) $$('.qstar svg', el).forEach((s, i) => s.style.transform = `scale(${pop(t, na + .15 + i * .08, .4)})`);
    }; } };
  },
});
