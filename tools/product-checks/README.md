# Product checks

| Tool | What it does |
|---|---|
| `prove_it.py` | Opens finished spreadsheets, PDFs, images and listing text and fails anything broken. `--self-test` breaks files on purpose to prove the checks work. |
| `excel_check.py` | Checks finished .xlsx files against the published Excel file format and common Excel-only traps. Needs lxml and the ISO 29500 schema files. It is not a test in real Excel. |
| `art_check.py` | Checks T-shirt print art: size, 300 dpi, clear background, haze, stray specks, hairlines, cut-off edges and a centered top logo. `--self-test` breaks a good file on purpose. Needs OpenCV. A person still has to look at the art. |
| `scan_secrets.sh` | Finds keys and passwords before files go public. Runs offline and hides the values. Uses Betterleaks (MIT). |
| `short_video.js` | Turns product pictures into a short vertical video. No voice, no accounts. A person posts it. |

Run `prove_it.py` and `scan_secrets.sh` before anything is published.
