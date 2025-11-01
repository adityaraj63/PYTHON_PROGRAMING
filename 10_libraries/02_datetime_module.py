# 🧠 Topic: datetime module
# Used for working with dates and times

from datetime import datetime, date, timedelta

# Current date and time
now = datetime.now()
print("Current DateTime:", now)

# Only date
today = date.today()
print("Today's Date:", today)

# Custom date
d = date(2025, 10, 29)
print("Custom Date:", d)

# Add or subtract days
tomorrow = today + timedelta(days=1)
yesterday = today - timedelta(days=1)
print("Tomorrow:", tomorrow)
print("Yesterday:", yesterday)

# Format date
print("Formatted Date:", now.strftime("%d-%m-%Y %H:%M:%S"))
