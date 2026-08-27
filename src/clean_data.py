import pandas as pd

# Read the raw job data
df = pd.read_csv("data/raw/jobs_raw.csv")

# Remove duplicate jobs
df = df.drop_duplicates()

# Convert publication_date into datetime format
df["publication_date"] = pd.to_datetime(
    df["publication_date"],
    errors="coerce"
)

# Remove rows where title or company name is missing
df = df.dropna(subset=["title", "company_name"])

# Fill missing salary values
df["salary"] = df["salary"].fillna("Not Provided")

# Fill missing location values
df["candidate_required_location"] = df[
    "candidate_required_location"
].fillna("Not Specified")

# Save the cleaned data
df.to_csv("data/processed/jobs_cleaned.csv", index=False)

print("Cleaning completed successfully!")
print("Total cleaned jobs:", len(df))

print("\nFirst 5 rows:")
print(df.head())