// Adegan pustaka: tips (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // 2-3 kartu langkah/tips bernomor
  tips(c, { at, T }) {
    const two = c.items.length === 2, BG = ['var(--t3),var(--y)', 'var(--t1),var(--g)', 'var(--t1),var(--lb)'], G = c.items.map(x => at(x.at) - .1);
    G.forEach((x, k) => { ev('whoosh', x - .05, .4); ev('chime', x + .35, .4, [84 + 2 * k, 91 + 2 * k]); });
    const html = head(c.lines, 112) + c.items.map((x, i) => `<div class="a tip glow" style="top:${two ? 600 + i * 450 : 560 + i * 330}px;${two ? 'height:400px;' : ''}background:linear-gradient(120deg,${BG[i % 3]})"><div class="il">${media(x.icon, 'tim', 'width:215px;height:215px', 130)}</div><div style="padding-right:44px"><h3>${x.title}</h3><p>${x.body || ''}</p></div><div class="a no og">${i + 1}</div></div>`).join('');
    return { html, setup: el => t => {
      lines($('.hd0', el), t, T + .15);
      $$('.tip', el).forEach((e, i) => { const g = G[i], p = pop(t, g, .6), ac = pr(t, g, .4) * (1 - (i < G.length - 1 ? pr(t, G[i + 1], .4) : 0)); tf(e, `translate(${(1 - p) * (i % 2 ? 500 : -500)}px,0) scale(${.97 + .035 * ac})`, p ? 1 : 0);
        $('.tim', e).style.transform = `rotate(${Math.sin(t * 3.2) * 5 * (.3 + ac)}deg) scale(${pop(t, g + .15, .6) * (1 + .05 * ac * Math.sin(t * 6))})`; $('.no', e).style.transform = `scale(${pop(t, g + .3, .45)}) rotate(8deg)`; });
    } };
  },
});
