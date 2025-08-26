import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import argparse

# --- Funciones del modelo ---
def esfuerzo_instantaneo(t, a, K):
    return 2 * K * a * t * np.exp(-a * t**2)

def esfuerzo_acumulado(t, a, K):
    return K * (1 - np.exp(-a * t**2))

# --- Dataset histórico ---
t_data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])  # meses
E_data = np.array([8, 21, 25, 30, 25, 24, 17, 15, 11, 6])  # esfuerzo instantáneo (PM)

# Esfuerzo total histórico
K_hist = np.sum(E_data)

# Ajuste del parámetro "a" al dataset
def modelo(t, a): 
    return esfuerzo_instantaneo(t, a, K_hist)

popt, _ = curve_fit(modelo, t_data, E_data, p0=[0.1], maxfev=1000)
a_est = popt[0]

# --- Argumentos para el programa ---
ap = argparse.ArgumentParser()
ap.add_argument("-k", "--esfuerzo", required=True, type=float, help="Esfuerzo total del proyecto en PM")
args = vars(ap.parse_args())

K_proyecto = args["esfuerzo"]

# --- Graficar ---
t_fit = np.linspace(min(t_data), max(t_data), 200)

# Crear dos gráficos
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Gráfico 1: Esfuerzo instantáneo
ax1.scatter(t_data, E_data, label="Datos históricos", color="blue")
ax1.plot(t_fit, esfuerzo_instantaneo(t_fit, a_est, K_hist), label="Modelo calibrado", color="red")
ax1.plot(t_fit, esfuerzo_instantaneo(t_fit, a_est, K_proyecto), label=f"Proyecto con K={K_proyecto} PM", color="green")
ax1.set_xlabel("Tiempo (meses)")
ax1.set_ylabel("Esfuerzo instantáneo (PM)")
ax1.set_title("Esfuerzo Instantáneo")
ax1.legend()
ax1.grid(True)

# Gráfico 2: Esfuerzo acumulado
E_acum_hist = np.cumsum(E_data)  # Acumulado del dataset histórico
ax2.plot(t_data, E_acum_hist, 'bo-', label="Histórico acumulado", markersize=6)
ax2.plot(t_fit, esfuerzo_acumulado(t_fit, a_est, K_hist), label="Modelo calibrado", color="red")
ax2.plot(t_fit, esfuerzo_acumulado(t_fit, a_est, K_proyecto), label=f"Proyecto con K={K_proyecto} PM", color="green")
ax2.set_xlabel("Tiempo (meses)")
ax2.set_ylabel("Esfuerzo acumulado (PM)")
ax2.set_title("Esfuerzo Acumulado")
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.show()

# --- Resumen ---
print(f"\nResumen:")
print(f"Esfuerzo histórico total: {K_hist} PM")
print(f"Esfuerzo del proyecto: {K_proyecto} PM")
print(f"Parámetro 'a' calibrado: {a_est:.4f}")