# 2b.py — Ejercicio 2 inciso b
# Proyecto entregado al mes 6, pago al mes 12

# Datos generales
tasa = 0.01
costo_mensual = 1000
pago_original = 14000
meses_original = 12

# VPN base del plan original
pv_inv_12 = sum(costo_mensual / ((1 + tasa) ** t) for t in range(1, meses_original + 1))
vpn_original = -pv_inv_12 + pago_original / ((1 + tasa) ** meses_original)

# Inciso b: costos 6 meses, pago en mes 12
meses_costo = 6
mes_pago = 12
pv_inv_6 = sum(costo_mensual / ((1 + tasa) ** t) for t in range(1, meses_costo + 1))
pago_12_adelantado = (vpn_original + pv_inv_6) * ((1 + tasa) ** mes_pago)

# Mostrar resultados
print("Ejercicio 2 — Inciso b")
print("----------------------")
print(f"VPN base (12 meses) = {vpn_original:.2f}")
print(f"Pago neutro al mes 12 si se entrega en mes 6 = {pago_12_adelantado:.2f}")
