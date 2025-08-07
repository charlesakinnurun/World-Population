import pandas as pd

# Load the data
df = pd.read_csv("datasets/population_cleaned.csv")

# List the Top 5 countries by LandAreaKm
top_5_land_area = df.nlargest(5,"landAreaKm")["country"].tolist()
print(top_5_land_area)