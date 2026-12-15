"""Junta as escalas da Série A 2026 (API da CBF) com as publicações "Análise do VAR".

Uso:
    python scripts/monta_base.py <pasta_raw_serie_a> <analise_var.json> dados/jogos.json

<pasta_raw_serie_a>: arquivos A_<rodada>.json baixados de
    https://www.cbf.com.br/api/cbf/jogos/campeonato/1260611/rodada/<n>/fase
<analise_var.json>: saída de scripts/analise_var.py (repositório arbitragem).
"""
import datetime as dt
import glob
import json
import os
import sys

raw, analises_p, saida = sys.argv[1:4]
TROCA = dt.date(2026, 6, 9)  # Rodrigo Cintra sai, Sandro Meira Ricci assume a Comissão de Arbitragem
NOME = {"Coritiba SAF": "Coritiba", "Santos FC": "Santos", "Vasco da Gama Saf": "Vasco da Gama"}
nome = lambda s: NOME.get(s.strip(), s.strip())

def pessoa(arbs, *funcoes):
    for a in arbs:
        if a.get("funcao", "").strip().lower() in funcoes:
            return {"id": a["id"], "nome": a["nome"].strip(), "cat": a.get("categoria", "")}
    return None

jogos = []
for f in sorted(glob.glob(os.path.join(raw, "A_*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    for g in d.get("jogos", []):
        for j in g["jogo"]:
            try:
                data = dt.datetime.strptime(j["data"].strip(), "%d/%m/%Y").date()
            except ValueError:
                data = None
            arbs = j.get("arbitros", [])
            jogos.append({
                "id": j["id_jogo"], "rodada": int(j["rodada"]), "data": str(data) if data else None,
                "mandante": nome(j["mandante"]["nome"]), "visitante": nome(j["visitante"]["nome"]),
                "gm": j["mandante"].get("gols"), "gv": j["visitante"].get("gols"),
                "arbitro": pessoa(arbs, "arbitro"), "var": pessoa(arbs, "var"),
                "gestao": ("cintra" if data < TROCA else "ricci") if data else None,
                "analise": None,
            })

idx = {(x["rodada"], x["mandante"], x["visitante"]): x for x in jogos}
sem_par = []
for p in json.load(open(analises_p, encoding="utf-8")):
    m, v = [nome(t) for t in p["jogo"].split(" x ")]
    jg = idx.get((p["rodada"], m, v))
    if not jg:  # jogo remarcado: a CBF às vezes rotula pela rodada de origem
        cands = [x for x in jogos if (x["mandante"], x["visitante"]) == (m, v)]
        jg = cands[0] if len(cands) == 1 else None
    if not jg:
        sem_par.append(p["jogo"] + f" (rodada {p['rodada']})")
        continue
    prazo = None
    if jg["data"] and p.get("publicado"):
        prazo = (dt.date.fromisoformat(p["publicado"]) - dt.date.fromisoformat(jg["data"])).days
    jg["analise"] = {
        "publicado": p.get("publicado"), "prazo": prazo, "link": p["link"],
        "lances": [{"situacao": l.get("situacao", ""), "decisao": l.get("decisao", ""), "veredito": l.get("veredito", "sem")}
                   for l in p["lances"]],
    }

jogos.sort(key=lambda x: (x["rodada"], x["data"] or "", x["mandante"]))
json.dump({"gerado": str(dt.date.today()), "troca": str(TROCA), "jogos": jogos},
          open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
com = sum(1 for x in jogos if x["analise"])
print(f"{len(jogos)} jogos, {com} com análise publicada")
if sem_par:
    print("Publicações sem jogo correspondente:", *sem_par, sep="\n  ")
