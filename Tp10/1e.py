# Datos
tasa = 0.01  # 1% mensual
inversion_mensual = 1000
extra_gerencia = inversion_mensual * 0.05  # 5% adicional
inversion_mensual_con_gestion = inversion_mensual + extra_gerencia
beneficio_final = 18000
meses = 12

# Cálculo del VPN con gestión profesional
vpn_gestion = sum((-inversion_mensual_con_gestion) / ((1 + tasa) ** t) for t in range(1, meses + 1)) \
              + beneficio_final / ((1 + tasa) ** meses)

# PV inversión con gestión
pv_inv_gestion = sum(inversion_mensual_con_gestion / ((1 + tasa) ** t) for t in range(1, meses + 1))

# Rentabilidad
rent_gestion = vpn_gestion / pv_inv_gestion

print("Con gestión profesional:")
print("VPN = {:.2f}".format(vpn_gestion))
print("PV inversión = {:.2f}".format(pv_inv_gestion))
print("Rentabilidad = {:.2%}".format(rent_gestion))
