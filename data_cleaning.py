import pandas as pd

# Load dataset
df = pd.read_csv("dataset/netflix_titles.csv")

print("Original Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Rename columns
df.columns = (
    df.columns
      .str.lower()
      .str.strip()
      .str.replace(" ", "_")
)

# Fill missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# Convert date format
df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
df["date_added"] = df["date_added"].dt.strftime("%d-%m-%Y")

# Standardize text values
df["type"] = df["type"].str.title()

# Save cleaned dataset
df.to_csv("dataset/netflix_titles_cleaned.csv", index=False)

print("\nCleaning completed successfully!")
print("Cleaned Shape:", df.shape)