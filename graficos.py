import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

ARCHIVO_CSV = "turismo_emisivo_muestra_2000.csv"

# Crear carpeta donde se guardarán los gráficos
os.makedirs("graficos", exist_ok=True)

# Leer datos
df = pd.read_csv(ARCHIVO_CSV)

# GRAFICOS Ejercicio 2.3 
# FUNCIÓN: GRÁFICO DE BARRAS

def grafico_barras_destino():

    # Frecuencias
    frecuencias = df["Destino"].value_counts()
    porcentajes = frecuencias / frecuencias.sum() * 100

    colores = [
        "#4285F4",
        "#0F9D58",
        "#DB4437",
        "#8E63CE",
        "#F4B400",
        "#9E9E9E",
        "#F06292",
        "#26C6DA",
        "#AB47BC",
        "#8D6E63",
        "#5C6BC0",
        "#66BB6A"
    ]

    fig, ax = plt.subplots(figsize=(12,6))

    bars = ax.bar(
        frecuencias.index,
        frecuencias.values,
        color=colores[:len(frecuencias)]
    )

    ax.set_xlabel("")
    ax.set_ylabel("Frecuencia")

    plt.xticks(rotation=35, ha="right")

    labels = [
        f"{pais} {porcentaje:.2f}%"
        for pais, porcentaje in zip(frecuencias.index, porcentajes)
    ]

    ax.legend(
        bars,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.22),
        ncol=5,
        fontsize=8,
        frameon=False
    )

    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout()

    plt.savefig(
        "graficos/barras_destino.png",
        dpi=600,
        bbox_inches="tight"
    )

    plt.close()

    print("Gráfico de barras generado.")


# FUNCIÓN: GRÁFICO CIRCULAR

def grafico_circular_destino():

    # Frecuencias
    frecuencias = df["Destino"].value_counts()

    # Top 5 + Otros
    top5 = frecuencias.iloc[:5]
    otros = frecuencias.iloc[5:].sum()

    frecuencias_final = top5.copy()
    frecuencias_final["Otros"] = otros

    colores = [
        "#4285F4",
        "#0F9D58",
        "#DB4437",
        "#8E63CE",
        "#F4B400",
        "#9E9E9E"
    ]

    fig, ax = plt.subplots(figsize=(9, 7))

    wedges, _ = ax.pie(
        frecuencias_final,
        colors=colores,
        startangle=90,
        counterclock=False,
        wedgeprops=dict(edgecolor="white")
    )

    ax.set_title(
        "Distribución porcentual por destino",
        fontsize=14,
        weight="bold",
        pad=20
    )

    # Leyenda debajo del gráfico
    etiquetas = [
        f"{destino} ({valor / frecuencias_final.sum() * 100:.2f}%)"
        for destino, valor in frecuencias_final.items()
    ]

    ax.legend(
        wedges,
        etiquetas,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.05),
        ncol=3,
        frameon=False,
        fontsize=10
    )

    plt.tight_layout()

    plt.savefig(
        "graficos/circular_destino.png",
        dpi=600,
        bbox_inches="tight"
    )

    plt.close()

    print("Gráfico circular generado.")



    # GRAFICOS Ejercicio 2.5 

def histograma_gasto():

    gastos = df["GastoTotal"]
    # Regla de Sturges
    k = int(round(1 + 3.322 * np.log10(len(gastos))))
    # Límites de los intervalos (1500 USD)
    bins = np.arange(0, 18001, 1500)
    # Estadísticos
    media = gastos.mean()
    mediana = gastos.median()
    asimetria = gastos.skew()
    fig, ax = plt.subplots(figsize=(12,6))
    ax.hist(
        gastos,
        bins=bins,
        color="#4285F4",
        edgecolor="black",
        alpha=0.8
    )
   
    ax.set_xlabel("GastoTotal (USD)")
    ax.set_ylabel("Frecuencia")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    # Mostrar los intervalos en el eje X
    etiquetas = [f"{bins[i]}-{bins[i+1]}" for i in range(len(bins)-1)]
    ax.set_xticks([(bins[i] + bins[i+1]) / 2 for i in range(len(bins)-1)])
    ax.set_xticklabels(etiquetas, rotation=30, ha="right", fontsize=8)
    # Mostrar estadísticas debajo del gráfico
    plt.figtext(
        0.15,
        -0.05,
        f"Media: ${media:,.0f}",
        fontsize=11,
        weight="bold"
    )
    plt.figtext(
        0.42,
        -0.05,
        f"Mediana: ${mediana:,.0f}",
        fontsize=11,
        weight="bold"
    )
    plt.figtext(
        0.70,
        -0.05,
        f"Coef. Asimetría: {asimetria:.2f}",
        fontsize=11,
        weight="bold"
    )
    plt.tight_layout()
    plt.savefig(
        "graficos/histograma_gasto.png",
        dpi=600,
        bbox_inches="tight"
    )
    plt.close()
    print("Histograma generado.")


    # GRAFICOS Ejercicio 2.6
def diagrama_cajas_gasto():

    gastos = df["GastoTotal"]

    # Cálculo de estadísticos
    q1 = gastos.quantile(0.25)
    mediana = gastos.median()
    q3 = gastos.quantile(0.75)
    ric = q3 - q1

    # Crear gráfico
    fig, ax = plt.subplots(figsize=(8, 6))

    ax.boxplot(
        gastos,
        vert=True,
        patch_artist=False,
        showfliers=True
    )

    ax.set_ylabel("Gasto Total (USD)")

    ax.grid(axis="y", linestyle="--", alpha=0.4)

    plt.tight_layout()

    # Guardar imagen
    plt.savefig(
        "graficos/diagrama_cajas_gasto.png",
        dpi=600,
        bbox_inches="tight"
    )

    plt.close()

    # Mostrar estadísticas
    print("\n===== Estadísticos del diagrama de cajas =====")
    print(f"Primer cuartil (Q1): {q1:.2f}")
    print(f"Mediana: {mediana:.2f}")
    print(f"Tercer cuartil (Q3): {q3:.2f}")
    print(f"Rango intercuartílico (RIC): {ric:.2f}")
    print(" ")


    # GRAFICOS Ejercicio 2.7
def diagrama_dispersion_gasto():

    fig, ax = plt.subplots(figsize=(8,6))

    ax.scatter(
        df["Gente"],
        df["GastoTotal"],
        color="#4F81BD",
        alpha=0.7,
        s=30
    )

    ax.set_xlabel("Gente")
    ax.set_ylabel("GastoTotal (USD)")

    ax.grid(True, linestyle="--", alpha=0.4)

    plt.tight_layout()

    plt.savefig(
        "graficos/dispersion_gente_gasto.png",
        dpi=600,
        bbox_inches="tight"
    )

    plt.close()

    print("Diagrama de dispersión generado.")

def calculo():
    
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

# EJECUCIÓN

if __name__ == "__main__":

    grafico_barras_destino()
    grafico_circular_destino()
    histograma_gasto()
    diagrama_cajas_gasto()
    diagrama_dispersion_gasto()
    calculo()

    print("\nTodos los gráficos fueron generados correctamente.")