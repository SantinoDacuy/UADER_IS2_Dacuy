import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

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

# --- PROYECTO DE 72 PM ---
K_proyecto = 72

print("ANÁLISIS PROYECTO 72 PM")
print("="*30)
print(f"Esfuerzo histórico: {K_hist} PM")
print(f"Esfuerzo del proyecto: {K_proyecto} PM")
print(f"Parámetro 'a' calibrado: {a_est:.4f}")
print(f"Relación de tamaño: {K_proyecto/K_hist:.2f}x el histórico")

# --- Graficar ---
t_fit = np.linspace(0.5, 12, 300)

# Crear gráfico único
plt.figure(figsize=(10, 6))

# 1) Dataset histórico (puntos)
plt.scatter(t_data, E_data, s=80, label="Datos históricos", color="blue", 
           zorder=5, edgecolors='darkblue')

# 2) Modelo suavizado histórico
plt.plot(t_fit, esfuerzo_instantaneo(t_fit, a_est, K_hist), 
         label=f"Modelo histórico (K={K_hist} PM)", color="red", 
         linewidth=2, linestyle='--')

# 3) Proyecto 72 PM
plt.plot(t_fit, esfuerzo_instantaneo(t_fit, a_est, K_proyecto), 
         label=f"Proyecto 72 PM", color="green", linewidth=3)

plt.xlabel("Tiempo (meses)")
plt.ylabel("Esfuerzo instantáneo (PM)")
plt.title("Comparación: Datos Históricos vs Proyecto 72 PM")
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 12)
plt.show()

# --- Análisis de diferencias ---
print("\nDIFERENCIAS OBSERVADAS:")
print("="*25)

# Calcular picos
pico_hist = max(esfuerzo_instantaneo(t_fit, a_est, K_hist))
pico_proyecto = max(esfuerzo_instantaneo(t_fit, a_est, K_proyecto))

# Tiempo de pico (teórico)
t_pico = 1/np.sqrt(2*a_est)

print(f"1. MAGNITUD:")
print(f"   • Pico histórico: {pico_hist:.1f} PM")
print(f"   • Pico proyecto 72 PM: {pico_proyecto:.1f} PM")
print(f"   • Diferencia: {pico_proyecto/pico_hist:.2f}x más alto")

print(f"\n2. TIMING:")
print(f"   • Tiempo de pico (ambos): {t_pico:.2f} meses")
print(f"   • El tiempo NO cambia, solo la magnitud")

print(f"\n3. FORMA DE LA CURVA:")
print(f"   • Misma forma (distribución de Rayleigh)")
print(f"   • Solo escalada verticalmente")
print(f"   • Patrón de crecimiento y decrecimiento idéntico")

print(f"\n4. INTERPRETACIÓN:")
print(f"   • Proyecto más grande requiere más personas simultáneamente")
print(f"   • Misma distribución temporal del esfuerzo")
print(f"   • Pico de actividad en el mismo momento ({t_pico:.1f} meses)")