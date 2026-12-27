#!/usr/bin/env python3
"""Compare the tools we use with their newest releases. Changes nothing.

python3 check_updates.py              show every tool
python3 check_updates.py --self-test  prove the version compare works
Exit code: 0 all current, 1 updates exist, 2 something could not be checked.
"""
import json, re, subprocess, sys, urllib.request
from pathlib import Path


def nums(text):
    m = re.search(r"\d+(?:\.\d+)+", text or "")
    return tuple(int(x) for x in m.group().split(".")) if m else None


def older(have, newest):
    n = max(len(have), len(newest))
    pad = lambda v: v + (0,) * (n - len(v))
    return pad(have) < pad(newest)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "tool-check"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def installed(cmd):
    out = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=40)
    line = re.search(r"^Version: (.+)$", out.stdout, re.M)
    return nums(line.group(1) if line else out.stdout) if out.returncode == 0 else None


def newest(source):
    kind, name = source.split(":", 1)
    if kind == "pypi":
        return fetch(f"https://pypi.org/pypi/{name}/json")["info"]["version"]
    if kind == "npm":
        return fetch(f"https://registry.npmjs.org/{name}/latest")["version"]
    if kind == "github":
        # Search is the GitHub call that works for repositories we do not own.
        out = subprocess.run(["gh", "api", "-X", "GET", "search/repositories", "-f", f"q=repo:{name}",
                              "--jq", ".items[0].pushed_at"], capture_output=True, text=True, timeout=40)
        if out.returncode or not out.stdout.strip().startswith("20"):
            raise RuntimeError("GitHub did not answer")
        return "last changed " + out.stdout.strip()[:10]
    raise ValueError(f"unknown source {source}")


def self_test():
    assert older((1, 9), (1, 10)) and not older((1, 10), (1, 9))
    assert not older((2, 0), (2,)) and not older((2,), (2, 0, 0))
    assert nums("ffmpeg version 6.1.1-3ubuntu5") == (6, 1, 1)
    assert nums("no version") is None
    print("self-test passed")


def main():
    data = json.loads((Path(__file__).parent / "tools.json").read_text())
    updates = unknown = 0
    print("TOOLS WE USE")
    for t in data["used"]:
        try:
            have = installed(t["version"])
        except Exception:
            have = None
        shown = ".".join(map(str, have)) if have else "NOT FOUND"
        note = ""
        if "source" in t:
            try:
                latest = newest(t["source"])
                if not have or not nums(latest):
                    note, unknown = "could not compare", unknown + 1
                elif older(have, nums(latest)):
                    note = f"{latest} is out"
                    if "pinned" not in t:
                        updates += 1
                else:
                    note = "current"
            except Exception as e:
                note, unknown = f"could not check ({type(e).__name__})", unknown + 1
        elif not have:
            unknown += 1
        if "pinned" in t:
            note = f"{note}. {t['pinned']}".lstrip(". ")
        print(f"- {t['name']} {shown}: {note}")
    print("TOOLS WE WATCH")
    for t in data["watch"]:
        try:
            latest = newest(t["source"])
        except Exception as e:
            latest, unknown = f"could not check ({type(e).__name__})", unknown + 1
        print(f"- {t['name']} {latest}: {t['why_not_now']}")
    print(f"{updates} to update, {unknown} not checked")
    return 2 if unknown else 1 if updates else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
