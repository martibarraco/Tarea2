import pandas as pd

# 1. Leer el CSV completo
df = pd.read_csv('turismo_emisivo.csv.csv', encoding='utf-8', sep=',')

print(f"Total de filas en el dataset: {len(df)}")
print(f"Columnas: {list(df.columns)}")

# 2. Tomar muestra aleatoria equiprobable de 2000 filas
# random_state fija la semilla para reproducibilidad (podés cambiar el número)
muestra = df.sample(n=2000, random_state=42)

print(f"\nMuestra generada: {len(muestra)} filas")
print(muestra.head())

# 3. Guardar la muestra en un nuevo CSV
muestra.to_csv('turismo_emisivo_muestra_2000.csv', index=False, encoding='utf-8')
print("\n✅ Archivo 'turismo_emisivo_muestra_2000.csv' generado correctamente.")