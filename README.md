# Atividade Aula 15 — Testes e Qualidade de Software

## Objetivos da atividade

O objetivo foi colocar em prática os conhecimentos sobre testes e qualidade de software, identificando possíveis erros, falhas de segurança e problemas de desempenho.

## Estrutura dos arquivos

- `desconto.py` — Função responsável pelo cálculo de descontos.
- `test_desconto.py` — Arquivo com os testes unitários da função.
- `Teste de Software.pdf` — Contém as respostas e os resultados da atividade.

## Etapas realizadas para os Testes

### Etapa 1 — TDD

Foi desenvolvida uma função em Python para calcular os descontos. Foram criados cinco testes para verificar diferentes valores de compra, incluindo valores negativos e limites de desconto.

Também foram aplicadas as etapas RED, GREEN e REFACTOR para identificar erros, corrigir o código e verificar seu funcionamento.

### Etapa 2 — Segurança

Foram realizados cinco testes para verificar o login, o acesso aos pedidos e a área administrativa. Com os resultados, foram identificadas falhas que permitem acessos sem autorização. Também foram propostos dois novos testes de segurança.

### Etapa 3 — Desempenho

Foram analisados testes com 10, 50, 100, 200 e 500 usuários simultâneos, observando a latência, a vazão e a taxa de erros.

Também foi avaliado o desempenho no Desktop e no Mobile, utilizando as métricas Lighthouse, LCP, INP e CLS para verificar a velocidade de carregamento e a experiência do usuário.

### Etapa 4 — Decisão final

Foi realizada uma análise geral dos resultados para verificar se o sistema está preparado para entrar em produção.

Também utilizei o site da Amazon como exemplo de comércio eletrônico para realizar um teste de desempenho com o Lighthouse.
