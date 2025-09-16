# Este archivo limpia y transforma los datos
# import
import pandas as pd

# Importar el dataset previamente cargado
df = pd.read_csv("movies.csv")

# Eliminar filas sin rating
df = df.dropna(subset=["Rating"])

# Crear columna con décadas
df["Decade"] = (df["Year"] // 10) * 10

# Normalizar géneros (tomar solo el primero si hay varios)
df["Genre"] = df["Genre"].str.split(",").str[0]

print(df)
