import pandas as pd  
import requests
from dateutil import parser as prs
from bs4 import BeautifulSoup
from datetime import datetime
from docx import Document
import argparse
import logging
import yaml
import os

# Helper function
def get_text_or_default(tag, default="N/A"):
    return tag.text if tag else default

# Load configuration
with open("../config.yml", "r") as f:
    config = yaml.safe_load(f)

# Logging setup
os.makedirs("../logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s -%(levelname)s - %(message)s",
    handlers=[logging.FileHandler("../logs/jobs.log"), logging.StreamHandler()]
)

# CLI arguments
parser = argparse.ArgumentParser(description="Arguments for fetching job details")
parser.add_argument("--feed", help="RSS feed URL", default="https://remotive.com/remote-jobs/feed")
parser.add_argument("--limit", type=int, help="Number of jobs to fetch", default=config["num_articles"])
parser.add_argument("--keywords", nargs="+", help="Filter Keywords,can be phrases like 'data analyst' ")  
args = parser.parse_args()
url = args.feed
limit = args.limit
keywords = args.keywords

# Fetch RSS feed
try:
    raw_xml = requests.get(url)
    soup = BeautifulSoup(raw_xml.text, "lxml-xml")
    jobs = soup.find_all("item")
    if not jobs:
        logging.warning(f"No jobs found in feed: {url}")
        exit()
    logging.info(f"Fetched {len(jobs)} jobs from feed successfully")
except Exception as e:
    logging.error(f"Failed to fetch RSS feed: {e}")
    exit()

# Parse jobs into a list of dictionaries
jobs_data = []
for job in jobs:
    jobs_data.append({
        "title": get_text_or_default(job.find("title")),
        "company": get_text_or_default(job.find("company")),
        "location": get_text_or_default(job.find("location")),
        "type": get_text_or_default(job.find("type")),
        "pubDate": get_text_or_default(job.find("pubDate"))
    })

df = pd.DataFrame(jobs_data)

# Filter using keywords if provided
if keywords:
    pattern = "|".join([k.lower() for k in keywords])
    filtered_jobs = df[df["title"].str.lower().str.contains(pattern)]
else:
    filtered_jobs = df

# Limit results
filtered_jobs = filtered_jobs[:limit]

# Parse jobs for final DataFrame
detailed_jobs = []

for _, job in filtered_jobs.iterrows():
    try:
        title = job["title"]
        date = job["pubDate"]
        company = job["company"]
        location = job["location"]
        job_type = job["type"]
        date_posted = prs.parse(date)

        detailed_jobs.append({
            "title": title,
            "date": date_posted,
            "company": company,
            "location": location,
            "type": job_type
        })
    except Exception as e:
        logging.warning(f"Skipped a job due to parsing issue: {e}")

jobs_df = pd.DataFrame(detailed_jobs)

# Save CSV
os.makedirs("../data", exist_ok=True)
csv_path = "../data/jobs.csv"
jobs_df.to_csv(csv_path, index=False)
logging.info(f"{len(jobs_df)} jobs saved to CSV at {csv_path}")

# Create Word document
doc = Document()
doc.add_heading("Jobs summary", level=1)
doc.add_paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

for item in detailed_jobs:
    doc.add_paragraph(item["title"])
    doc.add_paragraph(item["company"])
    doc.add_paragraph(item["location"])
    doc.add_paragraph(item["type"])
    doc.add_paragraph("")

docx_path = config["output_docx"]
doc.save(docx_path)
logging.info(f"{len(detailed_jobs)} jobs saved to Word document at {docx_path}")
