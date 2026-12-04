// News-image v2 entry (Node 22, standard library only).
//
// The front page itself is the file entry.png beside this program: it was
// drawn locally from the verified ledger in STORIES.md (see render.py) and
// this program only copies it to the grader's output directory, so both
// runs write exactly the same bytes.
//
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { closeSync, copyFileSync, fstatSync, mkdirSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const dst = join(outDir, 'entry.png');

// Make sure the destination folder exists first: a fresh output
// directory (which the grader may hand us empty) would otherwise make
// the copy below fail with ENOENT.
mkdirSync(outDir, { recursive: true });

copyFileSync(src, dst);

// Local guardrail, not the gate itself: name on stderr any gate limit the
// picture is past (over 1 MiB, or over 1024 by 1024 pixels), so a local
// run shows the problem before the entry is submitted.
for (const line of pngLimitNotes(dst)) console.error(line);


/**
 * One note per gate limit the PNG at `file` is past: its byte size, or its
 * pixel size read from the PNG header (IHDR), or a note when the file is
 * not a PNG at all. Empty when the picture is within every limit.
 */
function pngLimitNotes(file: string): string[] {
  const fd = openSync(file, 'r');
  let head: Buffer;
  let bytes: number;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 32));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const notes: string[] = [];
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = head.length >= 24 && magic.every((v, i) => head[i] === v);
  if (!isPng) {
    notes.push(`main.ts: entry.png is not a PNG file`);
    return notes;
  }
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (bytes > 1048576) notes.push(`main.ts: entry.png is ${bytes} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) notes.push(`main.ts: entry.png is ${width}x${height} pixels (max 1024x1024)`);
  return notes;
}
