// Preview interaktif (tidak aktif saat render ?export=1). Spasi = putar/jeda.
function player() {
  const TOT = TL.total, d = document.createElement('div');
  d.innerHTML = `<style>body{background:#0b1620}#wr{position:fixed;left:0;right:0;top:0;bottom:104px;display:flex;align-items:center;justify-content:center}#st{flex:none}
  #bar{position:fixed;left:0;right:0;bottom:0;height:104px;background:var(--n);color:#fff;font:500 14px RS;padding:10px 16px;z-index:99}#bar .r{display:flex;align-items:center;gap:10px}#bar button{font:800 13px RS;border:0;border-radius:9px;padding:8px 12px;background:rgba(255,255,255,.14);color:#fff;cursor:pointer;white-space:nowrap}#bar button.on{background:var(--o)}#pl{min-width:76px}#rg{flex:1;min-width:60px;accent-color:var(--o)}#tm{font-variant-numeric:tabular-nums}#ch{overflow-x:auto;margin-top:10px}
  #safe{position:absolute;inset:0;z-index:998;display:none;pointer-events:none}#safe i{position:absolute;background:rgba(255,0,0,.22)}</style>
  <div id="wr"></div><div id="bar"><div class="r"><button id="pl" class="on">Putar</button><input id="rg" type="range" min="0" max="${TOT}" step="0.01" value="0"><span id="tm"></span><button id="sf">Area aman</button></div><div class="r" id="ch"></div></div>`;
  document.body.appendChild(d); $('#wr').appendChild($('#st'));
  $('#st').insertAdjacentHTML('beforeend', '<div id="safe"><i style="left:0;right:0;top:0;height:130px"></i><i style="left:0;right:0;bottom:0;height:320px"></i><i style="right:0;width:84px;top:130px;bottom:320px"></i></div>');
  const fit = () => { $('#st').style.transform = `scale(${Math.min((innerHeight - 120) / 1920, (innerWidth - 16) / 1080)})`; }; fit(); onresize = fit;
  const au = new Audio(); window.AU = au; fetch('build/audio.mp3?' + Date.now()).then(r => r.blob()).then(b => { au.src = URL.createObjectURL(b); });
  $('#ch').innerHTML = SC.map((s, i) => `<button data-t="${s.T + (i ? .35 : 0)}">${s.T.toFixed(0)}s · ${s.c.name || s.c.type}</button>`).join('');
  $$('#ch button').forEach(b => { b.onclick = () => { au.currentTime = +b.dataset.t; }; });
  const tog = () => au.paused ? au.play() : au.pause(); $('#pl').onclick = tog; $('#rg').oninput = e => { au.currentTime = +e.target.value; };
  $('#sf').onclick = () => { const s = $('#safe'); s.style.display = s.style.display == 'block' ? 'none' : 'block'; };
  addEventListener('keydown', e => { if (e.code == 'Space') { e.preventDefault(); tog(); } });
  (function f() {
    const t = au.currentTime || 0; render(Math.min(t, TOT - .01)); $('#rg').value = t; $('#tm').textContent = t.toFixed(1) + ' / ' + TOT.toFixed(1); $('#pl').textContent = au.paused ? 'Putar' : 'Jeda';
    const k = SC.filter(s => t >= s.T - .05).length - 1; $$('#ch button').forEach((b, i) => b.classList.toggle('on', i == k)); requestAnimationFrame(f);
  })();
}
