# Fontes e reprodução de Markowitz

Abra `04_markowitz.ipynb` na raiz do projeto e execute todas as células com Python, NumPy, pandas, SciPy e Matplotlib instalados. Não é necessária internet. Nenhum notebook anterior é executado ou alterado.

- **Preços:** `dados/base_yahoo_triagem_preservada.csv`, snapshot já usado na revisão final de `01_selecao_triagem.ipynb`; fonte Yahoo Finance/yfinance, campo `Adj Close`. A proveniência original está em `dados/proveniencia_b3_20201120.json`. Não houve download de preços.
- **Calendário:** `calendario_b3_2018_2020.csv`, reprodução exata do calendário B3 definido na seção eliminatória do notebook 01. O manifesto registra os quatro links dos ofícios originais. O arquivo é um calendário derivado da definição existente; os PDFs não foram baixados novamente.
- **Taxa livre de risco:** `selic_meta_20201230_bcb.json`, observação de 30/12/2020 da série SGS 432, meta Selic de 2,00% a.a. [Download oficial](https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados?formato=json&dataInicial=30/12/2020&dataFinal=30/12/2020). [Decisão do Copom](https://www.bcb.gov.br/controleinflacao/comunicadoscopom/17268), reunião de 09/12/2020. Usa-se a meta como aproximação nominal bruta em BRL, não CAPM, Selic média histórica ou retorno líquido garantido.
- **Auditoria:** `manifesto_fontes.json` contém data de consulta, URLs, definição dos dados e hashes SHA-256. A data atual de coleta não muda a data histórica da observação da Selic.

O alinhamento antecede o cálculo `P[t]/P[t-1]-1`; linhas incompletas saem somente depois dos retornos. O primeiro pregão não gera retorno e a lacuna de Adj Close de 20/11/2020 impede também o retorno de 23/11/2020: 742 pregões, 741 preços ajustados e 739 retornos válidos comuns. O complemento COTAHIST da B3 não contém preços ajustados; não se utiliza seu Close para preencher Adj Close.

O snapshot Yahoo foi coletado em 2026, com ajustes retrospectivos. Todos os preços e retornos usados são de 2018–30/12/2020; não se reconstruiu uma versão da base disponível em 2020. Esta limitação do primeiro notebook foi preservada, sem alterar a convenção de ajuste.

Anualização: `mu_anual = 252 * mu_diario`, `sigma_anual = sqrt(252) * sigma_diario`. A Selic efetiva de 2% é convertida por `(1.02)**(1/252)-1`; o equivalente aritmético anual usado no Sharpe é `252 * rf_diario` (aproximadamente 1,98034%), e `Sharpe_anual = sqrt(252) * Sharpe_diario`. Não se mistura média aritmética com capitalização composta do retorno esperado. A escala de volatilidade/Sharpe adota a convenção sem autocorrelação.

As restrições são soma dos pesos igual a 1 e pesos entre 0 e 1. Por isso, a carteira ótima pode atribuir peso zero a ativos selecionados; não há restrição mínima de participação ou limite de 20%. A função objetivo da mínima variância é multiplicada por 252 para facilitar a precisão numérica, sem mudar a solução. São utilizados 81 alvos no ramo eficiente e sete inícios determinísticos na maximização de Sharpe, com verificação de sucesso e viabilidade. A comparação cobre as soluções viáveis consideradas, sem simulação aleatória.
