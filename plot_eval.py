import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Carga CSV
df = pd.read_csv("evaluation_data.csv", index_col="ID")


# Plot 1: Category counts
category_counts = df.sum().sort_values(ascending=False)
plt.figure(figsize=(10, 6))
category_counts.plot(kind="bar", color="skyblue")
plt.title("Evaluation Categories Count")
plt.ylabel("Number of Articles")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("category_counts.png")
plt.close()

# Plot 2: Heatmap of co-occurrence
# Calcula matriz de coocurrencia como correlación (puedes usar df.corr() o df.T.dot(df) para binario)
cooccurrence = df.T.dot(
    df
)  # coocurrencia binaria: número de artículos que comparten ambas categorías

# Normalización
np.fill_diagonal(cooccurrence.values, 0)  # diagonal a 0
norm_cooccurrence = cooccurrence / cooccurrence.values.max()  # escala al máximo valor
np.fill_diagonal(norm_cooccurrence.values, np.nan)  # diagonal a NaN
print(norm_cooccurrence)

# Heatmap normalizado
plt.figure(figsize=(10, 8))
sns.heatmap(
    norm_cooccurrence,
    annot=True,
    cmap="Blues",
    fmt=".2f",
    cbar_kws={"label": "Normalized Co-occurrence"},
)
plt.title("Normalized Category Co-occurrence Heatmap")
plt.tight_layout()
plt.savefig("category_heatmap.png")
plt.close()
