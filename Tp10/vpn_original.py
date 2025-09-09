# Datos del proyecto
tasa = 0.01
costo_mensual = 1000
pago_original = 14000
meses_original = 12

# 1️⃣ Calcular VPN base (12 meses, pago al mes 12)
pv_inv_12 = sum(costo_mensual / ((1+tasa)**t) for t in range(1, meses_original+1))
vpn_original = -pv_inv_12 + pago_original / ((1+tasa)**meses_original)

# 2️⃣ Inciso a: pago al mes 14
mes_pago = 14
pago_14 = (vpn_original + pv_inv_12) * ((1+tasa)**mes_pago)
print("Pago neutro al mes 14:", round(pago_14, 2))
