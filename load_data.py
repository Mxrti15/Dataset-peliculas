# Este archivo se encarga de cargar y mostrar el dataset

# import
import pandas as pd

# Leer archivo CSV
df = pd.read_csv("movies.csv")  # Nuestro CSV de ejemplo

print("Primeras filas del dataset:")
print(df.head())

# print("\nInformación general del dataset:")
# print(df.info())

print("Todas las filas del dataset:")
pd.set_option("display.max_rows", None)  # Muestra todas las filas
print(df)



