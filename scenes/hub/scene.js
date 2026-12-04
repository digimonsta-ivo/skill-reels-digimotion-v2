// Adegan pustaka: hub (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Inti (mis. "AI") di tengah + 2-4 sumber yang mengalir ke inti
  hub(c, { at, T }) {
    const POS = [[84, 690], [616, 690], [84, 1254], [616, 1254]], GR = ['var(--b),var(--s)', 'var(--o),var(--po)', 'var(--o),var(--po)', 'var(--b),var(--s)'];
    const N = c.nodes.map((n, i) => ({ ...n, p: c.nodes.length === 3 && i === 2 ? [350, 1254] : POS[i], g: at(n.at) - .1 })), na = c.note ? at(c.noteAt) : 0;
    ev('chime', T + .05, .45, [79, 86]); N.forEach((n, k) => ev('pop', n.g, .55, 720 + 80 * k));
    const html = head(c.lines, 92) + `<svg class="a" style="left:0;top:0" width="1080" height="1920">${N.map(() => '<line class="ln" stroke="#fff" stroke-opacity=".7" stroke-width="5" stroke-dasharray="4 18" stroke-linecap="round"/>' + '<circle class="pt" r="13" style="fill:var(--y)"/>'.repeat(3)).join('')}</svg><div class="a og core"${/\.png$/.test(c.core) ? ' style="background:#fff"' : ''}>${/\.png$/.test(c.core) ? `<img src="${c.core}" style="height:150px">` : c.core}</div>` +
      N.map((n, i) => `<div class="a node glow" style="left:${n.p[0]}px;top:${n.p[1]}px"><span class="ic" style="background:linear-gradient(145deg,${GR[i]})">${svgIcon(n.icon)}</span>${n.label}</div>`).join('') + (c.note ? `<div class="a note">${c.note[0]}<br><b>${c.note[1] || ''}</b></div>` : '');
    return { html, setup: el => t => {
      lines($('.hd0', el), t, T + .05); const k = pop(t, T + .1, .6); tf($('.core', el), `scale(${k * (1 + .03 * Math.sin(t * 5))}) rotate(${(1 - k) * -90}deg)`, k ? 1 : 0);
      const Ln = $$('.ln', el), Pt = $$('.pt', el);
      $$('.node', el).forEach((e, i) => { const n = N[i], p = pop(t, n.g, .5); tf(e, `translateY(${Math.sin(t * 2 + i * 1.4) * 7}px) scale(${p})`, p ? 1 : 0);
        const x0 = n.p[0] + 190, y0 = n.p[1] + 88, x1 = 540, y1 = 1060, q = ez(t, n.g + .15, .4), l = Ln[i]; l.setAttribute('x1', x0); l.setAttribute('y1', y0); l.setAttribute('x2', x0 + (x1 - x0) * q); l.setAttribute('y2', y0 + (y1 - y0) * q); l.setAttribute('stroke-dashoffset', -t * 40); l.style.opacity = q > 0 ? 1 : 0;
        for (let j = 0; j < 3; j++) { const f = (t * .75 + j / 3 + i * .13) % 1, pt = Pt[i * 3 + j]; pt.setAttribute('cx', x0 + (x1 - x0) * f); pt.setAttribute('cy', y0 + (y1 - y0) * f); pt.style.opacity = t > n.g + .5 ? Math.sin(Math.PI * f) : 0; } });
      if (c.note) { const z = ez(t, na, .5); tf($('.note', el), `translateY(${(1 - z) * 36}px)`, z); }
    } };
  },
});
