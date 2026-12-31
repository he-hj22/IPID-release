"""Read the public Markdown chapters and typeset each edition using Typst."""
from pathlib import Path
import csv
import json

import typst
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
fonts = root / ".build/fonts"


def parts(path):
    return (root / path).read_text().strip().split("\n\n")


def essay(name):
    title, lead, *sections = parts(f"docs/{name}.md")
    return dict(title=title[2:], lead=lead,
                blocks=[[a[3:], b] for a, b in zip(sections[::2], sections[1::2], strict=True)])


def content():
    chapters = []
    with (root / "reproduction/figure-index.csv").open() as rows:
        for i, r in enumerate(csv.DictReader(rows), 1):
            data = parts(r["document"])
            if r["png"] not in data[3]:
                raise ValueError(f"Unexpected chart for {r['id']}")
            chapters.append(dict(
                topic="RQ1" if i <= 8 else "RQ2" if i <= 13 else "RQ3",
                id=r["experiment"] + "    /    " + r["id"], caption=r["caption"],
                question=data[1].strip("*"), method=data[2], image="/"+r["png"],
                observation=data[6], limit=data[7], claims=data[9].split("[索引 ")[1].split("]")[0],
                source=r["data_experiment"]+"    "+r["source_table"],
                slide=i not in (4, 6, 9, 14)))
    notes = []
    for name, num in zip(("metrics", "evaluation", "ablation", "clock-estimation",
                          "destination-effects", "cost"), (10, 12, 15, 18, 21, 22), strict=True):
        title, lead = parts("docs/appendix/" + name + ".md")
        c = chapters[num-1]
        notes.append(dict(title=title[2:], lead=lead, image=c["image"],
                          detail=c["limit"], source=c["source"]))
    return dict(chapters=chapters, notes=notes,
                start=[essay(s) for s in ("introduction", "background", "methodology", "experimental-setup")],
                end=[essay(s) for s in ("discussion", "limitations", "conclusion", "references")])


if __name__ == "__main__":
    for name, directory in (("research-report", "paper"), ("executive-summary", "summary"),
                            ("presentation", "presentation"), ("supplementary-material", "supplementary")):
        out = root / "reports" / directory / (name + ".pdf")
        typst.compile(str(out.parent / "source/main.typ"), output=str(out), root=str(root),
                      font_paths=[str(fonts)] if fonts.exists() else [],
                      sys_inputs={"edition": name, "content": json.dumps(content(), ensure_ascii=False)})
        print(out.name, len(PdfReader(out).pages), "pages")
