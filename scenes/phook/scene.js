// Adegan pustaka: phook (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // [pustaka] Pembuka: orang lepasan di depan bentuk warna brand + pill + chip.
  // Varian: chipStyle "warn" (masalah, ikon alert, efek goyang) atau "good" (nilai positif, ikon centang, tanpa goyang).
  phook(c, { at, T }) {
    const pa = at(c.pill.at) - .1, wa = at(c.warnAt) - .1, good = c.chipStyle === 'good';
    ev('pop', .25, .5, 800); ev('chime', pa, .45, [86, 91]); c.warns.forEach((w, i) => good ? ev('pop', wa + .45 * i, .45, 880 + 80 * i) : ev('error', wa + .45 * i, .3));
    const [ix, iy, iw] = c.imagePos;
    const html = head(c.lines, 112, 290, 'h1') + `<div class="a phalo"></div><img class="a pic" src="${c.image}" style="left:${ix}px;top:${iy}px;width:${iw}px">` +
      `<div class="a pill ppill">${ico(c.pill.icon || 'drop', 44, 'currentColor')}${c.pill.text}</div>` +
      c.warns.map((w, i) => `<div class="a pill pwarn${good ? ' pgood' : ''}" style="top:${1120 + i * 124}px">${good ? ico(c.chipIcon || 'check', 40, 'var(--b)') : ico('alert', 40, 'var(--o)')}${w}</div>`).join('');
    return { html, setup: el => t => {
      lines($('.h1', el), t, -.45);
      const p = ez(t, -.3, 1); tf($('.pic', el), `translateY(${(1 - p) * 300}px) scale(${1 + t * .004})`); $('.pic', el).style.transformOrigin = '50% 100%';
      tf($('.phalo', el), `rotate(${8 + t * 1.5}deg) scale(${.85 + .15 * ez(t, -.2, 1)})`);
      const q = pop(t, pa, .5); tf($('.ppill', el), `scale(${q})`, q ? 1 : 0);
      $$('.pwarn', el).forEach((e, i) => { const s = wa + .45 * i, k = pop(t, s, .5), sh = !good && t > s + .3 && t < s + .7 ? Math.sin(t * 50) * 6 : 0; tf(e, `translateX(${sh}px) scale(${k})`, k ? 1 : 0); });
    } };
  },
});
