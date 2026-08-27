import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# MySQL connection details
username = "root"
password = "Rushi@18"
host = "127.0.0.1"
port = "3306"
database = "job_market_analytics"

# Encode special characters in password
password_encoded = quote_plus(password)

# Create connection to MySQL
engine = create_engine(
    f"mysql+pymysql://{username}:{password_encoded}@{host}:{port}/{database}"
)

# Read data from MySQL
query = "SELECT * FROM jobs"

df = pd.read_sql(query, engine)

# 1. Most common job titles
print("\n--- Most Common Job Titles ---")
print(df["title"].value_counts())

# 2. Most common companies
print("\n--- Top Companies by Number of Jobs ---")
print(df["company_name"].value_counts())

# 3. Most common job categories
print("\n--- Job Categories ---")
print(df["category"].value_counts())

# 4. Most common job locations
print("\n--- Job Locations ---")
print(df["candidate_required_location"].value_counts())

# 5. Most common job types
print("\n--- Job Types ---")
print(df["job_type"].value_counts())

# 6. Most recent jobs
print("\n--- 5 Most Recent Jobs ---")
recent_jobs = df.sort_values(
    by="publication_date",
    ascending=False
)

print(
    recent_jobs[
        ["title", "company_name", "publication_date"]
    ].head()
)

# =========================
# VISUALIZATIONS
# =========================

# 1. Top companies by number of jobs
top_companies = df["company_name"].value_counts().head(10)

plt.figure(figsize=(10, 6))
top_companies.plot(kind="bar")
plt.title("Top Companies by Number of Job Listings")
plt.xlabel("Company Name")
plt.ylabel("Number of Jobs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 2. Job types distribution
job_types = df["job_type"].value_counts()

plt.figure(figsize=(8, 5))
job_types.plot(kind="bar")
plt.title("Job Types Distribution")
plt.xlabel("Job Type")
plt.ylabel("Number of Jobs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 3. Job categories distribution
categories = df["category"].value_counts()

plt.figure(figsize=(10, 6))
categories.plot(kind="bar")
plt.title("Job Categories Distribution")
plt.xlabel("Category")
plt.ylabel("Number of Jobs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()