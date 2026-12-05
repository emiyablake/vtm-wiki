"""Kit de consulta VtM V5 — CLI interativa.

Uso:
    python vtm.py                 # modo interativo (prompt vtm>)
    python vtm.py busca "hunger"  # comando único, sem entrar no prompt

Comandos disponíveis (digite `help` no prompt):
    help                    mostra esta lista
    busca <termos...>       busca no texto do livro básico
    ler <página do livro>   mostra o texto da página (ex.: ler 219)
    wiki [arquivo]          lista os arquivos da wiki ou mostra um
    clao <nome>             resumo rápido de um clã
    resumo                  cheat-sheet de mecânicas
    sair                    encerra
"""
import json
import shlex
import sys
from pathlib import Path

BASE = Path(__file__).parent
PAGES = BASE / "data" / "pages.jsonl"
WIKI = BASE / "wiki"

BANNER = r"""
  _   _ _____ __  __
 | | | |_ _\ \/ /
 | |_| || | \  /
 |  _  || | /  \
 |_| |_|___/_/\_\   V5 — kit de consulta
Digite `help` para ver os comandos.
"""

HELP = """
Comandos:
  help                 esta lista
  busca <termos...>    busca no livro (ex.: busca hunger frenzy)
  ler <página>         mostra a página do livro (ex.: ler 219)
  wiki                 lista os arquivos da wiki
  wiki <arquivo>       mostra um arquivo (ex.: wiki 01)
  clao <nome>          resumo de clã (ex.: clao ventrue)
  resumo               cheat-sheet de mecânicas
  sair                 encerra
Nota: páginas são as do livro impresso (referência das nossas anotações).
"""

# Banco de clãs embutido (resumo da wiki/03)
CLANS = {
    "brujah": ("Brujah — Rebeldes", "Celerity, Potence, Presence",
               "Bane: -dados para resistir frenesi de fúria."),
    "gangrel": ("Gangrel — Selvagens", "Animalism, Fortitude, Protean",
                "Bane: em frenesi ganha traços animais que penalizam Physical/Social."),
    "malkavian": ("Malkavian — Loucos", "Auspex, Dominate, Obfuscate",
                  "Bane: desordem mental; quando aflora, -dados numa categoria de pools pela cena."),
    "nosferatu": ("Nosferatu — Repulsivos", "Animalism, Obfuscate, Potence",
                  "Bane: Repulsive (-2), nunca sobem Looks; -dados pra parecer humano."),
    "toreador": ("Toreador — Artistas", "Auspex, Celerity, Presence",
                 "Bane: ambientes feios dão -dados para usar Disciplinas."),
    "tremere": ("Tremere — Magos", "Auspex, Blood Sorcery, Dominate",
                "Bane: sangue precisa ser bebido mais vezes para criar Vínculo."),
    "ventrue": ("Ventrue — Reis", "Dominate, Fortitude, Presence",
                "Bane: paladar rarefeito; fora o tipo de vítima preferido, gasta Willpower ou vomita."),
    "caitiff": ("Caitiff — Sem Clã", "Qualquer 2 (2+1)",
                "Bane: Suspect (•) flaw, sem Status positivo na criação."),
}

RESUMO = """
MECÂNICAS EM 10 LINHAS
- Pool = Atributo + Habilidade; cada dado 6+ = 1 sucesso; precisa ≥ Dificuldade.
- Par de 10s = 4 sucessos (crítico). 10 solteiro = só 1 sucesso.
- Willpower (Composure+Resolve): 1 ponto = re-role dados que falharam.
- Dano Superficial divide por 2; Agravado 1:1. Em vampiros, só fogo/sol/garras = Agravado.
- Rouse Check (1 dado): ≤5 = +1 Fome.
- Dados de fome: 10 = crítico bagunçado; 1 = falha bestial.
- Fome 5 = faminto. Frenesi: a Fera assume.
- Contest: vence quem tiver mais sucessos; dano = margem (+ arma).
- Esquivar: Dexterity + Athletics (sem causar dano).
- Pool dobrando a Dificuldade = vitória automática.
"""


def load_pages():
    if not PAGES.exists():
        return None
    return [json.loads(l) for l in PAGES.read_text(encoding="utf-8").splitlines()]


def cmd_busca(args):
    if not args:
        print("Uso: busca <termos...>  (ex.: busca hunger frenzy)")
        return
    pages = load_pages()
    if pages is None:
        print("Base do livro não encontrada. Copie o PDF para data/raw/ e rode: python extract.py")
        return
    terms = [t.lower() for t in args if len(t) > 2] or [args[0].lower()]
    results = []
    for p in pages:
        text = p["text"].lower()
        score = sum(text.count(t) for t in terms)
        if score and all(t in text for t in terms):
            score += 10
        if score:
            results.append((score, p["page"], p["text"]))
    results.sort(key=lambda r: -r[0])
    if not results:
        print("Nada encontrado. Tente termos em inglês (o livro é em inglês).")
        return
    for score, page, text in results[:5]:
        print(f"\n===== p.{page - 2} do livro | relevância {score} =====")
        print(text[:800])


def cmd_ler(args):
    if not args or not args[0].isdigit():
        print("Uso: ler <página do livro>  (ex.: ler 219)")
        return
    pages = load_pages()
    if pages is None:
        print("Base do livro não encontrada. Copie o PDF para data/raw/ e rode: python extract.py")
        return
    book_page = int(args[0])
    pdf_page = book_page + 2
    if not (1 <= pdf_page <= len(pages)):
        print(f"Página fora do intervalo (livro tem ~{len(pages) - 2} páginas).")
        return
    p = pages[pdf_page - 1]
    print(f"===== livro p.{book_page} =====")
    print(p["text"])


def cmd_wiki(args):
    files = sorted(WIKI.glob("*.md"))
    if not args:
        print("Arquivos da wiki (use: wiki <número ou nome>):")
        for i, f in enumerate(files, 1):
            print(f"  [{i}] {f.name}")
        return
    q = args[0]
    alvo = None
    if q.isdigit() and 1 <= int(q) <= len(files):
        alvo = files[int(q) - 1]
    else:
        for f in files:
            if q.lower() in f.name.lower():
                alvo = f
                break
    if alvo is None:
        print(f"Não achei '{q}'. Opções: " + ", ".join(f.name for f in files))
        return
    print(f"===== {alvo.name} =====")
    print(alvo.read_text(encoding="utf-8"))


def cmd_clao(args):
    if not args:
        print("Clãs: " + ", ".join(k.capitalize() for k in CLANS))
        return
    key = " ".join(args).lower()
    for nome, (titulo, disc, bane) in CLANS.items():
        if key in nome or key in titulo.lower():
            print(f"\n{titulo}")
            print(f"  Disciplinas: {disc}")
            print(f"  {bane}")
            return
    print(f"Clã '{key}' não encontrado. Opções: " + ", ".join(CLANS))


def cmd_help(_args):
    print(HELP)


COMMANDS = {
    "help": cmd_help,
    "busca": cmd_busca,
    "ler": cmd_ler,
    "wiki": cmd_wiki,
    "clao": cmd_clao,
    "resumo": lambda _a: print(RESUMO),
    "sair": None,
    "exit": None,
    "quit": None,
}


def run_command(line):
    try:
        parts = shlex.split(line)
    except ValueError:
        print("Comando inválido.")
        return True
    if not parts:
        return True
    cmd, args = parts[0].lower(), parts[1:]
    if cmd in ("sair", "exit", "quit"):
        return False
    fn = COMMANDS.get(cmd)
    if fn is None:
        print(f"Comando '{cmd}' desconhecido. Digite `help`.")
        return True
    fn(args)
    return True


def interactive():
    print(BANNER)
    while True:
        try:
            line = input("vtm> ")
        except (EOFError, KeyboardInterrupt):
            print("\nAté a próxima noite. 🦇")
            break
        if not run_command(line):
            print("Até a próxima noite. 🦇")
            break


def main():
    if len(sys.argv) > 1:
        run_command(" ".join(sys.argv[1:]))
    else:
        interactive()


if __name__ == "__main__":
    main()
