import math
import random

# 1. Função Analítica (Teórica)
def calc_analitico(n, k, p):
    if k <= 0 or k > n: return 0.0
    return sum(math.comb(n, i) * (p**i) * ((1-p)**(n-i)) for i in range(k, n+1))

# 2. Função de Simulação Estocástica
def calc_simulado(n, k, p, rodadas=10000):
    sucessos = 0
    for _ in range(rodadas):
        ativos = sum(1 for _ in range(n) if random.random() <= p)
        if ativos >= k:
            sucessos += 1
    return sucessos / rodadas

print("Iniciando simulacao... (Aguarde, processando 10.000 rodadas por cenario)\n")

# Configurações do experimento
n_values = [3, 5, 10]
p_values = [0.50, 0.70, 0.85, 0.90, 0.95]
rodadas = 10000
resultados = []

print(f"{'n':<4} | {'k':<4} | {'p':<6} | {'Analítico':<10} | {'Simulado':<10} | {'Erro Absoluto'}")
print("-" * 65)

# 3. Execução e impressão direta na tela
for n in n_values:
    k_values = [1, math.ceil(n / 2), n]
    for k in k_values:
        for p in p_values:
            a = calc_analitico(n, k, p)
            s = calc_simulado(n, k, p, rodadas)
            erro = abs(a - s)
            resultados.append({'n': n, 'k': k, 'p': p, 'a': a, 's': s})
            
            print(f"{n:<4} | {k:<4} | {p:<6.2f} | {a:<10.5f} | {s:<10.5f} | {erro:.5f}")

# 4. Geração e Exibição dos Gráficos na tela
try:
    import matplotlib.pyplot as plt
    print("\nGerando graficos... Uma nova janela deve abrir.")
    print("Feche a janela do grafico para encerrar o programa.")
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
    fig.suptitle(f'Simulação vs Modelo Analítico ({rodadas} rodadas)', fontsize=14)

    for idx, n in enumerate(n_values):
        ax = axes[idx]
        k_values = [1, math.ceil(n / 2), n]
        
        for k in k_values:
            p_plot = [res['p'] for res in resultados if res['n'] == n and res['k'] == k]
            a_plot = [res['a'] for res in resultados if res['n'] == n and res['k'] == k]
            s_plot = [res['s'] for res in resultados if res['n'] == n and res['k'] == k]
            
            line = ax.plot(p_plot, a_plot, label=f'k={k} (Teórico)', linewidth=2)[0]
            ax.scatter(p_plot, s_plot, color=line.get_color(), marker='x', s=60, label=f'k={k} (Simulado)', zorder=3)

        ax.set_title(f'Cluster n = {n}')
        ax.set_xlabel('Probabilidade (p)')
        if idx == 0: ax.set_ylabel('Disponibilidade (A)')
        ax.legend(fontsize=8)
        ax.grid(True, linestyle='--', alpha=0.6)

    plt.tight_layout()
    plt.show() 

except ImportError:
    print("\n[AVISO] A biblioteca 'matplotlib' nao esta instalada no seu Python.")
    print("A tabela foi gerada com sucesso acima, mas a janela dos graficos nao pode ser aberta.")
    print("Se quiser ver os graficos, abra o terminal e digite: pip install matplotlib")