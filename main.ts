import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The entry image lives next to this file in the repository.
// Resolve it from this file's own location, never from the
// process working directory: the grader runs `node /bot/main.ts`
// with cwd `/`, so a relative path would point at the wrong place.
const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

if (!existsSync(source)) {
  throw new Error(`entry image missing next to main.ts: ${source}`);
}

// Sanity-check the shipped file really is a PNG before copying it.
const magic = readFileSync(source).subarray(0, 8);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!magic.equals(pngMagic)) {
  throw new Error("entry.png does not start with the PNG signature");
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
