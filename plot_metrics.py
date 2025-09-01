import pandas as pd
import matplotlib.pyplot as plt

# Cargar CSV
df = pd.read_csv("metrics_data.csv")

# Sumar por categoría
category_counts = df.drop(columns=["ID"]).sum().sort_values(ascending=False)

# Crear gráfico de barras
plt.figure(figsize=(12, 6))
category_counts.plot(kind="bar", color="skyblue")
plt.title("Metric Categories Usage Across Papers")
plt.xlabel("Metric Category")
plt.ylabel("Number of Papers")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("metric_usage.png")
plt.show()
