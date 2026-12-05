"""Extrai o texto do livro básico V5, página por página, para um JSONL indexado."""
import json
from pathlib import Path

from pypdf import PdfReader

RAW = Path(__file__).parent / "data" / "raw" / "Vampire the Masquerade V5.pdf"
OUT = Path(__file__).parent / "data" / "pages.jsonl"

reader = PdfReader(str(RAW))
print(f"Total de páginas: {len(reader.pages)}")

with OUT.open("w", encoding="utf-8") as f:
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as e:
            text = f"[ERRO AO EXTRAIR: {e}]"
        text = " ".join(text.split())
        f.write(json.dumps({"page": i, "text": text}, ensure_ascii=False) + "\n")

print(f"Extração concluída -> {OUT}")
