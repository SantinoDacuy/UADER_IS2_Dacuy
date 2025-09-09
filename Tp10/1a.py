# Datos iniciales
inversion_mensual = -1000  # negativo porque es un egreso
meses = 12
beneficio_final = 18000
tasa = 0.01

# Cálculo de los flujos de inversión
flujos = [inversion_mensual] * meses
flujos[-1] += beneficio_final  # en el mes 12 sumamos el beneficio

# Cálculo del VPN
vpn = sum(flujos[t] / ((1 + tasa) ** (t + 1)) for t in range(meses))
vpn
