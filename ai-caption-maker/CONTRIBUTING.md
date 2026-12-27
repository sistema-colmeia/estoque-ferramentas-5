# Contributing

Thanks for your interest in improving Caption Maker! Contributions of all kinds
are welcome — bug reports, new caption styles, docs, and fixes.

## Getting set up

1. Fork and clone the repo.
2. Install dependencies (see [README](README.md#installation)):
   ```bash
   pip install -r requirements.txt
   cd remotion && npm install && cd ..
   ```
3. Verify your setup with the bundled sample:
   ```bash
   node render.mjs samples/demo.mp4 --transcript samples/demo.json --style karaoke
   ```

## Adding a new caption style

This is the most common contribution and it's easy:

1. Create `remotion/src/styles/YourStyle.tsx`. It receives `StyleProps`
   (`line`, `time`, `activeIndex`, `config`) — copy an existing style such as
   `KaraokeHighlight.tsx` as a starting point.
2. Register it in `remotion/src/styles/index.ts` and add its id to
   `CaptionStyleId` in `remotion/src/types.ts`.
3. Add the id to the `STYLES` array in `render.mjs` so the CLI accepts it.
4. Add a screenshot to `docs/screenshots/` and a row to the styles table in the
   README.

## Pull requests

- Keep changes focused and describe what you changed and why.
- Don't commit personal media or rendered output — the `.gitignore` already
  excludes `output/`, `transcripts/` (except the sample), input videos, and
  `node_modules/`. Double-check `git status` before committing.
- Be kind in code review and issues. This project is for everyone.

## Reporting bugs

Open an issue with: your OS, Node/Python/FFmpeg versions, the exact command you
ran, and the full error output.
