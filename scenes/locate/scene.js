// Adegan pustaka: locate (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // [khusus -> masuk pustaka] Lokasi bertingkat: wilayah besar -> kecil, pin jatuh di tingkat terakhir, lalu chip "dekat dengan".
  locate(c, { at, T }) {
    const A = c.levels.map(x => at(x.at) - .1), N = c.near.map(x => at(x.at) - .1), last = A[A.length - 1];
    A.forEach((a, i) => ev('whoosh', a - .05, .25)); ev('impact', last + .55, .4); N.forEach(a => ev('pop', a, .45, 900));
    const n = c.levels.length;
    const html = head(c.lines, 104, 290, 'h1') +
      `<div class="a lline" style="top:${640}px;height:${(n - 1) * 150}px"></div>` +
      c.levels.map((x, i) => `<div class="a glow lcard${i === n - 1 ? ' lhere' : ''}" data-i="${i}" style="top:${600 + i * 150}px;left:${84 + i * 46}px;width:${912 - i * 46}px">` +
        `<span>${ico('pin', 46, i === n - 1 ? '#fff' : 'var(--b)')}</span><div><small>${x.kind}</small><b>${x.name}</b></div></div>`).join('') +
      `<div class="a lpin" style="top:${600 + (n - 1) * 150 - 70}px">${ico('pin', 120, 'var(--y)')}</div>` +
      `<div class="a lnear"><div class="lnt">${c.nearLabel}</div><div class="lnr">${c.near.map(x => `<div class="pill">${ico(x.icon, 40, 'var(--o)')}${x.text}</div>`).join('')}</div></div>`;
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      $$('.lcard', el).forEach(e => { const i = +e.dataset.i, k = ez(t, A[i], .55); tf(e, `translateY(${(1 - k) * -50}px)`, k); });
      $('.lline', el).style.transform = `scaleY(${ez(t, A[0], last - A[0] + .5)})`;
      const d = pr(t, last + .3, .5), b = d >= 1 ? Math.max(0, Math.sin((t - last - .8) * 12)) * 14 * Math.exp(-(t - last - .8) * 5) : 0;
      tf($('.lpin', el), `translateY(${(1 - out(d)) * -500 - b}px)`, d ? 1 : 0);
      $('.lnt', el).style.opacity = ez(t, N[0] - .4, .5);
      $$('.lnr .pill', el).forEach((e, i) => { const k = pop(t, N[i], .5); tf(e, `scale(${k})`, k ? 1 : 0); });
    } };
  },
});
