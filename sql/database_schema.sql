CREATE DATABASE IF NOT EXISTS job_market_analytics;

USE job_market_analytics;

CREATE TABLE IF NOT EXISTS jobs (
    id INT PRIMARY KEY,
    title VARCHAR(255),
    company_name VARCHAR(255),
    category VARCHAR(100),
    tags TEXT,
    job_type VARCHAR(100),
    publication_date DATETIME,
    candidate_required_location VARCHAR(255),
    salary VARCHAR(255),
    url TEXT
);