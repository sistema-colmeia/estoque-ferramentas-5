<div align="center">

# 🎬 Caption Maker

**Add stylized, word-by-word animated captions to your vertical videos — 100% locally, no subscriptions, no uploads.**

Transcription runs on your machine with [faster-whisper](https://github.com/SYSTRAN/faster-whisper).
Captions are rendered with [Remotion](https://www.remotion.dev/). The transcript is plain,
editable JSON — so you stay in full control of every word.

![Karaoke caption demo](docs/demo.gif)

</div>

---

## ✨ Features

- 🟢 **Word-by-word highlight** — each word lights up the moment it's spoken (the "karaoke" look used by Reels/Shorts/TikTok creators).
- 🎨 **4 built-in styles**, swappable with one flag — and easy to add your own.
- 🔒 **Fully local & private** — your video never leaves your computer.
- ✏️ **Editable captions** — the transcript is human-readable JSON. Fix a typo, retime a word, re-split a line.
- 🎯 **Accurate** — uses Whisper `large-v3` with a vocabulary prompt so proper nouns come out right.
- 🆓 **Free & open source** — MIT licensed.

## 🖌️ Caption styles

| Style (`--style`) | Preview |
|---|---|
| **`karaoke`** — full line, the spoken word turns green | <img src="docs/screenshots/karaoke.png" width="220"> |
| **`wordpop`** — one word at a time, pops in | <img src="docs/screenshots/wordpop.png" width="220"> |
| **`highlightbox`** — spoken word gets a filled accent box | <img src="docs/screenshots/highlightbox.png" width="220"> |
| **`classic`** — clean minimal subtitles, no highlight | <img src="docs/screenshots/classic.png" width="220"> |

## ⚙️ How it works

```
 your video ─▶ [1] transcribe.py ─▶ transcript JSON ─▶ [2] render.mjs ─▶ captioned MP4
                (faster-whisper)      (editable!)         (Remotion)
```

1. **Transcribe** — extracts the audio and produces **word-level timestamps**.
2. **Edit (optional)** — the timestamps land in `transcripts/<name>.json`, ready for you to tweak.
3. **Render** — burns the chosen caption style onto the video and exports an MP4.

---

## 📦 Prerequisites

You need three things installed and on your `PATH`:

| Tool | Version | Get it |
|---|---|---|
| [Node.js](https://nodejs.org/) | 18+ (20/22 recommended) | nodejs.org |
| [Python](https://www.python.org/downloads/) | 3.9+ | python.org |
| [FFmpeg](https://ffmpeg.org/download.html) | any recent | ffmpeg.org |

## 🚀 Installation

Clone the repo, then run the setup script for your OS:

**macOS / Linux**
```bash
git clone https://github.com/abep29/ai-caption-maker.git
cd ai-caption-maker
./setup.sh
```

**Windows (PowerShell)**
```powershell
git clone https://github.com/abep29/ai-caption-maker.git
cd ai-caption-maker
powershell -ExecutionPolicy Bypass -File setup.ps1
```

<details>
<summary>Or install manually</summary>

```bash
pip install -r requirements.txt
cd remotion && npm install && cd ..
```
</details>

## ✅ Verify it works (no model download needed)

A small sample clip + transcript ship with the repo, so you can confirm your
install immediately — this only needs `npm install`, not Whisper:

```bash
node render.mjs samples/demo.mp4 --transcript samples/demo.json --style karaoke
```

You should get `output/demo-karaoke.mp4`. 🎉

---

## 🎥 Usage

It's two steps per video.

### 1. Transcribe

```bash
python transcribe.py "my-clip.mp4"
```

Creates `transcripts/my-clip.json`.

> **First run downloads the model.** The default is `large-v3` (~3 GB, most
> accurate). Want a quick trial instead? Add `--model small` (~500 MB, faster).

### 2. Render

```bash
node render.mjs "my-clip.mp4" --style karaoke
```

Creates `output/my-clip-karaoke.mp4`. Swap `--style` for any of
`karaoke`, `wordpop`, `highlightbox`, `classic`.

```bash
node render.mjs "my-clip.mp4" --style wordpop --out output/final.mp4
```

---

## ✏️ Editing captions

Between the two steps, open `transcripts/<name>.json`. Each word has its own
`text`, `start`, and `end` (seconds):

```json
{ "text": "highlight", "start": 1.46, "end": 1.78 }
```

Fix a misheard word, nudge timing, or move words between lines — then render.
**This is the editable layer; nothing is locked.**

### Live preview (optional)

Prefer a visual editor? After a render, open Remotion Studio to scrub and tweak:

```bash
node render.mjs "my-clip.mp4" --studio
```

## 🎚️ Customization

Colors, font size, outline, and position live in
[`remotion/src/types.ts`](remotion/src/types.ts) → `DEFAULT_CONFIG`:

| Setting | What it does |
|---|---|
| `fontSize` | Caption size (px on a 1080-wide canvas) |
| `activeColor` | Highlight color for the spoken word (default green) |
| `baseColor` | Normal word color |
| `strokeColor` / `strokeWidth` | Text outline |
| `bottomMargin` | Distance of captions from the bottom edge |
| `uppercase` | Force ALL CAPS |

## 🧩 Add your own style

1. Copy `remotion/src/styles/KaraokeHighlight.tsx` to a new file.
2. Register it in `remotion/src/styles/index.ts` and add its id to
   `CaptionStyleId` in `remotion/src/types.ts`.
3. Add the id to the `STYLES` array in `render.mjs`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for details — PRs welcome!

## 🧠 Transcription accuracy

Two levers make the biggest difference:

- **Model** (`--model`): `large-v3` (default, best) · `large-v3-turbo` /
  `distil-large-v3` (faster, still great) · `medium` · `small` (fastest).
- **Vocabulary prompt** (`--prompt`): biases Whisper toward your jargon so
  proper nouns are spelled right. Edit the default in
  [`transcribe.py`](transcribe.py) or pass your own:
  ```bash
  python transcribe.py clip.mp4 --prompt "Acme, Acme Cloud, Kubernetes, gRPC"
  ```

Other handy flags: `--lang en`, `--max-words 3` (fewer words per line),
`--max-seconds`.

## 📁 Project structure

```
caption-maker/
├─ transcribe.py          # video → word-level transcript JSON
├─ render.mjs             # transcript + style → captioned MP4
├─ requirements.txt       # Python deps
├─ setup.sh / setup.ps1   # one-shot installers
├─ samples/               # bundled demo clip + transcript
├─ transcripts/           # generated transcripts (your editable layer)
├─ output/                # rendered videos (git-ignored)
└─ remotion/
   └─ src/
      ├─ CaptionedVideo.tsx   # composition: video + active caption
      ├─ types.ts             # DEFAULT_CONFIG (colors, size, position)
      └─ styles/              # one file per caption style
```

## 🩹 Troubleshooting

| Problem | Fix |
|---|---|
| `FFmpeg not found` | Install FFmpeg and ensure `ffmpeg`/`ffprobe` are on your PATH. |
| `Remotion isn't installed` | `cd remotion && npm install` (or run the setup script). |
| `faster-whisper is not installed` | `pip install -r requirements.txt`. |
| First transcribe is slow | It's downloading the model once; later runs are fast. Use `--model small` for a quick test. |
| Wrong proper nouns | Add them to `--prompt` (see above). |
| Captions too high/low | Adjust `bottomMargin` in `remotion/src/types.ts`. |

## ❓ FAQ

**Does my video get uploaded anywhere?** No. Everything runs locally.

**Which aspect ratios are supported?** The output matches your input
resolution; styles are tuned for vertical 9:16 (Reels/Shorts/TikTok).

**Do I need a GPU?** No — it runs on CPU. A GPU just makes transcription faster.

## 🤝 Contributing

Contributions are welcome — especially new caption styles. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## 📝 License

[MIT](LICENSE) — free for personal and commercial use.

## 🙏 Acknowledgements

Built on [faster-whisper](https://github.com/SYSTRAN/faster-whisper),
[OpenAI Whisper](https://github.com/openai/whisper), and
[Remotion](https://www.remotion.dev/).
