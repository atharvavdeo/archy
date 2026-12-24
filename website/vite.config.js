import { defineConfig } from 'vite';
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';

// SITE_URL is the public address without a trailing slash; BASE is the path it is served from.
// On Vercel the production address is filled in automatically.
const vercel = process.env.VERCEL_PROJECT_PRODUCTION_URL;
const SITE = (process.env.SITE_URL || (vercel ? `https://${vercel}` : 'https://atharvavdeo.github.io/archy')).replace(/\/$/, '');
const BASE = process.env.BASE_PATH || new URL(SITE + '/').pathname;
const guides = existsSync('guides') ? readdirSync('guides') : [];
const strip = (s) => s.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();

const page = {
  name: 'archy-page',
  transformIndexHtml: {
    order: 'pre',
    handler(html) {
      html = html
        .replace(/\{\{icon:(\w+)\}\}/g, (_, n) => readFileSync(`src/icons/${n}.svg`, 'utf8').replace(/<title>.*?<\/title>/, '').replace('<svg', '<svg aria-hidden="true"'))
        .replace(/\{\{part:(\w+)\}\}/g, (_, n) => readFileSync(`src/parts/${n}.html`, 'utf8'))
        .replaceAll('{{site}}', SITE).replaceAll('{{base}}', BASE);
      // The FAQ data search engines read is built from the FAQ people see.
      const qa = [...html.matchAll(/<details[^>]*>\s*<summary>([\s\S]*?)<\/summary>([\s\S]*?)<\/details>/g)];
      const faq = { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: qa.map(([, q, a]) => ({ '@type': 'Question', name: strip(q), acceptedAnswer: { '@type': 'Answer', text: strip(a) } })) };
      return html.replace('{{faq}}', JSON.stringify(faq));
    },
  },
  closeBundle() {
    const urls = ['/', ...guides.map((g) => `/guides/${g}/`)];
    const pictures = (u) => [...new Set([...readFileSync(`dist${u}index.html`, 'utf8').matchAll(/img\/([\w-]+-1600\.webp)/g)].map((m) => m[1]))].map((f) => `<image:image><image:loc>${SITE}/img/${f}</image:loc></image:image>`).join('');
    const today = new Date().toISOString().slice(0, 10);
    writeFileSync('dist/sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n${urls.map((u) => `  <url><loc>${SITE}${u}</loc><lastmod>${today}</lastmod>${pictures(u)}</url>`).join('\n')}\n</urlset>\n`);
    writeFileSync('dist/robots.txt', `User-agent: *\nAllow: /\n\nSitemap: ${SITE}/sitemap.xml\n`);
    writeFileSync('dist/llms.txt', readFileSync('src/llms.txt', 'utf8').replaceAll('{{site}}', SITE));
  },
};

export default defineConfig({
  base: BASE,
  plugins: [page],
  build: { target: 'es2022', chunkSizeWarningLimit: 900, rollupOptions: { input: { main: resolve('index.html'), ...Object.fromEntries(guides.map((g) => [g, resolve('guides', g, 'index.html')])) } } },
});
