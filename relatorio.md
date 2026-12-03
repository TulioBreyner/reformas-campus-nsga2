# Gestão Predial & Infraestrutura: Plano de Reformas Prioritárias

- **Algoritmo:** NSGA-II (pymoo), evoluindo 100 planos de reforma ao longo de 200 gerações. Cada plano é uma lista de 25 respostas sim/não (0 ou 1).
- **Dados:** as 25 obras do arquivo `tema11_reformas_prediais.csv`.

## Fronteira de Pareto

![Fronteira de Pareto](imagens/fronteira_pareto.png)

Os primeiros reais investidos compram muita segurança. A partir de certo ponto, cada real a mais rende cada vez menos.

## Ponto de melhor segurança orçamentária

![Ponto de joelho](imagens/ponto_joelho.png)

O joelho (em vermelho) é o plano mais distante da diagonal que liga "nenhuma obra" a "todas as obras". É o ponto em que gastar mais deixa de compensar.

## Emergencial × Enxuto × Joelho

| Plano               | Custo                | Risco mitigado | Obras       |
| ------------------- | -------------------- | -------------- | ----------- |
| Emergencial urgente | R$ 3.745.000 (100%)  | 1.543 (100%)   | todas as 25 |
| Manutenção enxuta   | R$ 12.000 (0,3%)     | 96 (6%)        | 1           |
| **Joelho**          | **R$ 684.000 (18%)** | **750 (49%)**  | **10**      |

**Obras do joelho:** barramento elétrico principal (risco 82, R$ 95.000), alarme de incêndio (risco 57, R$ 32.000), para-raios SPDA (risco 89, R$ 20.000), automação do recalque de água (risco 40, R$ 49.000), esquadrias e vidros (risco 86, R$ 85.000), portaria e controle de acesso (risco 46, R$ 100.000), câmeras CFTV (risco 76, R$ 17.000), reservatório inferior de água (risco 98, R$ 224.000), portões automáticos (risco 96, R$ 12.000), paisagismo e drenagem (risco 80, R$ 50.000).

**Obra do plano enxuto:** portões automáticos (risco 96, R$ 12.000).

## Conclusão

O plano recomendado usa 18% do orçamento e mitiga quase metade do risco. O plano emergencial custaria mais R$ 3 milhões para um retorno 4 vezes menor por real investido.
