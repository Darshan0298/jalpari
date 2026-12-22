// Store artwork for Jalpari, drawn with the game's own drawing code (window.__J).
// "Dottie" name tag in Pacifico, drawn under the Jalpari title
window.drawDottie = function (g, x, y, size, align) {
  g.save(); g.textBaseline = 'middle'; g.textAlign = align || 'center'; g.lineJoin = 'round';
  g.font = `400 ${Math.round(size)}px Pacifico`;
  g.fillStyle = 'rgba(4,60,62,.35)'; g.fillText('Dottie', x + size * .05, y + size * .07);
  g.lineWidth = size * .16; g.strokeStyle = '#0a5b63'; g.strokeText('Dottie', x, y);
  g.fillStyle = '#ffe08a'; g.fillText('Dottie', x, y);
  g.restore();
};
(() => {
const J = window.__J, TAU = Math.PI * 2;
let seed = 7;
const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const rr = (a, b) => a + rnd() * (b - a);
const canvas = (w, h) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; return cv; };

function water(g, w, h, x0, y0, x1, y1, top, bot, k) {
  const gr = g.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, top); gr.addColorStop(1, bot);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
  const cols = ['#109e94', '#0e938b', '#1db5a8', '#0c8b85', '#5cbfa9'];
  for (let i = 0; i < w * h / 9000 * k; i++) {
    const r = rr(4, 16) * k * (rnd() < .1 ? 1.9 : 1);
    g.globalAlpha = rr(.18, .42); g.fillStyle = cols[(rnd() * 5) | 0];
    g.beginPath(); g.ellipse(rr(0, w), rr(0, h), r, r * rr(.6, .9), rr(0, TAU), 0, TAU); g.fill();
  }
  g.globalAlpha = 1; g.strokeStyle = 'rgba(255,255,255,.11)'; g.lineCap = 'round';
  for (let i = 0; i < w * h / 26000 * k; i++) {
    g.lineWidth = rr(1.5, 4) * k; const a = rr(0, TAU);
    g.beginPath(); g.arc(rr(0, w), rr(0, h), rr(18, 46) * k, a, a + rr(1, 2.4)); g.stroke();
  }
}
function pad(g, x, y, r, rot, flower) {
  g.save(); g.translate(x + r * .1, y + r * .15); g.rotate(rot); g.fillStyle = 'rgba(3,50,52,.25)'; J.padPath(g, r); g.fill(); g.restore();
  g.save(); g.translate(x, y); g.rotate(rot);
  g.fillStyle = '#3d8f3b'; J.padPath(g, r); g.fill();
  g.fillStyle = '#57ad4c'; J.padPath(g, r * .86); g.fill();
  g.strokeStyle = 'rgba(30,90,30,.45)'; g.lineWidth = r * .035; g.beginPath();
  for (let i = 1; i < 7; i++) { const a = .3 + i * (TAU - .35) / 7; g.moveTo(0, 0); g.lineTo(Math.cos(a) * r * .8, Math.sin(a) * r * .8); }
  g.stroke();
  if (flower) {
    g.fillStyle = '#ffc2d1';
    for (let i = 0; i < 6; i++) { const a = i / 6 * TAU; g.beginPath(); g.ellipse(Math.cos(a) * r * .24, Math.sin(a) * r * .24, r * .22, r * .12, a, 0, TAU); g.fill(); }
    g.fillStyle = '#ff8fb1';
    for (let i = 0; i < 4; i++) { const a = i / 4 * TAU + .4; g.beginPath(); g.ellipse(Math.cos(a) * r * .12, Math.sin(a) * r * .12, r * .13, r * .08, a, 0, TAU); g.fill(); }
    g.fillStyle = '#ffd84a'; J.circ(g, 0, 0, r * .09);
  }
  g.restore();
}
function rock(g, x, y, r, k, col) {
  const pts = J.blob(), rot = rr(0, TAU); col = col || J.ROCKS[0];
  g.fillStyle = 'rgba(255,255,255,.26)'; g.beginPath(); g.ellipse(x + r * .3, y, r * .8, r * 1.12, 0, -Math.PI / 2, Math.PI / 2); g.fill();
  g.fillStyle = 'rgba(4,60,62,.28)'; J.blobPath(g, x + 4 * k, y + 7 * k, r, pts, rot); g.fill();
  g.fillStyle = col[0]; J.blobPath(g, x, y, r, pts, rot); g.fill();
  g.save(); g.clip();
  g.fillStyle = col[1]; J.blobPath(g, x - r * .2, y - r * .24, r * .92, pts, rot); g.fill();
  g.fillStyle = col[2]; g.beginPath(); g.ellipse(x - r * .3, y - r * .38, r * .28, r * .16, -.5, 0, TAU); g.fill();
  g.fillStyle = 'rgba(96,165,74,.8)'; g.beginPath(); g.ellipse(x + r * .28, y - r * .02, r * .22, r * .13, .4, 0, TAU); g.fill();
  g.restore();
}
function koi(g, cx, cy, ang, L, t, shadowOff) {
  const dx = Math.cos(ang), dy = Math.sin(ang);
  const ox = cx + dx * .065 * L, oy = cy + dy * .065 * L;
  g.fillStyle = 'rgba(3,50,52,.24)'; g.beginPath();
  g.ellipse(ox + shadowOff * .55, oy + shadowOff, L * .46, L * .21 * 1.05, ang, 0, TAU); g.fill();
  J.drawFish(g, ox, oy, ang, L, t, J.KOI, 0);
  return { hx: ox + dx * L * .5, hy: oy + dy * L * .5, tx: ox - dx * L * .45, ty: oy - dy * L * .45, dx, dy };
}
function ripples(g, x, y, r0, n, k) {
  for (let i = 0; i < n; i++) { g.strokeStyle = `rgba(255,255,255,${.4 - i * .1})`; g.lineWidth = 3 * k; g.beginPath(); g.arc(x, y, r0 * (1 + i * .8), 0, TAU); g.stroke(); }
}
function bush(g, x, y, r, k) {
  g.fillStyle = 'rgba(20,60,20,.28)'; J.circ(g, x + 4 * k, y + 6 * k, r);
  g.fillStyle = '#3c8a37'; J.circ(g, x, y, r); g.fillStyle = '#55a84a'; J.circ(g, x - r * .2, y - r * .22, r * .72); g.fillStyle = '#78c562'; J.circ(g, x - r * .38, y - r * .4, r * .3);
}
function flowerDot(g, x, y, f, col) {
  g.fillStyle = col; for (let i = 0; i < 5; i++) { const a = i / 5 * TAU; J.circ(g, x + Math.cos(a) * f * .34, y + Math.sin(a) * f * .34, f * .28); }
  g.fillStyle = '#ffd84a'; J.circ(g, x, y, f * .2);
}

window.ART = {
  icon(size, mode) {
    seed = 11; const cv = canvas(size, size), g = cv.getContext('2d'), k = size / 1024;
    if (mode !== 'fg') {
      water(g, size, size, 0, 0, size, size, '#24c6b6', '#0a7a7c', k);
      if (mode === 'full') { pad(g, 860 * k, 870 * k, 175 * k, 2.4, true); pad(g, 130 * k, 140 * k, 105 * k, .6, false); }
    }
    if (mode === 'bg') return cv.toDataURL('image/png');
    const full = mode === 'full', L = (full ? 600 : 540) * k, ang = -Math.PI / 2 + .62;
    const cx = (full ? 470 : 500) * k, cy = (full ? 560 : 540) * k;
    const dx = Math.cos(ang), dy = Math.sin(ang);
    ripples(g, cx - dx * L * .62, cy - dy * L * .62, 34 * k * (full ? 1 : .7), 3, k * (full ? 1 : .7));
    const f = koi(g, cx, cy, ang, L, 1.15, (full ? 30 : 20) * k);
    const pr = (full ? 25 : 19) * k;
    [[.13, 1], [.27, .82], [.4, .66]].slice(0, full ? 3 : 2).forEach(([d, s]) => J.drawPelletAt(g, f.hx + dx * L * d, f.hy + dy * L * d, pr * s));
    return cv.toDataURL('image/png');
  },
  feature() {
    seed = 21; const w = 1024, h = 500, cv = canvas(w, h), g = cv.getContext('2d'), k = 1;
    water(g, w, h, 0, 0, 0, h, '#18b4a6', '#0c8a87', 1);
    const sl = g.createLinearGradient(0, 70, 0, 120); sl.addColorStop(0, 'rgba(220,255,240,.24)'); sl.addColorStop(1, 'rgba(220,255,240,0)'); g.fillStyle = sl; g.fillRect(0, 70, w, 60);
    // floating things
    pad(g, 430, 392, 46, 1.2, true); pad(g, 930, 110, 34, 4, false); pad(g, 120, 400, 30, 2.6, false);
    rock(g, 585, 145, 40, 1, J.ROCKS[0]); rock(g, 975, 330, 30, 1, J.ROCKS[2]);
    // log
    g.save(); g.translate(300, 140); g.rotate(1.35);
    const hl = 66, th = 17;
    g.fillStyle = 'rgba(4,60,62,.28)'; J.rr(g, -hl + 6, -th / 2 + 4, hl * 2, th, th / 2); g.fill();
    g.fillStyle = '#7a4f2c'; J.rr(g, -hl, -th / 2, hl * 2, th, th / 2); g.fill();
    g.fillStyle = '#9c6a3d'; J.rr(g, -hl + th * .3, -th / 2 + th * .14, hl * 2 - th * .6, th * .36, th * .18); g.fill();
    g.fillStyle = '#d9b07a'; g.beginPath(); g.ellipse(hl - th * .28, 0, th * .26, th * .46, 0, 0, TAU); g.fill();
    g.restore();
    // koi + trail
    const ang = -.18, L = 250;
    ripples(g, 740 - Math.cos(ang) * L * .62, 262 - Math.sin(ang) * L * .62, 16, 3, 1);
    const f = koi(g, 740, 262, ang, L, 1.2, 16);
    [[.14, 1], [.3, .85], [.46, .7]].forEach(([d, s]) => J.drawPelletAt(g, f.hx + Math.cos(ang) * L * d, f.hy + Math.sin(ang) * L * d - d * 20, 11 * s));
    // banks (river runs left-right)
    const edge = (x, top) => { const v = Math.sin(x * .021) * 4 + Math.sin(x * .057 + 1.3) * 3; return top ? 62 + v : h - 62 + v; };
    for (const top of [true, false]) {
      for (const [off, col] of [[0, '#efdca2'], [8, '#5aa64a']]) {
        g.fillStyle = col; g.beginPath(); g.moveTo(-10, top ? -10 : h + 10);
        for (let x = -10; x <= w + 10; x += 8) g.lineTo(x, edge(x, top) + (top ? -off : off));
        g.lineTo(w + 10, top ? -10 : h + 10); g.closePath(); g.fill();
      }
      g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 2.5; g.beginPath();
      for (let x = -10; x <= w + 10; x += 8) { const y = edge(x, top) + (top ? 3 : -3); x === -10 ? g.moveTo(x, y) : g.lineTo(x, y); }
      g.stroke();
    }
    [[40, 28, 20], [210, 30, 16], [520, 24, 18], [880, 26, 20], [120, 478, 18], [640, 474, 20], [990, 476, 16]].forEach(([x, y, r]) => bush(g, x, y, r, 1));
    [[330, 30, '#ffffff'], [760, 34, '#ffc2d1'], [360, 470, '#ffc2d1'], [850, 474, '#ffffff']].forEach(([x, y, c]) => flowerDot(g, x, y, 13, c));
    // title
    g.textBaseline = 'middle'; g.textAlign = 'left'; g.lineJoin = 'round';
    g.font = '700 132px Fredoka';
    g.fillStyle = 'rgba(4,60,62,.35)'; g.fillText('Jalpari', 64, 266);
    g.lineWidth = 16; g.strokeStyle = '#0a5b63'; g.strokeText('Jalpari', 56, 256);
    g.fillStyle = '#ffffff'; g.fillText('Jalpari', 56, 256);
    window.drawDottie(g, 70, 352, 60, 'left');
    return cv.toDataURL('image/png');
  },
  splash(size) {
    seed = 31; const cv = canvas(size, size), g = cv.getContext('2d'), k = size / 1024;
    water(g, size, size, 0, 0, 0, size, '#17b2a5', '#0b8584', k * .5);
    pad(g, size * .2, size * .3, 70 * k, 1, true); pad(g, size * .82, size * .62, 56 * k, 3, false); pad(g, size * .74, size * .24, 40 * k, 5, false);
    const L = 300 * k, ang = -Math.PI / 2;
    const f = koi(g, size / 2, size * .47, ang, L, 1.15, 14 * k);
    [[.14, 1], [.28, .82]].forEach(([d, s]) => J.drawPelletAt(g, f.hx, f.hy - L * d, 11 * k * s));
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
    g.font = `700 ${Math.round(92 * k)}px Fredoka`;
    g.lineWidth = 12 * k; g.strokeStyle = '#0a5b63'; g.strokeText('Jalpari', size / 2, size * .64);
    g.fillStyle = '#ffffff'; g.fillText('Jalpari', size / 2, size * .64);
    window.drawDottie(g, size / 2, size * .64 + 82 * k, 46 * k);
    return cv.toDataURL('image/png');
  }
};
})();

// ---------- CrazyGames covers ----------
(() => {
const J = window.__J, TAU = Math.PI * 2;
const A = window.ART;
let seed = 41;
const rnd = () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const rr = (a, b) => a + rnd() * (b - a);
function water(g, w, h, gx0, gy0, gx1, gy1, top, bot, k) {
  const gr = g.createLinearGradient(gx0, gy0, gx1, gy1); gr.addColorStop(0, top); gr.addColorStop(1, bot);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
  const cols = ['#109e94', '#0e938b', '#1db5a8', '#0c8b85', '#5cbfa9'];
  for (let i = 0; i < w * h / (9000 * k * k) * .9; i++) {
    const r = rr(4, 16) * k * (rnd() < .1 ? 1.9 : 1);
    g.globalAlpha = rr(.18, .42); g.fillStyle = cols[(rnd() * 5) | 0];
    g.beginPath(); g.ellipse(rr(0, w), rr(0, h), r, r * rr(.6, .9), rr(0, TAU), 0, TAU); g.fill();
  }
  g.globalAlpha = 1; g.strokeStyle = 'rgba(255,255,255,.11)'; g.lineCap = 'round';
  for (let i = 0; i < w * h / (26000 * k * k); i++) {
    g.lineWidth = rr(1.5, 4) * k; const a = rr(0, TAU);
    g.beginPath(); g.arc(rr(0, w), rr(0, h), rr(18, 46) * k, a, a + rr(1, 2.4)); g.stroke();
  }
}
function pad(g, x, y, r, rot, flower) {
  g.save(); g.translate(x + r * .1, y + r * .15); g.rotate(rot); g.fillStyle = 'rgba(3,50,52,.25)'; J.padPath(g, r); g.fill(); g.restore();
  g.save(); g.translate(x, y); g.rotate(rot);
  g.fillStyle = '#3d8f3b'; J.padPath(g, r); g.fill(); g.fillStyle = '#57ad4c'; J.padPath(g, r * .86); g.fill();
  g.strokeStyle = 'rgba(30,90,30,.45)'; g.lineWidth = r * .035; g.beginPath();
  for (let i = 1; i < 7; i++) { const a = .3 + i * (TAU - .35) / 7; g.moveTo(0, 0); g.lineTo(Math.cos(a) * r * .8, Math.sin(a) * r * .8); }
  g.stroke();
  if (flower) {
    g.fillStyle = '#ffc2d1';
    for (let i = 0; i < 6; i++) { const a = i / 6 * TAU; g.beginPath(); g.ellipse(Math.cos(a) * r * .24, Math.sin(a) * r * .24, r * .22, r * .12, a, 0, TAU); g.fill(); }
    g.fillStyle = '#ff8fb1';
    for (let i = 0; i < 4; i++) { const a = i / 4 * TAU + .4; g.beginPath(); g.ellipse(Math.cos(a) * r * .12, Math.sin(a) * r * .12, r * .13, r * .08, a, 0, TAU); g.fill(); }
    g.fillStyle = '#ffd84a'; J.circ(g, 0, 0, r * .09);
  }
  g.restore();
}
function rock(g, x, y, r, k, col, foamDir) {
  const pts = J.blob(), rot = rr(0, TAU);
  g.fillStyle = 'rgba(255,255,255,.26)'; g.beginPath();
  if (foamDir === 'right') g.ellipse(x + r * .3, y, r * .8, r * 1.12, 0, -Math.PI / 2, Math.PI / 2);
  else g.ellipse(x, y - r * .3, r * 1.12, r * .8, 0, Math.PI, TAU);
  g.fill();
  g.fillStyle = 'rgba(4,60,62,.28)'; J.blobPath(g, x + 4 * k, y + 7 * k, r, pts, rot); g.fill();
  g.fillStyle = col[0]; J.blobPath(g, x, y, r, pts, rot); g.fill();
  g.save(); g.clip();
  g.fillStyle = col[1]; J.blobPath(g, x - r * .2, y - r * .24, r * .92, pts, rot); g.fill();
  g.fillStyle = col[2]; g.beginPath(); g.ellipse(x - r * .3, y - r * .38, r * .28, r * .16, -.5, 0, TAU); g.fill();
  g.fillStyle = 'rgba(96,165,74,.8)'; g.beginPath(); g.ellipse(x + r * .28, y - r * .02, r * .22, r * .13, .4, 0, TAU); g.fill();
  g.restore();
}
function koi(g, cx, cy, ang, L, t, sh) {
  const dx = Math.cos(ang), dy = Math.sin(ang), ox = cx + dx * .065 * L, oy = cy + dy * .065 * L;
  g.fillStyle = 'rgba(3,50,52,.24)'; g.beginPath(); g.ellipse(ox + sh * .55, oy + sh, L * .46, L * .22, ang, 0, TAU); g.fill();
  J.drawFish(g, ox, oy, ang, L, t, J.KOI, 0);
  return { hx: ox + dx * L * .5, hy: oy + dy * L * .5, tx: ox - dx * L * .45, ty: oy - dy * L * .45, dx, dy };
}
function ripples(g, x, y, r0, k) { for (let i = 0; i < 3; i++) { g.strokeStyle = `rgba(255,255,255,${.4 - i * .1})`; g.lineWidth = 3 * k; g.beginPath(); g.arc(x, y, r0 * (1 + i * .8), 0, TAU); g.stroke(); } }
function bush(g, x, y, r, k) {
  g.fillStyle = 'rgba(20,60,20,.28)'; J.circ(g, x + 4 * k, y + 6 * k, r);
  g.fillStyle = '#3c8a37'; J.circ(g, x, y, r); g.fillStyle = '#55a84a'; J.circ(g, x - r * .2, y - r * .22, r * .72); g.fillStyle = '#78c562'; J.circ(g, x - r * .38, y - r * .4, r * .3);
}
function flowerDot(g, x, y, f, col) {
  g.fillStyle = col; for (let i = 0; i < 5; i++) { const a = i / 5 * TAU; J.circ(g, x + Math.cos(a) * f * .34, y + Math.sin(a) * f * .34, f * .28); }
  g.fillStyle = '#ffd84a'; J.circ(g, x, y, f * .2);
}
function log(g, x, y, hl, th, a) {
  g.save(); g.translate(x, y); g.rotate(a);
  g.fillStyle = 'rgba(4,60,62,.28)'; J.rr(g, -hl + th * .35, -th / 2 + th * .3, hl * 2, th, th / 2); g.fill();
  g.fillStyle = '#7a4f2c'; J.rr(g, -hl, -th / 2, hl * 2, th, th / 2); g.fill();
  g.fillStyle = '#9c6a3d'; J.rr(g, -hl + th * .3, -th / 2 + th * .14, hl * 2 - th * .6, th * .36, th * .18); g.fill();
  g.fillStyle = '#d9b07a'; g.beginPath(); g.ellipse(hl - th * .28, 0, th * .26, th * .46, 0, 0, TAU); g.fill();
  g.fillStyle = '#5fae4c'; g.beginPath(); g.ellipse(-hl * .3, -th * .55, th * .36, th * .16, -.6, 0, TAU); g.fill();
  g.restore();
}
function title(g, x, y, size, align) {
  g.textBaseline = 'middle'; g.textAlign = align || 'center'; g.lineJoin = 'round';
  g.font = `700 ${Math.round(size)}px Fredoka`;
  g.fillStyle = 'rgba(4,60,62,.35)'; g.fillText('Jalpari', x + size * .06, y + size * .08);
  g.lineWidth = size * .12; g.strokeStyle = '#0a5b63'; g.strokeText('Jalpari', x, y);
  g.fillStyle = '#ffffff'; g.fillText('Jalpari', x, y);
  window.drawDottie(g, (align === 'left') ? x + size * .06 : x, y + size * .7, size * .42, align || 'center');
}
function banksH(g, w, h, k) {
  const bh = h * .1, edge = (x, top) => { const v = (Math.sin(x / k * .021) * 4 + Math.sin(x / k * .057 + 1.3) * 3) * k; return top ? bh + v : h - bh + v; };
  for (const top of [true, false]) {
    for (const [off, col] of [[0, '#efdca2'], [9 * k, '#5aa64a']]) {
      g.fillStyle = col; g.beginPath(); g.moveTo(-10, top ? -10 : h + 10);
      for (let x = -10; x <= w + 10; x += 8) g.lineTo(x, edge(x, top) + (top ? -off : off));
      g.lineTo(w + 10, top ? -10 : h + 10); g.closePath(); g.fill();
    }
    g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 2.5 * k; g.beginPath();
    for (let x = -10; x <= w + 10; x += 8) { const y = edge(x, top) + (top ? 3 * k : -3 * k); x === -10 ? g.moveTo(x, y) : g.lineTo(x, y); }
    g.stroke();
  }
  for (let i = 0; i < 9; i++) { bush(g, (i + .3 + rnd() * .4) * w / 9, bh * rr(.25, .5), rr(16, 24) * k, k); bush(g, (i + .2 + rnd() * .5) * w / 9, h - bh * rr(.25, .5), rr(16, 24) * k, k); }
  for (let i = 0; i < 6; i++) { flowerDot(g, rr(0, w), bh * rr(.3, .7), 13 * k, i % 2 ? '#ffffff' : '#ffc2d1'); flowerDot(g, rr(0, w), h - bh * rr(.3, .7), 13 * k, i % 2 ? '#ffc2d1' : '#ffffff'); }
}
function banksV(g, w, h, k) {
  const bw = w * .07, edge = (y, left) => { const v = (Math.sin(y / k * .021) * 3.2 + Math.sin(y / k * .057 + 1.3) * 2.2) * k; return left ? bw + v : w - bw - v; };
  for (const left of [true, false]) {
    for (const [off, col] of [[0, '#efdca2'], [8 * k, '#5aa64a']]) {
      g.fillStyle = col; g.beginPath(); g.moveTo(left ? -10 : w + 10, -10);
      for (let y = -10; y <= h + 10; y += 8) g.lineTo(edge(y, left) + (left ? -off : off), y);
      g.lineTo(left ? -10 : w + 10, h + 10); g.closePath(); g.fill();
    }
    g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 2.2 * k; g.beginPath();
    for (let y = -10; y <= h + 10; y += 8) { const x = edge(y, left) + (left ? 2 * k : -2 * k); y === -10 ? g.moveTo(x, y) : g.lineTo(x, y); }
    g.stroke();
  }
}
A.cover = function (w, h, kind) {
  seed = 41; const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d');
  if (kind === 'land') {
    const k = h / 540;
    water(g, w, h, 0, 0, 0, h, '#18b4a6', '#0c8a87', k);
    pad(g, .41 * w, .79 * h, 50 * k, 1.2, true); pad(g, .9 * w, .24 * h, 38 * k, 4, false); pad(g, .08 * w, .8 * h, 32 * k, 2.6, false);
    rock(g, .56 * w, .27 * h, 44 * k, k, J.ROCKS[0], 'right'); rock(g, .94 * w, .66 * h, 32 * k, k, J.ROCKS[2], 'right');
    log(g, .3 * w, .26 * h, 72 * k, 18 * k, 1.35);
    const ang = -.18, L = .24 * w;
    ripples(g, .7 * w - Math.cos(ang) * L * .62, .53 * h - Math.sin(ang) * L * .62, 16 * k, k);
    const f = koi(g, .7 * w, .53 * h, ang, L, 1.2, 16 * k);
    [[.14, 1], [.3, .85], [.46, .7]].forEach(([d, s]) => J.drawPelletAt(g, f.hx + Math.cos(ang) * L * d, f.hy + Math.sin(ang) * L * d - d * 22 * k, 12 * k * s));
    banksH(g, w, h, k);
    title(g, .055 * w, .52 * h, .135 * w, 'left');
  } else if (kind === 'port') {
    const k = w / 800;
    water(g, w, h, 0, 0, 0, h, '#17b2a5', '#0b8584', k);
    pad(g, .78 * w, .48 * h, 54 * k, 2, true); pad(g, .2 * w, .88 * h, 44 * k, .5, false); pad(g, .22 * w, .42 * h, 30 * k, 3.4, false);
    rock(g, .26 * w, .6 * h, 46 * k, k, J.ROCKS[1]); rock(g, .76 * w, .78 * h, 34 * k, k, J.ROCKS[0]);
    const ang = -Math.PI / 2 + .12, L = .44 * w;
    ripples(g, .52 * w - Math.cos(ang) * L * .62, .74 * h - Math.sin(ang) * L * .62, 16 * k, k);
    const f = koi(g, .52 * w, .74 * h, ang, L, 1.15, 18 * k);
    [[.14, 1], [.3, .85], [.46, .7]].forEach(([d, s]) => J.drawPelletAt(g, f.hx + Math.cos(ang) * L * d, f.hy + Math.sin(ang) * L * d, 13 * k * s));
    banksV(g, w, h, k);
    title(g, w / 2, .2 * h, .23 * w);
  } else {
    const k = w / 800;
    water(g, w, h, 0, 0, w, h, '#22c4b4', '#0a7c7d', k);
    pad(g, .86 * w, .86 * h, 120 * k, 2.4, true); pad(g, .1 * w, .62 * h, 70 * k, .6, false);
    const m = Math.min(w, h), wide = w > h * 1.1, ky = wide ? .68 * h : .62 * h;
    const ang = -Math.PI / 2 + .55, L = .5 * m;
    ripples(g, .48 * w - Math.cos(ang) * L * .62, ky - Math.sin(ang) * L * .62, 22 * k, k);
    const f = koi(g, .48 * w, ky, ang, L, 1.15, 22 * k);
    title(g, w / 2, (wide ? .15 : .17) * h, .22 * m);
  }
  return cv.toDataURL('image/png');
};
})();
