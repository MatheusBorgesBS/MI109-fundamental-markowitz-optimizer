# Projeto de Matemática Financeira

Implementação das cinco etapas em `Projeto_Final.ipynb`: triagem, indicadores fundamentalistas, valuation DDM de ITUB4, dois cenários de Markowitz e backtesting de 2021 a 2025. FCFF/WACC está fora do escopo desta versão. Os notebooks `01` a `05` permanecem como histórico; não precisam ser executados antes do notebook final.

## Execução

Ambiente testado: **Python 3.14.4**. As versões das bibliotecas estão fixadas em `requirements.txt`.

1. Baixe ou clone o repositório completo e abra um terminal na pasta que contém `Projeto_Final.ipynb`.
2. Instale as dependências:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Abra o JupyterLab:

   ```bash
   python -m jupyterlab
   ```

4. Abra `Projeto_Final.ipynb`, selecione o kernel desse ambiente e execute **Restart Kernel and Run All Cells**.

A instalação inicial pode exigir internet. A execução dos cálculos é offline: não consulta Yahoo Finance, Banco Central ou outros serviços. `yfinance` não é uma dependência do notebook final. Os caminhos são relativos à raiz do repositório.

## Arquivos necessários à execução

Além do notebook e das dependências instaladas, mantenha estes sete arquivos nos caminhos indicados:

| Arquivo | Função |
|---|---|
| `dados/base_yahoo_triagem_preservada.csv` | Preços e volumes preservados para a triagem e a calibração de 2018–2020. |
| `dados/cotahist_b3_20201120_cinco_acoes.txt` | Fechamentos nominais e volumes oficiais para a liquidez de 20/11/2020. |
| `dados/proveniencia_b3_20201120.json` | Origem e hashes do snapshot e do complemento da B3. |
| `dados/fontes_markowitz/calendario_b3_2018_2020.csv` | Calendário de 742 pregões, com feriados e dias sem sessão excluídos. |
| `dados/fontes_markowitz/selic_meta_20201230_bcb.json` | Meta Selic de 2% a.a., usada na otimização. |
| `dados/fontes_backtesting/precos_yahoo_2020_2025.csv` | Preços ajustados das cinco ações e Ibovespa, incluindo a data-base de 30/12/2020. |
| `dados/fontes_backtesting/cdi_sgs12_2020_2025.json` | Taxas históricas do CDI em % ao dia, usadas no backtest. |

Os pesos são calculados em memória. O notebook final não lê nem gera `carteiras_cenarios.json`, não executa outros notebooks e não altera as bases. Entregar somente o `.ipynb` não é suficiente: esses arquivos precisam acompanhá-lo, preservando as pastas.

## Documentação e comprovação das fontes

Entregue o repositório completo para manter a rastreabilidade:

- `dados/`: preserva as bases históricas, planilhas, fontes auxiliares e manifestos. Os demais arquivos dessa pasta servem à auditoria, sem serem necessários à execução final.
- `dados_empresas/`: demonstrativos oficiais em PDF. Os valores fundamentalistas e do DDM estão transcritos no código; os PDFs não são lidos automaticamente.
- [Fontes fundamentalistas](dados/fontes_fundamentalistas/manifesto_fontes.json): preços nominais, proventos, demonstrativos e páginas. O notebook `02` conserva as referências por indicador.
- [Fontes do DDM](dados/fontes_ddm_itub4/LEIA_ME.md): beta histórico, ERP, risco Brasil, Treasury, Focus, Fed e Itaú 2019/3T20. A planilha original de beta continua em `dados/betaemerg19 (1).xls`.
- [Fontes de Markowitz](dados/fontes_markowitz/manifesto_fontes.json), [cenários](dados/fontes_markowitz/COMPARACAO_CENARIOS.md) e [fontes do backtest](dados/fontes_backtesting/manifesto_coleta.json): calendários, taxas, opções de coleta e hashes.

`Projeto.pdf` contém o enunciado. Os notebooks `01` a `05` e `test.ipynb` documentam o desenvolvimento; suas dependências antigas de coleta não se aplicam à versão final.

## Convenções mantidas

- Os limites de liquidez e cobertura são escolhas metodológicas. Ordens de R$ 20 mil e R$ 100 mil representam 0,4% e 2% da liquidez mínima, sem garantia de execução. Não há limite de 20% por ativo.
- A lacuna de `Adj Close` em 20/11/2020 permanece: 741 preços em 742 pregões e 739 retornos comuns. Não há interpolação nem remoção de extremos.
- Indicadores anuais são retrospectivos. O DDM normaliza 2019 e depende da recuperação dessas condições; suas fontes documentam as aproximações e a disponibilidade histórica.
- Markowitz usa anualização aritmética por 252; risco e Sharpe por sqrt(252), na convenção sem autocorrelação. A Selic efetiva é convertida para diária; as nuvens não escolhem os pesos.
- Backtest em unidades ajustadas fixas, com reinvestimento implícito na própria ação, sem rebalanceamento, custos ou impostos. Não equivale a dividendos em caixa. CDI acumula dias entre avaliações; CAGR usa dias/365,25; Sharpe usa média/desvio amostral dos excessos sobre CDI. O Sharpe do CDI é NaN (0/0).
- As bases Yahoo são retrospectivamente ajustadas, não arquivadas em 2020. Calibração até 30/12/2020 e teste até 30/12/2025, sem retornos futuros na estimação.
