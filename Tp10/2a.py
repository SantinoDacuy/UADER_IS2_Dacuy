# 2a.py — Ejercicio 2 inciso a
# Cálculo del pago neutro al mes 14 (2 meses después de la entrega)

# Datos del proyecto
tasa = 0.01                  # Tasa efectiva mensual
costo_mensual = 1000         # Costo del staff mensual
pago_original = 14000         # Pago acordado al mes 12
meses_original = 12           # Plazo original del proyecto

# 1️⃣ Calcular VPN base (VPN del plan original)
pv_inv_12 = sum(costo_mensual / ((1 + tasa) ** t) for t in range(1, meses_original + 1))
vpn_original = -pv_inv_12 + pago_original / ((1 + tasa) ** meses_original)

# 2️⃣ Inciso a: pago diferido al mes 14
mes_pago = 14
pago_14 = (vpn_original + pv_inv_12) * ((1 + tasa) ** mes_pago)

# Mostrar resultado
print("Ejercicio 2 — Inciso a")
print("----------------------")
print(f"VPN base (12 meses) = {vpn_original:.2f}")
print(f"Pago neutro al mes 14 = {pago_14:.2f}")
