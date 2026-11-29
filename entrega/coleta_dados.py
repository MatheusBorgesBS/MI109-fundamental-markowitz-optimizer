"""Coleta opcional, com internet; não é executada pelo notebook final.

Instalação: python -m pip install -r requirements-coleta.txt
Execução: python coleta_dados.py

As novas respostas ficam em coletas_novas/<data UTC>/, sem substituir dados/.
O Yahoo pode revisar preços ajustados retrospectivamente. Uma nova coleta não
reconstitui necessariamente o snapshot validado e exige conferência separada.
"""

from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

import pandas as pd
import requests
import yfinance as yf


def main():
    agora = datetime.now(timezone.utc)
    pasta = (Path(__file__).resolve().parent / "coletas_novas"
             / agora.strftime("%Y%m%dT%H%M%S_%fZ"))
    pasta.mkdir(parents=True, exist_ok=False)

    ativos = ["VULC3.SA", "EMBJ3.SA", "ITUB4.SA", "PETR4.SA", "SUZB3.SA"]
    registro = {
        "coleta_utc": agora.isoformat(),
        "versoes": {"yfinance": yf.__version__, "pandas": pd.__version__,
                    "requests": requests.__version__},
        "janelas_analise": {
            "calibracao": ["2018-01-01", "2020-12-30"],
            "data_base_backtest": "2020-12-30",
            "teste": ["2021-01-01", "2025-12-30"],
        },
        "embraer": {
            "ticker_historico_b3": "EMBR3", "ticker_consultado_yahoo": "EMBJ3.SA",
            "mudanca_em": "2025-11-03",
            "fonte": "https://www.sec.gov/Archives/edgar/data/1355444/000129281425003530/erj20251013_6k.htm",
        },
        "observacao": "Coleta bruta nova; preços ajustados podem ser revisados. O notebook final continua usando exclusivamente os arquivos preservados em dados/.",
        "yahoo": [], "bcb": [],
    }

    # Datas finais do yfinance são exclusivas. A primeira janela reproduz o pedido
    # original, inclusive o auxiliar de 2017, excluído da calibração pelo calendário.
    janelas = [
        ("precos_calibracao_novos.csv", "2017-12-29", "2021-01-01", ativos, False),
        ("precos_backtest_novos.csv", "2020-12-30", "2026-01-01", ativos + ["^BVSP"], True),
    ]
    for nome, inicio, fim, tickers, eventos in janelas:
        parametros = {
            "tickers": tickers, "start": inicio, "end": fim, "interval": "1d",
            "auto_adjust": False, "back_adjust": False, "repair": False,
            "actions": eventos, "group_by": "column", "threads": False,
            "progress": False, "rounding": False, "keepna": False,
            "ignore_tz": True, "multi_level_index": True,
        }
        # Close, Adj Close e Volume permanecem separados; não se preenchem lacunas.
        precos = yf.download(**parametros)
        if precos is None or precos.empty:
            raise RuntimeError(f"Yahoo não retornou dados para {nome}.")
        for ticker in tickers:
            for campo in ["Close", "Adj Close", "Volume"]:
                coluna = (campo, ticker)
                if coluna not in precos.columns or not precos[coluna].notna().any():
                    raise RuntimeError(f"Histórico ausente: {ticker}, {campo}.")
        # O Yahoo identifica a série retrospectiva pela sigla atual. Não se juntam
        # automaticamente EMBR3 e EMBJ3, pois escalas de ajuste podem ser diferentes.
        if not precos.loc[:"2020-12-30", ("Adj Close", "EMBJ3.SA")].notna().any():
            raise RuntimeError("EMBJ3 sem histórico anterior a 2021; conferir a fonte.")
        precos.to_csv(pasta / nome)
        registro["yahoo"].append({
            "arquivo": nome, "parametros": parametros, "observacoes": len(precos),
            "fonte": "https://finance.yahoo.com/",
            "documentacao": "https://ranaroussi.github.io/yfinance/reference/api/yfinance.download.html",
        })

    # SGS 12: CDI em % ao dia; SGS 432: meta Selic em % ao ano.
    # O CDI inclui dias sem pregão; a capitalização e o alinhamento ficam no notebook.
    series_bcb = [
        (12, "30/12/2020", "31/12/2025", "% a.d.", "cdi_sgs12_novo.json"),
        (432, "30/12/2020", "30/12/2020", "% a.a.", "selic_meta432_nova.json"),
    ]
    for serie, inicio, fim, unidade, nome in series_bcb:
        url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{serie}/dados"
        parametros = {"formato": "json", "dataInicial": inicio, "dataFinal": fim}
        resposta = requests.get(url, params=parametros, timeout=30)
        resposta.raise_for_status()
        valores = resposta.json()
        if not isinstance(valores, list) or not valores:
            raise RuntimeError(f"Resposta vazia ou inválida do SGS {serie}.")
        (pasta / nome).write_bytes(resposta.content)
        registro["bcb"].append({
            "serie": serie, "arquivo": nome, "unidade": unidade,
            "url": resposta.url, "parametros": parametros, "observacoes": len(valores),
        })

    # Calendário B3 e complemento de 20/11/2020 têm proveniência própria no projeto;
    # este script não substitui o registro oficial nem infere um Adj Close para ele.
    registro["sha256"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in sorted(pasta.iterdir()) if p.is_file()}
    (pasta / "origem_coleta.json").write_text(
        json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Novos dados salvos em: {pasta}")
    print("Bases validadas preservadas; nenhuma nova coleta é adotada automaticamente.")


if __name__ == "__main__":
    main()
