"""Partes determinísticas do perfil. Só biblioteca padrão e o `gh`, que já vem no runner.

  python .github/scripts/perfil.py coletar   PRs e commits públicos dos últimos 14 dias, em JSON (stdout)
  python .github/scripts/perfil.py artigos   os últimos artigos do feed, em JSON (stdout)
  python .github/scripts/perfil.py blocos    reescreve WRITING e OSS nos dois READMEs

O Substack recusa o feed para as máquinas do GitHub (403, medido em 27/12/2026). Por isso, ao publicar, a lista sai do
meu computador e chega pela variável ARTIGOS:

  gh workflow run update-lists.yml --repo caiocv18/caiocv18 -f artigos="$(python .github/scripts/perfil.py artigos)"

Fonte fora do ar não apaga nada: o bloco fica como estava e o passo avisa.
"""
import collections
import datetime as dt
import email.utils
import html
import json
import os
import re
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET

LOGIN = "caiocv18"
FEED = "https://caiocv18.substack.com/feed"
LOJA = "https://caiocv18.substack.com/p/"
QUANTOS = 3
ACEITOS = f"is:pr is:merged is:public author:{LOGIN} -user:{LOGIN}"
NOMES = {"FasterXML": "Jackson", "stablyai/orca": "Orca"}  # dono inteiro ou dono/repositório
MESES = "jan. fev. mar. abr. mai. jun. jul. ago. set. out. nov. dez.".split()
LEIAMES = {"README.md": "en", "README.pt-BR.md": "pt"}


def gh(caminho, **params):
    args = ["gh", "api", "-X", "GET", caminho]
    for nome, valor in params.items():
        args += ["-f", f"{nome}={valor}"]
    return json.loads(subprocess.run(args, check=True, capture_output=True, text=True, encoding="utf-8").stdout)


def coletar():
    # A rota de eventos deixou de trazer título de PR e mensagem de commit; a busca ainda traz os dois.
    desde = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=14)).strftime("%Y-%m-%d")
    prs = gh("search/issues", q=f"is:pr is:public author:{LOGIN} updated:>={desde}", sort="updated", per_page=60)["items"]
    commits = gh("search/commits", q=f"author:{LOGIN} author-date:>={desde}", sort="author-date", per_page=60)["items"]
    perfil = f"{LOGIN}/{LOGIN}"
    return {
        "since": desde,
        "pull_requests": [{"repo": p["repository_url"].split("/repos/")[1], "title": p["title"],
                           "state": "merged" if p["pull_request"].get("merged_at") else p["state"], "updated": p["updated_at"][:10]}
                          for p in prs if not p["repository_url"].endswith(perfil)],
        "commits": [{"repo": c["repository"]["full_name"], "message": c["commit"]["message"].split("\n")[0],
                     "date": c["commit"]["author"]["date"][:10]}
                    for c in commits if not c["repository"]["private"] and c["repository"]["full_name"] != perfil],
    }


def artigos():
    """Os últimos do feed, por língua. Cada artigo termina com o link para a outra, e é ele que diz qual é qual."""
    pedido = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (profile readme)"})
    with urllib.request.urlopen(pedido, timeout=30) as r:
        raiz = ET.fromstring(r.read())
    por_lingua = {"en": [], "pt": []}
    for item in raiz.iter("item"):
        corpo = html.unescape(item.findtext("{http://purl.org/rss/1.0/modules/content/}encoded") or "")  # o feed codifica o acento
        lingua = "en" if "Leia em português" in corpo else "pt" if "Read in English" in corpo else None
        if lingua:
            por_lingua[lingua].append((item.findtext("title").strip(), item.findtext("link").split("?")[0],
                                       email.utils.parsedate_to_datetime(item.findtext("pubDate"))))
    return {k: sorted(v, key=lambda a: a[2], reverse=True)[:QUANTOS] for k, v in por_lingua.items()}


def recebidos(texto):
    """A lista que veio de fora do GitHub: só link do próprio Substack, título de uma linha e data ISO."""
    dados, por_lingua = json.loads(texto), {}
    for lingua in ("en", "pt"):
        por_lingua[lingua] = []
        for a in dados[lingua][:QUANTOS]:
            if not re.fullmatch(re.escape(LOJA) + r"[a-z0-9-]+", a["link"]) or re.search(r"[<>\n]", a["titulo"]) or len(a["titulo"]) > 200:
                raise SystemExit(f"artigo recusado: {a}")
            por_lingua[lingua].append((a["titulo"], a["link"], dt.datetime.fromisoformat(a["data"])))
    return por_lingua


def dia(d, lingua):
    d = d.astimezone(dt.timezone(dt.timedelta(hours=-3)))  # Brasília
    return f"{d:%b} {d.day}, {d.year}" if lingua == "en" else f"{d.day} {MESES[d.month - 1]} {d.year}"


def bloco_artigos(lista, lingua):
    escapa = lambda t: re.sub(r"([\[\]])", r"\\\1", t)
    return "\n".join(f"- [{escapa(t)}]({u}) <sub>{dia(d, lingua)}</sub>" for t, u, d in lista)


def bloco_aceitos(lingua):
    r = gh("search/issues", q=ACEITOS, per_page=100)
    donos = [i["repository_url"].split("/repos/")[1] for i in r["items"]]
    conta = collections.Counter(NOMES.get(d) or NOMES.get(d.split("/")[0]) or d.split("/")[1] for d in donos)
    partes = [f"{n} ({q})" for n, q in sorted(conta.items(), key=lambda x: (-x[1], x[0].lower()))]
    lista = ", ".join(partes[:-1]) + (" and " if lingua == "en" else " e ") + partes[-1] if len(partes) > 1 else partes[0]
    busca = "https://github.com/search?type=pullrequests&q=" + ACEITOS.replace(":", "%3A").replace(" ", "+")
    if lingua == "en":
        return f"**{r['total_count']} pull requests** merged into other people's projects: {lista}. [See them all]({busca})."
    return f"**{r['total_count']} pull requests** aceitos em projetos de terceiros: {lista}. [Ver todos]({busca})."


def trocar(texto, nome, novo):
    padrao = re.compile(rf"(<!-- {nome}:START -->\n).*?(<!-- {nome}:END -->)", re.S)
    if len(padrao.findall(texto)) != 1:
        raise SystemExit(f"marcador {nome} ausente ou repetido")
    return padrao.sub(lambda m: m.group(1) + novo + "\n" + m.group(2), texto)


def blocos():
    try:
        textos = recebidos(os.environ["ARTIGOS"]) if os.environ.get("ARTIGOS") else artigos()
    except Exception as erro:  # noqa: BLE001 - rede, 403 ou XML quebrado: o README fica como está
        print(f"::warning::feed não lido ({erro}); a lista de artigos ficou como estava")
        textos = {}
    for arquivo, lingua in LEIAMES.items():
        with open(arquivo, encoding="utf-8", newline="") as f:
            antes = f.read()
        depois = antes
        if textos.get(lingua):
            depois = trocar(depois, "WRITING", bloco_artigos(textos[lingua], lingua))
        try:
            depois = trocar(depois, "OSS", bloco_aceitos(lingua))
        except subprocess.CalledProcessError as erro:
            print(f"::warning::busca de PRs falhou ({erro.returncode}); a contagem ficou como estava")
        if depois != antes:
            with open(arquivo, "w", encoding="utf-8", newline="") as f:
                f.write(depois)
        print(arquivo, "mudou" if depois != antes else "igual")


if __name__ == "__main__":
    acao = sys.argv[1] if len(sys.argv) == 2 else ""
    if acao == "coletar":
        print(json.dumps(coletar(), ensure_ascii=False, indent=1))
    elif acao == "artigos":
        print(json.dumps({k: [{"titulo": t, "link": u, "data": d.isoformat()} for t, u, d in v] for k, v in artigos().items()}))
    elif acao == "blocos":
        blocos()
    else:
        sys.exit(__doc__)
