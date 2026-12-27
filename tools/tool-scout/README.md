# Tool scout

Keeps the tools behind our builds current, and looks for better ones.

| File | What it does |
|---|---|
| `tools.json` | Tools we use, what each does, and tools we only watch |
| `check_updates.py` | Compares installed versions with the newest releases. Changes nothing. |

## Rules for an update
1. Install the new version in a separate folder first, pinned to an exact number.
2. Rebuild a finished product with it. Run that product's tests and `../product-checks/prove_it.py`.
3. Compare every page with the old build. Any change must be explained.
4. Only then use it. If a check fails, keep the old version and write down why.

## Rules for a new tool
Add it only if it beats what we do now on our own files, including a file broken on purpose.
It must be free or approved, have a clear license, and be kept up to date. Skip anything that needs personal logins,
posts for us, gets around a site's blocks, or sends our files to unknown companies.
