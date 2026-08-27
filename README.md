# Real-Time Job Market Analytics

##  Project Overview

This project analyzes real-time job market data to understand job demand, job categories, employment types, salary trends, companies, and job locations.

The project follows an end-to-end data analytics workflow using Python, MySQL, and Power BI.

##  Project Workflow

API → Python → Data Cleaning → CSV → MySQL → Power BI Dashboard

##  Technologies Used

- Python
- Pandas
- SQLAlchemy
- MySQL
- Power BI
- REST API
- Python-dotenv

##  Project Structure

```text
Real-Time-Job-Market-Analytics/
│
├── data/                 # Raw and processed job data
│
├── notebooks/
│   └── powerbi/
│       ├── dashboard.png
│       └── Job_Market_Analytics_Dashboard.pbix
│
├── reports/              # Project reports and outputs
│
├── sql/                  # SQL queries and database files
│
├── src/
│   ├── collect_jobs.py       # Collects job data
│   ├── clean_data.py         # Cleans and transforms data
│   ├── analyze_jobs.py       # Performs data analysis
│   ├── load_to_mysql.py      # Loads data into MySQL
│   └── main.py               # Main project workflow
│
├── .env                  # Environment variables
├── .gitignore
├── requirements.txt
└── README.md



📊 Dashboard Insights

The Power BI dashboard provides insights into:

Total number of jobs
Jobs by category
Jobs by job type
Average salary by category
Average salary by job type
Top companies by number of jobs
Most active companies
Number of jobs by category
Top job locations

The dashboard also includes interactive filters for:

Job Category
Job Type
Candidate Required Location
📸 Dashboard Preview

⚙️ How to Run the Project
1. Clone the repository
git clone <your-repository-url>


2. Install dependencies
pip install -r requirements.txt


3. Create a .env file
Add your required API and MySQL credentials.

Example:

MYSQL_USERNAME=your_username
MYSQL_PASSWORD=your_password
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_DATABASE=job_market_analytics

4. Run the project
python src/main.py


📈 Power BI Dashboard

Open the following file in Power BI Desktop:

notebooks/powerbi/Job_Market_Analytics_Dashboard.pbix
👨‍💻 Author

Rushikesh Vyas

⭐ Conclusion

This project demonstrates an end-to-end data analytics workflow, from collecting real-time job market data to cleaning, storing, analyzing, and visualizing it through an interactive Power BI dashboard.