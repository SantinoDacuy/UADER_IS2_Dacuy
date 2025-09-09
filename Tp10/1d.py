import pandas as pd

# Datos comunes
tasa = 0.01  # 1% mensual
inversion_mensual = 1000
beneficio_final = 18000

def calcular_vpn_y_pv_inv(meses):
    # VPN: egresos mensuales + ingreso final
    vpn = sum((-inversion_mensual) / ((1 + tasa) ** t) for t in range(1, meses + 1)) \
          + beneficio_final / ((1 + tasa) ** meses)
    # PV inversión (los egresos descontados)
    pv_inversion = sum(inversion_mensual / ((1 + tasa) ** t) for t in range(1, meses + 1))
    rentabilidad = vpn / pv_inversion
    return vpn, pv_inversion, rentabilidad

# Calcular para los 3 casos
resultados = {}
for meses in [12, 15, 18]:
    vpn, pv_inv, rent = calcular_vpn_y_pv_inv(meses)
    resultados[f"{meses} meses"] = {
        "VPN": round(vpn, 2),
        "PV inversión": round(pv_inv, 2),
        "Rentabilidad": f"{rent:.2%}"
    }

# Mostrar tabla comparativa
df = pd.DataFrame(resultados).T
df
