import subprocess
import sys

print("===== REAL-TIME JOB MARKET ANALYTICS PIPELINE =====")

print("\nStep 1: Collecting job data...")
subprocess.run([sys.executable, "src/collect_jobs.py"], check=True)

print("\nStep 2: Cleaning job data...")
subprocess.run([sys.executable, "src/clean_data.py"], check=True)

print("\nStep 3: Loading data into MySQL...")
subprocess.run([sys.executable, "src/load_to_mysql.py"], check=True)

print("\nStep 4: Analyzing job data...")
subprocess.run([sys.executable, "src/analyze_jobs.py"], check=True)

print("\n===== PIPELINE COMPLETED SUCCESSFULLY =====")