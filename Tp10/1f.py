# Cálculo del c_max para que VPN(15 meses, c) == VPN(12 meses, 1000)
i = 0.01                     # tasa mensual
inversion_original = 1000
beneficio_final = 18000

def pv_factor(n, i=0.01):
    return sum(1/((1+i)**t) for t in range(1, n+1))

# VPN original (12 meses, 1000 por mes)
pv_fact_12 = pv_factor(12, i)
vpn_12 = -inversion_original * pv_fact_12 + beneficio_final / ((1+i)**12)

# Factor de descuento acumulado para 15 meses
pv_fact_15 = pv_factor(15, i)

# Calcular c_max
c_max = (beneficio_final / ((1+i)**15) - vpn_12) / pv_fact_15

# Mostrar resultados
print("VPN original (12 meses) = {:.2f}".format(vpn_12))
print("Factor PV sum t=1..15 = {:.6f}".format(pv_fact_15))
print("c_max = {:.2f} (valor mensual máximo aceptable)".format(c_max))
