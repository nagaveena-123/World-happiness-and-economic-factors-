import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('/content/WHR2023.csv')

# Calculate Mean and Median
mean_score = df['Ladder score'].mean()
median_score = df['Ladder score'].median()

# Create Histogram
plt.figure(figsize=(12, 7))

plt.hist(
    df['Ladder score'],
    bins=15,
    color='steelblue',
    edgecolor='white'
)

# Add Mean and Median lines
plt.axvline(
    mean_score,
    color='red',
    linewidth=2,
    label=f'Mean = {mean_score:.2f}'
)

plt.axvline(
    median_score,
    color='black',
    linewidth=2,
    label=f'Median = {median_score:.2f}'
)

# Add title and labels
plt.title('Happiness score distribution of the countries', fontsize=20)
plt.xlabel('Happiness score', fontsize=14)
plt.ylabel('Number of countries', fontsize=14)

# Show legend
plt.legend()

# Display graph
plt.tight_layout()
plt.show()
