import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
data = [
    ["FS1", "ROS", "reactive/emergent", 1, 2018],
    ["FS2", "ROS", "hybrid", 0, 2018],
    ["FS3", "ROS", "hybrid", 1, 2018],
    ["FS4", "ROS", "hybrid", 1, 2019],
    ["FS5", "RoboComp", "hybrid", 0, 2019],
    ["FS6", "ROS", "hybrid", 0, 2019],
    ["FS7", "ROS", "reactive/emergent", 0, 2020],
    ["FS8", "ROS", "hybrid", 1, 2020],
    ["FS9", "ROS", "hybrid", 0, 2021],
    ["FS10", "ROS", "hybrid", 1, 2022],
    ["FS11", "ROS 2", "hybrid", 1, 2022],
    ["FS12", "ROS", "hybrid", 0, 2023],
    ["FS13", "ROS", "deliberative/symbolic", 0, 2023],
    ["FS14", "ROS", "reactive/emergent", 0, 2023],
    ["FS15", "ROS", "deliberative/symbolic", 0, 2023],
    ["FS16", "ROS", "reactive/emergent", 0, 2024],
    ["FS17", "ROS 2", "hybrid", 1, 2024],
    ["FS18", "ROS", "deliberative/symbolic", 0, 2024],
    ["FS19", "YARP", "reactive/emergent", 0, 2025],
    ["FS20", "ROS", "deliberative/symbolic", 0, 2025],
    ["FS21", "ROS", "hybrid", 1, 2025],
    ["FS22", "ROS 2/RoboComp", "hybrid", 0, 2025],
]

# Create DataFrame
df = pd.DataFrame(
    data, columns=["ID", "Middleware", "ArchitectureType", "LayeredOrganization", "Year"]
)

# Plot settings
sns.set(style="whitegrid")

# Chart 1: Middleware distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, y="Middleware", order=df["Middleware"].value_counts().index)
plt.title("Number of Articles by Middleware")
plt.xlabel("Number of Articles")
plt.ylabel("Middleware")
plt.tight_layout()
plt.savefig("middleware_chart.png")
plt.close()

# Chart 2: Architecture type per year
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x="Year", hue="ArchitectureType")
plt.title("Architecture Type by Year")
plt.ylabel("Number of Articles")
plt.xticks(rotation=45)
plt.legend(title="Architecture Type")
plt.tight_layout()
plt.savefig("architecture_year_chart.png")
plt.close()

# Chart 3: Layered organization usage by year
plt.figure(figsize=(10, 6))
df["LayeredOrganization"] = df["LayeredOrganization"].map(
    {0: "No", 1: "Yes"}
)  # map for clarity
sns.countplot(data=df, x="Year", hue="LayeredOrganization")
plt.title("Layered Organization by Year")
plt.ylabel("Number of Articles")
plt.xticks(rotation=45)
plt.legend(title="Layered?")
plt.tight_layout()
plt.savefig("layered_org_chart.png")
plt.close()
