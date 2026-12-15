# O que a CBF explica

Protótipo do observatório da comunicação da arbitragem, ligado ao projeto de mestrado de Igor Siqueira (FGV ECMI). Acompanha a regra que define o que a CBF explica sobre a arbitragem, como ela mudou entre 2025 e 2026 e o que deixa de fora, a partir das publicações "Análise do VAR" da Série A masculina de 2026. O total de 380 jogos não é base para medir omissão: a CBF declara publicar só lances com revisão, e o número de jogos com revisão ainda não foi levantado.

Página: https://igorsiqueirahub.github.io/observatorio-arbitragem/

O painel de escalas, que serve de camada de apoio, fica em https://igorsiqueirahub.github.io/arbitragem/

## Arquivos

- `index.html`: a página, gerada a partir do modelo
- `modelos/observatorio.html`: modelo da página
- `dados/jogos.json`: os 380 jogos com árbitro, VAR, gestão da Comissão e, quando houver, a análise publicada (data, prazo, link e lances)
- `dados/contestados.json`: lances contestados publicamente sem análise publicada, com fonte. Amostra inicial, preenchida à mão
- `scripts/monta_base.py` e `scripts/monta_site.py`

## Como atualizar

1. Baixe as rodadas da Série A da API da CBF (`https://www.cbf.com.br/api/cbf/jogos/campeonato/1260611/rodada/{n}/fase`) para uma pasta, como `A_{n}.json` (ou rode `scripts/baixar.py` do repositório `arbitragem`).
2. Gere as publicações com `python scripts/analise_var.py <saida.json>` do repositório `arbitragem`, que lê o CMS da CBF e classifica cada lance.
3. Monte a base e a página:

```
python scripts/monta_base.py <pasta_raw> <analise_var.json> dados/jogos.json
python scripts/monta_site.py modelos/observatorio.html dados/jogos.json dados/contestados.json index.html
```

## Regras

- Recorte: Série A masculina de 2026. Publicações rotuladas como Série A com jogos de outras divisões ficam de fora.
- Gestão: jogos até 8/6/2026 são da gestão de Rodrigo Cintra; a partir de 9/6, de Sandro Meira Ricci.
- Prazo: dias entre a data do jogo e a data de publicação no CMS da CBF.
- O que a Comissão diz em cada lance: "endossa o VAR", "aponta erro do VAR" ou "sem avaliação", conforme o texto da publicação. Casos ambíguos foram lidos à mão (lista em `analise_var.py`).
