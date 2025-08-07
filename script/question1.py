import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# 1. Which country is projected to have the highest population in 2050
highest_pop2050 = df.loc[df["pop2050"].idxmax()]["country"]
print(highest_pop2050)