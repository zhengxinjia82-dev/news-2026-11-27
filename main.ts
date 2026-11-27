// A working news-image-daily entry (Node 22, standard library only): its image is the entry.png beside this file, and
// the program copies it to /output/entry.png. The image sums up Friday 27 November 2026 in one newspaper front page:
// 33 dated stories, 9 regions, 15 fields, drawn by draw.py (Pillow) from stories.json. The gate takes a whole PNG of
// at most 1 MiB and 1024 by 1024 pixels, and the judge sees exactly the bytes copied.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const bytes = readFileSync(src);
// A whole PNG: magic 89 50 4E 47 0D 0A 1A 0A, and the IEND chunk at the end.
const PNG_MAGIC = '89504e470d0a1a0a';
if (bytes.length < 12 || bytes.subarray(0, 8).toString('hex') !== PNG_MAGIC) {
  throw new Error('entry.png is not a PNG');
}
if (bytes.subarray(bytes.length - 8, bytes.length - 4).toString('ascii') !== 'IEND') {
  throw new Error('entry.png has no IEND trailer');
}
copyFileSync(src, join(outDir, 'entry.png'));
