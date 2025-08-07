import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# What is the average density for countries in the top 50 in terms of pop2025
top_50_pop2025 = df.nlargest(50,"pop2025")
avg_density_top50 = top_50_pop2025["density"].mean()
print(avg_density_top50)