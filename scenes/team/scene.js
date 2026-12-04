// Adegan pustaka: team (baru). 2-3 orang lepasan berdampingan di depan ubin warna, kartu nama muncul satu per satu.
Object.assign(SCENES, {
  team(c, { at, T }) {
    const n = c.people.length, A = c.people.map(x => at(x.at) - .1), w = 912 / n;
    A.forEach((a, i) => { ev('whoosh', a - .1, .3); ev('pop', a + .25, .45, 820 + 80 * i); });
    const html = head(c.lines, 104, 290, 'h1') + c.people.map((p, i) => {
      const x = 84 + i * w;
      return `<div class="a tmb" data-i="${i}" style="left:${x + 14}px;width:${w - 28}px;background:linear-gradient(160deg,${i % 2 ? 'var(--s),var(--b)' : 'var(--o2),var(--o)'})"></div>` +
        `<img class="a tmp" data-i="${i}" src="${p.image}" style="left:${x - 20}px;width:${w + 40}px">` +
        `<div class="a glow tmc" data-i="${i}" style="left:${x + 10}px;width:${w - 20}px"><b>${p.name}</b>${p.role ? `<small>${p.role}</small>` : ''}</div>`;
    }).join('');
    return { html, setup: el => t => {
      lines($('.h1', el), t, T + .15);
      $$('.tmb', el).forEach(e => { const k = ez(t, A[+e.dataset.i] - .2, .6); tf(e, `scaleY(${k})`, 1); });
      $$('.tmp', el).forEach(e => { const k = ez(t, A[+e.dataset.i], .7); tf(e, `translateY(${(1 - k) * 600}px)`, 1); });
      $$('.tmc', el).forEach(e => { const k = pop(t, A[+e.dataset.i] + .25, .5); tf(e, `scale(${k})`, k ? 1 : 0); });
    } };
  },
});
