import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Step 1: Load the dataset
df = pd.read_csv("WHR2023.csv")

# Step 2: Rename columns
df = df.rename(columns={
    'Ladder score': 'happiness_score',
    'Logged GDP per capita': 'gdp_per_capita',
    'Social support': 'social_support',
    'Healthy life expectancy': 'healthy_life_expectancy',
    'Freedom to make life choices': 'freedom_to_make_life_choices',
    'Generosity': 'generosity',
    'Perceptions of corruption': 'perceptions_of_corruption'
})

# Step 3: Create rank column
df['rank'] = df['happiness_score'].rank(
    ascending=False,
    method='min'
)

# Step 4: Select numerical columns
columns = [
    'happiness_score',
    'gdp_per_capita',
    'social_support',
    'healthy_life_expectancy',
    'freedom_to_make_life_choices',
    'generosity',
    'perceptions_of_corruption',
    'rank'
]

# Step 5: Calculate correlation
corr = df[columns].corr()

# Step 6: Plot correlation heatmap
plt.figure(figsize=(12, 9))

sns.heatmap(
    corr,
    annot=True,
    cmap='PiYG',
    fmt='.2f',
    linewidths=0.5
)

# Step 7: Add title
plt.title('Correlation heatmap', fontsize=20)

plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)

# Step 8: Display plot
plt.tight_layout()
plt.show()
