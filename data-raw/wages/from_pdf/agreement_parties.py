"""Who signed each collective agreement since 1989, and which central accord it cites: writes agreement_parties.csv. Done once (2026-12-29).

    python3 data-raw/wages/from_pdf/agreement_parties.py OCR_DIR      # needs pdftoppm, tesseract (ara, fra), pandas and Pillow

Not part of the build. The pages before each wage table are machine-read (OCR_DIR/t); pages of the single Arabic texts are read a
second time stretched, because the scans of 2002 and 2006 are squashed (OCR_DIR/u). Only the block "Between the undersigned" of
the agreement is searched for the organisations. OCR already in OCR_DIR is not redone.
"""
import csv
import glob
import os
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

HERE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
START = r"بين ?المم?ضي+ن ?ا?سفله|بين المم?ضي+ن|المم?ضي+ن ?اسفله|Entre les? sou[sa]s?ign"
END = r"بعد الاطلاع|بعد الا?طلا|وبعد الاطلاع|اتفق|اتفقت|تم الاتفاق|\bVu l|Il a [ée]t[ée]|Vu,? "
AR = {"ugtt": r"العام التونسي للش|الاتحاد العام التون|ا?لاتحاد العام", "utica": r"التونسي للصناع|للصناعه والتجاره",
      "conect": r"كن?و?نفي?دراليه|كنفدرال|CONECT", "utt": r"اتحاد عمال|عمال تونس", "cgtt": r"العامه التونسيه للشغل|الكنفدراليه العامه"}
FR = {"ugtt": r"g.n.rale .?.unisienne du", "utica": r"tunis\w+ de l.industrie|de l.industrie, du commerce", "conect": r"CONECT|Entreprises Citoyennes",
      "utt": r"Travailleurs (?:de )?Tunisi", "cgtt": r"Conf.d.ration G.n.rale"}
MONTHS = {m: i for i, m in enumerate("جانفي فيفري مارس افريل ماي جوان جويليه اوت سبتمبر اكتوبر نوفمبر ديسمبر".split(), 1)}


def norm(t):
    t = re.sub("[\u064b-\u0652\u0640\u200e\u200f]", "", t)
    return re.sub(r"\s+", " ", re.sub("[إأآ]", "ا", t).replace("ى", "ي").replace("ة", "ه"))


def folder(pdf):
    return next((d for d in ("cache/jort/texts", "cache/jort", "cache/pdf") if os.path.exists(f"{HERE}/{d}/{pdf}")), None)


def ocr(job):
    pdf, page, lang, stretch, out = job
    if os.path.exists(out + ".txt"):
        return
    subprocess.run(["pdftoppm", "-r", "150" if stretch else "170", "-gray", "-f", str(page), "-l", str(page), "-singlefile", "-png", pdf, out],
                   stderr=subprocess.DEVNULL)
    if not os.path.exists(out + ".png"):
        return
    if stretch:
        from PIL import Image
        m = Image.open(out + ".png")
        m.resize((int(m.width * .85), int(m.height * 1.75)), Image.LANCZOS).save(out + ".png")
    subprocess.run(["tesseract", out + ".png", out, "-l", lang, "--psm", "4" if stretch else "3"],
                   env={**os.environ, "OMP_THREAD_LIMIT": "1"}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(out + ".png")


def pages(tmp, pdf):
    o = {}
    for d in ("t", "u"):
        for k in glob.glob(f"{tmp}/{d}/{pdf[:-4]}-*.txt"):
            o.setdefault(int(k[:-4].rsplit("-", 1)[1]), {})[d] = norm(open(k, errors="ignore").read())
    return o


def blocks(o):
    found = []
    for d in ("t", "u"):
        full = " ".join(f"\x01{i}\x02 " + o[i].get(d, "") for i in sorted(o))
        for m in re.finditer(START, full, re.I):
            z = full[m.end():m.end() + 900]
            e = re.search(END, z, re.I)
            page = int(re.findall("\x01(\\d+)\x02", full[:m.start()])[-1])
            found.append((page, re.sub("\x01\\d+\x02", "", z[:e.start()] if e else z[:450]).strip()))
    return found


def main(tmp):
    os.makedirs(tmp + "/t", exist_ok=True)
    os.makedirs(tmp + "/u", exist_ok=True)
    g = pd.read_csv(f"{HERE}/tables/wage_grids.csv.gz", usecols=["sector", "pdf_file", "pdf_page"], low_memory=False)
    first = g.groupby(["pdf_file", "sector"]).pdf_page.min().to_dict()
    A = [x for x in csv.DictReader(open(f"{HERE}/csv/jort_agreements.csv", encoding="utf-8")) if x["approved"] >= "1989"]
    jobs = {}
    for x in A:
        d, lang = folder(x["pdf"]), "fra" if x["lang"] == "fr" else "ara"
        if d:
            f = first.get((x["pdf"], x["sector"]))
            single = d.endswith("texts")
            for i in range(1, 5) if single else (range(max(1, int(f) - 4), int(f) + 1) if f else []):
                jobs[f"{tmp}/t/{x['pdf'][:-4]}-{i}"] = (f"{HERE}/{d}/{x['pdf']}", i, lang, False)
                if single and i < 4 and lang == "ara" and x["approved"][:4] in ("1999", "2002", "2003", "2006", "2007"):
                    jobs[f"{tmp}/u/{x['pdf'][:-4]}-{i}"] = (f"{HERE}/{d}/{x['pdf']}", i, lang, True)
    with ThreadPoolExecutor(3) as e:
        list(e.map(ocr, [(*j, out) for out, j in jobs.items()]))
    out = []
    for x in A:
        o, f = pages(tmp, x["pdf"]), first.get((x["pdf"], x["sector"]))
        B = blocks(o)
        if B and f and not (folder(x["pdf"]) or "").endswith("texts"):   # whole issue: the block just before the sector's table
            B = [b for b in B if b[0] <= f]
            B = [b for b in B if b[0] == max(c[0] for c in B)][-1:]
        t = " || ".join(b[1] for b in B)
        P = FR if x["lang"] == "fr" else AR
        every = " ".join(v for k in sorted(o) for v in o[k].values())
        cited = [f"{y}-{MONTHS[m]:02d}-{int(n):02d}" for n, m, y in
                 re.findall(r"(\d{1,2}) (" + "|".join(MONTHS) + r") ((?:19|20)\d\d) ?بين ?ا?ل?ا?لاتحاد العام", every)]
        kind = ("framework" if re.search(r"الاتفاق الاطاري حول|accord cadre|accord-cadre", every, re.I) else
                "wage protocol" if re.search(r"(?:بروتوكول|محضر) ?الاتفاق|protocole d.accord", every, re.I) else "")
        out.append(dict(sector=x["sector"], instrument=x["instrument"], avenant=x["avenant"], approved=x["approved"], jort_no=x["jort_no"],
                        jort_date=x["jort_date"], pdf_file=x["pdf"], pdf_page=B[0][0] if B else "", block_read="yes" if B else "no",
                        **{k: ("yes" if re.search(v, t, re.I) else "no") if B else "" for k, v in P.items()}, accord_kind=kind, cited=cited))
    # a date read once or twice is a misreading of the accord of the round (2 for 12 April, 9 for 29 July): take the closest frequent one
    n = Counter(c for r in out for c in set(r["cited"]))
    good = [c for c, k in n.items() if k >= 15]
    for r in out:
        c = {k if k in good else min(good, key=lambda q: (sum(a != b for a, b in zip(q, k)), q)) for k in r.pop("cited")
             if k in good or min(sum(a != b for a, b in zip(q, k)) for q in good) == 1}
        r["central_accord"] = max(c) if c else ""
    for r in out:                                    # read on the page image
        r["central_accord"] = {"1999-02-07": "1999-02-27"}.get(r["central_accord"], r["central_accord"])
        if r["pdf_file"] == "ar-2003-1001.pdf":
            r.update(ugtt="yes", utica="yes", pdf_page=2)
    pd.DataFrame(out).to_csv(f"{HERE}/agreement_parties.csv", index=False, lineterminator="\n")
    R = pd.DataFrame(out)
    print(len(R), "agreements;", (R.block_read == "yes").sum(), "blocks read;", {k: int((R[k] == "yes").sum()) for k in AR}, "\naccords", R.central_accord.value_counts().sort_index().to_dict())


if __name__ == "__main__":
    main(sys.argv[1])
