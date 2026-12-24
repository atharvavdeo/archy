const NS = 'http://www.w3.org/2000/svg';
export const $ = (s, r = document) => r.querySelector(s);
export const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const j = (a) => (Math.random() - 0.5) * a;

// One wobbly pen stroke, drawn twice, the way Archy draws every line.
export function stroke(x1, y1, x2, y2, a = 2.2) {
  let d = ''; for (let i = 0; i < 2; i++) { const mx = (x1 + x2) / 2 + j(a * 1.6), my = (y1 + y2) / 2 + j(a * 1.6); d += `M${x1 + j(a)} ${y1 + j(a)}Q${mx} ${my} ${x2 + j(a)} ${y2 + j(a)}`; } return d;
}
export const box = (x, y, w, h, a = 2.2, o = 2) => stroke(x - o, y, x + w + o, y, a) + stroke(x + w, y - o, x + w, y + h + o, a) + stroke(x + w + o, y + h, x - o, y + h, a) + stroke(x, y + h + o, x, y - o, a);
export const head = (x, y, ang, s = 11) => [2.6, -2.6].map((d) => stroke(x, y, x + Math.cos(ang + d) * s, y + Math.sin(ang + d) * s, 0.8)).join('');

export function sketch(el) {
  let s = el.querySelector(':scope > .sk');
  if (!s) { s = document.createElementNS(NS, 'svg'); s.setAttribute('class', 'sk'); s.setAttribute('aria-hidden', 'true'); s.append(document.createElementNS(NS, 'path')); el.append(s); }
  const w = el.offsetWidth, h = el.offsetHeight; if (w) s.firstChild.setAttribute('d', box(6, 6, w, h, 2.4, 4));
}

export async function copy(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch {
    const t = document.createElement('textarea'); t.value = text; t.style.cssText = 'position:fixed;opacity:0'; document.body.append(t); t.select();
    let ok = false; try { ok = document.execCommand('copy'); } catch { /* clipboard blocked */ } t.remove(); return ok;
  }
}

// A crowd of people facing you. mood 0 = puzzled, 1 = happy.
export function crowd(canvas, urls, still) {
  const ctx = canvas.getContext('2d'), S = 300, img = urls.map((u) => Object.assign(new Image(), { src: u }));
  let peeps = [], W = 0, H = 0, dpr = 1, mx = -9999, on = false, raf = 0, last = 0; const api = { mood: 0 };
  const build = () => {
    W = canvas.clientWidth; H = canvas.clientHeight; dpr = Math.min(devicePixelRatio, 2); canvas.width = W * dpr; canvas.height = H * dpr; peeps = [];
    const size = Math.max(118, Math.min(H * 0.6, W * 0.15)), rows = 4;
    for (let r = 0; r < rows; r++) { const gap = size * 0.6, n = Math.ceil(W / gap) + 3;
      for (let i = 0; i < n; i++) peeps.push({ r, i, k: (i * 5 + r * 11) % 28, x: (i - 1 + (r % 2) * 0.5) * gap + j(gap * 0.3), span: n * gap, y: H - size * 0.8 - (rows - 1 - r) * size * 0.27 + j(size * 0.14), s: size * (0.9 + r * 0.05), v: (r % 2 ? 1 : -1) * (5 + r * 2), ph: Math.random() * 7, sp: 1.3 + Math.random(), t: Math.random(), hop: 0 }); }
  };
  const draw = (now) => {
    const dt = Math.min(0.05, (now - last) / 1000 || 0); last = now; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    for (const p of peeps) {
      if (!still) { p.x += p.v * dt; if (p.x < -p.s * 1.1) p.x += p.span; if (p.x > p.span - p.s * 0.4) p.x -= p.span; }
      const near = Math.abs(p.x + p.s / 2 - mx) < p.s * 0.55 ? 1 : 0, glad = api.mood > p.t * 0.9 + 0.05; p.hop += ((near || 0) - p.hop) * 0.12;
      const bob = still ? 0 : Math.sin(now / 1000 * p.sp * (glad ? 3.4 : 1.2) + p.ph) * (glad ? 5 : 2.2), im = img[glad ? 1 : 0];
      if (im.complete && im.naturalWidth) ctx.drawImage(im, (p.k % 7) * S + 2, Math.floor(p.k / 7) * S + 2, S - 4, S - 4, p.x, p.y + bob - p.hop * p.s * 0.17, p.s, p.s);
    }
    if (on && !still) raf = requestAnimationFrame(draw);
  };
  new ResizeObserver(() => { build(); draw(performance.now()); }).observe(canvas);
  new IntersectionObserver(([e]) => { cancelAnimationFrame(raf); on = e.isIntersecting; if (on) raf = requestAnimationFrame(draw); }).observe(canvas);
  img.forEach((i) => i.addEventListener('load', () => draw(performance.now())));
  addEventListener('pointermove', (e) => { const r = canvas.getBoundingClientRect(); mx = e.clientY > r.top ? e.clientX - r.left : -9999; }, { passive: true });
  return api;
}
