# Punto 1.b - VPN con extensión de 3 meses
inversion_mensual = -1000   # egreso mensual
meses = 15                  # ahora son 12 + 3 = 15 meses
beneficio_final = 18000     # valor presente de flujos que se recibe al final (mes 15)
tasa = 0.01                 # 1% mensual

# Armamos los flujos: -1000 cada mes, y en el último mes sumamos el beneficio
flujos = [inversion_mensual] * meses
flujos[-1] += beneficio_final

# Cálculo del VPN descontando cada flujo al presente
vpn = sum(flujos[t] / ((1 + tasa) ** (t + 1)) for t in range(meses))

# Mostrar resultado
vpn
