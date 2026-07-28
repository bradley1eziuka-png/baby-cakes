// Converts client HEIC/JPEG source photos into web-ready WebP + JPEG fallbacks.
// Run: node build-images.mjs
import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import sharp from 'sharp';

const SRC = 'Pictures';
const OUT = 'images';
const TMP = '.img-tmp';

// Excluded on purpose:
//   Testimonial 1/2/3 - identifiable minors, no published consent
//   Gallery 2         - Fourth of July signage clashes with the editorial direction
//   Ted               - testimonials run text-only, and a child is visible in frame
//   Services optional - Sundae Bar, unconfirmed as a fifth service
const ASSETS = [
  { src: '5 dishes.jpeg',      name: 'pancake-flight' },
  { src: 'Hand holding.heic',  name: 'pancake-detail' },
  { src: 'Gallery 1.heic',     name: 'cart-outdoor' },
  { src: 'Gallery 3.HEIC',     name: 'cart-indoor' },
  { src: 'Gallery-4.HEIC',     name: 'ramen-setup' },
  { src: 'Ramen bar.HEIC',     name: 'ramen-bowl' },
  { src: 'Gallery 5.HEIC',     name: 'mimosa-cart' },
  { src: 'Blue shirt.heic',    name: 'guest-pancakes' },
  { src: 'Blue dress.heic',    name: 'guest-outdoor' },
  { src: 'Team photo 1.heic',  name: 'team-crew' },
  { src: 'Team photo 2.jpeg',  name: 'team-duo' },
  { src: 'Brittnay.png',       name: 'brittnay' },
  { src: 'Hero main.png',      name: 'hero-main' },
  { src: 'Hero corner.png',    name: 'hero-corner' },
];

const WIDTHS = [1600, 1000, 640];

mkdirSync(OUT, { recursive: true });
mkdirSync(TMP, { recursive: true });

for (const { src, name } of ASSETS) {
  const from = join(SRC, src);
  if (!existsSync(from)) {
    console.warn(`missing: ${from}`);
    continue;
  }

  // sips is the only thing on macOS that reads HEIC and honours EXIF rotation,
  // so everything routes through a full-resolution JPEG first.
  const staged = join(TMP, `${name}.jpg`);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '100', from, '--out', staged]);

  // sips leaves the EXIF orientation tag in place rather than baking the
  // rotation into the pixels, so every sharp pipeline has to .rotate() first
  // or the portrait shots come out on their side.
  const meta = await sharp(staged).rotate().toBuffer({ resolveWithObject: true })
    .then(r => r.info);

  for (const w of WIDTHS) {
    if (w > meta.width * 1.2) continue; // don't upscale past a fifth over native
    await sharp(staged).rotate().resize({ width: w, withoutEnlargement: true })
      .webp({ quality: 82 }).toFile(join(OUT, `${name}-${w}.webp`));
  }
  await sharp(staged).rotate().resize({ width: 1000, withoutEnlargement: true })
    .jpeg({ quality: 80, mozjpeg: true }).toFile(join(OUT, `${name}.jpg`));

  console.log(`${name.padEnd(18)} ${meta.width}x${meta.height}`);
}

rmSync(TMP, { recursive: true, force: true });
console.log('\ndone');
