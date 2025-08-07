import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")
# 2. What is the average population growth rate for the top most poplation countries in the world
top_10_pop2025 = df.nlargest(10,"pop2025")
avg_growth_rate = top_10_pop2025["growthRate"].mean()
print(avg_growth_rate)