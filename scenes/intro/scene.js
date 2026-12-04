// Adegan pustaka: intro (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Perkenalan: ikon logo besar, nama, lencana distributor, sektor
  intro(c, { at, T }) {
    const na = at(c.nameAt) - .1, ba = at(c.badgeAt) - .1, sa = c.sectors.map(s => at(s.at) - .1);
    ev('impact', na, .4); ev('chime', na + .2, .5, [79, 86, 91]); ev('pop', ba, .5, 760); sa.forEach(a => ev('pop', a, .45, 900));
    const html = `<img class="a imark" src="${c.mark}"><div class="a iname">${c.brandName}</div>` +
      `<div class="a glow ibadge"><span>${ico('check', 52)}</span><div><small>${c.badge[0]}</small><b>${c.badge[1]}</b></div></div>` +
      `<div class="a isec">${c.sectors.map(s => `<div class="pill">${s.text}</div>`).join('')}</div>` + (c.source ? `<div class="a isrc">${c.source}</div>` : '');
    return { html, setup: el => { hideLogo(el); return t => {
      const m = pop(t, na, .7); tf($('.imark', el), `scale(${m}) rotate(${(1 - m) * -20}deg)`, m ? 1 : 0);
      const n = ez(t, na + .2, .6); tf($('.iname', el), `translateY(${(1 - n) * 40}px)`, n);
      const b = pop(t, ba, .6); tf($('.ibadge', el), `scale(${b})`, b ? 1 : 0);
      $$('.isec .pill', el).forEach((e, i) => { const k = pop(t, sa[i], .5); tf(e, `scale(${k})`, k ? 1 : 0); });
      if (c.source) $('.isrc', el).style.opacity = ez(t, ba + .5, .6);
    }; } };
  },
});
