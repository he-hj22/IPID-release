"""Typeset all three editions from the research narrative and the five plots."""
from pathlib import Path
import typst
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
fonts = root / ".build/fonts"
for name in ("research-report", "executive-summary", "presentation"):
    out = root / "reports" / (name + ".pdf")
    typst.compile(str(root / "scripts/layout.typ"), output=str(out), root=str(root),
                  font_paths=[str(fonts)] if fonts.exists() else [],
                  sys_inputs={"edition": name})
    print(out.name, len(PdfReader(out).pages), "pages")
