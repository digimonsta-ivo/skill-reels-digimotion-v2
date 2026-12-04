// Adegan pustaka: steps (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Ponsel dengan aplikasi + tiga langkah + selesai
  steps(c, { at, T }) {
    const A = c.items.map(x => at(x.at) - .1), dn = at(c.doneAt) - .1;
    A.forEach((a, i) => ev('click', a, .45)); ev('chime', dn, .55, [84, 88, 91, 96]); 
    const rows = c.rows || ['Pilihan 1', 'Pilihan 2', 'Pilihan 3'];
    const html = head(c.lines, 112, 290, 'h1') +
      `<div class="a phone"><div class="scr"><div class="ah">${c.app}</div>${rows.map((r, i) => `<div class="pr" data-i="${i}"><b>${r}</b><u></u></div>`).join('')}<div class="pay">${c.button || 'Lanjut'}</div><div class="ok"><span>${ico('check', 90)}</span><b>${c.done}</b></div></div></div>` +
      c.items.map((x, i) => `<div class="a glow stp" data-i="${i}" style="top:${700 + i * 190}px"><span>${i + 1}</span><b>${x.text}</b></div>`).join('') +
      `<div class="a pill sdone">${ico('check', 44)}${c.done}</div>`;
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      const p = ez(t, T + .2, .8); tf($('.phone', el), `translateY(${(1 - p) * 400}px) rotate(${-4 + (1 - p) * -6}deg)`, 1);
      $$('.stp', el).forEach(e => { const i = +e.dataset.i, k = pop(t, A[i], .5), on = t >= A[i] && (i == 2 || t < A[i + 1]); tf(e, `scale(${k})`, k ? 1 : 0); e.classList.toggle('on', on && t < dn); });
      $$('.pr', el).forEach(e => e.classList.toggle('sel', t >= A[1] + .2 && +e.dataset.i === 0));
      const py = pop(t, A[2], .4); $('.pay', el).style.transform = `scale(${t >= A[2] && t < A[2] + .25 ? .92 : 1})`; $('.pay', el).style.opacity = t >= A[1] + .2 ? 1 : .35;
      const o = pop(t, dn, .55); tf($('.ok', el), `scale(${o})`, o ? 1 : 0);
      const d = pop(t, dn + .1, .5); tf($('.sdone', el), `scale(${d})`, d ? 1 : 0);

    } };
  },
});
