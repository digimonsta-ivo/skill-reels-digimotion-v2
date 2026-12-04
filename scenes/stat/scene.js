// Adegan pustaka: stat (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Angka besar + cincin, opsional kartu & sumber
  stat(c, { at, T }) {
    const s0 = c.at ? at(c.at) - .8 : T + .4, land = c.landAt ? at(c.landAt) : s0 + 1.8, ring = c.ring === undefined ? c.value / 100 : c.ring, d = Math.max(.8, land - s0), k0 = c.card ? at(c.card.at) - .1 : 0;
    for (let k = 0; k < 13; k++) ev('blip', s0 + .1 + k * d / 14, .18, 900 + 60 * k); ev('chime', land, .5, [84, 88, 91]); if (c.card) ev('pop', k0, .6, 900);
    const html = head(c.lines, 88) + `<svg class="a" style="left:210px;top:500px" width="660" height="660" viewBox="-330 -330 660 660"><circle r="270" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="64"/><circle class="ring" r="270" fill="none" stroke="#fff" stroke-width="64" stroke-linecap="round" transform="rotate(-90)" style="filter:drop-shadow(0 0 26px color-mix(in srgb,var(--y) 90%,transparent))"/></svg><div class="a h num"></div><div class="a slab">${(c.label || []).map((x, i) => i ? x : `<b>${x}</b>`).join('<br>')}</div>` +
      (c.card ? `<div class="a glow scard">${media(c.card.icon || 'star', 'sci', 'width:180px;height:180px;flex:none', 110)}<div><div class="t1">${acc(c.card.title)}</div><div class="t2">${c.card.sub}</div></div></div>` : '') + (c.source ? `<div class="a src0" style="${c.card ? '' : 'top:1350px'}">Sumber: ${c.source}</div>` : '');
    return { html, setup: el => t => {
      lines($('.hd0', el), t, T + .12); const p = io(pr(t, s0, d)), C = 2 * Math.PI * 270, r = $('.ring', el); r.style.strokeDasharray = `${C * ring * p} ${C}`; r.style.opacity = p > .004 ? 1 : 0;
      const v = c.value * p; $('.num', el).innerHTML = (c.prefix || '') + (c.decimals ? v.toFixed(c.decimals).replace('.', ',') : Math.round(v).toLocaleString('id-ID')) + `<span style="font-size:.62em;margin-left:.04em">${c.suffix === undefined ? '%' : c.suffix}</span>`;
      tf($('.num', el), `scale(${pop(t, s0 - .1, .5) * (1 + .07 * Math.sin(Math.PI * pr(t, land, .4)))})`);
      const a = ez(t, land, .5); tf($('.slab', el), `translateY(${(1 - a) * 40}px)`, a); if (c.source) $('.src0', el).style.opacity = ez(t, land + .25, .5) * .95;
      if (c.card) { const k = pop(t, k0, .55); tf($('.scard', el), `scale(${k})`, k ? 1 : 0); $('.sci', el).style.transform = `rotate(${Math.sin(t * 3) * 6}deg)`; }
    } };
  },
});
