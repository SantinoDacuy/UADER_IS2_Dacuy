import numpy as np
import matplotlib.pyplot as plt

# Fórmulas
def esfuerzo(S):
    return 8 * (S ** 0.95)

def tiempo(E):
    return 2.4 * (E ** 0.33)

# Intervalos
S_vals = np.linspace(0, 10000, 500)   # tamaños de proyecto
E_vals = np.linspace(1, 500, 500)     # esfuerzos

# Cálculos
E_from_S = esfuerzo(S_vals)
td_from_E = tiempo(E_vals)

# Gráfico 1: Esfuerzo vs Tamaño
plt.plot(S_vals, E_from_S, label="E(S)")
plt.xlabel("Tamaño del proyecto (S)")
plt.ylabel("Esfuerzo (E)")
plt.title("Esfuerzo en función del tamaño del proyecto")
plt.grid(True)
plt.legend()
plt.show()

# Gráfico 2: Tiempo vs Esfuerzo
plt.plot(E_vals, td_from_E, color="orange", label="τd(E)")
plt.xlabel("Esfuerzo (E)")
plt.ylabel("Tiempo calendario (τd)")
plt.title("Tiempo calendario en función del esfuerzo")
plt.grid(True)
plt.legend()
plt.show()
