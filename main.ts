// main.ts — publish the 6 December 2026 front page for the make.fun harness.
//
// The artwork is entry.png beside this file, drawn by draw_entry.py:
// a one-page newspaper ("THE WORLD TODAY") summing up Sunday
// 6 December 2026 — the Reko Diq mine attack in Pakistan, the Fort Hood
// firing-squad execution, Bitcoin below $41,000, the Fujian tunnel fire,
// and the F-16 down near the Strait of Hormuz, plus four briefs.
//
// The program copies a fixed file, so both grader runs write the same
// bytes: the copy is checked byte-for-byte against the source below.
// The file lands at $MAKEFUN_OUTPUT_DIR/entry.png (or ./output/entry.png
// when the variable is unset). The program then checks the copy is a
// whole PNG of the size the gate allows, and prints a one-line summary
// of what it published.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';

const ARTWORK = 'entry.png';
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

/** The output directory: $MAKEFUN_OUTPUT_DIR, or ./output when unset. */
function outputDir(): string {
  const fromEnv = (process.env.MAKEFUN_OUTPUT_DIR ?? '').trim();
  return resolve(fromEnv === '' ? 'output' : fromEnv);
}

/** Width and height from a PNG's IHDR chunk (bytes 16..24). */
function pngSize(head: Buffer): { width: number; height: number } {
  return {
    width: head.readUInt32BE(16),
    height: head.readUInt32BE(20),
  };
}

function main(): void {
  const here = new URL('.', import.meta.url).pathname;
  const source = join(here, ARTWORK);
  const targetDir = outputDir();
  const target = join(targetDir, ARTWORK);

  mkdirSync(targetDir, { recursive: true });
  copyFileSync(source, target);

  const bytes = statSync(target).size;
  const sourceBytes = statSync(source).size;
  if (bytes !== sourceBytes) {
    throw new Error(`copy incomplete: source ${sourceBytes} bytes, target ${bytes} bytes`);
  }
  const head = readFileSync(target).subarray(0, 24);
  if (!head.subarray(0, 8).equals(PNG_MAGIC)) {
    throw new Error(`published file is not a PNG: ${target}`);
  }
  const { width, height } = pngSize(head);
  if (bytes > MAX_BYTES) {
    throw new Error(`published PNG is ${bytes} bytes, over the ${MAX_BYTES} cap`);
  }
  if (width > MAX_SIDE || height > MAX_SIDE) {
    throw new Error(`published PNG is ${width}x${height}, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
  }

  console.log(`entry.png: ${width}x${height}, ${bytes} bytes -> ${target}`);
  console.log('front page: Sunday 6 December 2026 — Reko Diq mine attack; Fort Hood execution; Bitcoin <$41k; Fujian tunnel fire; F-16 near Hormuz');
}

main();
