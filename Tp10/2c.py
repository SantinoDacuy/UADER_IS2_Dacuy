# 2c.py — Ejercicio 2 inciso c
# Proyecto entregado al mes 6, pago al mes 6

# Datos generales
tasa = 0.01
costo_mensual = 1000
pago_original = 14000
meses_original = 12

# VPN base del plan original
pv_inv_12 = sum(costo_mensual / ((1 + tasa) ** t) for t in range(1, meses_original + 1))
vpn_original = -pv_inv_12 + pago_original / ((1 + tasa) ** meses_original)

# Inciso c: costos 6 meses, pago en mes 6
meses_costo = 6
mes_pago = 6
pv_inv_6 = sum(costo_mensual / ((1 + tasa) ** t) for t in range(1, meses_costo + 1))
pago_6 = (vpn_original + pv_inv_6) * ((1 + tasa) ** mes_pago)

# Mostrar resultados
print("Ejercicio 2 — Inciso c")
print("----------------------")
print(f"VPN base (12 meses) = {vpn_original:.2f}")
print(f"Pago neutro al mes 6 si se entrega en mes 6 = {pago_6:.2f}")
