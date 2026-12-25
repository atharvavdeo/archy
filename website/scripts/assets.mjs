// Builds the crowd sprite sheets and the web-sized gallery images.
import sharp from 'sharp';
import { createAvatar } from '@dicebear/core';
import { openPeeps } from '@dicebear/collection';

const N = 28, COLS = 7, SIZE = 300, INK = '14161a';
const heads = ['flatTop', 'bun', 'bangs', 'short1', 'long', 'grayShort', 'turban', 'mediumBangs', 'noHair1', 'pomp', 'hijab', 'afro', 'medium1', 'hatBeanie', 'short3', 'longBangs', 'grayBun', 'mohawk', 'mediumStraight', 'short5', 'bantuKnots', 'noHair2', 'longCurly', 'hatHip', 'cornrows', 'medium3', 'shaved2'];
const moods = {
  puzzled: ['blank', 'suspicious', 'concerned', 'serious', 'solemn', 'tired', 'contempt', 'concernedFear'],
  happy: ['smile', 'smileBig', 'cute', 'lovingGrin1', 'smileTeethGap', 'awe', 'cheeky', 'smileLOL'],
};
for (const [mood, faces] of Object.entries(moods)) {
  const parts = await Promise.all(Array.from({ length: N }, async (_, i) => {
    const svg = createAvatar(openPeeps, {
      seed: `archy-${i * 7}`, face: [faces[(i * 3) % faces.length]],
      head: heads[(i * 5) % heads.length] ? [heads[(i * 5) % heads.length]] : undefined, skinColor: ['ffffff'], clothingColor: [i % 3 ? 'ffffff' : INK], headContrastColor: [i % 5 ? INK : 'ffffff'],
      accessoriesProbability: i % 4 === 0 ? 100 : 0, accessories: ['glasses', 'glasses2', 'glasses3', 'glasses4'],
      facialHairProbability: i % 5 === 1 ? 100 : 0, maskProbability: 0,
    }).toString();
    const art = await sharp(Buffer.from(svg), { density: 200 }).resize(SIZE - 16, SIZE - 16).extend({ top: 8, bottom: 8, left: 8, right: 8, background: '#0000' }).png().toBuffer();
    // A white outline, like a cut-out sticker, keeps dark hair readable in a crowd.
    const halo = await sharp(await sharp(art).extractChannel('alpha').blur(3).linear(6, -90).png().toBuffer()).toColourspace('b-w').raw().toBuffer();
    const white = await sharp({ create: { width: SIZE, height: SIZE, channels: 3, background: '#fff' } }).joinChannel(halo, { raw: { width: SIZE, height: SIZE, channels: 1 } }).png().toBuffer();
    const input = await sharp(white).composite([{ input: art }]).png().toBuffer();
    return { input, left: (i % COLS) * SIZE, top: Math.floor(i / COLS) * SIZE };
  }));
  await sharp({ create: { width: COLS * SIZE, height: (N / COLS) * SIZE, channels: 4, background: '#0000' } })
    .composite(parts).webp({ quality: 82, alphaQuality: 90 }).toFile(`public/img/crowd-${mood}.webp`);
}
const G = '../docs/showcase/', A = '../skills/archy/assets/';
const D = 'art/';
const imgs = {
  iceberg: D + 'iceberg.png', waterfall: D + 'waterfall.png', bisect: D + 'bisect.png', cycle: D + 'cycle.png',
  'hand-marker': A + 'example-hand-marker.png', 'hand-notebook': A + 'example-hand-notebook.jpg', 'hand-wash': A + 'example-hand-wash.jpg',
  'hand-warli': A + 'example-hand-warli.jpg', 'hand-woodblock': A + 'example-hand-woodblock.jpg',
  system: A + 'example-system.png',
  flow: G + 'google-drive-sync.png', lanes: G + 'razorpay-payment.png', architecture: G + 'webex-architecture.png',
  map: A + 'example-scene.png', honeycomb: A + 'example-honeycomb.png',
  'sakring-1': G + '1-how-it-works.png', 'sakring-2': G + '2-who-talks-to-whom.png', 'sakring-3': G + '3-made-of.png', 'sakring-4': G + '4-new-country.png',
};
await Promise.all(Object.entries(imgs).flatMap(([n, p]) => [1600, 800].map((w) =>
  sharp(p).resize({ width: w }).webp({ quality: w > 800 ? 86 : 80 }).toFile(`public/img/${n}-${w}.webp`))));
