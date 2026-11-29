# Dados do backtesting 2021–2025

Execute `04_markowitz.ipynb` para produzir `dados/fontes_markowitz/carteiras_cenarios.json`, depois execute `05_backtesting.ipynb` na raiz. Os dois notebooks usam dados locais; nenhuma célula precisa de internet. As dependências são NumPy, pandas, SciPy (apenas otimização no 04), Matplotlib e Jupyter.

## Arquivos e fontes

- `precos_yahoo_2020_2025.csv`: Yahoo Finance, via yfinance, `auto_adjust=False`, campo `Adj Close`. Inclui 30/12/2020 como base e todos os preços de 2021 a 2025 (última data: 30/12/2025). A coleta usa os cinco tickers e `^BVSP`; não foram baixados os preços de calibração de 2018–2020. Outros campos e eventos recebidos estão preservados para auditoria, mas não são somados aos preços ajustados. As URLs de cada ativo, opções e hash estão em `manifesto_coleta.json`.
- `cdi_sgs12_2020_2025.json`: Banco Central do Brasil, SGS série 12, Taxa de juros — CDI, porcentagem **ao dia**. [API oficial](https://api.bcb.gov.br/dados/serie/bcdata.sgs.12/dados?formato=json&dataInicial=30/12/2020&dataFinal=31/12/2025). As taxas são divididas por 100, não convertidas de uma taxa anual. [Consulta da série no SGS](https://www3.bcb.gov.br/sgspub/consultarvalores/consultarValoresSeries.do?method=consultarValores&hdOidSeriesSelecionadas=12).
- `manifesto_coleta.json`: data de consulta, links, período solicitado, parâmetros e SHA-256 das duas fontes.
- Pesos: `dados/fontes_markowitz/carteiras_cenarios.json`, produzido pelo notebook 04 com precisão integral, junto com mu, Sigma, taxa livre de risco, corte e hashes da calibração. A e B só diferem na restrição mínima dos pesos. Nenhum retorno de 2021–2025 é usado para determinar a alocação.

## Convenções

Duas carteiras independentes, cada uma iniciada com R$ 100.000, sem custos, tributos ou movimentações externas, com unidades ajustadas fracionárias fixas. `q = capital * w / AdjClose_base`; `V(t) = soma(q * AdjClose(t))`. Não se aplica `w` constante aos retornos diários: isso seria rebalanceamento diário. Os pesos de mercado flutuam. O fechamento-base pertence à mesma coleta dos preços futuros para não misturar escalas de ajuste de snapshots diferentes.

`Adj Close` incorpora a convenção de proventos e eventos da fonte, com reinvestimento implícito na própria ação; esta versão não simula ações nominais fixas com proventos pagos em caixa. Os eventos do Yahoo não são acrescentados novamente. O Ibovespa é uma exposição teórica ao índice normalizada para o mesmo capital, não uma aplicação em ETF com despesas.

O CDI começa com fator 1 em 30/12/2020 e acumula todas as observações posteriores até 30/12/2025. Inclui dias com bolsa fechada, como 31/12/2020 e 25/01/2021. A curva é avaliada nas mesmas datas das ações, com CDI acumulado entre avaliações; nenhuma taxa é interpolada. Preços ausentes ou não positivos provocam erro: não há preenchimento automático de preços. Volumes zero observados não excluem fechamentos válidos, preservando a convenção da triagem.

A série de preços tem 1.247 datas (base + 1.246 observações de teste). O universo e as convenções são os mesmos para as duas carteiras. O último pregão de 2025 é 30/12/2025; não se cria uma cotação para 31/12. Nenhum dado de 2026 entra no teste, embora a data da coleta seja posterior, e os ajustes da fonte sejam retrospectivos.

Métricas calculadas com somas e divisões explícitas, retornos simples, desvio amostral com N−1 e volatilidade com sqrt(252). CAGR usa dias corridos/365,25. Sharpe usa retornos excedentes sobre o CDI acumulado entre as mesmas avaliações, com desvio amostral dos excessos, anualizado por sqrt(252). O Sharpe do próprio CDI é indefinido (0/0), mantido como NaN. A Selic de 2% da otimização não substitui o CDI realizado do backtesting.
