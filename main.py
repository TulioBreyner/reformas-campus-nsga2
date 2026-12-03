from pymoo.operators.sampling.rnd import BinaryRandomSampling
from pymoo.operators.crossover.pntx import TwoPointCrossover
from pymoo.operators.mutation.bitflip import BitflipMutation
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize
from pymoo.core.problem import ElementwiseProblem
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv('tema11_reformas_prediais.csv', sep=',')

A = df['Risco_Estrutural_Mitigado'].tolist()
B = df['Custo_Obras_R$'].tolist()
obras = df['Nome_Obra'].tolist()

# 1. Define o problema 
class Reformas(ElementwiseProblem):
    def __init__(self, A, B):
        self.A = A
        self.B = B
        super().__init__(n_var=25, n_obj=2, xl=0, xu=1, vtype=bool) # nvar - numeros de obras; nobj - numero de objetivos 

    def _evaluate(self, x, out, *args, **kwargs):
        f1 = np.dot(self.A, x)
        f2 = np.dot(self.B, x)
        out["F"] = [-f1, f2]

problema = Reformas(A, B)

# 2. Configura o NSGA-II com população de tamanho 100
algorithm = NSGA2(pop_size=100, 
                  sampling=BinaryRandomSampling(), 
                  crossover=TwoPointCrossover(), 
                  mutation=BitflipMutation(), 
                  eliminate_duplicates=True)

# 3. Executa a otimização por 200 gerações
res = minimize(
    problema,
    algorithm,
    ('n_gen', 200),
    seed=42,
    verbose=False
)

# 4. Plota o gráfico da fronteira de Pareto
risco = -(res.F[:, 0])
custo = res.F[:, 1]

def formata_reais(valor, pos=None):
    if valor == 0:
        return "R$ 0"
    if abs(valor) >= 1_000_000:
        return f"R$ {valor / 1_000_000:.1f} mi".replace(".", ",")
    return f"R$ {valor / 1_000:.0f} mil"

plt.figure(figsize=(9, 6))
plt.scatter(custo, risco)
plt.gca().xaxis.set_major_formatter(formata_reais)
plt.xlabel("Custo das Obras (R$)")
plt.ylabel("Risco Estrutural Mitigado")
plt.title("Fronteira de Pareto - NSGA-II")
plt.grid(alpha=0.5)

# 5. Grafico com diagonal e joelho
# Normaliza para a escala 0–1
risco_norm = (risco - risco.min()) / (risco.max() - risco.min())
custo_norm = (custo - custo.min()) / (custo.max() - custo.min())

joelho = np.argmax(risco_norm - custo_norm)

plt.figure(figsize=(9, 6))
plt.scatter(custo_norm, risco_norm)
plt.plot([0, 1], [0, 1], linestyle="--", color="gray")
plt.scatter(custo_norm[joelho], risco_norm[joelho], color="red", s=100)
plt.xlabel("Custo normalizado")
plt.ylabel("Risco mitigado normalizado")
plt.title("Ponto de joelho")
plt.grid(alpha=0.5)

# 6. Planos para a tomada de decisão (análise no relatorio.md)
emergencial = np.argmax(risco)                          # maior risco mitigado
enxuto = np.argmin(np.where(custo > 0, custo, np.inf))  # mais barato, sem contar o plano vazio

for nome, plano in [("Emergencial", emergencial), ("Enxuto", enxuto), ("Joelho", joelho)]:
    ids = (np.where(res.X[plano])[0] + 1).tolist()
    print(f"{nome}: {formata_reais(custo[plano])} | risco {risco[plano]:.0f} | obras {ids}")

plt.show()
