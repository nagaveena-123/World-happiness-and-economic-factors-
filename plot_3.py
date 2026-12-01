import pandas as pd
import matplotlib.pyplot as plt
import country_converter as coco

# Load dataset
df = pd.read_csv('/content/WHR2023.csv')

# Convert country names into continents
cc = coco.CountryConverter()

df['Region'] = cc.convert(
    names=df['Country name'],
    to='continent'
)

# Combine North America and South America
df['Region'] = df['Region'].replace({
    'North America': 'Americas',
    'South America': 'Americas'
})

# Select required regions
regions = ['Africa', 'Asia', 'Americas', 'Europe', 'Oceania']

# Prepare happiness score data by region
data = [
    df[df['Region'] == region]['Ladder score'].dropna()
    for region in regions
]

# Create Boxplot
plt.figure(figsize=(12, 7))

bp = plt.boxplot(
    data,
    vert=False,
    patch_artist=True,
    labels=regions,
    widths=0.7,
    flierprops=dict(
        marker='d',
        markerfacecolor='black',
        markeredgecolor='black',
        markersize=6
    )
)

# Add green shades
colors = [
    '#d9f0d3',
    '#a8ddb5',
    '#7bba80',
    '#43945f',
    '#238443'
]

for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_edgecolor('black')
    patch.set_linewidth(1.5)

# Titles and labels
plt.title(
    'Happiness score boxplot by region',
    fontsize=22
)

plt.xlabel('Happiness Score', fontsize=14)
plt.ylabel('Region', fontsize=14)

# Customize axes
plt.xticks(fontsize=12)
plt.yticks(fontsize=12)

plt.tight_layout()

# Display chart
plt.show()
