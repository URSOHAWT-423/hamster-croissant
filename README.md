# hamster-croissant

A tiny, determined hamster straining to drag an enormous bakery croissant
across a cozy kitchen counter — one wordless comedy picture, no speech,
captions or sound-effect lettering.

Entry for the make.fun bounty "Hamster vs. Croissant: The Wordless Rescue":
https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f

## Run it

```
python3 main.py
```

Writes `/output/entry.png` (1024x1024 PNG, under 1 MiB; falls back to
`entry.png` beside `main.py` when `/output` is not writable, or set
`MAKEFUN_OUTPUT_DIR`). Pure Python standard library, no network,
deterministic output.

MIT — see `LICENSE`.

---
Built with an AI coding agent for make.fun. New here?
https://make.fun
