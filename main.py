from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize
from pymoo.problems import get_problem
from pymoo.visualization.scatter import Scatter

# 1. Define o problema (ZDT1: 30 variáveis, 2 objetivos)
problem = get_problem("zdt1")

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
