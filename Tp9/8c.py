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

# --- PARÁMETRO CUÁDRUPLE ---
a_cuadruple = 4 * a_est
K_proyecto = 180  # Usamos un proyecto ejemplo

print("EFECTO DEL PARÁMETRO 'a' CUÁDRUPLE")
print("="*35)
print(f"Parámetro 'a' original: {a_est:.4f}")
print(f"Parámetro 'a' cuádruple: {a_cuadruple:.4f}")
print(f"Proyecto ejemplo: {K_proyecto} PM")

# Calcular tiempos de pico
t_pico_original = 1/np.sqrt(2*a_est)
t_pico_cuadruple = 1/np.sqrt(2*a_cuadruple)

print(f"\nTiempo de pico original: {t_pico_original:.2f} meses")
print(f"Tiempo de pico cuádruple: {t_pico_cuadruple:.2f} meses")
print(f"Reducción del tiempo: {t_pico_original/t_pico_cuadruple:.2f}x más rápido")

# --- Graficar comparación ---
t_fit = np.linspace(0.1, 8, 300)

plt.figure(figsize=(12, 8))

# Gráfico 1: Esfuerzo instantáneo
plt.subplot(2, 1, 1)

plt.scatter(t_data, E_data, s=80, label="Datos históricos", color="blue", 
           zorder=5, edgecolors='darkblue')

plt.plot(t_fit, esfuerzo_instantaneo(t_fit, a_est, K_proyecto), 
         label=f"a original ({a_est:.4f})", color="green", linewidth=3)

plt.plot(t_fit, esfuerzo_instantaneo(t_fit, a_cuadruple, K_proyecto), 
         label=f"a cuádruple ({a_cuadruple:.4f})", color="red", linewidth=3)

# Marcar tiempos de pico
plt.axvline(x=t_pico_original, color='green', linestyle=':', alpha=0.7, 
           label=f'Pico original ({t_pico_original:.1f} meses)')
plt.axvline(x=t_pico_cuadruple, color='red', linestyle=':', alpha=0.7, 
           label=f'Pico cuádruple ({t_pico_cuadruple:.1f} meses)')

plt.xlabel("Tiempo (meses)")
plt.ylabel("Esfuerzo instantáneo (PM)")
plt.title("Efecto del parámetro 'a' cuádruple - Esfuerzo Instantáneo")
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 6)

# Gráfico 2: Esfuerzo acumulado
plt.subplot(2, 1, 2)

plt.plot(t_fit, esfuerzo_acumulado(t_fit, a_est, K_proyecto), 
         label=f"a original ({a_est:.4f})", color="green", linewidth=3)

plt.plot(t_fit, esfuerzo_acumulado(t_fit, a_cuadruple, K_proyecto), 
         label=f"a cuádruple ({a_cuadruple:.4f})", color="red", linewidth=3)

plt.axhline(y=K_proyecto, color='black', linestyle='--', alpha=0.5, 
           label=f'Esfuerzo total = {K_proyecto} PM')

plt.xlabel("Tiempo (meses)")
plt.ylabel("Esfuerzo acumulado (PM)")
plt.title("Efecto del parámetro 'a' cuádruple - Esfuerzo Acumulado")
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 6)

plt.tight_layout()
plt.show()

# --- Análisis de efectos ---
print("\nEFECTOS OBSERVABLES:")
print("="*20)

# Calcular picos
pico_original = max(esfuerzo_instantaneo(t_fit, a_est, K_proyecto))
pico_cuadruple = max(esfuerzo_instantaneo(t_fit, a_cuadruple, K_proyecto))

print(f"1. TIEMPO DE DESARROLLO:")
print(f"   • Se acelera {t_pico_original/t_pico_cuadruple:.1f}x")
print(f"   • Pico de actividad mucho más temprano")

print(f"2. INTENSIDAD DEL ESFUERZO:")
print(f"   • Pico original: {pico_original:.1f} PM")
print(f"   • Pico cuádruple: {pico_cuadruple:.1f} PM")
print(f"   • Incremento: {pico_cuadruple/pico_original:.1f}x más alto")

print(f"3. FORMA DE LA CURVA:")
print(f"   • Mucho más angosta y puntiaguda")
print(f"   • Concentra el esfuerzo en menos tiempo")

print(f"\n4. ZONA IMPOSIBLE:")
print(f"   • Pico de {pico_cuadruple:.0f} PM significa {pico_cuadruple:.0f} personas trabajando simultáneamente")
print(f"   • Para proyectos pequeños esto puede ser IMPOSIBLE:")
print(f"     - No hay suficientes tareas independientes")
print(f"     - Costos de comunicación se vuelven prohibitivos")
print(f"     - Ley de Brooks: 'Adding people to a late project makes it later'")

print(f"\n5. INTERPRETACIÓN PRÁCTICA:")
if pico_cuadruple > 50:
    print(f"     ZONA IMPOSIBLE: {pico_cuadruple:.0f} personas simultáneas es irealista")
    print(f"     Indica planificación agresiva poco factible")
else:
    print(f"     Factible: {pico_cuadruple:.0f} personas simultáneas es manejable")

print(f"\n6. RIESGOS:")
print(f"   • Sobrecarga de comunicación")
print(f"   • Dificultad de coordinación")
print(f"   • Posible degradación de calidad")
print(f"   • El proyecto podría tardar MÁS, no menos")