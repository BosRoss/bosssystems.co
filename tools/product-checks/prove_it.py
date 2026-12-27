#!/usr/bin/env python3
"""Prove it: pass/fail checks for finished product files. Nothing here needs the network.
  python3 prove_it.py FOLDER_OR_FILE ...     check xlsx, pdf, images, md (looks inside zips)
  python3 prove_it.py --self-test            break files on purpose and confirm each check catches it
Needs: openpyxl, pillow, soffice, poppler (pdfinfo, pdffonts, pdftoppm)."""
import os, re, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import openpyxl
from PIL import Image, ImageStat
ERR = re.compile(r"^#(REF!|NAME\?|VALUE!|DIV/0!|N/A|NUM!|NULL!)|^Err:\d+")
HOLD = re.compile(r"\{\{|\bTODO\b|\bTBD\b|\bFIXME\b|lorem ipsum|YOURSHOP|INSERT .{0,20}HERE", re.I)
BASE = {"Helvetica", "Helvetica-Bold", "ZapfDingbats", "Courier", "Times-Roman"}    # every PDF reader ships these
out = lambda *c: subprocess.run(c, capture_output=True, text=True).stdout

def xlsx(p, tmp):
    bad = []
    try: raw = openpyxl.load_workbook(p)
    except Exception as e: return [f"will not open: {type(e).__name__}"]
    if any("vbaProject" in n or "externalLinks/" in n for n in zipfile.ZipFile(p).namelist()): bad.append("has a macro or a link to another file")
    d = Path(tempfile.mkdtemp(dir=tmp))
    subprocess.run(["soffice", f"-env:UserInstallation=file://{d}/lo", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(d / "o"), str(p)], capture_output=True, timeout=100)
    r = d / "o" / p.name
    if not r.exists(): return bad + ["could not be recalculated"]
    n = 0
    for s in openpyxl.load_workbook(r, data_only=True):
        for row in s.iter_rows():
            for c in row:
                if isinstance(c.value, str) and ERR.match(c.value): n += 1; bad.append(f"{s.title}!{c.coordinate} shows {c.value}") if n <= 3 else None
    if n > 3: bad.append(f"{n} error cells in all")
    if not any(c.value is not None for s in raw for row in s.iter_rows() for c in row): bad.append("workbook is empty")
    return bad

def pdf(p, tmp):
    info = out("pdfinfo", str(p)); m = re.search(r"Pages:\s+(\d+)", info)
    if not m: return ["will not open"]
    bad = []; f = [l for l in out("pdffonts", str(p)).splitlines()[2:] if l.strip() and l.split()[-5] != "yes" and l.split()[0] not in BASE]
    if f: bad.append(f"{len(f)} fonts not embedded")
    d = Path(tempfile.mkdtemp(dir=tmp)); subprocess.run(["pdftoppm", "-r", "20", "-gray", str(p), str(d / "p")], capture_output=True)
    pages = sorted(d.glob("p*")); blank = [i + 1 for i, q in enumerate(pages) if ImageStat.Stat(Image.open(q)).stddev[0] < 0.5]
    if len(pages) != int(m[1]): bad.append("some pages do not render")
    if blank: bad.append(f"blank pages: {blank[:8]}")
    if len(set(re.findall(r"size:\s+([\d.]+ x [\d.]+)", out("pdfinfo", "-l", m[1], str(p))))) > 1: bad.append("pages are different sizes")
    if HOLD.search(out("pdftotext", str(p), "-")): bad.append("leftover placeholder text")
    return bad

def image(p, tmp):
    try: i = Image.open(p); i.load()
    except Exception: return ["will not open"]
    bad = [] if max(ImageStat.Stat(i.convert("RGB")).stddev) > 1 else ["image is blank"]
    return bad + ([f"only {i.width} x {i.height}"] if min(i.size) < 300 else [])

def text(p, tmp):
    s = p.read_text(errors="replace"); bad = [f"leftover placeholder: {m[0]}" for m in list(HOLD.finditer(s))[:3]]
    return bad + (["has an em dash"] if "\u2014" in s else []) + (["file is empty"] if not s.strip() else [])

KIND = {".xlsx": xlsx, ".pdf": pdf, ".png": image, ".jpg": image, ".jpeg": image, ".md": text}
def files(a, tmp):
    a = Path(a)
    for p in ([a] if a.is_file() else sorted(x for x in a.rglob("*") if x.is_file())):
        if p.suffix == ".zip":
            d = Path(tempfile.mkdtemp(dir=tmp))
            for n in (z := zipfile.ZipFile(p)).namelist():
                if Path(n).suffix in KIND and ".." not in n and not n.startswith("/"): yield Path(z.extract(n, d)), f"{p.name} > {n}"
        elif p.suffix in KIND: yield p, p.name

def check(args, show=True):
    with tempfile.TemporaryDirectory() as t:
        L = [x for a in args for x in files(a, t)]
        with ThreadPoolExecutor(4) as ex: R = list(ex.map(lambda x: KIND[x[0].suffix](x[0], t), L))
    if show:
        for (p, n), r in zip(L, R):
            if r: print("FAIL", n, "|", "; ".join(r))
        print(f"{sum(not r for r in R)} of {len(R)} files passed")
    return {n: r for (p, n), r in zip(L, R)}

def self_test():
    from PIL import ImageDraw
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); want = {}
        def wb(n, v, w): b = openpyxl.Workbook(); b.active["A1"] = 2; b.active["A2"] = v; b.save(t / n); want[n] = w
        wb("good.xlsx", "=A1*2", ""); wb("div.xlsx", "=A1/0", "shows #DIV"); wb("name.xlsx", "=NOPE(A1)", "shows #NAME"); openpyxl.Workbook().save(t / "empty.xlsx"); want["empty.xlsx"] = "empty"
        (t / "junk.xlsx").write_text("no"); want["junk.xlsx"] = "will not open"; (t / "junk.pdf").write_text("no"); want["junk.pdf"] = "will not open"
        def pg(txt, s=(600, 800)): i = Image.new("RGB", s, "white"); ImageDraw.Draw(i).text((90, 90), txt, fill="black", font_size=60); return i
        for n, ps, w in (("good.pdf", [pg("one"), pg("two")], ""), ("blank.pdf", [pg("one"), pg("")], "blank pages: [2]"), ("size.pdf", [pg("one"), pg("two", (500, 500))], "different sizes")): ps[0].save(t / n, save_all=True, append_images=ps[1:]); want[n] = w
        pg("ok").save(t / "good.png"); want["good.png"] = ""; pg("").save(t / "blank.png"); want["blank.png"] = "blank"; pg("x", (120, 120)).save(t / "small.png"); want["small.png"] = "only"
        for n, s, w in (("good.md", "Ready to sell.", ""), ("hold.md", "Buy at {{LINK}}", "placeholder"), ("dash.md", "a \u2014 b", "em dash")): (t / n).write_text(s); want[n] = w
        got = check([t], False); ok = 0
        for n, w in want.items():
            g = "; ".join(got[n]); good = (g == "") if not w else (w in g); ok += good; print("ok  " if good else "MISS", n, "->", g or "passed")
        print(f"self-test: {ok} of {len(want)}"); return ok == len(want)
if __name__ == "__main__":
    if "--self-test" in sys.argv: sys.exit(0 if self_test() else 1)
    if not sys.argv[1:]: sys.exit(__doc__)
    R = check(sys.argv[1:]); sys.exit(0 if R and not any(R.values()) else 1)
