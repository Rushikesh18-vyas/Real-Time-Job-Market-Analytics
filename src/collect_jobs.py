import requests
import pandas as pd

url = "https://remotive.com/api/remote-jobs?limit=10"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

# Extract only the jobs list
jobs = data["jobs"]

# Convert jobs into a Pandas DataFrame
df = pd.DataFrame(jobs)

# Select useful columns
selected_columns = [
    "id",
    "title",
    "company_name",
    "category",
    "tags",
    "job_type",
    "publication_date",
    "candidate_required_location",
    "salary",
    "url"
]

df = df[selected_columns]

# Save raw data as CSV
df.to_csv("data/raw/jobs_raw.csv", index=False)

print("\nTotal jobs received:", len(df))
print("\nFirst 5 rows:")
print(df.head())

print("\nAvailable columns:")
print(df.columns)

print("\nRaw data saved successfully!") 