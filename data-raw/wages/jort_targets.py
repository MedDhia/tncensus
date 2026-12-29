"""List the JORT issues that publish past avenants, from csv/agreement_history.csv -> jort_targets.csv.

Agreements marked "(VO)" (version originale) are printed in full only in the Arabic edition; the
French edition just announces them. priority 1 = issues holding a textile, construction or bank avenant.
"""
import csv
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = {"18", "55", "67"}
d = defaultdict(lambda: dict(sectors=set(), vo=False, pilot=False))
for r in csv.DictReader(open(os.path.join(HERE, "csv", "agreement_history.csv"), encoding="utf-8")):
    if r["jort_no"] and r["jort_date"]:
        k = (int(r["jort_date"][:4]), int(r["jort_no"]))
        d[k]["sectors"].add(r["page_id"])
        d[k]["vo"] |= "VO" in r["jort_text"]
        d[k]["pilot"] |= r["page_id"] in PILOT
with open(os.path.join(HERE, "jort_targets.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["priority", "spec", "year", "issue", "n_agreements", "page_ids"])
    for (y, n), v in sorted(d.items(), key=lambda x: (not x[1]["pilot"], x[0])):
        w.writerow([1 if v["pilot"] else 2, f"{'ar' if v['vo'] else 'fr'}:{y}:{n}", y, n, len(v["sectors"]),
                    " ".join(sorted(v["sectors"], key=int))])
