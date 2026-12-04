// Adegan pustaka: why (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Angka pengalaman + kartu alasan + dua hasil
  why(c, { at, T }) {
    const na = at(c.numAt) - .1, A = c.items.map(x => at(x.at) - .1), R = c.results.map(x => at(x.at) - .1);
    ev('chime', na + .9, .45, [84, 91]); A.forEach(a => ev('pop', a, .45, 760)); R.forEach(a => ev('chime', a, .4, [91, 96]));
    const html = `<div class="a wnum"><span class="wn">0</span>+</div><div class="a wlab">${c.numLabel}</div>` +
      c.items.map((x, i) => `<div class="a glow wcard" data-i="${i}" style="top:${780 + i * 196}px"><span>${ico(x.icon, 52)}</span><b>${x.text}</b></div>`).join('') +
      `<div class="a wres">${c.results.map((x, i) => `<div class="pill" data-i="${i}">${ico(x.icon, 44)}${x.text}</div>`).join('')}</div>`;
    return { html, setup: el => t => {
      const p = ez(t, T + .1, .6); tf($('.wnum', el), `translateY(${(1 - p) * 60}px)`, p); $('.wlab', el).style.opacity = ez(t, T + .4, .6);
      $('.wn', el).textContent = Math.round(c.num * out(pr(t, na, 1)));
      $$('.wcard', el).forEach(e => { const k = ez(t, A[+e.dataset.i], .6); tf(e, `translateX(${(1 - k) * 1000}px)`, 1); });
      $$('.wres .pill', el).forEach(e => { const k = pop(t, R[+e.dataset.i], .55); tf(e, `scale(${k})`, k ? 1 : 0); });
    } };
  },
});
