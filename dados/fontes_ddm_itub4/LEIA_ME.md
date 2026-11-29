# Fontes do DDM de ITUB4

Decisão simulada: **30/12/2020**. Os arquivos foram coletados na data registrada no manifesto. Conservam-se somente observações históricas anteriores ao corte nos cálculos; os arquivos completos podem conter observações posteriores.

`dados_utilizados.csv` registra os números e unidades; `manifesto_fontes.json` registra URLs, localização, ressalvas e SHA-256. Os arquivos que já existiam em outras pastas são referenciados, sem alteração. A planilha histórica de beta fornecida pelo usuário continua em `dados/betaemerg19 (1).xls`.

Para executar: abra `03_valuation_ddm_itub4.ipynb` na raiz do projeto, selecione um kernel Python com `pandas` e execute todas as células em ordem. O notebook usa dados inseridos manualmente: não faz downloads nem lê PDFs ou planilhas durante a execução. As fontes locais são necessárias para auditoria e relatório, e não para buscar dados na internet.

O DDM é um cenário condicionado à normalização de 2019, com proventos brutos e JCP antes do imposto do investidor. Não é um cálculo com o lucro anual de 2020. O valor por ação normalizado difere do total efetivamente pago no calendário de 2020. O prêmio-país de julho foi mantido como aproximação conhecida, com defasagem explícita. O histórico mensal de ERP foi baixado atualmente; não se dispõe de uma cópia original do arquivo publicada em dezembro de 2020.

## BETA — Damodaran — betas setoriais de mercados emergentes

- Arquivo: `dados/betaemerg19 (1).xls`.
- Fonte: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html
- Referência: Base janeiro de 2020, dados de 2019.
- Localização: Industry Averages: B1 = 05/01/2020; G3 = Emerging Markets; A17 = Bank (Money Center); B17 = 449; C10 = Beta; C17 = 0.658743811991678. F17 é beta desalavancado e não foi usado.
- Observação: Arquivo histórico fornecido pelo usuário; URL é a página de referência da série, não um comprovante do download original. O arquivo original foi preservado.

## ERP — Damodaran — histórico mensal do prêmio implícito

- Arquivo: `dados/fontes_ddm_itub4/damodaran_erp_mensal.xlsx`.
- Fonte: https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPbymonth.xlsx
- Referência: 01/12/2020, início do mês.
- Localização: Historical ERP: A149 = 01/12/2020; J1 = ERP (T12m); J149 = 0.0449. I149 (sustainable payout) e O149 (Covid Adjusted) não utilizados.
- Observação: Compilação histórica baixada na data de consulta, contendo também observações posteriores. Somente a observação de 01/12/2020 foi utilizada; não é uma cópia arquivada do arquivo tal como existia em 2020.

## CRP — Damodaran — Country Risk Premiums, julho de 2020

- Arquivo: `dados/fontes_ddm_itub4/damodaran_premios_paises_julho_2020.xlsx`.
- Fonte: https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctrypremJuly20.xlsx
- Referência: 01/07/2020.
- Localização: ERPs by country: B2 = 01/07/2020; A30 = Brazil; C30 = Ba2; F7 = Country Risk Premium; F30 = 0.04414189667705352. E30 é ERP total de julho e não foi somado ao ERP de dezembro.
- Observação: Prêmio-país por rating, mantido como aproximação defasada conhecida na data da decisão; não representa uma medição de 30/12/2020.

## CRP_CONTEXTO — Damodaran — publicações de julho de 2020

- Arquivo: `dados/fontes_ddm_itub4/damodaran_blog_julho_2020.html`.
- Fonte: https://aswathdamodaran.blogspot.com/2020/07/
- Referência: Julho de 2020.
- Localização: Discussão dos prêmios-país em julho de 2020: ERP total Brasil = 9,64%; prêmio maduro = 5,23%. Confere a ordem de grandeza do prêmio-país da planilha.
- Observação: Fonte de conferência; o cálculo usa a precisão de F30 da planilha.

## TREASURY — U.S. Treasury — Daily Treasury Par Yield Curve Rates

- Arquivo: `dados/fontes_ddm_itub4/treasury_dezembro_2020.html`.
- Fonte: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value=202012&type=daily_treasury_yield_curve
- Referência: 30/12/2020.
- Localização: Tabela de dezembro de 2020: linha Date = 12/30/2020, coluna 10 Yr = 0.93 (% a.a.).
- Observação: Taxa nominal em USD; não é usada diretamente para descontar dividendos em BRL.

## FOCUS — Banco Central do Brasil — Focus, Relatório de Mercado

- Arquivo: `dados/fontes_ddm_itub4/focus_2020-12-24.pdf`.
- Fonte: https://www.bcb.gov.br/content/focus/focus/R20201224.pdf
- Referência: Expectativas de 24/12/2020 para 2023.
- Localização: Página 1: Mediana — Agregado; bloco 2023, coluna Hoje: IPCA = 3,25% e PIB = 2,50%. Conferência visual, pois a codificação do texto do PDF dificulta extração.
- Observação: Projeções disponíveis antes do corte, adotadas como proxies de longo prazo. Não são valores realizados de 2020. Metadados: criação do PDF em 24/12/2020.

## FED — Federal Reserve — Summary of Economic Projections

- Arquivo: `dados/fontes_ddm_itub4/fed_projecoes_2020-12-16.pdf`.
- Fonte: https://www.federalreserve.gov/monetarypolicy/files/fomcprojtabl20201216.pdf
- Referência: Divulgação em 16/12/2020.
- Localização: Página 2 do PDF, Table 1: PCE inflation, Median, Longer run = 2,0%.

## FED_HTML — Federal Reserve — versão acessível das projeções

- Arquivo: `dados/fontes_ddm_itub4/fed_projecoes_2020-12-16.html`.
- Fonte: https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20201216.htm
- Referência: 16/12/2020.
- Localização: Table 1: PCE inflation, Median, Longer run = 2,0%; cabeçalho de divulgação de 16/12/2020.
- URL efetiva de download: https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20201216.htm?source=ddm

## METODO — Damodaran — Measuring Company Exposure to Country Risk: Theory and Practice

- Arquivo: `dados/fontes_ddm_itub4/damodaran_metodo_risco_pais.html`.
- Fonte: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/CountryRisk.htm
- Referência: Referência metodológica, sem uso dos exemplos numéricos históricos da página.
- Localização: Seção sobre incorporar risco-país ao custo de capital; CAPM de mercado maduro acrescido de exposição ao prêmio-país.

## ITAU_2019 — Itaú Unibanco — Relatório Anual Integrado 2019, demonstrações consolidadas IFRS

- Arquivo: `dados/fontes_ddm_itub4/itau_anual_ifrs_2019.pdf`.
- Fonte: https://www.itau.com.br/download-file/v2/d/7e52c211-7192-4231-abba-b349721b6a07/1dda7c19-36b8-44f0-8e42-21c5de520a51?origin=2
- Referência: Exercício 2019.
- Localização: Páginas do PDF: 11, PL controladores 136.925; 13, LL controladores 27.113; 92, proventos brutos atribuídos a 2019, 19.597 (inclui pagos, provisionados e destacados), líquidos 18.777; p. 92, igualdade de participação ON/PN; p. 25, aprovação em 10/02/2020. Valores agregados em R$ milhões.
- URL efetiva de download: https://api.mziq.com/mzfilemanager/v2/d/7e52c211-7192-4231-abba-b349721b6a07/1dda7c19-36b8-44f0-8e42-21c5de520a51?origin=2
- Observação: Não é o anual de 2020. Esta edição contém fatos até abril de 2020 e metadados de criação em 02/06/2020; aprovação das demonstrações em 10/02/2020. Data exata de publicação desta edição não confirmada.

## ITAU_3T20 — Itaú Unibanco — Demonstrações Contábeis Completas IFRS, 3T20

- Arquivo: `dados_empresas/itau/demonstrações contábeis completas em IFRS3.pdf`.
- Fonte: https://www.itau.com.br/relacoes-com-investidores/
- Referência: 30/09/2020 e nove meses até 30/09/2020.
- Localização: P. 76: ON 4.958.290.359, PN 4.845.844.989, tesouraria PN 41.678.452; ações sem tesouraria 9.762.456.896. P. 15: PL controladores 135.825; p. 16: LL controladores 9M20 9.914 e 9M19 18.439; p. 77: proventos brutos atribuídos a 9M20 2.768 (R$ milhões). P. 11: aprovação em 03/11/2020.
- Observação: Documento já fornecido no projeto, preservado sem duplicação. URL aponta o RI; download original não registrado.

## B3 — B3 — recorte literal do COTAHIST de 2020

- Arquivo: `dados/fontes_fundamentalistas/cotahist_b3_20201230_cinco_acoes.txt`.
- Fonte: https://bvmf.bmfbovespa.com.br/InstDados/SerHist/COTAHIST_A2020.ZIP
- Referência: 30/12/2020.
- Localização: Linha 2 do recorte: ITUB4, 30/12/2020, mercado 010; PREULT, posições 109–121 (índices Python 108:121), dividido por 100 = R$ 31,63.
- Observação: Fonte já salva no projeto. Proveniência adicional no manifesto de dados/fontes_fundamentalistas/.
