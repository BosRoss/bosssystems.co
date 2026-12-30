"""Checks a workbook against the published Excel file format plus known Excel-only traps.
python3 -I xlsx_schema.py FILE...   Uses only lxml and the ISO 29500 schemas already on this machine."""
import re,sys,zipfile,posixpath
from lxml import etree
S="/mnt/skills/public/xlsx/scripts/office/schemas/"; M="{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
X={k:etree.XMLSchema(etree.parse(S+v)) for k,v in dict(sml="ISO-IEC29500-4_2016/sml.xsd",chart="ISO-IEC29500-4_2016/dml-chart.xsd",draw="ISO-IEC29500-4_2016/dml-spreadsheetDrawing.xsd",ct="ecma/fouth-edition/opc-contentTypes.xsd",rel="ecma/fouth-edition/opc-relationships.xsd").items()}
NEW="CONCAT TEXTJOIN IFS SWITCH MAXIFS MINIFS XLOOKUP XMATCH FILTER SORT SORTBY UNIQUE SEQUENCE LET LAMBDA RANDARRAY VSTACK HSTACK TAKE DROP TEXTSPLIT TEXTBEFORE TEXTAFTER DAYS ISOWEEKNUM IFNA NUMBERVALUE FORMULATEXT ISFORMULA SHEET SHEETS XOR".split()
LO="REGEX EASTERSUNDAY CURRENT STYLE ROUNDSIG RAWSUBTRACT WEEKS MONTHS YEARS ISLEAPYEAR DAYSINMONTH DAYSINYEAR WEEKSINYEAR ROT13 COLOR NUMBERTEXT".split()
def check(p):
    b=[]
    try: z=zipfile.ZipFile(p)
    except Exception as e: return [f"not a zip: {e}"]
    n=set(z.namelist())
    if z.testzip(): b.append("damaged zip")
    for f in n:
        k="ct" if f=="[Content_Types].xml" else "rel" if f.endswith(".rels") else "chart" if "/charts/chart" in f else "draw" if "/drawings/drawing" in f and f.endswith("xml") else "sml" if f.startswith("xl/") and f.endswith(".xml") and "/theme/" not in f and "vml" not in f else None
        if not k: continue
        try: r=etree.fromstring(z.read(f))
        except etree.XMLSyntaxError as e: b.append(f"{f}: broken XML {e}"); continue
        for t in r.iter(): t.attrib.pop('{http://www.w3.org/XML/1998/namespace}space',None)   # Excel writes this itself
        if not X[k].validate(r): b+= [f"{f}:{e.line} {e.message}" for e in list(X[k].error_log)[:3]]
        if k=="rel":
            d=posixpath.dirname(posixpath.dirname(f))
            for t in r:
                if t.get("TargetMode")!="External":
                    q=t.get("Target"); q=q.lstrip("/") if q.startswith("/") else posixpath.normpath(posixpath.join(d,q))
                    if q not in n: b.append(f"{f}: points at missing {q}")
        if k=="sml":
            for d in r.iter(M+"dataValidation"):
                if d.get("showErrorMessage") not in("1","true") and d.get("type"): b.append(f"{f} {d.get('sqref')}: entry rule blocks nothing in Excel")
                a=d.findtext(M+"formula1") or ""
                if a.startswith('"') and len(a)>257: b.append(f"{f} {d.get('sqref')}: list over 255 characters")
            for d in r.iter(M+"dxf"):
                q=d.find(f"{M}fill/{M}patternFill")
                if q is not None and q.get("patternType") in(None,"solid") and q.find(M+"bgColor") is None: b.append(f"{f}: colour rule has no bgColor, Excel shows no colour")
            for t in ("f","formula","formula1","formula2","definedName"):
                for c in r.iter(M+t):
                    s=c.text or ""; q=re.sub(r'"[^"]*"|\'[^\']*\'',"",s); at=f"{f} {c.getparent().get('r') or c.getparent().get('sqref') or ''}"
                    for m in re.finditer(r"(?<![\w.])([A-Z][A-Z0-9]+)\(",q):
                        if m[1] in LO: b.append(f"{at}: {m[1]} is not an Excel function")
                        elif m[1] in NEW: b.append(f"{at}: {m[1]} needs the _xlfn. prefix")
                    if len(s)>8192: b.append(f"{at}: formula over 8,192 characters")
            for s in r.iter(M+"sheet"):
                if len(s.get("name"))>31: b.append(f"tab name too long: {s.get('name')}")
            mg=[m.get("ref") for m in r.iter(M+"mergeCell")]
            if len(mg)!=len(set(mg)): b.append(f"{f}: same merge twice")
    return b
if __name__=="__main__":
    bad=0
    for p in sys.argv[1:]:
        r=check(p); bad+=bool(r); print("FAIL" if r else "PASS",p.split("/")[-1],len(r)); [print("    ",x[:230]) for x in r[:6]]
    sys.exit(bool(bad))
