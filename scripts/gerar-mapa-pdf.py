"""
Gera PDF de mapa mental a partir de arquivo HTML usando Playwright.
Uso: python gerar-mapa-pdf.py <arquivo.html>
"""
import sys
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

def gerar_pdf(html_path: str):
    html_path = Path(html_path).resolve()
    if not html_path.exists():
        print(f"Arquivo não encontrado: {html_path}")
        sys.exit(1)

    output_dir = html_path.parent.parent.parent / "mapas-gerados"
    output_dir.mkdir(exist_ok=True)
    pdf_path = output_dir / (html_path.stem + ".pdf")

    print(f"Gerando PDF: {pdf_path}")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1122, "height": 794})
        page.goto(f"file:///{html_path.as_posix()}")
        page.wait_for_load_state("networkidle")

        page.pdf(
            path=str(pdf_path),
            width="297mm",
            height="210mm",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        browser.close()

    print(f"PDF gerado com sucesso: {pdf_path}")
    return pdf_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python gerar-mapa-pdf.py <arquivo.html>")
        sys.exit(1)
    gerar_pdf(sys.argv[1])
