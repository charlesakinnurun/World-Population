import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# What is the total projected populstion of all countries in 2050
total_pop2050 = df["pop2050"].sum()
print(total_pop2050)