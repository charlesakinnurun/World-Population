import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# Find the country that has the greatest projected population increase between 2025 and 2050
df["pop_increase"] = df["pop2050"] - df["pop2025"]
greatest_pop_increase_country = df.loc[df["pop_increase"].idxmax()]["country"]
print(greatest_pop_increase_country)