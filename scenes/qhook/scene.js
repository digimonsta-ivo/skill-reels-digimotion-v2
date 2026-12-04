// Adegan pustaka: qhook (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Foto stok dalam kartu + notifikasi kuota + meter kuota yang menyusut + chip aktivitas
  qhook(c, { at, T }) {
    const ta = at(c.toast.at) - .15, de = at(c.drainEnd) + .2;
    ev('pop', .25, .5, 800); ev('chime', ta, .5, [88, 84]); ev('error', de, .35);
    c.chips.forEach(x => ev('pop', at(x.at), .45, 900));
    const html = head(c.lines, 112, 290, 'h1') +
      `<div class="a qcard"><img src="${c.image}"><i></i></div>` +
      `<div class="a toast"><span>${ico('bell', 44)}</span><div><small>${c.toast.from || BRAND.name}</small><b>${c.toast.text}</b></div></div>` +
      c.chips.map((x, i) => `<div class="a pill qchip" data-i="${i}">${x.text}</div>`).join('') +
      `<div class="a meter"><div class="mt"><b>${c.meter || 'Sisa kuota'}</b><span class="mp">35%</span></div><div class="mb"><i></i></div></div>`;
    return { html, setup: el => t => {
      lines($('.h1', el), t, -.45);
      const p = ez(t, -.3, .9); tf($('.qcard', el), `translateY(${(1 - p) * 260}px)`, 1);
      $('.qcard img', el).style.transform = `scale(${1.08 + t * .006})`;
      const o = pop(t, ta, .55); tf($('.toast', el), `translateY(${(1 - o) * -140}px) scale(${.9 + .1 * o})`, o ? 1 : 0);
      const d = pr(t, ta + .2, de - ta - .2), v = 35 - 33 * io(d);
      $('.mb i', el).style.width = v + '%'; $('.mp', el).textContent = Math.round(v) + '%';
      $('.mb i', el).style.background = v < 10 ? 'var(--o)' : 'linear-gradient(90deg,var(--o2),var(--t2))';
      const m = ez(t, .2, .7), sh = t > de && t < de + .5 ? Math.sin(t * 60) * 7 : 0; tf($('.meter', el), `translate(${sh}px,${(1 - m) * 80}px)`, m);
      $$('.qchip', el).forEach(e => { const k = pop(t, at(c.chips[+e.dataset.i].at), .5); tf(e, `scale(${k}) rotate(${(+e.dataset.i - 1) * 4}deg)`, k ? 1 : 0); });
    } };
  },
});
