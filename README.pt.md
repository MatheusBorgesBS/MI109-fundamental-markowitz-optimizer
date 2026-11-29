# Projeto de Matemática Financeira

[English version](README.md)

Trabalho de graduação em Matemática Industrial com seleção e triagem de ações, indicadores fundamentalistas, valuation de ITUB4 por desconto de dividendos, otimização de Markowitz e backtesting. As ações selecionadas são VULC3, EMBJ3 (antiga EMBR3), ITUB4, PETR4 e SUZB3.

A implementação final está em [entrega/Projeto_Final.ipynb](entrega/Projeto_Final.ipynb). Os notebooks de desenvolvimento permanecem em [notebooks/](notebooks/) como histórico do trabalho.

## Execução

Ambiente testado: **Python 3.14.4**. Na raiz do repositório:

```bash
cd entrega
python -m pip install -r requirements.txt
python -m jupyterlab
```

Abra `Projeto_Final.ipynb`, reinicie o kernel e execute todas as células. A instalação das dependências pode exigir internet; os cálculos executam inteiramente offline com os oito arquivos de entrada em `entrega/dados/`. Não é necessário executar outro notebook antes.

Os gráficos aparecem no notebook e são salvos a 300 dpi em `entrega/graficos/`. Uma nova execução sobrescreve os mesmos arquivos PNG.

### Coleta opcional

[coleta_dados.py](entrega/coleta_dados.py) demonstra as consultas ao Yahoo Finance e às APIs oficiais do BCB para preços, CDI e meta Selic. Na pasta `entrega/`, com internet:

```bash
python -m pip install -r requirements-coleta.txt
python coleta_dados.py
```

Cada execução grava arquivos separados e suas fontes em `entrega/coletas_novas/<data UTC>/`, sem substituir as entradas validadas. Preços ajustados podem sofrer revisões retrospectivas. O script registra a mudança EMBR3 → EMBJ3 e consulta o histórico pelo identificador atual. Executá-lo é opcional; o notebook não lê suas saídas.

## Resultados

A calibração utiliza retornos diários de 2018 até 30/12/2020. O cenário A permite pesos zero; o cenário B exige pelo menos 1% em cada ação. Ambos proíbem vendas a descoberto e utilizam as mesmas estimativas de retorno, matriz de covariância e taxa livre de risco.

As séries de preços ajustados abaixo começam em 100 em 02/01/2018, permitindo comparar sua evolução relativa sem alterar os dados usados na estimação.

![Séries de preços ajustados da calibração, normalizadas em 100](entrega/graficos/series_2018_2020.png)

O notebook também exibe a matriz de covariância diária usada na otimização, em tabela e no mapa de calor abaixo. A diagonal contém as variâncias; os valores estão em retorno decimal ao quadrado, sem anualização.

![Matriz de covariância dos retornos diários de 2018–2020](entrega/graficos/matriz_covariancia.png)

Na sequência, a matriz de correlação mostra a associação linear entre os mesmos retornos, com diagonal igual a 1 e escala de −1 a 1.

![Matriz de correlação dos retornos diários de 2018–2020](entrega/graficos/matriz_correlacao.png)

Os índices de Sharpe máximos anualizados estimados são **1,095724** no A e **1,082685** no B. As nuvens ilustram carteiras viáveis; os pesos são determinados pela otimização.

![Fronteiras eficientes dos dois cenários de Markowitz](entrega/graficos/fronteira_eficiente.png)

O backtest cobre **2021–2025**, com **R$ 100.000 inicialmente aplicados em cada estratégia**. As carteiras mantêm unidades ajustadas fracionárias fixas, sem rebalanceamento. Os preços ajustados incorporam proventos conforme a convenção da fonte, com reinvestimento implícito na própria ação. Não há custos de transação ou impostos.

![Retornos acumulados entre 2021 e 2025](entrega/graficos/backtesting.png)

| Estratégia | Retorno acumulado (%) | CAGR (% a.a.) | Volatilidade anualizada (%) | Sharpe (Rf = CDI) | Patrimônio final (R$) |
|---|---:|---:|---:|---:|---:|
| A — Sem peso mínimo | 78,8161 | 12,3281 | 21,2309 | 0,1649 | 178.816,15 |
| B — Peso mínimo de 1% | 89,1649 | 13,5993 | 20,9817 | 0,2187 | 189.164,91 |
| Ibovespa | 35,0519 | 6,1949 | 17,7524 | −0,1606 | 135.051,88 |
| CDI | 68,0850 | 10,9461 | 0,2223 | NaN | 168.085,03 |

Esses são resultados realizados no backtest, distintos dos Sharpes estimados apresentados acima. O Sharpe do CDI em relação a si próprio é indefinido (0/0).

O modelo de desconto de dividendos de ITUB4 estima **R$ 51,1486 por ação**, contra a cotação de **R$ 31,63 em 30/12/2020**, condicionado à normalização das condições de lucro e payout de 2019.

## Dados e entrega

[dados/](dados/) preserva as bases históricas e as fontes completas; [dados_empresas/](dados_empresas/) contém os demonstrativos oficiais das empresas. Os manifestos registram URLs, datas, unidades e hashes. Os preços são retrospectivamente ajustados; retornos de 2021–2025 não entram na estimação dos pesos.

A pasta `entrega/` é independente. O arquivo local `Projeto_Financeiro_Entrega.zip` contém o notebook final, suas dependências, oito arquivos de entrada, as fontes arquivadas da comparação histórica de ITUB4 até 27/11/2026, cinco gráficos e o script opcional com dependências de coleta separadas. Novas coletas ficam fora do pacote. O ZIP e sua cópia extraída local ficam fora do Git. Os PDFs empresariais e as fontes auxiliares permanecem no repositório para auditoria e não são necessários para executar a entrega.
