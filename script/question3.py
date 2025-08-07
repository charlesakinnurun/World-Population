import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# How many contries have a population density greater than the average density of all countries
avg_density = df["density"].mean()
countries_above_avg_density = df[df["density"] > avg_density]
num_countries_above_avg_density = len(countries_above_avg_density)
print(num_countries_above_avg_density)