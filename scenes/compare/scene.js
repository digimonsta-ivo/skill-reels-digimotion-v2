// Adegan pustaka: compare (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Dulu (tumpukan browser) vs Sekarang (chat + robot)
  compare(c, { at, T, end }) {
    const b = c.before, a = c.after, sk = at(a.at), b0 = at(b.at), urls = b.urls || ['brand-a.com', 'brand-b.com', 'review-produk.id', 'brand-c.com', 'forum-belanja.id'];
    const bt = spread(urls.length, b0 + .3, Math.min(sk - .8, b0 + 2.8)), qa = at(a.questionAt || a.at) - .1, it = a.items.map(x => at(x.at)), an = Math.max(qa + 1.2, it[0] - 1.1);
    const qd = cl(an - qa - .5, .8, 2);
    bt.forEach((x, k) => ev('pop', x, .5, 620 + 70 * k)); ev('whoosh', sk - .1, .5); ev('chime', sk + .2, .4, [84, 91]); ev('pop', qa, .5, 760);
    for (let k = 0; k < 16; k++) ev('blip', qa + .4 + k * qd / 16, .11, 1600 + 50 * (k % 4)); ev('pop', an, .5, 950); it.forEach((x, k) => ev('chime', x, .4, [84 + 2 * k]));
    const G = ['var(--po),var(--o)', 'var(--lb),var(--b)', 'var(--y),var(--po)', 'var(--g),var(--s)', 'var(--p),var(--po)'];
    const html = head(c.lines, 100) + `<div class="a pill lab x">${b.label || 'Dulu'}</div><div class="a pill og lab y">${a.label || 'Sekarang'}</div>` +
      urls.map((u, i) => `<div class="a br"><div class="t"><i></i><i></i><i></i><b>${u}</b></div><div class="c"><div class="im" style="background:linear-gradient(150deg,${G[i % 5]})"></div><div style="flex:1;padding-top:14px"><div class="sk" style="width:90%;height:40px;border-radius:20px;background:var(--t4)"></div><div class="sk"></div><div class="sk" style="width:80%"></div><div class="sk" style="width:60%"></div><div class="sk" style="width:46%;height:52px;border-radius:26px;background:${i % 2 ? 'var(--b)' : 'var(--o)'}"></div></div></div></div>`).join('') +
      media(b.icon || 'search', 'a mag', 'width:400px;height:400px', 220) + (b.caption ? `<div class="a cap">${acc(b.caption)}</div>` : '') +
      `<div class="a og ask"><span></span></div><div class="a glow ans"><div class="a dots" style="left:46px;top:46px;display:flex;gap:16px">${'<i style="width:26px;height:26px;border-radius:13px;background:var(--o)"></i>'.repeat(3)}</div>${a.items.map(x => `<div class="row"><span class="ck">${CKSVG}</span>${x.text}</div>`).join('')}</div>` +
      media(a.mascot || 'chat', 'a rob', 'left:690px;top:1080px;width:330px;height:330px', 180);
    const P = [[130, 790, -5], [290, 850, 4], [110, 930, -2], [320, 980, 5], [200, 900, -3]];
    return { html, setup: el => t => {
      lines($('.hd0', el), t, T + .15);
      const p1 = pop(t, b0, .45), o = io(pr(t, sk - .05, .3)); tf($('.lab.x', el), `scale(${p1 * (1 - o)})`); const p2 = pop(t, sk + .1, .5); tf($('.lab.y', el), `scale(${p2})`, p2 ? 1 : 0);
      $$('.br', el).forEach((e, i) => { const p = pop(t, bt[i], .5), q = io(pr(t, sk - .1 + i * .05, .45)), [x, y, r] = P[i % 5], s = i % 2 ? 1 : -1; tf(e, `translate(${x + s * q * 1300}px,${y + (1 - p) * 400 - q * 200 + Math.sin(t * 1.6 + i) * 6}px) rotate(${r + s * q * 25}deg) scale(${.6 + .4 * p})`, p > 0 && q < 1 ? 1 : 0); });
      const mp = pop(t, bt[bt.length - 1] + .1, .5), mo = io(pr(t, sk, .4)), g = (t - T) * 2.2; tf($('.mag', el), `translate(${390 + Math.cos(g) * 190 + mo * 900}px,${1080 + Math.sin(g * 1.3) * 110}px) scale(${mp})`, mp && mo < 1 ? 1 : 0);
      if (b.caption) { const d = ez(t, b0 + 1.2, .5) * (1 - pr(t, sk - .1, .2)); tf($('.cap', el), `translateY(${(1 - d) * 30}px)`, d); }
      const r = pop(t, sk + .2, .7); tf($('.rob', el), `translateY(${(1 - r) * 600 + Math.sin(t * 2.4) * 16}px) rotate(${Math.sin(t * 1.8) * 4}deg)`, r ? 1 : 0);
      const u = pop(t, qa, .5); tf($('.ask', el), `scale(${u})`, u ? 1 : 0); type($('.ask span', el), a.question, t, qa + .4, qd);
      const k = pop(t, an, .55); tf($('.ans', el), `scale(${k})`, k ? 1 : 0); $('.dots', el).style.opacity = t < it[0] - .1 ? 1 : 0;
      [...$('.dots', el).children].forEach((e, i) => e.style.transform = `translateY(${-14 * Math.max(0, Math.sin(t * 9 - i * .9))}px)`);
      $$('.row', el).forEach((e, i) => { const p = ez(t, it[i], .5); tf(e, `translateX(${(1 - p) * -50}px)`, p); e.firstChild.style.transform = `scale(${pop(t, it[i] + .05, .45)})`; });
    } };
  },
});
