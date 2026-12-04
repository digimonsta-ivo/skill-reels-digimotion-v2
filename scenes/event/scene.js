// Adegan pustaka: event (baru). Undangan acara: label, judul, ubin tanggal, baris info (jam, tempat), tombol ajakan.
Object.assign(SCENES, {
  event(c, { at, T }) {
    const da = at(c.dateAt) - .1, R = c.rows.map(x => at(x.at) - .1), ca = c.cta ? at(c.ctaAt) - .1 : 0;
    ev('pop', T + .2, .45, 760); ev('impact', da, .35); ev('chime', da + .1, .45, [84, 91]); R.forEach(a => ev('pop', a, .4, 880)); if (c.cta) ev('pop', ca, .55, 980);
    const html = `<div class="a pill evtag">${c.tag || 'Save the date'}</div>` + head(c.lines, 100, 400, 'h1') +
      `<div class="a glow evdate"><small>${c.date.dow || ''}</small><b>${c.date.day}</b><span>${c.date.month}</span></div>` + (c.note ? `<div class="a evnote">${acc(c.note)}</div>` : '') +
      c.rows.map((x, i) => `<div class="a evrow" data-i="${i}" style="top:${1080 + i * 140}px"><span>${ico(x.icon || 'clock', 44, 'var(--o)')}</span>${x.text}</div>`).join('') +
      (c.cta ? `<div class="a pill evcta">${c.cta}</div>` : '');
    return { html, setup: el => t => {
      const g = pop(t, T + .2, .5); tf($('.evtag', el), `scale(${g})`, g ? 1 : 0);
      lines($('.h1', el), t, T + .3);
      const d = pop(t, da, .6); tf($('.evdate', el), `scale(${d}) rotate(${(1 - d) * -12}deg)`, d ? 1 : 0);
      if (c.note) { const n = ez(t, da + .3, .5); tf($('.evnote', el), `translateX(${(1 - n) * 40}px)`, n); }
      $$('.evrow', el).forEach(e => { const k = ez(t, R[+e.dataset.i], .5); tf(e, `translateX(${(1 - k) * -900}px)`, 1); });
      if (c.cta) { const k = pop(t, ca, .55), pu = t > ca + 1 ? .025 * Math.sin((t - ca) * 5) : 0; tf($('.evcta', el), `scale(${k * (1 + pu)})`, k ? 1 : 0); }
    } };
  },
});
