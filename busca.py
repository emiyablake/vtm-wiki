"""Busca no texto do livro V5 (RAG-lite).

Uso:
    python busca.py "como funciona a fome"
    python busca.py "ofuscacao nivel 2" --max 5
"""
import argparse
import json
import re
from pathlib import Path

DATA = Path(__file__).parent / "data" / "pages.jsonl"


def load_pages():
    return [json.loads(l) for l in DATA.read_text(encoding="utf-8").splitlines()]


def search(query: str, max_results: int = 5):
    terms = [t.lower() for t in re.findall(r"\w+", query) if len(t) > 2]
    if not terms:
        terms = [query.lower()]
    results = []
    for p in load_pages():
        text = p["text"].lower()
        score = sum(text.count(t) for t in terms)
        # bônus se todos os termos aparecem (busca mais precisa)
        if score and all(t in text for t in terms):
            score += 10
        if score:
            results.append((score, p["page"], p["text"]))
    results.sort(key=lambda r: -r[0])
    return results[:max_results]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("--max", type=int, default=5)
    args = ap.parse_args()

    hits = search(args.query, args.max)
    if not hits:
        print("Nenhum resultado. Tente outros termos (em inglês funciona melhor).")
        return
    for score, page, text in hits:
        print(f"\n===== p.{page - 2} do livro (pdf p.{page}) | relevância {score} =====")
        print(text[:900])


if __name__ == "__main__":
    main()
