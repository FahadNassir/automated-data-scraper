import argparse

parser = argparse.ArgumentParser(description="Simple example")

parser.add_argument("--feed", help="Name of RSS feed")
parser.add_argument("--limit", type=int, help="Number of articles")
parser.add_argument("--email", choices=["yes","No"], help="Send email or not")

args = parser.parse_args()

print("rss_feed:", args.feed)
print("limit:", args.limit)
print("Send email:", args.email)