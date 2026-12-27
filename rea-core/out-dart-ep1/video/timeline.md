---
videomd: 1
part: timeline
shots: 7
tokens: 452
---

# Timeline

One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
`story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).

```videomd-timeline
#01 0.0-3.0 | camera static (subject moves) | made~ AI-generated video 70% · runner-up AI avatar (talking head) 3% | material~ AI-generated | remake AI generation · G1 | flag to confirm
#02 3.0-19.1 | camera static | made~ AI-generated video 50% · runner-up live action 38% | material~ AI-generated | remake AI generation · G2 | flag low confidence,to confirm
#03 19.1-32.8 | camera static | made~ AI-generated video 48% · runner-up live action 39% | material~ AI-generated | remake AI generation · G3 | flag low confidence,to confirm
#04 32.8-45.9 | camera static | made~ AI-generated video 70% · runner-up live action 7% | material~ AI-generated | remake AI generation · G4 | flag to confirm
#05 45.9-58.0 | camera static | made~ AI-generated video 53% · runner-up live action 34% | material~ AI-generated | remake AI generation · G5 | flag low confidence,to confirm
#06 58.0-72.4 | camera static | made~ AI-generated video 63% · runner-up live action 22% | material~ AI-generated | remake AI generation · G6 | flag to confirm
#07 72.4-86.6 | camera static | made~ AI-generated video 60% · runner-up live action 27% | material~ AI-generated | remake AI generation · G7 | flag to confirm
```
