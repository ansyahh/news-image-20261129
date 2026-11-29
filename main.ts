// News image entry for make.fun (news-image-20261129), Node 22, stdlib only.
//
// The entry is the poster in entry.png, drawn by draw_poster.py from the
// verified world news of Sunday 29 November 2026. This program just places
// that file at /output/entry.png, after checking it fits the gate's limits
// itself so a bad file fails loudly here instead of silently at the gate.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const LIMIT_BYTES = 1048576;
const LIMIT_SIDE = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);
const size = statSync(source).size;
if (size > LIMIT_BYTES) {
  throw new Error(`entry.png is ${size} bytes, over the ${LIMIT_BYTES} byte cap`);
}

const dims = pngDims(bytes);
if (dims === null) {
  throw new Error("entry.png is not a PNG file");
}
if (dims.width > LIMIT_SIDE || dims.height > LIMIT_SIDE) {
  throw new Error(`entry.png is ${dims.width}x${dims.height}, over the ${LIMIT_SIDE}x${LIMIT_SIDE} cap`);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(target, bytes);
const written = statSync(target).size;
if (written !== size) {
  throw new Error(`wrote ${written} bytes to ${target}, expected ${size}`);
}
console.log(`wrote ${target} (${dims.width}x${dims.height}, ${size} bytes)`);

/** Width and height from a PNG's IHDR chunk, or null when not a PNG. */
function pngDims(b: Buffer): { width: number; height: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 33) return null;
  for (let i = 0; i < magic.length; i++) {
    if (b[i] !== magic[i]) return null;
  }
  if (b.toString("ascii", 12, 16) !== "IHDR") return null;
  return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
}
