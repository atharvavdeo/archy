import './style.css';
import { inject } from '@vercel/analytics';
import { $, $$, sketch, copy, crowd } from './util.js';
export const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const base = import.meta.env.BASE_URL;
if (import.meta.env.PROD) inject({ mode: 'production' }); // page views in Vercel Web Analytics

const redraw = () => $$('[data-sk]').forEach(sketch);
redraw(); document.fonts?.ready.then(redraw);
const ro = new ResizeObserver((es) => es.forEach((e) => sketch(e.target))); $$('[data-sk]').forEach((e) => ro.observe(e));
if (!still) $$('button[data-sk],a[data-sk],.step,.fan figure').forEach((el) => el.addEventListener('pointerenter', () => { let n = 0; const t = setInterval(() => { sketch(el); if (++n > 3) clearInterval(t); }, 90); }));

$$('[data-copy]').forEach((b) => b.addEventListener('click', async () => {
  const out = b.querySelector('.cmd-act,em'), ok = await copy(b.dataset.copy); out.textContent = ok ? 'Copied' : 'Select it'; setTimeout(() => { out.textContent = 'Copy'; }, 1800);
}));
const urls = [`${base}img/crowd-puzzled.webp`, `${base}img/crowd-happy.webp`];
export const crowds = Object.fromEntries($$('[data-crowd]').map((c) => [c.dataset.crowd, crowd(c, urls, still)]));
export { $, $$ };

/* click a diagram to see it large */
const dlg = document.createElement('dialog'); dlg.setAttribute('aria-label', 'Large diagram'); document.body.append(dlg); dlg.onclick = () => dlg.close();
$$('.zoom').forEach((a) => a.addEventListener('click', (e) => { if (e.metaKey || e.ctrlKey || !dlg.showModal) return; e.preventDefault(); const i = new Image(); i.src = a.href; i.alt = a.querySelector('img').alt; dlg.replaceChildren(i); dlg.showModal(); }));
