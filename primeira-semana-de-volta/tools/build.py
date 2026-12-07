"""Monta o site publicável a partir de site/ (versionado) e dos dados privados do vendedor.

Uso:
  python3 tools/build.py <saida> [--publico]

- Sem --publico: noindex, aviso de minuta visível e marcadores de pendência no lugar de CPF/endereço.
- CPF e endereço vêm só de _privado/vendedor.env (nunca versionado):
    VENDEDOR_CPF=...
    VENDEDOR_ENDERECO=...
- --publico recusa montar se CPF ou endereço faltarem.
"""
import html, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ENV = ROOT / "_privado" / "vendedor.env"
NOME = "Elias David Sousa Martins"
EMAIL = "eclyssai@gmail.com"

LEGAL = {
    "termos": "Termos de Compra e Uso",
    "licenca": "Licença de Uso Pessoal",
    "privacidade": "Privacidade",
    "suporte-reembolso": "Suporte e Reembolso",
}


def env():
    data = {}
    if ENV.exists():
        for line in ENV.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                data[k.strip()] = v.strip()
    return data


def tokens(publico):
    d = env()
    cpf, end = d.get("VENDEDOR_CPF", ""), d.get("VENDEDOR_ENDERECO", "")
    if publico and not (cpf and end):
        sys.exit("Faltam VENDEDOR_CPF e/ou VENDEDOR_ENDERECO em _privado/vendedor.env. Build público recusado.")
    pend = '<span class="pending">[pendente: confirmar por meio privado]</span>'
    cpf_h = html.escape(cpf) if cpf else pend
    end_h = html.escape(end) if end else pend
    ident = (f"{NOME}, pessoa física, CPF {cpf_h}, endereço {end_h}, "
             f'e-mail <a href="mailto:{EMAIL}">{EMAIL}</a>.')
    aviso = "" if publico else (
        '<p class="draft"><strong>Minuta para revisão.</strong> Este texto ainda será revisado pelo vendedor '
        "e, onde indicado, por profissional habilitado. Ele não garante conformidade legal por si só.</p>")
    return {
        "{{ROBOTS}}": "index,follow" if publico else "noindex,nofollow",
        "{{VENDEDOR_NOME}}": NOME,
        "{{VENDEDOR_RESUMO}}": f"{NOME}, pessoa física · CPF {cpf_h} · {end_h}. "
                               '<a href="termos.html">Termos</a>',
        "{{VENDEDOR_IDENT}}": ident,
        "{{AVISO_MINUTA}}": aviso,
    }


def page(slug, title, body):
    nav = "".join(
        f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{t}</a>' for s, t in LEGAL.items())
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="{{{{ROBOTS}}}}">
<title>{title} — Primeira Semana de Volta</title>
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="top"><div class="bar">
  <a class="brand" href="index.html"><span class="sun" aria-hidden="true">☀︎</span> Primeira Semana de Volta</a>
  <a class="direct" href="index.html#E_OFERTA">Ver o kit e o preço</a>
</div></header>
<main id="conteudo" class="shell legal">
<nav class="legal-nav" aria-label="Páginas legais">{nav}</nav>
{body}
<p class="meta">Para guardar: use “Imprimir” no navegador e escolha “Salvar como PDF”.</p>
</main>
<footer class="foot"><div class="shell foot-end">
  <a href="index.html">← Voltar ao kit</a> · <a href="mailto:{EMAIL}">{EMAIL}</a>
</div></footer>
</body>
</html>
"""


def build(out, publico):
    out = pathlib.Path(out)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(SITE, out, ignore=shutil.ignore_patterns("legal", "*.md"))
    for slug, title in LEGAL.items():
        body = (SITE / "legal" / f"{slug}.body.html").read_text(encoding="utf-8")
        (out / f"{slug}.html").write_text(page(slug, title, body), encoding="utf-8")
    t = tokens(publico)
    for f in out.glob("*.html"):
        s = f.read_text(encoding="utf-8")
        for k, v in t.items():
            s = s.replace(k, v)
        left = re.findall(r"\{\{[A-Z_]+\}\}", s)
        if left:
            sys.exit(f"Marcador sem valor em {f.name}: {left}")
        f.write_text(s, encoding="utf-8")
    if not publico:
        (out / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
    print(f"ok: {out} ({'público' if publico else 'pré-visualização'})")


if __name__ == "__main__":
    build(sys.argv[1], "--publico" in sys.argv)
