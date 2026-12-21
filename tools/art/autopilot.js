window.__AI = function () {
  const J = window.__J, f = J.fish, S = J.S, H = J.H, FX0 = J.FX0, FX1 = J.FX1, FW = J.FW;
  const obs = J.arr('obs'), items = J.arr('items'), herons = J.arr('herons');
  const look = H * .45;
  let best = f.tx, bs = -1e9;
  for (let i = 0; i <= 32; i++) {
    const x = FX0 + 30 * S + (FW - 60 * S) * i / 32;
    let sc = -Math.abs(x - f.x) / FW * 25;
    for (const o of obs) {
      if (o.dead) continue;
      const dy = f.y - o.y; if (dy < -70 * S || dy > look) continue;
      const w = 1 + (look - dy) / look * 2;
      if (o.k === 'rock') { const g = Math.abs(x - o.x) - (o.r + 30 * S); if (g < 0) sc -= 220 * w; else if (g < 24 * S) sc -= 40 * w; }
      else if (o.k === 'whirl') { if (Math.abs(x - o.x) < o.R * 1.4 + 24 * S) sc -= 240 * w; }
      else if (o.k === 'pike' && !(o.warn > 0)) { if (Math.abs(x - o.x) < 46 * S) sc -= 180 * w; }
      else if (o.k === 'log' || o.k === 'net') { const x0 = o.k === 'net' ? o.x0 : o.x - o.hl, x1 = o.k === 'net' ? o.x1 : o.x + o.hl; if (x > x0 - 18 * S && x < x1 + 18 * S) sc -= 6 * w; }
    }
    for (const it of items) { const dy = f.y - it.y; if (dy < 0 || dy > look) continue; if (Math.abs(x - it.x) < 24 * S) sc += it.k === 'pow' ? 70 : it.k === 'gem' ? 16 : 12; }
    for (const h of herons) if (!h.hit && Math.abs(x - h.x) < h.r + 36 * S) sc -= 30;
    if (sc > bs) { bs = sc; best = x; }
  }
  f.tx += (best - f.tx) * .3; f.ty = H * .72;
  if (f.dive <= 0 && f.dcd <= 0) {
    for (const o of obs) {
      if (o.k !== 'log' && o.k !== 'net') continue;
      const dy = f.y - o.y, x0 = o.k === 'net' ? o.x0 : o.x - o.hl - 10 * S, x1 = o.k === 'net' ? o.x1 : o.x + o.hl + 10 * S;
      if (dy > 0 && dy < 80 * S && f.x > x0 - 14 * S && f.x < x1 + 14 * S) { J.dive(); break; }
    }
    for (const it of items) if (it.k === 'gem' && f.y - it.y > 0 && f.y - it.y < 60 * S && Math.abs(f.x - it.x) < 30 * S) { J.dive(); break; }
    for (const h of herons) if (!h.hit && h.t > h.warn - .3 && Math.hypot(f.x - h.x, f.y - h.y) < h.r + 30 * S) { J.dive(); break; }
  }
};
