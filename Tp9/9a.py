#*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=
#* EffortModel
#* Programa para procesar modelos lineales mediante correlación por cuadrados mínimos
#* 
#* UADER - FCyT
#* Ingeniería de Software II
#*
#* Dr. Pedro E. Colla
#* copyright (c) 2023,2024
#*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=
import numpy as np
import pandas as pd
import argparse
import statsmodels.api as sm
import sys
import os
import matplotlib.pyplot as plt
#*------------------------------------------------------------------------------------------------
#* Almacena dataset histórico (nuevos datos)
#*------------------------------------------------------------------------------------------------
data = {
    'LOC': [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000],
    'Esfuerzo': [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
}

#*------------------------------------------------------------------------------------------------
#* Inicialización del programa
#*------------------------------------------------------------------------------------------------
version="7.0"
linear=False
exponential=False
os.system('clear')
#*------------------------------------------------------------------------------------------------
#* Procesa argumentos
#*------------------------------------------------------------------------------------------------
# Construct the argument parser
ap = argparse.ArgumentParser()

# Add the arguments to the parser
ap.add_argument("-v", "--version",required=False,help="version",action="store_true")
ap.add_argument("-x", "--exponential", required=False,help="Exponential model",action="store_true")
ap.add_argument("-l", "--linear", required=False,help="Linear model",action="store_true")
args = vars(ap.parse_args())

if args['version'] == True:
   print("Program %s version %s" % (sys.argv[0],version))
   sys.exit(0)

if args['linear'] == True:
   print("Program %s version %s" % (sys.argv[0],version))
   print("Linear correlation model selected")
   linear=True

if args['exponential'] == True:
   print("Program %s version %s" % (sys.argv[0],version))
   print("Exponential correlation model selected")
   exponential=True

if linear==False and exponential==False:
   print("Program %s version %s" % (sys.argv[0],version))
   print("Debe indicar modelo lineal (-l) o exponencial (-x) o ambos")

#*-----------------------------------------------------------------------------------------------
#* Definir dataset y procesar correlación entre LOC (complejidad) y Esfuerzo (PM)
#*-----------------------------------------------------------------------------------------------
df = pd.DataFrame(data)
correlation = df['LOC'].corr(df['Esfuerzo'])

# Variables para almacenar resultados
linear_r2 = 0
exponential_r2 = 0
best_model = ""

#*------------------------------------------------------------------------------------------------
#* Procesa modelo lineal, usa numpy polyfit()
#*------------------------------------------------------------------------------------------------

if linear==True:

   a, b = np.polyfit(df['LOC'], df['Esfuerzo'], 1)
   R = np.corrcoef(df['LOC'], df['Esfuerzo'])
   R2=R*R
   r_value=R2[0][1]
   linear_r2 = r_value

   print("Modelo lineal: E = %.6f + %.6f * LOC" % (b, a))
   print("R-squared = %.4f (lineal)" % (r_value))

   lbl=("Modelo lineal (R²=%.4f)" % (r_value))
   plt.plot(df['LOC'], a*df['LOC']+b, label=lbl, color='red')

#*------------------------------------------------------------------------------------------------
#* procesa modelo exponencial utiliza OLS fit()
#*------------------------------------------------------------------------------------------------
if exponential==True:
   df['logEsfuerzo']=np.log(df['Esfuerzo'])
   df['logLOC']=np.log(df['LOC'])

   X = df['logLOC']
   Y = df['logEsfuerzo']
   X = sm.add_constant(X)  # Añadir una constante para el intercepto

   mx = sm.OLS(Y, X).fit()
   print(mx.summary())

   k=np.exp(mx.params['const'])
   b=mx.params['logLOC']
   exponential_r2 = mx.rsquared

   print("Modelo exponencial: E = %.6f * LOC^%.6f" % (k, b))
   print("R-squared = %.4f (exponencial)" % (mx.rsquared))

   lbl=("Modelo exponencial (R²=%.4f)" % (mx.rsquared))
   plt.plot(df['LOC'], k*(df['LOC']**b), label=lbl, color='green')

#*------------------------------------------------------------------------------------------------
#* Determina el mejor modelo basado en R²
#*------------------------------------------------------------------------------------------------
if linear and exponential:
    if linear_r2 > exponential_r2:
        best_model = "LINEAL"
        print("\nCONCLUSIÓN: El modelo LINEAL es mejor (R² = %.4f vs R² = %.4f)" % (linear_r2, exponential_r2))
    else:
        best_model = "EXPONENCIAL"
        print("\nCONCLUSIÓN: El modelo EXPONENCIAL es mejor (R² = %.4f vs R² = %.4f)" % (exponential_r2, linear_r2))
elif linear:
    best_model = "LINEAL"
    print("\nSolo se evaluó el modelo lineal (R² = %.4f)" % linear_r2)
elif exponential:
    best_model = "EXPONENCIAL"
    print("\nSolo se evaluó el modelo exponencial (R² = %.4f)" % exponential_r2)

#*------------------------------------------------------------------------------------------------
#* Hace plot del dataset histórico
#*------------------------------------------------------------------------------------------------

plt.scatter(df['LOC'], df['Esfuerzo'], label='Datos históricos', color='blue')
plt.xlabel('Complejidad [LOC]')
plt.ylabel('Esfuerzo (persona-mes)')
plt.title('Modelos de Regresión para Esfuerzo de Desarrollo\nMejor modelo: ' + best_model)
plt.legend()
plt.grid(True)
plt.show()