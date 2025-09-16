import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar y transformar dataset
df = pd.read_csv("movies.csv")
df["Decade"] = (df["Year"] // 10) * 10
df["Genre"] = df["Genre"].str.split(",").str[0]

# 1️⃣ Histograma de ratings
df["Rating"].hist(bins=10)
plt.xlabel("Rating")
plt.ylabel("Cantidad de películas")
plt.title("Distribución de Ratings")
plt.show()

# 2️⃣ Scatter plot de Votes vs Rating
sns.scatterplot(x="Votes", y="Rating", data=df)
plt.title("Rating vs Votos")
plt.show()

# 3️⃣ Rating promedio por década
df.groupby("Decade")["Rating"].mean().plot(kind="line", marker='o')
plt.ylabel("Rating promedio")
plt.xlabel("Década")
plt.title("Rating promedio por Década")
plt.show()
