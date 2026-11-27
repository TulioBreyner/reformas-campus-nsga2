from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize
from pymoo.problems import get_problem
from pymoo.visualization.scatter import Scatter
from pymoo.core.problem import ElementwiseProblem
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
teste = np.ones(25, dtype=bool)
print(problema.evaluate(teste))
print(f'a= {sum(A)}, b= {sum(B)}')


'''
# 2. Configura o NSGA-II com população de tamanho 100
algorithm = NSGA2(pop_size=100)

# 3. Executa a otimização por 200 gerações
res = minimize(
    problem,
    algorithm,
    ('n_gen', 200),
    seed=42,
    verbose=False
)

# 4. Exibe os valores dos objetivos na fronteira de Pareto encontrada
print("Soluções encontradas (F1, F2):")
print(res.F[:5])

# 5. Plota o gráfico da fronteira de Pareto
plot = Scatter(title="Fronteira de Pareto - NSGA-II")
plot.add(problem.pareto_front(), plot_type="line", color="black", alpha=0.7, label="Ideal")
plot.add(res.F, facecolor="none", edgecolor="red", label="NSGA-II")
plot.show()
'''