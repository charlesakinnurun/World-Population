import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# What is the total worldpercentage of the top 3 populous countries in 2025
top_3_pop2025 = df.nlargest(3,"pop2025")
total_world_percentage_top3 = top_3_pop2025["worldPercentage"].sum()
print(total_world_percentage_top3)