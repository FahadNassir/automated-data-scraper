import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
import os
import glob

# Logging helper
log_file = ""

def log(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(log_file, "a") as f:
        f.write(f"{timestamp} - {message}\n")
    print(message)

# Main email function
def send_email():
    try:
        # Email credentials
        sender = ""  #your email
        password = ""    #your app password
        receiver = ""

        # Create the email
        msg = MIMEMultipart()
        msg["From"] = sender
        msg["To"] = receiver
        msg["Subject"] = f"Automated Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        body = "Hello,\n\nPlease find the attached daily report.\n\nRegards,\nAutomation Bot"
        msg.attach(MIMEText(body, "plain"))

        # Find the latest CSV report
        report_folder = ""
        report_files = glob.glob(os.path.join(report_folder, "*.csv"))
        if not report_files:
            log("No report files found. Email not sent.")
            return

        latest_report = max(report_files, key=os.path.getmtime)
        log(f"Latest report found: {latest_report}")

        # Attach the latest report
        with open(latest_report, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(latest_report)}")
        msg.attach(part)

        # Send the email
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender, password)
            server.send_message(msg)

        log(f"Email sent successfully at {datetime.now().strftime('%H:%M:%S')}")
    except Exception as e:
        log(f"Error occurred: {e}")

# Run the function when executed
if __name__ == "__main__":
    send_email()
