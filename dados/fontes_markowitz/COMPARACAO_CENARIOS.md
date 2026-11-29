# Comparação dos dois cenários de Markowitz

O notebook 04 preserva a calibração original e acrescenta o cenário B sem substituir o A. A aceita pesos zero; B exige ao menos 1% em cada ativo. Ambos usam exatamente os mesmos mu, Sigma, rf diário, 739 retornos comuns e convenções de anualização. Os dados e fontes anteriores permanecem intactos.

A GMV e a tangência são calculadas separadamente por SLSQP, com as restrições próprias de cada cenário. Os vértices do B têm 96% em um ativo e 1% nos outros quatro; o limite superior 1 é mantido, mas a soma torna 96% o máximo efetivamente viável. Cada fronteira tem 81 alvos desde a respectiva GMV até o vértice de maior retorno. Apenas soluções bem-sucedidas e viáveis são usadas. As nuvens têm 1.500 pontos cada, semente 2020, com pesos Dirichlet transformados para cada simplex: servem à ilustração e não escolhem a carteira.

Sete pontos iniciais determinísticos são usados por cenário para o Sharpe. Os resultados são verificados frente às soluções viáveis, fronteiras e nuvens. O Sharpe anual de A deve ser maior ou igual ao de B, salvo tolerância de 1e-7; a variância mínima de A também não deve superar a de B. A exportação `carteiras_cenarios.json` conserva os pesos sem arredondamento, mu, Sigma, rf, corte e hashes das fontes para uso no notebook 05. Reexecute 04 se alterar suas premissas e depois reexecute 05.

As instruções e o manifesto anteriores em `LEIA_ME.md` e `manifesto_fontes.json` continuam documentando os dados comuns. O arquivo `COMPARACAO_CENARIOS.md` documenta a nova restrição; não há alteração nas fontes de calibração. O README anterior descreve o caso sem mínimo (A).
