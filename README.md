Automated Data Scraper and Reporter.

This project automates daily data collection, processing, and reporting from online sources such as RSS feeds, APIs, or websites. It creates structured datasets and generates professional reports in CSV or Word formats, with optional email notifications.

    Features:

        Fetch data from RSS feeds, APIs, or websites

        Clean and structure data into pandas DataFrames

        Generate CSV and Word reports automatically

        Send daily email updates with attachments

        Fully configurable via config.yml and command-line arguments

        Built-in logging and error handling for reliability

        Easily extendable to new data sources

    Example Output(CSV):

        title,date,company,location,type
        Senior Data Engineer,2025-10-28 15:57:05+00:00,Proxify,Europe,full_time
        "Full Stack Engineer (NestJS, Next.js, PostgreSQL) - Data Pipelines & Reporting",2025-10-15 16:51:49+00:00,Pronto Pilates,"Europe, Asia, APAC",contract
        Tech Lead Databricks Data Engineer,2025-10-14 21:26:03+00:00,Mitre Media,"USA, Canada, USA timezones",full_time

    Command Line Example:

        python main.py --feed "https://remotive.com/remote-jobs/feed" --limit 10 --keywords "Data analyst" data

Configuration is managed in config.yml

    Tech Stack

        Python 3.10+

        pandas

        requests

        BeautifulSoup4

        python-docx

        PyYAML

Optional Email Automation

The script can attach the generated reports to an email and send it to a specified recipient.(see send_report.py)
