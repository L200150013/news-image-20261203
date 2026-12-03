// The World in One Day — Thursday 3 December 2026 (Node 22, stdlib only).
// The front page lives in entry.png beside this file; this program only
// carries it to /output/entry.png and double-checks the gate limits itself
// (PNG, at most 1 MiB, at most 1024 by 1024) so a bad file fails loudly here
// instead of silently at the gate. Nothing is fetched, nothing is timed:
// the same bytes go out on every run, so two runs are byte-identical.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SOURCE = new URL("./entry.png", import.meta.url);
const TARGET = join(OUT_DIR, "entry.png");

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, TARGET);

// Read the PNG header back and refuse on stderr when the gate would refuse.
const head = readFileSync(TARGET);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngMagic.every((v, i) => head[i] === v);
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
const problems: string[] = [];
if (!isPng) problems.push("not a PNG");
if (head.length > 1048576) problems.push(`too big: ${head.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024) problems.push(`too large: ${width}x${height} (max 1024x1024)`);
if (problems.length > 0) {
  console.error(`entry.png refused: ${problems.join("; ")}`);
  process.exit(1);
}
console.log(`wrote ${TARGET} (${head.length} bytes, ${width}x${height})`);
