import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# Which country has the lowest projected population in 2025
lowest_pop2025 = df.loc[df["pop2025"].idxmin()]["country"]
print(lowest_pop2025)