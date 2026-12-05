# vtm-wiki

Kit de consulta pessoal de **Vampire: The Masquerade V5** — resumos em PT-BR das regras, criação de personagem, clãs e glossário, mais uma ferramenta de busca por palavra-chave no texto do livro básico (RAG-lite).

> ⚠️ **Material protegido**: este repo contém apenas resumos originais e ferramentas. O PDF do livro básico e o texto extraído dele (`data/`) **não** são versionados — cada um precisa ter sua própria cópia do livro para usar a busca.

## Instalação

```bash
pip install -r requirements.txt
```

Única dependência: `pypdf` (usada só pelo `extract.py` — a CLI `vtm.py` e o `busca.py` usam apenas biblioteca padrão do Python).

## Conteúdo

| Arquivo | O que é |
|---|---|
| `wiki/01-mecanicas.md` | Testes, críticos, dano (Superficial/Agravado), Fome, conflitos, XP |
| `wiki/02-criacao-de-personagem.md` | Passo a passo completo de criação (V5) |
| `wiki/03-claos.md` | Os 7 clãs + Caitiff + sangue-fraco, com disciplinas e banes |
| `wiki/04-glossario.md` | Termos do mundo e jargão de mesa |
| `vtm.py` | **CLI interativa** — prompt `vtm>` com comandos |
| `busca.py` | Busca por palavra-chave no texto extraído do livro (uso único) |
| `extract.py` | Extrai o texto do PDF página a página (`data/pages.jsonl`) |

## Como usar a CLI interativa

```bash
python vtm.py            # abre o prompt vtm>
python vtm.py busca "hunger frenzy"   # ou direto, sem prompt
```

Comandos no prompt (digite `help` para ver a lista):

| Comando | O que faz |
|---|---|
| `help` | lista os comandos |
| `busca <termos...>` | busca no texto do livro (inglês funciona melhor) |
| `ler <página>` | mostra a página do livro impresso (ex.: `ler 219`) |
| `wiki` / `wiki <arquivo>` | lista ou abre os resumos da wiki |
| `clao <nome>` | resumo rápido de clã (ex.: `clao ventrue`) |
| `resumo` | cheat-sheet de mecânicas |
| `sair` | encerra |

## Como usar a busca

1. Tenha o livro básico V5 (`Vampire the Masquerade.pdf`) em `data/raw/`
2. Rode `python extract.py` para gerar `data/pages.jsonl`
3. Consulte: `python busca.py "hunger frenzy rouse check"`

A busca funciona melhor com termos em **inglês** (o livro é em inglês).

## Notas

- Referências de página nos resumos são da edição impressa do V5 corebook (2018).
- Projeto pessoal de estudo; resumos não substituem o livro.
