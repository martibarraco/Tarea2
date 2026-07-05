import pandas as pd
import numpy as np
from scipy.stats import norm,ttest_rel,chi2_contingency
from sklearn.linear_model import LinearRegression

ARCHIVO_CSV = "turismo_emisivo_muestra_2000.csv"

def Ejercicio_1():
    print("========== Ejercicio 1 ==========\n")
    # 1. Leer el CSV completo
    df = pd.read_csv(ARCHIVO_CSV, encoding='utf-8', sep=',')

    print(f"Total de filas en el dataset: {len(df)}")
    print(f"Columnas: {list(df.columns)}")

    # 2. Tomar muestra aleatoria equiprobable de 2000 filas
    # random_state fija la semilla para reproducibilidad 
    muestra = df.sample(n=2000, random_state=42)

    print(f"\nMuestra generada: {len(muestra)} filas")
    print(muestra.head())

    # 3. Guardar la muestra en un nuevo CSV
    muestra.to_csv('turismo_emisivo_muestra_2000.csv', index=False, encoding='utf-8')
    print("\n Archivo 'turismo_emisivo_muestra_2000.csv' generado correctamente.")



def Ejercicio_2_7():
    print("========== Ejercicio 2.7 ==========\n")
    df = pd.read_csv(ARCHIVO_CSV)

    variables_gasto = [
        "GastoTotal",
        "GastoAlojamiento",
        "GastoAlimentacion",
        "GastoTransporteInternac",
        "GastoCultural",
        "GastoTours",
        "GastoCompras",
        "GastoResto"
    ]

    Z = 1.96

    resultados = []

    for variable in variables_gasto:

        datos = df[variable].dropna()

        n = len(datos)
        media = datos.mean()
        desvio = datos.std(ddof=1)

        error = Z * desvio / np.sqrt(n)

        li = media - error
        ls = media + error

        resultados.append([
            variable,
            round(media,2),
            round(desvio,2),
            round(li,2),
            round(ls,2)
        ])

    tabla = pd.DataFrame(
        resultados,
        columns=[
            "Variable",
            "Media",
            "Desvío",
            "Límite inferior",
            "Límite superior"
        ]
    )
   
    print(tabla)

def Ejercicio_3_1():
    df = pd.read_csv(ARCHIVO_CSV)

    # Datos
    datos = df["GastoAlojamiento"].dropna()

    # Hipótesis
    mu0 = 350          # Valor propuesto
    alpha = 0.05

    # Estadísticos muestrales
    n = len(datos)
    media = datos.mean()
    desvio = datos.std(ddof=1)

    # Estadístico Z
    z = (media - mu0) / (desvio / np.sqrt(n))

    # p-valor (cola izquierda)
    p_valor = norm.cdf(z)

    print("========== Ejercicio 3.1 ==========\n")

    print(f"Tamaño de muestra: {n}")
    print(f"Media muestral: {media:.2f}")
    print(f"Desvío estándar: {desvio:.2f}\n")

    print(f"Estadístico Z = {z:.4f}")
    print(f"p-valor = {p_valor:.4f}\n")

    if p_valor < alpha:
        print("Decisión: Se rechaza H0.")
        print("Conclusión: Existe evidencia suficiente para afirmar que")
        print("el gasto promedio en alojamiento es menor a 350 USD.")
    else:
        print("Decisión: No se rechaza H0.")
        print("Conclusión: No existe evidencia suficiente para afirmar")
        print("que el gasto promedio en alojamiento es menor a 350 USD.")

def Ejercicio_3_3():
    print("========== Ejercicio 3.3 ==========\n")
    # Leer la muestra
    df = pd.read_csv(ARCHIVO_CSV)

    # Seleccionar ambas variables
    alimentacion = df["GastoAlimentacion"]
    compras = df["GastoCompras"]

    # Test t para muestras relacionadas
    t, p_bilateral = ttest_rel(alimentacion, compras)

    # Como la hipótesis es unilateral (>)
    if t > 0:
        p = p_bilateral / 2
    else:
        p = 1 - p_bilateral / 2

    print(f"Tamaño de muestra: {len(df)}")
    print(f"Media GastoAlimentacion: {alimentacion.mean():.2f}")
    print(f"Media GastoCompras:      {compras.mean():.2f}\n")

    print(f"Estadístico t = {t:.4f}")
    print(f"p-valor = {p:.4f}\n")

    alpha = 0.05

    if p < alpha:
        print("Decisión: Se rechaza H0.")
        print("Conclusión: Existe evidencia suficiente para afirmar")
        print("que el gasto promedio en alimentación es mayor")
        print("que el gasto promedio en compras.")
    else:
        print("Decisión: No se rechaza H0.")
        print("Conclusión: No existe evidencia suficiente para afirmar")
        print("que el gasto promedio en alimentación es mayor")
        print("que el gasto promedio en compras.")

def Ejercicio_3_3():

    # Leer la muestra
    df = pd.read_csv(ARCHIVO_CSV)

    # Tabla de contingencia
    tabla = pd.crosstab(df["Estadia"], df["Lugar Salida"])

    # Test Chi-Cuadrado
    chi2, p, gl, esperadas = chi2_contingency(tabla)

    print("========== Ejercicio 3.3 ==========\n")

    print("Tabla de contingencia:\n")
    print(tabla)

    print("\nResultados del test:\n")

    print(f"Estadístico χ² = {chi2:.4f}")
    print(f"Grados de libertad = {gl}")
    print(f"p-valor = {p:.4e}\n")

    alpha = 0.05

    if p < alpha:
        print("Decisión: Se rechaza H0.")
        print("Conclusión: Existe evidencia estadísticamente significativa")
        print("para afirmar que las variables Estadía y LugarSalida")
        print("no son independientes (existe asociación).")
    else:
        print("Decisión: No se rechaza H0.")
        print("Conclusión: No existe evidencia suficiente para afirmar")
        print("que exista asociación entre las variables.")

def Ejercicio_3_4():

    df = pd.read_csv(ARCHIVO_CSV)

    # Variable independiente
    X = df[["Gente"]]

    # Variable dependiente
    y = df["GastoTotal"]

    # Modelo
    modelo = LinearRegression()
    modelo.fit(X, y)

    pendiente = modelo.coef_[0]
    ordenada = modelo.intercept_
    r2 = modelo.score(X, y)

    print("========== Ejercicio 3.4 ==========\n")

    print(f"Ordenada al origen = {ordenada:.2f}")
    print(f"Pendiente = {pendiente:.2f}")
    print(f"Coeficiente de determinación (R²) = {r2:.4f}\n")


# EJECUCIÓN

if __name__ == "__main__":

    Ejercicio_1()
    Ejercicio_2_7()
    Ejercicio_3_1()
    Ejercicio_3_3()
    Ejercicio_3_3()
    Ejercicio_3_4()