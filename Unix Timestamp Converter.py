from datetime import datetime

# Your date string in DD MM YYYY format
date_string = "25 12 2026"
dt_object = datetime.strptime(date_string, "%d %m %Y")
unix_timestamp = dt_object.timestamp()
unix_timestamp_int = int(unix_timestamp)
print(f"Unix Timestamp (Int): {unix_timestamp_int}")