import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load dataset
df = pd.read_csv("WHR2023.csv")

# Select top 10 happiest countries
happiest = df.nlargest(10, "Ladder score")

# Select bottom 10 least happy countries
least_happy = df.nsmallest(10, "Ladder score")

# Combine both datasets
plot_data = pd.concat([happiest, least_happy])

# Sort countries by happiness score
plot_data = plot_data.sort_values("Ladder score", ascending=False)

# Create colors
colors = (
    plt.cm.Greens(np.linspace(0.65, 0.95, 10)).tolist()
    + plt.cm.OrRd(np.linspace(0.3, 0.95, 10)).tolist()
)

# Create figure
plt.figure(figsize=(12, 9))

# Plot horizontal bar chart
plt.barh(
    plot_data["Country name"],
    plot_data["Ladder score"],
    color=colors
)

# Reverse order to show happiest countries at the top
plt.gca().invert_yaxis()

# Add title and labels
plt.title(
    "10 Happiest and Least Happy Countries",
    fontsize=20
)

plt.xlabel("Happiness Score", fontsize=12)
plt.ylabel("Country", fontsize=12)

# Set x-axis limits
plt.xlim(0, 8.2)

# Adjust layout
plt.tight_layout()

# Display chart
plt.show()
