#!/usr/bin/env node
/**
 * Render styled captions onto a video using Remotion.
 *
 * Prereq: run `python transcribe.py <video>` first to create transcripts/<name>.json
 * (that JSON is the editable caption layer — tweak it before rendering).
 *
 * Usage:
 *   node render.mjs <video> [--style karaoke|wordpop|highlightbox|classic]
 *   node render.mjs <video> --style wordpop --out output/clip.mp4
 *   node render.mjs <video> --transcript path/to.json   # use a specific transcript
 *   node render.mjs <video> --studio        # just prep + open live editor, no render
 */

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REMOTION = path.join(__dirname, "remotion");
const PUBLIC_INPUT = path.join(REMOTION, "public", "input");
const STYLES = ["karaoke", "wordpop", "highlightbox", "classic"];

function die(msg) {
  console.error("\n" + msg + "\n");
  process.exit(1);
}

// Resolve Remotion's CLI JS entry and run it with `node` directly. On Windows,
// spawning the npx/remotion `.cmd` shim throws EINVAL under Node 20+/22.
const require = createRequire(import.meta.url);
let REMOTION_CLI;
try {
  const cliPkg = require.resolve("@remotion/cli/package.json", {
    paths: [REMOTION],
  });
  REMOTION_CLI = path.join(path.dirname(cliPkg), "remotion-cli.js");
} catch {
  die(
    "Remotion isn't installed yet.\n" +
      "Run:  cd remotion && npm install      (or run ./setup.sh / setup.ps1)"
  );
}

function parseArgs(argv) {
  const args = { _: [], style: "karaoke", studio: false, out: null, transcript: null };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--style") args.style = argv[++i];
    else if (a === "--out") args.out = argv[++i];
    else if (a === "--transcript") args.transcript = argv[++i];
    else if (a === "--studio") args.studio = true;
    else args._.push(a);
  }
  return args;
}

const args = parseArgs(process.argv.slice(2));
if (args._.length === 0) {
  die("Usage: node render.mjs <video> [--style karaoke|wordpop|highlightbox|classic] [--transcript file.json] [--out file.mp4] [--studio]");
}
if (!STYLES.includes(args.style)) {
  die(`Unknown style "${args.style}". Choose one of: ${STYLES.join(", ")}`);
}

const videoPath = path.resolve(args._[0]);
if (!fs.existsSync(videoPath)) die(`Video not found: ${videoPath}`);

const name = path.parse(videoPath).name;
const videoFile = path.basename(videoPath);

// Locate the editable transcript: --transcript wins, else transcripts/<name>.json
const transcriptPath = args.transcript
  ? path.resolve(args.transcript)
  : path.join(__dirname, "transcripts", `${name}.json`);
if (!fs.existsSync(transcriptPath)) {
  die(
    `No transcript found at ${transcriptPath}\n` +
      `Create one first:  python transcribe.py "${videoPath}"\n` +
      `or point at an existing one:  node render.mjs "${videoPath}" --transcript path/to.json`
  );
}
const transcript = JSON.parse(fs.readFileSync(transcriptPath, "utf-8"));

// Remotion's staticFile() reads from public/. Copy the input video in.
fs.mkdirSync(PUBLIC_INPUT, { recursive: true });
fs.copyFileSync(videoPath, path.join(PUBLIC_INPUT, videoFile));

const props = { videoFile, transcript, style: args.style };

// Persist as defaultProps so `npm run studio` previews this exact video.
fs.writeFileSync(
  path.join(REMOTION, "src", "defaultProps.json"),
  JSON.stringify(props, null, 2)
);

if (args.studio) {
  console.log("Opening Remotion Studio (live preview/edit)... Ctrl+C to stop.");
  execFileSync(process.execPath, [REMOTION_CLI, "studio", "src/index.ts"], {
    cwd: REMOTION,
    stdio: "inherit",
  });
  process.exit(0);
}

// Write props for the render and go.
const propsFile = path.join(REMOTION, "props.tmp.json");
fs.writeFileSync(propsFile, JSON.stringify(props));

const outDir = path.join(__dirname, "output");
fs.mkdirSync(outDir, { recursive: true });
const outPath = args.out
  ? path.resolve(args.out)
  : path.join(outDir, `${name}-${args.style}.mp4`);

console.log(`Rendering "${videoFile}" with style "${args.style}" -> ${outPath}`);
execFileSync(
  process.execPath,
  [
    REMOTION_CLI,
    "render",
    "src/index.ts",
    "CaptionedVideo",
    outPath,
    `--props=${propsFile}`,
  ],
  { cwd: REMOTION, stdio: "inherit" }
);

fs.rmSync(propsFile, { force: true });
console.log(`\nDone -> ${outPath}`);
