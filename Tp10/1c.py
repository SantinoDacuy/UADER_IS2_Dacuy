# Datos comunes
tasa = 0.01  # 1% mensual
inversion_mensual = 1000
beneficio_final = 18000

def calcular_vpn_y_pv_inv(mesesh):
    n = mesesh
    # VPN: flujos (egresos mensuales) y el beneficio al final
    vpn = sum((-inversion_mensual) / ((1 + tasa) ** t) for t in range(1, n + 1)) \
          + beneficio_final / ((1 + tasa) ** n)
    # PV de la inversión (valor presente absoluto de los egresos)
    pv_inversion = sum(inversion_mensual / ((1 + tasa) ** t) for t in range(1, n + 1))
    # Rentabilidad = VPN / PV_inversion
    rentabilidad = vpn / pv_inversion
    return vpn, pv_inversion, rentabilidad

# Caso A: 12 meses
vpn_12, pv_inv_12, rent_12 = calcular_vpn_y_pv_inv(12)

# Caso B: 15 meses (12 + 3)
vpn_15, pv_inv_15, rent_15 = calcular_vpn_y_pv_inv(15)

# Mostrar resultados con formato
print("Caso 12 meses:")
print("VPN = {:.2f}".format(vpn_12))
print("PV inversión = {:.2f}".format(pv_inv_12))
print("Rentabilidad = {:.4f} -> {:.2%}".format(rent_12, rent_12))
print()
print("Caso 15 meses:")
print("VPN = {:.2f}".format(vpn_15))
print("PV inversión = {:.2f}".format(pv_inv_15))
print("Rentabilidad = {:.4f} -> {:.2%}".format(rent_15, rent_15))
