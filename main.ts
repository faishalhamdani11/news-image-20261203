// Entry point for the make.fun news-image bounty.
// Copies the shipped entry.png (1024x1024) to the output directory,
// byte for byte, so repeated runs are identical.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");

let outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
try {
  mkdirSync(outDir, { recursive: true });
} catch {
  outDir = join(here, "output");
  mkdirSync(outDir, { recursive: true });
}
copyFileSync(src, join(outDir, "entry.png"));
console.log("entry.png written to", join(outDir, "entry.png"));
