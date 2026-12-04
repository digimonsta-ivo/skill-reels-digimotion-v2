// Adegan pustaka: end (v1). Lihat meta.json untuk isian.
Object.assign(SCENES, {
  // Penutup: logo, pertanyaan/ajakan, CTA, alamat web, tagline
  end(c, { at, T }) {
    const ca = c.cta ? at(c.ctaAt) : 0, ua = c.url ? at(c.urlAt) : 0, ta = Math.max(ua, ca) + .75, la = c.linesAt ? at(c.linesAt) : T + .5;
    ev('impact', T, .45); ev('chime', T + .4, .45, [79, 83, 86, 91]); if (c.cta) ev('pop', ca, .6, 900); if (c.url) ev('chime', ua, .4, [86, 93]);
    const html = `<img class="a lg" src="${c.logo || BRAND.logo.light}" style="left:250px;top:400px;width:580px;max-height:240px;object-fit:contain">` + `<div class="a h hd0" style="left:0;width:1080px;top:690px;text-align:center;font-size:96px">${L(c.lines)}</div>` +
      (c.cta ? `<div class="a pill cta">${c.cta}</div>` : '') + (c.url ? `<div class="a url"><svg width="64" height="64" viewBox="0 0 24 24" fill="none" style="stroke:var(--y)" stroke-width="2.2" stroke-linecap="round">${ICON.globe}</svg>${c.url}</div>` : '') + (c.tagline ? `<div class="a tagl">${c.tagline}</div>` : '');
    return { html, setup: el => t => {
      const a = pop(t, T + .25, .7); tf($('.lg', el), `scale(${.6 + .4 * a})`, cl(a * 2)); lines($('.hd0', el), t, la);
      if (c.cta) { const k = pop(t, ca, .55), pu = t > ca + 1.8 ? .02 * Math.sin((t - ca - 1.8) * 5) : 0; tf($('.cta', el), `scale(${k * (1 + pu)})`, k ? 1 : 0); }
      if (c.url) { const u = ez(t, ua, .7); tf($('.url', el), `translateY(${(1 - u) * 40}px)`, u); }
      if (c.tagline) { const g = ez(t, ta, .6); tf($('.tagl', el), `translateY(${(1 - g) * 30}px)`, g); }
    } };
  },
});
