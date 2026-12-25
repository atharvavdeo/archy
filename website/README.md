# Archy website

Static site built with Vite, three.js, GSAP and Lenis.

- `npm install`, then `npm run dev` to work on it and `npm run build` to write `dist/`.
- Live at https://archy-skill.vercel.app. Set `SITE_URL` to build for another address.
- Publish with `vercel deploy --prod` from this folder.
- `node scripts/assets.mjs` rebuilds the images in `public/img`. `scripts/diagrams.py` draws the four pictures in `art/`.
- `scripts/layers.py` paints the loose layers of the scrolling watercolour, woodblock and Warli scenes with the skill's own code. They are saved as `public/img/world-*.webp`, with half-size `-s` copies for phones.
- Crowd drawings: Open Peeps by Pablo Stanley, CC0.
