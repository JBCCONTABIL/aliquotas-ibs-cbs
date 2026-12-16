"""Gera index.html (arquivo único) a partir de fonte.html: embute a logo da JBC e o pdf.js (Mozilla, Apache 2.0)."""
import base64
import pathlib

d = pathlib.Path(__file__).parent
logo = "data:image/png;base64," + base64.b64encode((d / "assets/jbc-horizontal-cor.png").read_bytes()).decode()
pdfjs = (d / "vendor/pdf.min.js").read_text()
worker = (d / "vendor/pdf.worker.min.js").read_text()
for nome, js in (("pdf.min.js", pdfjs), ("pdf.worker.min.js", worker)):
    assert "</script" not in js.lower() and "<!--" not in js, f"{nome} quebraria o <script> embutido"
html = (d / "fonte.html").read_text()
html = html.replace("__LOGO__", logo).replace("__PDFJS__", pdfjs).replace("__WORKER__", worker)
(d / "index.html").write_text(html)
print(f"index.html gerado ({len(html) / 1e6:.1f} MB)")
