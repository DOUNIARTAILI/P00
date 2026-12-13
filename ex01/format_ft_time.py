import time
from datetime import datetime
import locale

locale.setlocale(locale.LC_TIME, "C")

timestamp = time.time()

print(f"Seconds since January 1, 1970: {timestamp:,.4f} or {timestamp:.2e} in scientific notation")

current_date = datetime.now()
print(current_date.strftime("%b %d %Y"))
