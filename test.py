from dateutil import parser
dates = [
    "Fri, 08 Nov 2025 12:00:00 GMT",
    "Fri, 08 Nov 2025 12:00:00 UTC",
    "Fri, 08 Nov 2025 12:00:00 +0000"
]

for d in dates:
    date_posted = parser.parse(d)
    print(date_posted)
