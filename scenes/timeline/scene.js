// Adegan pustaka: timeline (baru). Sejarah/tonggak: garis vertikal tumbuh, tiap tahun muncul saat disebut.
Object.assign(SCENES, {
  timeline(c, { at, T }) {
    const A = c.items.map(x => at(x.at) - .1), n = c.items.length, gap = n > 3 ? 222 : 270, y0 = 640;
    A.forEach((a, i) => ev('pop', a, .45, 760 + 80 * i));
    const html = head(c.lines, 104, 290, 'h1') + `<div class="a tlbar" style="top:${y0 + 40}px;height:${(n - 1) * gap}px"></div>` +
      c.items.map((x, i) => `<div class="a tli" data-i="${i}" style="top:${y0 + i * gap}px"><i class="tld"></i><div class="tly">${x.year}</div><div class="glow tlc"><b>${x.title}</b>${x.sub ? `<small>${x.sub}</small>` : ''}</div></div>`).join('');
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      $('.tlbar', el).style.transform = `scaleY(${ez(t, A[0], A[n - 1] - A[0] + .4)})`;
      $$('.tli', el).forEach(e => { const i = +e.dataset.i, k = ez(t, A[i], .55); tf(e, `translateX(${(1 - k) * 80}px)`, k); $('.tld', e).style.transform = `rotate(45deg) scale(${pop(t, A[i], .5)})`; });
    } };
  },
});
