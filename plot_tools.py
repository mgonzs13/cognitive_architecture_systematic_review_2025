import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Leer CSV
df = pd.read_csv('tools_data.csv', index_col='PaperID')

# Normalizar
cooccurrence = df.T.dot(df)
np.fill_diagonal(cooccurrence.values, 0,0)
norm_cooccurrence = cooccurrence / cooccurrence.max().max()
# norm_cooccurrence = cooccurrence / np.minimum.outer(np.diag(cooccurrence), np.diag(cooccurrence))

# Eliminar diagonal
np.fill_diagonal(norm_cooccurrence.values, np.nan)

# Graficar
plt.figure(figsize=(12, 10))
ax = sns.heatmap(norm_cooccurrence, cmap="YlGnBu", cbar=True)
print(norm_cooccurrence.to_string())
# Anotar manualmente solo valores no NaN
for i in range(norm_cooccurrence.shape[0]):
    for j in range(norm_cooccurrence.shape[1]):
        value = norm_cooccurrence.iloc[i, j]
        if not pd.isna(value):
            ax.text(j + 0.5, i + 0.5, f"{value:.2f}",
                    ha='center', va='center', color='black', fontsize=8)

plt.title("Normalized Co-Occurrence")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("heatmap_normalized_cooccurrence.png")
plt.close()

# === 2. Frecuencia de aparición de cada herramienta ===
tool_counts = df.sum().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
bars = sns.barplot(x=tool_counts.index, y=tool_counts.values, palette="crest")
plt.title("Tool Frequency")
plt.ylabel("Frequency")
plt.xticks(rotation=45, ha='right')
plt.ylim(0, tool_counts.max() + 1)

# Añadir valores sobre las barras
for bar in bars.containers[0]:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height + 0.2, int(height), ha='center', va='bottom')

plt.tight_layout()
plt.savefig("tool_frequencies.png")
plt.close()

# === 3. Tools by Paper as stacked bar chart ===
df_sorted = df.sort_index()  # Asegurar orden por ID

# Crear el gráfico de barras apiladas
plt.figure(figsize=(14, 6))
bottom = pd.Series([0] * df.shape[0], index=df.index)

# Asignar un color distinto por categoría
colors = sns.color_palette("tab20", n_colors=len(df.columns))

for i, tool in enumerate(df.columns):
    plt.bar(df.index, df[tool], bottom=bottom, label=tool, color=colors[i])
    bottom += df[tool]

plt.title("Tools Used per Paper")
plt.xlabel("Paper ID")
plt.ylabel("Tool Count")
plt.xticks(rotation=45, ha='right')
plt.legend(loc='upper right', bbox_to_anchor=(1.25, 1))
plt.tight_layout()
plt.savefig("tools_by_paper_barplot.png")
plt.close()
