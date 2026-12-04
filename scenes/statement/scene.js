// Adegan pustaka: statement (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Pernyataan: kalimat dicoret + kata-kata besar + foto + siluet Indonesia
  statement(c, { at, T }) {
    const W = c.words.map(x => at(x.at) - .05), sk = c.strikeAt ? at(c.strikeAt) + .2 : null;
    if (sk) ev('click', sk, .6); W.forEach((x, k) => ev('pop', x, .55, 760 + 100 * k));
    const [sx, sy, sw2] = c.imagePos || [300, 895, 820];
    const html = `${c.landmark ? `<img class="a meru" src="${c.landmark}" style="left:-40px;top:760px;width:820px;opacity:.9">` : '<i class="a meru"></i>'}<img class="a pic" src="${c.image || ''}"${c.image ? '' : ' hidden'} style="left:${sx}px;top:${sy}px;width:${sw2}px">` +
      head(c.lines, 78, 280, 'hd0') + c.words.map((x, i) => `<div class="a h w6" data-one="1" style="left:84px;top:${478 + i * 126}px;font-size:112px;transform-origin:0 50%">${acc(x.text)}</div>`).join('');
    return { html, setup: el => { const last = $$('.hd0 .l', el).pop(); if (sk) { last.style.position = 'relative'; last.firstChild.style.position = 'relative'; last.firstChild.insertAdjacentHTML('beforeend', '<span class="a" style="left:0;top:52%;height:11px;border-radius:6px;background:var(--o)"></span>'); }
      return t => {
        lines($('.hd0', el), t, T + .1); if (sk) last.firstChild.lastChild.style.width = ez(t, sk, .45) * 100 + '%';
        const m = ez(t, T + .1, 1.1), pic = $('.pic', el); tf(pic, `translateY(${(1 - m) * 300}px) scale(${1 + .012 * (t - T)})`); pic.style.transformOrigin = '50% 100%'; tf($('.meru', el), `translateY(${(1 - ez(t, T, 1.6)) * 200}px)`);
        $$('.w6', el).forEach((e, i) => { const p = pop(t, W[i], .5); tf(e, `translateX(${(1 - ez(t, W[i], .5)) * -120}px) scale(${.8 + .2 * p})`, cl(p * 2)); });
      }; } };
  },
});
