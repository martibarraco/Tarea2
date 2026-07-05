# Análisis Estadístico con Python

Este proyecto contiene los programas desarrollados en **Python** para resolver los ejercicios de la Tarea de Probabilidad y Estadística Aplicada.

Los scripts realizan automáticamente los cálculos estadísticos solicitados y generan los gráficos utilizados en el informe.

---

## Requisitos

Antes de ejecutar el proyecto es necesario tener instalado:

- Python 3.10 o superior
- pip (administrador de paquetes de Python)

Para comprobar la instalación:

```bash
python --version
pip --version
```

---

## Instalación

Se recomienda crear un entorno virtual.

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows

```cmd
python -m venv .venv
.venv\Scripts\activate
```

---

## Instalación de dependencias

Instalar las bibliotecas necesarias ejecutando:

```bash
pip install pandas numpy matplotlib scipy scikit-learn
```

Las bibliotecas utilizadas son:

pandas: Lectura y manipulación de datos 
numpy: Operaciones matemáticas y numéricas 
matplotlib: Generación de gráficos 
scipy: Tests estadísticos (t de Student, Chi-Cuadrado, etc.) 
scikit-learn: Modelo de regresión lineal 

---

## Archivos necesarios

El script debe ejecutarse en la misma carpeta donde se encuentra el archivo turismo_emisivo_muestra_2000.csv

---

## Ejecución

Para ejecutar todos los cálculos 

```bash
python Calculos.py
```

y generar los gráficos:

```bash
python3 graficos.py
```

---

## Salida

Durante la ejecución se mostrarán en consola los resultados de los distintos ejercicios, incluyendo:

- Intervalos de confianza.
- Test de hipótesis.
- Test Chi-Cuadrado.
- Regresión lineal simple.
- Estadísticos descriptivos.

En caso de ejecutar graficos.py, se generará automáticamente la carpeta:

```
graficos/
```

que contendrá las imágenes correspondientes a:

- Gráfico de barras.
- Gráfico circular.
- Histograma.
- Diagrama de cajas.
- Diagrama de dispersión.

---

## Estructura del proyecto

```
Proyecto/
│
├── graficos.py
├── Calculos.py
├── turismo_emisivo.csv.csv
├── turismo_emisivo_muestra_2000.csv
├── graficos/
│   ├── barras_destino.png
│   ├── circular_destino.png
│   ├── histograma_gasto.png
│   ├── boxplot_gasto.png
│   └── dispersion_gente_gasto.png
│
└── README.md
```

---

## Notas

- Todos los cálculos estadísticos y gráficos incluidos en el informe fueron obtenidos mediante programas desarrollados en Python.
- Los resultados impresos por el programa coinciden con los utilizados en el documento entregado.
- Para garantizar la reproducibilidad del muestreo aleatorio se utilizó una semilla fija (`random_state = 42`).