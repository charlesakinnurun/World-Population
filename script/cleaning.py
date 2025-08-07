import pandas as pd

# Load the data
df = pd.read_csv("datasets/population.csv")

# Step 1: Initial state
print(f"Original number of rows: {len(df)}")
print("-" * 30)

# Step 2: Handle missing values
# Drop rows where "cca2" is null
df_cleaned = df.dropna(subset=["cca2"]).copy()
print(f"Number of rows after dropping rows with missing 'cca2' values: {len(df_cleaned)}")
print("-" * 30)

# Step 3 : Handle  Duplicates
num_duplicates = df_cleaned.duplicated().sum()
if num_duplicates > 0:
    df_cleaned.drop_duplicates(inplace=True)
print(f"Number of rows after removing duplicates:",{len(df_cleaned)})
print("-" * 30)

# Step 4: Final Verification
print("Final cleaned data:")
print(df_cleaned.head())

print("Final Cleaned data info")
print(df_cleaned.info)

# Save the cleaned data to a new CSV file
df_cleaned.to_csv("datasets/population_cleaned.csv",index=False)
print("Cleaned data saved to 'datasets/population_cleaned.csv'")