
from pathlib import Path
import sys
from pdf_markup.extractor import extract_pdf_to_markdown

# ---- Defaults (edit here, no CLI needed) ----
INPUT_DIR  = Path("input")
OUTPUT_DIR = Path("output")
CROP_TOP   = 0.10  # 10% top crop
# ---------------------------------------------

def run(input_dir: Path, output_dir: Path, crop_top: float) -> int:
    output_dir.mkdir(parents=True, exist_ok=True)
    pdfs = sorted(p for p in input_dir.glob("*.pdf"))
    if not pdfs:
        print(f"No PDFs found in {input_dir}/", file=sys.stderr)
        return 1
    for pdf in pdfs:
        md = extract_pdf_to_markdown(pdf, crop_top_ratio=crop_top)
        out = output_dir / (pdf.stem + ".md")
        out.write_text(md, encoding="utf-8")
        print(f"✓ {pdf.name} -> {out.name}")
    return 0

if __name__ == "__main__":
    raise SystemExit(run(INPUT_DIR, OUTPUT_DIR, CROP_TOP))
