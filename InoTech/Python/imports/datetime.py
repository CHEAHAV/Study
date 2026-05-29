# basic class
from datetime import datetime, date, time, timedelta

# Current date and time
now = datetime.now()
print(now)                    # 2024-01-15 14:30:45.123456
print(now.year, now.month, now.day)
print(now.hour, now.minute, now.second)

# Creating specific dates
my_date = date(2024, 12, 25)
my_time = time(14, 30, 45)
my_datetime = datetime(2024, 12, 25, 14, 30, 45)

# strftime - format datetime to string
print(now.strftime("%Y-%m-%d %H:%M:%S"))      # 2024-01-15 14:30:45
print(now.strftime("%A, %B %d, %Y"))          # Monday, January 15, 2024
print(now.strftime("%I:%M %p"))               # 02:30 PM

# strptime - parse string to datetime
date_str = "2024-12-25 14:30:00"
parsed = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")