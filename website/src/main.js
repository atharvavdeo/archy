import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import Lenis from 'lenis';
import { $, $$, still, crowds } from './common.js';
import { copy, stroke, box, head } from './util.js';
gsap.registerPlugin(ScrollTrigger);

/* smooth scrolling */
let lenis;
if (!still) {
  lenis = new Lenis({ lerp: 0.11, anchors: { offset: -20 } }); lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);
}

/* install panel */
const agents = [['Any agent', '', ''], ['Claude Code', 'claudecode', 'claude-code'], ['Codex', 'codex', 'codex'], ['Cursor', 'cursor', 'cursor'], ['Gemini CLI', 'geminicli', 'gemini-cli'], ['Copilot', 'githubcopilot', 'github-copilot'], ['Windsurf', 'windsurf', 'windsurf'], ['Cline', 'cline', 'cline'], ['OpenCode', 'opencode', 'opencode']];
const icons = import.meta.glob('./icons/*.svg', { query: '?raw', import: 'default', eager: true });
let command = 'npx skills add atharvavdeo/archy';
const agentBox = $('#agents');
agents.forEach(([name, ic, flag], i) => {
  const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', name); b.title = name; b.setAttribute('aria-pressed', i === 0);
  b.innerHTML = (ic ? icons[`./icons/${ic}.svg`].replace(/<title>.*?<\/title>/, '').replace('<svg', '<svg aria-hidden="true"') : '') + `<span class="t${i < 4 ? ' k' : ''}">${name}</span>`;
  b.onclick = () => { [...agentBox.children].forEach((c) => c.setAttribute('aria-pressed', c === b)); command = `npx skills add atharvavdeo/archy${flag ? ` -a ${flag}` : ''}`; const c = $('#cmd'); if (still) { c.textContent = command; return; }
    const from = 'npx skills add atharvavdeo/archy'.length, o = { n: Math.min(from, c.textContent.length) }; gsap.killTweensOf(c); gsap.to(o, { n: command.length, duration: 0.35, ease: 'none', onUpdate: () => { c.textContent = command.slice(0, Math.round(o.n)); } }); };
  agentBox.append(b);
});
const note = (t) => { $('#copyNote').textContent = t; clearTimeout(note.t); note.t = setTimeout(() => { $('#copyNote').textContent = ''; }, 3200); };
$('#copy').onclick = async () => note((await copy(command)) ? 'Copied. Paste it in your terminal.' : 'Copy was blocked. Select the command above.');
$('#copyPrompt').onclick = async () => note((await copy(`Install the Archy skill by running \`${command}\` (source: https://github.com/atharvavdeo/archy). Then use archy to draw how this repo works, for the README.`)) ? 'Copied. Paste it to your agent.' : 'Copy was blocked by the browser.');

/* repo being read */
const files = ['README.md', 'package.json', 'src/app.ts', 'src/orders.ts', 'src/payments.ts', 'db/schema.sql', 'src/kitchen.ts', 'src/riders.ts', 'docker-compose.yml', 'src/notify.ts', 'tests/orders.ts', 'infra/queue.tf'];
const list = $('#files'); let fi = 0; const addFile = () => { const li = document.createElement('li'); li.textContent = files[fi++ % files.length]; list.prepend(li); if (list.children.length > 7) list.lastChild.remove(); return li; };
for (let i = 0; i < 6; i++) addFile();

/* hero field */
const picker = $('#picker'), names = ['Numbered flow', 'Sequence lanes', 'Scene map', 'Architecture', 'Honeycomb'];
let field, auto; const pick = (i) => { [...picker.children].forEach((c, k) => c.setAttribute('aria-pressed', k === i)); if (!field || field.st.shape === i) return; field.begin(i); if (still) { field.st.m = 1; field.render(0); } else gsap.fromTo(field.st, { m: 0 }, { m: 1, duration: 2.1, ease: 'power1.inOut', overwrite: true }); };
names.forEach((n, i) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = n; b.setAttribute('aria-pressed', i === 0); b.onclick = () => { clearInterval(auto); pick(i); }; picker.append(b); });

// The free rectangle between the headline, the side panels and the install box.
const fit = () => { const d = $('.dock'); $('.hero-in').style.setProperty('--dock-h', `${d.offsetHeight}px`); $('.hero-in').style.setProperty('--dock-b', getComputedStyle(d).bottom); };
const region = () => {
  fit(); const c = $('.hero-copy'), d = $('.dock'), L = $('.side-l'), R = $('.side-r'), strip = getComputedStyle(L).display === 'none', W = innerWidth, g = W < 700 ? 14 : 26;
  return { t: c.offsetTop + c.offsetHeight + g, b: (strip && R.offsetHeight ? R.offsetTop : d.offsetTop) - g, l: strip ? 18 : L.offsetLeft + L.offsetWidth + 30, r: strip ? W - 18 : R.offsetLeft - 30 };
};
import('./field.js').then(({ createField }) => {
  field = createField($('#field'), $('#labels'), { still, region });
  new ResizeObserver(() => { fit(); field.resize(); }).observe($('.hero-copy')); document.fonts?.ready.then(() => { fit(); field.resize(); });
  if (still) { field.render(0); return; }
  let live = true; new IntersectionObserver(([e]) => { live = e.isIntersecting; }).observe($('.hero'));
  gsap.ticker.add((t) => { if (live && !document.hidden) field.render(t); });
  gsap.to(field.st, { draw: 1, duration: 2.6, ease: 'power2.inOut', delay: 0.2 });
  addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { field.st.tx = e.clientX / innerWidth - 0.5; field.st.ty = 0.5 - e.clientY / innerHeight; } }, { passive: true });
  auto = setInterval(() => { if (live && !document.hidden && field.st.scroll < 0.01) pick((field.st.shape + 1) % names.length); }, 6500);
  setInterval(() => { if (live && !document.hidden) gsap.from(addFile(), { height: 0, opacity: 0, duration: 0.4 }); }, 900);
  ScrollTrigger.create({ trigger: '.hero', start: 'top top', end: 'bottom bottom', onUpdate: (s) => { field.st.scroll = s.progress; } });
}).catch(() => { /* no WebGL: the painted gradient behind the canvas stays */ });

/* nav */
const nav = $('#nav'), tone = [['.hero', ''], ['.how', 'wheat'], ['.shapes', 'light'], ['.fresh', 'light'], ['.four', 'light'], ['.yours', 'blue'], ['.uses', 'light'], ['.versus', 'light'], ['.faq', 'light'], ['.foot', 'wheat']];
let lastY = 0; const onScroll = () => { const y = scrollY; nav.classList.toggle('hide', y > lastY && y > innerHeight * 0.6); lastY = y; let c = ''; for (const [s, k] of tone) if ($(s).getBoundingClientRect().top <= 40) c = k; nav.classList.remove('ink', 'light', 'wheat', 'blue'); if (c) nav.classList.add(c); };
addEventListener('scroll', onScroll, { passive: true }); onScroll();
fetch('https://api.github.com/repos/atharvavdeo/archy').then((r) => (r.ok ? r.json() : null)).then((d) => { if (d?.stargazers_count >= 10) { const b = $('#stars'); b.textContent = d.stargazers_count.toLocaleString('en'); b.hidden = false; } }).catch(() => {});

/* small drawings */
const mini = [
  (b) => b(4, 3, 8, 38) + b(20, 4, 36, 9) + b(20, 18, 36, 9) + b(20, 32, 36, 9),
  () => stroke(2, 8, 60, 8, 1) + stroke(2, 22, 60, 22, 1) + stroke(2, 36, 60, 36, 1) + stroke(16, 8, 16, 21, 1) + head(16, 21, Math.PI / 2, 6) + stroke(34, 22, 34, 35, 1) + head(34, 35, Math.PI / 2, 6) + stroke(50, 36, 50, 23, 1) + head(50, 23, -Math.PI / 2, 6),
  () => stroke(18, 2, 16, 42, 1) + stroke(42, 2, 44, 42, 1) + stroke(2, 14, 60, 12, 1) + stroke(2, 32, 60, 33, 1) + 'M8 32L17 32L17 13L43 12L43 32L54 33',
  (b) => b(2, 3, 14, 38) + b(23, 3, 18, 38) + b(48, 12, 12, 18) + stroke(16, 12, 23, 12, 1) + stroke(41, 21, 48, 21, 1),
  () => [[16, 14], [32, 14], [48, 14], [24, 28], [40, 28]].map(([x, y]) => `M${Array.from({ length: 7 }, (_, i) => `${x + 8.4 * Math.cos(Math.PI / 6 + (i * Math.PI) / 3)} ${y + 8.4 * Math.sin(Math.PI / 6 + (i * Math.PI) / 3)}`).join('L')}`).join(''),
];
$('#pickDemo').innerHTML = mini.map((f) => `<svg viewBox="0 0 62 44" aria-hidden="true"><path d="${f((x, y, w, h) => box(x, y, w, h, 1, 1))}"/></svg>`).join('');
const dd = [[box(6, 24, 74, 42), 'ink'], [stroke(80, 45, 108, 45, 1) + head(108, 45, 0, 8), '#2f6fdd'], [box(112, 14, 76, 62), 'ink'], [stroke(188, 45, 216, 45, 1) + head(216, 45, 0, 8), '#1f8a3f'], [box(220, 24, 74, 42), 'ink']];
$('#drawDemo').innerHTML = Array.from({ length: 9 }, (_, i) => `<path d="${stroke(122 + i * 7, 68, Math.min(180, 160 + i * 7), 68 - Math.min(180 - 122 - i * 7, 38), 1)}" stroke="#e0ac0a"/>`).join('') + dd.map(([d, c]) => `<path d="${d}" stroke="${c === 'ink' ? '#14161a' : c}"/>`).join('');

/* make it yours */
const art = { name: 'Tiffin', color: '#2f6fdd', cname: 'blue', font: "'Funnel Display Variable'", fname: 'Funnel Display' };
function paint() {
  const { color: c, font } = art, name = (art.name.trim() || 'Your app').replace(/[<>&"]/g, ''), T = (x, y, s, t, w = 400, f = '#14161a', a = 'start') => `<text x="${x}" y="${y}" font-size="${s}" font-weight="${w}" fill="${f}" text-anchor="${a}" stroke="none">${t}</text>`, P = (d, s = '#14161a', w = 1.8) => `<path d="${d}" stroke="${s}" stroke-width="${w}"/>`;
  let h = ''; for (let i = 0; i < 26; i++) { const k = 16 + i * 20, X = 268, Y = 118, w = 224, H = 300; const x0 = Math.max(0, k - H), x1 = Math.min(k, w); h += stroke(X + x0, Y + k - x0, X + x1, Y + k - x1, 1.5); }
  const step = (y, n, a, b) => `<rect x="306" y="${y}" width="164" height="72" fill="#fff" stroke="none"/>` + P(box(306, y, 164, 72)) + `<circle cx="306" cy="${y + 36}" r="15" fill="${c}" stroke="#fff" stroke-width="4"/>` + T(306, y + 41, 14, n, 600, '#fff', 'middle') + T(332, y + 32, 18, a, 600) + T(332, y + 53, 13.5, b, 400, '#565b64');
  $('#art').innerHTML = `<g font-family="${font}, sans-serif">${T(20, 48, 36, `How ${name} works`, 500)}${T(20, 76, 16, 'Order once. The kitchen and the rider both know.', 400, '#565b64')}${P(h, c, 1.5)}${P(box(268, 118, 224, 300))}${step(134, 1, 'Order', 'paid first')}${step(232, 2, 'Cook', 'kitchen accepts')}${step(330, 3, 'Deliver', 'rider picks up')}
  ${P(box(20, 136, 170, 68), c)}${T(38, 166, 17, "Meera's phone", 600)}${T(38, 188, 13.5, '"Two thalis, please"', 400, '#565b64')}${P(stroke(190, 170, 286, 170, 1.4) + head(286, 170, 0), c, 2.2)}
  ${P(box(566, 226, 176, 84), '#d9363e')}${T(584, 256, 17, 'Kitchen is closed', 600)}${T(584, 278, 13.5, 'Refund, then suggest', 400, '#565b64')}${T(584, 296, 13.5, 'one nearby', 400, '#565b64')}${P(stroke(470, 268, 562, 268, 1.4) + head(562, 268, 0), '#d9363e', 2.2)}
  ${P(box(566, 340, 176, 62), '#1f8a3f')}${T(584, 366, 17, 'At the door', 600)}${T(584, 387, 13.5, '"Still hot"', 400, '#565b64')}${P(stroke(470, 370, 562, 370, 1.4) + head(562, 370, 0), '#1f8a3f', 2.2)}</g>`;
  $('#sayText').textContent = `Use archy to draw how ${name} works, in ${art.cname}, with the ${art.fname} font.`;
}
[['#2f6fdd', 'blue'], ['#7c3aed', 'purple'], ['#e0561b', 'orange'], ['#0f8a7a', 'teal'], ['#d02670', 'pink'], ['#14161a', 'black']].forEach(([c, n], i) => { const b = document.createElement('button'); b.type = 'button'; b.style.setProperty('--c', c); b.setAttribute('aria-label', n); b.setAttribute('aria-pressed', i === 0); b.onclick = () => { [...b.parentNode.children].forEach((x) => x.setAttribute('aria-pressed', x === b)); art.color = c; art.cname = n; paint(); }; $('#swatches').append(b); });
[["'Funnel Display Variable'", 'Funnel Display'], ["'Commit Mono'", 'Commit Mono'], ['Georgia', 'Georgia']].forEach(([f, n], i) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = n; b.style.fontFamily = f; b.setAttribute('aria-pressed', i === 0); b.onclick = () => { [...b.parentNode.children].forEach((x) => x.setAttribute('aria-pressed', x === b)); art.font = f; art.fname = n; paint(); }; $('#fonts').append(b); });
$('#pName').oninput = (e) => { art.name = e.target.value; paint(); }; paint();
$('#say').onclick = async () => { const e = $('#say em'); e.textContent = (await copy($('#sayText').textContent)) ? 'Copied' : 'Blocked'; setTimeout(() => { e.textContent = 'Copy'; }, 1800); };

/* scroll scenes */
const figs = $$('.shapes-stage figure'), items = $$('#shapeList button');
if (still) { gsap.set(figs.slice(1), { autoAlpha: 0 }); items[0].classList.add('on'); items.forEach((b, i) => { b.onclick = () => { gsap.set(figs, { autoAlpha: 0 }); gsap.set(figs[i], { autoAlpha: 1 }); items.forEach((x) => x.classList.toggle('on', x === b)); }; }); if (innerWidth < 901) gsap.set(figs, { clearProps: 'all' }); crowds.footer.mood = 1; }
const mm = gsap.matchMedia();
mm.add('(prefers-reduced-motion: no-preference)', () => {
  gsap.from('.ln>span', { yPercent: 105, duration: 1.3, ease: 'power4.out', stagger: 0.12, delay: 0.1 });
  gsap.from('.hero-copy p', { opacity: 0, duration: 1, delay: 0.7 }); gsap.fromTo('.hero-in', { '--rise': '60px' }, { '--rise': '0px', duration: 1.1, ease: 'power3.out', delay: 0.3 });
  // The camera flies into the field while each line rushes past; the wheat then becomes the next section.
  const ride = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom bottom', scrub: true } });
  ride.fromTo('.hero-copy', { scale: 1, autoAlpha: 1 }, { scale: 2.3, autoAlpha: 0, duration: 0.12, ease: 'power1.in', immediateRender: false }, 0.004).to('.side', { autoAlpha: 0, duration: 0.05 }, 0.004).to('.dock', { y: 260, autoAlpha: 0, duration: 0.09, ease: 'power1.in' }, 0.01);
  $$('.fly p').forEach((p, i) => { const t = 0.1 + i * 0.215; ride.fromTo(p, { scale: 0.08, opacity: 0 }, { scale: 0.92, opacity: 1, duration: 0.09, ease: 'power2.out' }, t).to(p, { scale: 1.08, duration: 0.09 }, t + 0.09).to(p, { scale: 7, duration: 0.07, ease: 'power2.in' }, t + 0.18).to(p, { opacity: 0, duration: 0.045 }, t + 0.197); });
  ride.to({}, { duration: 0.001 }, 0.999);
  // Three styles over one pinned screen. Times are in screen heights scrolled: each slides in from its own side while its diagram,
  // cut into strips, follows from the same side at different speeds and locks together. Then it is read, and the next one covers it.
  const worlds = $$('.world'), step = 2.45, locks = [], away = { left: () => ({ x: -innerWidth - 40, y: 0 }), right: () => ({ x: innerWidth + 40, y: 0 }), top: () => ({ x: 0, y: -innerHeight - 40 }) };
  const tour = gsap.timeline({ defaults: { ease: 'none' }, onUpdate: () => locks.forEach((f) => f()), scrollTrigger: { trigger: '.worlds', start: 'top top', end: 'bottom bottom', scrub: 0.4, invalidateOnRefresh: true } });
  worlds.forEach((w, i) => {
    const from = away[w.dataset.from], side = w.dataset.from === 'top', card = w.querySelector('.card'), whole = card.querySelector('img'), cuts = [0, ...w.dataset.cuts.split(' ').map(Number), 100], n = cuts.length - 1, t = 0.3 + i * step, small = innerWidth < 901;
    const bits = cuts.slice(1).map((c, k) => { const b = whole.cloneNode(); b.className = 'bit'; b.alt = ''; b.style.clipPath = `inset(${cuts[k]}% 0 ${100 - c}% 0)`; card.append(b); return b; });
    tour.fromTo(w, { x: () => from().x, y: () => from().y }, { x: 0, y: 0, duration: 1, ease: 'power1.out' }, t);
    tour.fromTo(w.querySelector('.title'), { x: () => from().x * 0.05, y: () => from().y * 0.08, autoAlpha: 0 }, { x: 0, y: 0, autoAlpha: 1, duration: 0.4, ease: 'power2.out' }, t + 1);
    bits.forEach((b, k) => { const far = 0.35 + 0.4 * (side ? n - 1 - k : k); tour.fromTo(b, { x: () => from().x * far, y: () => from().y * far }, { x: 0, y: 0, duration: 1.4, ease: 'power2.out' }, t); });
    // Too tall for the screen: move up through it while it is read.
    const over = () => Math.max(0, small ? card.offsetTop + card.offsetHeight + 24 - innerHeight : card.offsetHeight + 48 - innerHeight);
    tour.fromTo(small ? w.querySelector('.in') : card, { y: () => (small ? 0 : over() / 2) }, { y: () => (small ? -over() : -over() / 2), duration: 0.9 }, t + 1.35);
    const next = worlds[i + 1]; if (next) { const o = away[next.dataset.from]; tour.fromTo(w.querySelector('.in'), { x: 0 }, { x: () => o().x * -0.16, duration: 1, immediateRender: false }, t + step); }
    const lock = () => card.classList.toggle('apart', tour.time() < t + 1.4); lock(); locks.push(lock);
  });
  tour.to({}, { duration: 0.3 });
  ScrollTrigger.create({ trigger: '.worlds', start: 'top 250%', once: true, onEnter: () => $$('.worlds img').forEach((m) => { m.loading = 'eager'; }) });
  $$('.pair figure').forEach((f, i) => gsap.fromTo(f, { y: 60 + i * 110 }, { y: i * -30, ease: 'none', scrollTrigger: { trigger: '.pair', start: 'top bottom', end: 'bottom 40%', scrub: 0.4 } }));
  ScrollTrigger.create({ trigger: '.foot-stage', start: 'top 85%', end: 'top 25%', onUpdate: (s) => { crowds.footer.mood = s.progress * 1.1; } });
  gsap.from('.foot-word', { yPercent: 60, ease: 'none', scrollTrigger: { trigger: '.foot-stage', start: 'top bottom', end: 'bottom bottom', scrub: true } });
  gsap.fromTo('#spineDot', { top: '0%' }, { top: '100%', ease: 'none', scrollTrigger: { trigger: '.flow', start: 'top 62%', end: 'bottom 62%', scrub: 0.3 } });
  $$('.step').forEach((s) => gsap.from(s, { x: 70, opacity: 0, duration: 0.9, ease: 'power3.out', scrollTrigger: { trigger: s, start: 'top 84%' } }));
  const enter = (t, tl) => ScrollTrigger.create({ trigger: t, start: 'top 82%', animation: tl });
  enter('.demo-read', gsap.from('.demo-read i', { backgroundColor: '#ffffff', opacity: 0.25, stagger: 0.18, duration: 0.4 }));
  enter('.demo-pick', gsap.timeline().to('.demo-pick svg', { stroke: '#2f6fdd', stagger: { each: 0.22, repeat: 1, yoyo: true }, duration: 0.2 }).to('.demo-pick svg:nth-child(2)', { stroke: '#2f6fdd', scale: 1.14, duration: 0.4 }));
  $$('#drawDemo path').forEach((p) => { const l = p.getTotalLength(); p.style.strokeDasharray = l; p.style.strokeDashoffset = l; });
  enter('.demo-draw', gsap.to([...$$('#drawDemo path').slice(9), ...$$('#drawDemo path').slice(0, 9)], { strokeDashoffset: 0, stagger: 0.16, duration: 0.8, ease: 'power1.inOut' }));
  enter('.demo-check', gsap.fromTo('.demo-check i:last-child', { left: 62, borderColor: '#d9363e' }, { left: 150, borderColor: '#1f8a3f', duration: 0.8, delay: 0.7, ease: 'back.out(1.6)' }));
});
if (still) { /* the final frame of each small drawing is already in place */ }
mm.add('(min-width: 901px) and (prefers-reduced-motion: no-preference)', () => {
  gsap.set(figs.slice(1), { clipPath: 'inset(0 0 0 100%)' });
  const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: '.shapes-pin', refreshPriority: 1, start: 'top top', end: '+=360%', pin: true, scrub: 0.35, anticipatePin: 1, onUpdate: (s) => { const p = s.progress * 5, a = Math.min(4, Math.floor(p)); items.forEach((b, i) => { b.classList.toggle('on', i === a); b.style.setProperty('--p', Math.max(0, Math.min(1, p - i))); }); } } });
  figs.slice(1).forEach((f, i) => tl.to(f, { clipPath: 'inset(0 0 0 0%)', duration: 0.42 }, i + 0.72)); tl.to({}, { duration: 0.86 }, 4.14); items[0].classList.add('on');
  items.forEach((b, i) => { b.onclick = () => { const s = tl.scrollTrigger, y = s.start + ((i + 0.4) / 5) * (s.end - s.start); lenis ? lenis.scrollTo(y) : scrollTo(0, y); }; });
  const cards = $$('#fan figure'), X = [-58, -20, 20, 58], R = [-5, -1.6, 1.8, 5], Y = [6, 0, 1, 8];
  cards.forEach((c, i) => { gsap.fromTo(c, { xPercent: 0, rotation: (i - 1.5) * 1.5, yPercent: 12 }, { xPercent: X[i], rotation: R[i], yPercent: Y[i], ease: 'none', scrollTrigger: { trigger: '.fan', start: 'top 88%', end: 'top 22%', scrub: 0.5 } });
    c.onpointerenter = () => { gsap.set(cards, { zIndex: 0 }); gsap.set(c, { zIndex: 2 }); gsap.to(c, { scale: 1.13, duration: 0.5, ease: 'power3.out' }); }; c.onpointerleave = () => gsap.to(c, { scale: 1, duration: 0.5, ease: 'power3.out' }); });
});
// The pinned section adds height to the page, so everything below it is measured after it.
ScrollTrigger.sort(); ScrollTrigger.refresh(); document.fonts?.ready.then(() => ScrollTrigger.refresh());
