USE job_market_analytics;

-- 1. View all jobs
SELECT *
FROM jobs;

-- 2. Total number of jobs
SELECT COUNT(*) AS total_jobs
FROM jobs;

-- 3. Most common job titles
SELECT title, COUNT(*) AS job_count
FROM jobs
GROUP BY title
ORDER BY job_count DESC
LIMIT 10;

-- 4. Top companies by number of job listings
SELECT company_name, COUNT(*) AS job_count
FROM jobs
GROUP BY company_name
ORDER BY job_count DESC
LIMIT 10;

-- 5. Job type distribution
SELECT job_type, COUNT(*) AS job_count
FROM jobs
GROUP BY job_type
ORDER BY job_count DESC;

-- 6. Most recent jobs
SELECT title, company_name, publication_date
FROM jobs
ORDER BY publication_date DESC
LIMIT 5;