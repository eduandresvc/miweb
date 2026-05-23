# =============================================================================
# CARGA Y UNIÓN DE DATASETS DESDE GOOGLE DRIVE
# Entorno: Google Colab  (ejecutar en https://colab.research.google.com)
#
# LIBRERÍAS UTILIZADAS
#   google.colab.drive  → monta tu Google Drive dentro de Colab
#   pathlib.Path        → construye rutas de archivos de forma segura y legible
#   pandas              → lee CSVs, maneja DataFrames y etiquetas de datos
#   os                  → lista archivos del sistema para verificar la carpeta
# =============================================================================

from google.colab import drive   # solo disponible en Google Colab
import os
import pandas as pd
from pathlib import Path

# -----------------------------------------------------------------------------
# PASO 1 · Montar Google Drive
# Colab monta tu Drive en /content/drive; necesitas autorizar el acceso
# la primera vez que ejecutes esta celda.
# -----------------------------------------------------------------------------
drive.mount('/content/drive')

# -----------------------------------------------------------------------------
# PASO 2 · Ruta de la carpeta donde están tus archivos CSV
#
# ▼▼▼ CAMBIA ESTA LÍNEA CON LA RUTA EXACTA DE TU CARPETA EN DRIVE ▼▼▼
# Ejemplo: si la carpeta se llama "Datos" dentro de "Mi unidad":
#   CARPETA = Path('/content/drive/MyDrive/Datos')
# -----------------------------------------------------------------------------
CARPETA = Path('/content/drive/MyDrive/NOMBRE_DE_TU_CARPETA')   # ← EDITAR

# Verificación rápida: muestra los archivos en la carpeta
print("Archivos encontrados en la carpeta:")
for f in os.listdir(CARPETA):
    print(" ", f)

# -----------------------------------------------------------------------------
# PASO 3 · Nombres exactos de los cuatro archivos CSV
#
# ▼▼▼ CAMBIA CADA NOMBRE POR EL NOMBRE REAL DE TU ARCHIVO ▼▼▼
# Ejemplo: si tus archivos se llaman "ventas_2021.csv", "ventas_2022.csv", ...
#   cambia 'nombre_2021.csv' → 'ventas_2021.csv'  y así para cada uno.
# -----------------------------------------------------------------------------
ARCHIVO_2021 = 'nombre_2021.csv'   # ← EDITAR
ARCHIVO_2022 = 'nombre_2022.csv'   # ← EDITAR
ARCHIVO_2023 = 'nombre_2023.csv'   # ← EDITAR
ARCHIVO_2024 = 'nombre_2024.csv'   # ← EDITAR

# -----------------------------------------------------------------------------
# PASO 4 · Leer cada CSV con pandas
#
# pd.read_csv() interpreta automáticamente:
#   - separator=',' (coma) que es el separador por defecto
#   - La primera fila del CSV como nombres de columnas
#
# ETIQUETAS EN PANDAS — qué son y por qué importan
# ─────────────────────────────────────────────────
# En pandas, un DataFrame tiene DOS tipos de etiquetas (labels):
#
#   1. Etiquetas de COLUMNA (column labels / column index)
#      Son los nombres de cada columna: df.columns
#      Ejemplo: ['id', 'fecha', 'ventas', 'región']
#      Se usan para seleccionar datos: df['ventas']  o  df.loc[:, 'ventas']
#
#   2. Etiquetas de FILA / ÍNDICE (row labels / row index)
#      Son los identificadores de cada fila: df.index
#      Por defecto son enteros 0, 1, 2, 3, ...
#      Se usan para seleccionar filas: df.loc[0]  o  df.iloc[5]
#
# Ambos tipos de etiquetas son objetos pd.Index y permiten acceder a datos
# de forma explícita en lugar de por posición numérica.
# -----------------------------------------------------------------------------

# ETIQUETA DE COLUMNA: pandas toma la primera fila del CSV como column labels.
# ETIQUETA DE ÍNDICE:  por defecto 0, 1, 2... (se reinicia por cada archivo).
df_2021 = pd.read_csv(CARPETA / ARCHIVO_2021)
df_2022 = pd.read_csv(CARPETA / ARCHIVO_2022)
df_2023 = pd.read_csv(CARPETA / ARCHIVO_2023)
df_2024 = pd.read_csv(CARPETA / ARCHIVO_2024)

print(f"\nFilas leídas → 2021: {len(df_2021)} | 2022: {len(df_2022)} | "
      f"2023: {len(df_2023)} | 2024: {len(df_2024)}")

# -----------------------------------------------------------------------------
# PASO 5 · Añadir columna identificadora de año (nueva column label)
#
# ETIQUETA DE COLUMNA NUEVA: se crea la etiqueta 'año' asignando un valor
# escalar a df['año']; pandas la propaga a todas las filas del DataFrame.
# Esto permite saber, después de unir todo, de qué año proviene cada fila.
# -----------------------------------------------------------------------------
df_2021['año'] = 2021   # ← column label 'año' con valor constante 2021
df_2022['año'] = 2022
df_2023['año'] = 2023
df_2024['año'] = 2024

# -----------------------------------------------------------------------------
# PASO 6 · Unir los cuatro DataFrames en uno solo con pd.concat()
#
# pd.concat([...], axis=0)  → apila los DataFrames verticalmente (fila a fila)
# ignore_index=True          → recalcula el row index (etiquetas de fila) de
#                              forma continua: 0, 1, 2, ... hasta el final.
#                              Sin esto, las etiquetas de índice de cada
#                              dataset se repetirían, causando duplicados.
# -----------------------------------------------------------------------------
df_total = pd.concat(
    [df_2021, df_2022, df_2023, df_2024],
    axis=0,
    ignore_index=True   # ← reinicia las etiquetas de índice para el df unido
)

print(f"\nDataFrame unido → {len(df_total)} filas × {len(df_total.columns)} columnas")
print(f"Columnas: {list(df_total.columns)}")
print(f"Distribución por año:\n{df_total['año'].value_counts().sort_index()}")

# -----------------------------------------------------------------------------
# PASO 7 · Vista rápida del DataFrame unido
# -----------------------------------------------------------------------------
df_total.head(10)

# -----------------------------------------------------------------------------
# PASO 8 · Guardar cada DataFrame individual y el unido en Drive
#
# index=False evita que pandas escriba la columna de etiquetas de índice
# (los números 0, 1, 2...) como una columna extra en el CSV guardado.
# -----------------------------------------------------------------------------
df_2021.to_csv(CARPETA / 'df_2021_limpio.csv', index=False)
df_2022.to_csv(CARPETA / 'df_2022_limpio.csv', index=False)
df_2023.to_csv(CARPETA / 'df_2023_limpio.csv', index=False)
df_2024.to_csv(CARPETA / 'df_2024_limpio.csv', index=False)
df_total.to_csv(CARPETA / 'df_total_2021_2024.csv', index=False)

print("\nArchivos guardados en Drive:")
print("  df_2021_limpio.csv")
print("  df_2022_limpio.csv")
print("  df_2023_limpio.csv")
print("  df_2024_limpio.csv")
print("  df_total_2021_2024.csv  ← todos los años unidos")
