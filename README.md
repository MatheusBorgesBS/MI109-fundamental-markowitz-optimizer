# Financial Mathematics Project

[Versão em português](README.pt.md)

An undergraduate Industrial Mathematics project covering stock screening, fundamental indicators, dividend discount valuation of ITUB4, Markowitz optimization and backtesting. The selected stocks are VULC3, EMBJ3 (formerly EMBR3), ITUB4, PETR4 and SUZB3.

The final implementation is in [entrega/Projeto_Final.ipynb](entrega/Projeto_Final.ipynb). Development notebooks are kept in [notebooks/](notebooks/) as a record of the work.

## Running the project

Tested with **Python 3.14.4**. From the repository root:

```bash
cd entrega
python -m pip install -r requirements.txt
python -m jupyterlab
```

Open `Projeto_Final.ipynb` and restart the kernel before running all cells. Installing dependencies may require internet; the calculations run entirely offline using the eight input files in `entrega/dados/`. No other notebook needs to be executed first.

Figures are displayed in the notebook and saved at 300 dpi in `entrega/graficos/`. Running the notebook again overwrites the same PNG files.

### Optional data collection

[coleta_dados.py](entrega/coleta_dados.py) demonstrates the Yahoo Finance and official BCB API requests used for prices, CDI and the Selic target. From `entrega/`, with internet access:

```bash
python -m pip install -r requirements-coleta.txt
python coleta_dados.py
```

Each run writes separate files and source information to `entrega/coletas_novas/<UTC timestamp>/`, without overwriting validated inputs. Adjusted prices may be revised retrospectively. The script records the EMBR3 → EMBJ3 ticker change and queries the history under the current symbol. Running it is optional; the notebook does not read its outputs.

## Results

Calibration uses daily returns from 2018 through December 30, 2020. Scenario A allows zero weights; Scenario B requires at least 1% in each stock. Both prohibit short selling and use the same estimated returns, covariance matrix and risk-free rate.

The adjusted price series below start at 100 on January 2, 2018, allowing their relative performance to be compared without changing the estimation inputs.

![Adjusted price series used for calibration, normalized to 100](entrega/graficos/series_2018_2020.png)

The notebook also displays the daily covariance matrix used in optimization as a table and the heatmap below. Diagonal entries are variances; values are in squared decimal returns, without annualization.

![Covariance matrix of daily returns from 2018–2020](entrega/graficos/matriz_covariancia.png)

The correlation matrix follows, showing the linear association between the same returns, with ones on the diagonal and a scale from −1 to 1.

![Correlation matrix of daily returns from 2018–2020](entrega/graficos/matriz_correlacao.png)

The estimated maximum annualized Sharpe ratios are **1.095724** for A and **1.082685** for B. The point clouds illustrate feasible portfolios; optimization determines the weights.

![Efficient frontiers for both Markowitz scenarios](entrega/graficos/fronteira_eficiente.png)

The backtest covers **2021–2025**, with **R$ 100,000 initially invested in each strategy**. Portfolios hold fixed fractional adjusted units without rebalancing. Adjusted prices incorporate distributions according to the provider's convention, with implicit reinvestment within each asset. No transaction costs or taxes are included.

![Cumulative returns from 2021 to 2025](entrega/graficos/backtesting.png)

| Strategy | Total return (%) | CAGR (% p.a.) | Annualized volatility (%) | Sharpe (risk-free: CDI) | Final value (R$) |
|---|---:|---:|---:|---:|---:|
| A — No minimum weight | 78.8161 | 12.3281 | 21.2309 | 0.1649 | 178,816.15 |
| B — Minimum weight of 1% | 89.1649 | 13.5993 | 20.9817 | 0.2187 | 189,164.91 |
| Ibovespa | 35.0519 | 6.1949 | 17.7524 | −0.1606 | 135,051.88 |
| CDI | 68.0850 | 10.9461 | 0.2223 | NaN | 168,085.03 |

These are realized backtest results, distinct from the estimated Sharpe ratios above. CDI's Sharpe relative to itself is undefined (0/0).

The ITUB4 dividend discount model estimates **R$ 51.1486 per share**, compared with **R$ 31.63 on December 30, 2020**, conditional on normalization to the earnings and payout conditions of 2019.

## Data and submission

[dados/](dados/) preserves the full historical data and source files; [dados_empresas/](dados_empresas/) contains the official company statements. Source manifests record URLs, dates, units and hashes. Prices are retrospectively adjusted; returns from 2021–2025 are not used to estimate portfolio weights.

The `entrega/` folder is self-contained. The locally generated `Projeto_Financeiro_Entrega.zip` includes the final notebook, its requirements, eight input files, archived sources for the supplementary ITUB4 price comparison through November 27, 2026, five figures, and the optional collection script with separate collection requirements. New collections are excluded. The ZIP and its extracted local copy are excluded from Git. Company PDFs and auxiliary source files remain in the repository for auditing and are not required to run the submission.
