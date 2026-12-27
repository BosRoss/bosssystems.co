# Product checks

| Tool | What it does |
|---|---|
| `prove_it.py` | Opens finished spreadsheets, PDFs, images and listing text and fails anything broken. `--self-test` breaks files on purpose to prove the checks work. |
| `scan_secrets.sh` | Finds keys and passwords before files go public. Runs offline and hides the values. Uses Betterleaks (MIT). |
| `short_video.js` | Turns product pictures into a short vertical video. No voice, no accounts. A person posts it. |

Run `prove_it.py` and `scan_secrets.sh` before anything is published.
