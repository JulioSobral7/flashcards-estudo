"""Gera docs/index.html a partir dos cards em cards/<tema>/<assunto>.md."""
import base64
import html
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TEMAS = ["cpp", "csharp", "ia", "visao-computacional", "api-rest", "algoritmos", "matematica", "otimizacao"]

def inline(texto):
    codigos = []

    def guardar(m):
        codigos.append(f"<code>{html.escape(m[1])}</code>")
        return f"\0{len(codigos) - 1}\0"

    t = html.escape(re.sub(r"`([^`]+)`", guardar, texto))
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"https://\S+", lambda m: f'<a href="{m[0]}" target="_blank" rel="noopener">{m[0]}</a>', t)
    return re.sub(r"\0(\d+)\0", lambda m: codigos[int(m[1])], t)


def embutir(corpo, pasta):
    """Troca o caminho de cada imagem pelo conteúdo em base64."""
    def troca(m):
        png = base64.b64encode((pasta / m[2]).read_bytes()).decode()
        return f"![{m[1]}](data:image/png;base64,{png})"
    return re.sub(r"!\[(.*?)\]\((.*?\.png)\)", troca, corpo)


def bloco(b):
    imagem = re.fullmatch(r"!\[(.*?)\]\((data:.*?)\)", b)
    if imagem:
        return f'<img src="{imagem[2]}" alt="{html.escape(imagem[1])}">'
    if b.startswith("```"):
        return f"<pre><code>{html.escape(chr(10).join(b.split(chr(10))[1:-1]))}</code></pre>"
    if b.startswith("$$"):
        return f'<div class="formula">{html.escape(b.strip("$"))}</div>'
    linhas = b.split("\n")
    if linhas[0].startswith("- "):
        return "<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in linhas) + "</ul>"
    if linhas[0].startswith("|"):
        celulas = [[inline(c.strip()) for c in l.strip("|").split("|")] for l in linhas if not l.startswith("|---")]
        return "<table>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in celulas) + "</table>"
    titulo = re.fullmatch(r"\*\*(.+?):?\*\*:?(.*)", b)
    if titulo and not titulo[2].strip():
        return f"<h3>{inline(titulo[1].rstrip(':'))}</h3>"
    if linhas[0].startswith("Nível:"):
        return f'<p class="meta">{"<br>".join(inline(l) for l in linhas)}</p>'
    return f"<p>{inline(' '.join(linhas))}</p>"


def resposta(corpo):
    blocos = re.findall(r"```.*?\n```|\$\$.*?\$\$|(?:[^\n]+(?:\n(?!\n|```|\$\$)[^\n]+)*)", corpo, re.S)
    return "".join(bloco(b) for b in blocos)


def carregar():
    cards = []
    for tema in TEMAS:
        for arquivo in sorted((RAIZ / "cards" / tema).glob("*.md")):
            texto = arquivo.read_text(encoding="utf-8")
            nome, assunto = re.match(r"# (.+?) > (.+)", texto).groups()
            for card in re.split(r"^## ", texto, flags=re.M)[1:]:
                pergunta, _, corpo = card.partition("\n")
                r = resposta(embutir(corpo, arquivo.parent))
                cards.append({"tema": nome, "assunto": assunto, "p": inline(pergunta), "r": r})
    return cards


if __name__ == "__main__":
    modelo = (RAIZ / "scripts/modelo_site.html").read_text(encoding="utf-8")
    cards = carregar()
    dados = json.dumps(cards, ensure_ascii=False).replace("</", "<\\/")
    (RAIZ / "docs/index.html").write_text(modelo.replace("__CARDS__", dados), encoding="utf-8")
    print(len(cards), "cards")
