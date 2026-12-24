"""Rebuild a readable PDF from an incomplete JORT download (cache/jort/*.pdf.partial, kept by fetch_jort.py).

    python3 -I data-raw/wages/recover_partial.py ar_2022_071.pdf.partial out.pdf     # needs PyMuPDF

The site drops long connections, but its PDFs mostly store pages in order, so an incomplete file can hold
whole pages. Page objects are collected into a new page tree; the first page comes first. Where the file
was cut, the last page or image can be damaged: check that a table is complete before typing it, and take
the JORT page number from the page footer.
"""
import os
import re
import sys

import pymupdf

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache", "jort")


def recover(src, out):
    with open(src, "rb") as f:
        raw = f.read()
    pymupdf.TOOLS.mupdf_display_errors(False)
    d = pymupdf.open(stream=raw, filetype="pdf")
    pages = [x for x in range(1, d.xref_length()) if d.xref_get_key(x, "Type")[1] == "/Page"]
    first = re.search(rb"/Linearized 1/L \d+/O (\d+)", raw)
    if first and int(first[1]) in pages:
        pages.sort(key=lambda x: x != int(first[1]))
    tree, root = d.get_new_xref(), d.get_new_xref()
    d.update_object(tree, f"<</Type/Pages/Count {len(pages)}/Kids[{' '.join(f'{x} 0 R' for x in pages)}]>>")
    for x in pages:
        d.xref_set_key(x, "Parent", f"{tree} 0 R")
    d.update_object(root, f"<</Type/Catalog/Pages {tree} 0 R>>")
    d.xref_set_key(-1, "Root", f"{root} 0 R")
    d.save(out)
    return len(pages)


if __name__ == "__main__":
    p = sys.argv[1] if os.path.exists(sys.argv[1]) else os.path.join(CACHE, sys.argv[1])
    print(recover(p, sys.argv[2]), "pages")
