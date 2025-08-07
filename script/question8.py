import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# Which country has the highest growthRate
highest_growth_rate_country = df.loc[df["growthRate"].idxmax()]["country"]
print(highest_growth_rate_country)