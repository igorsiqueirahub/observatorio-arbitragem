"""Monta index.html a partir do modelo e dos dados.

Uso:
    python scripts/monta_site.py modelos/observatorio.html dados/jogos.json dados/contestados.json index.html
"""
import json
import sys

modelo, jogos_p, cont_p, saida = sys.argv[1:5]
h = open(modelo, encoding="utf-8").read()
base = json.load(open(jogos_p, encoding="utf-8"))
base["contestados"] = json.load(open(cont_p, encoding="utf-8"))
dados = json.dumps(base, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
assert "/*DADOS*/null" in h
open(saida, "w", encoding="utf-8").write(h.replace("/*DADOS*/null", dados))
print("ok", saida)
