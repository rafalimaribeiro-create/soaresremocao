#!/usr/bin/env python3
"""Regenera o sitemap.xml com lastmod honesto.

A data de cada página vem do "dateModified" do JSON-LD, que é a verdade
sobre quando o CONTEÚDO mudou. Só quando a página não tem esse campo a
data vem do último commit do git.

Não usa changefreq nem priority: o Google declara que os ignora. O lastmod
ele usa — e desconfia de sitemap em que tudo mudou hoje, por isso a data
não pode sair de um carimbo de cache.

Uso:  python3 sitemap.py
"""
import re, os, subprocess
from collections import Counter

BASE = "https://soareseribeiro.adv.br"


def schema_mod(arq):
    if not arq.lower().endswith((".html", ".htm")):
        return None
    try:
        s = open(arq, encoding="utf-8").read()
    except OSError:
        return None
    m = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"', s)
    return m.group(1) if m else None


def git_mod(arq):
    try:
        r = subprocess.run(["git", "log", "-1", "--format=%ad", "--date=short", "--", arq],
                           capture_output=True, text=True, check=True)
        return r.stdout.strip() or None
    except Exception:
        return None


def main():
    locs = re.findall(r"<loc>([^<]+)</loc>", open("sitemap.xml", encoding="utf-8").read())
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    datas = []
    for loc in locs:
        rel = loc.replace(BASE + "/", "")
        arq = rel if rel else "index.html"
        d = schema_mod(arq) if os.path.exists(arq) else None
        if not d:
            d = git_mod(arq)
        linhas += ["  <url>", "    <loc>%s</loc>" % loc]
        if d:
            linhas.append("    <lastmod>%s</lastmod>" % d)
        linhas.append("  </url>")
        datas.append(d or "-")
    linhas += ["</urlset>", ""]
    open("sitemap.xml", "w", encoding="utf-8").write("\n".join(linhas))
    print("sitemap: %d urls, %d com lastmod" % (len(datas), sum(1 for d in datas if d != "-")))
    for d, n in sorted(Counter(datas).items())[-3:]:
        print("   %s  %d" % (d, n))


if __name__ == "__main__":
    main()
