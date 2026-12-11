import time
from datetime import datetime
import locale

# 🌍 On force la locale "C" (locale POSIX) pour que les noms de mois
# soient affichés en anglais, quel que soit le système (utile pour les
# scripts portables ou les évaluations automatisées).

# What does "C" mean?
# It forces date and time formatting to use a standard English-style format, regardless of your computer's language settings.
# locale -a : COMMAND
locale.setlocale(locale.LC_TIME, "C")

# Get the current timestamp
timestamp = time.time()

# Display timestamp in decimal and scientific notation
# , adds thousands separators.
# .4f displays 4 digits after the decimal point.
# .2e displays the number in scientific notation with 2 digits after the decimal point.
print(f"Seconds since January 1, 1970: {timestamp:,.4f} or {timestamp:.2e} in scientific notation")

# Format the current date
current_date = datetime.now()
# %b	Abbreviated month	Oct
# %d	Day (2 digits)	21
# %Y	Year (4 digits)	2022
# %B    MONTH  EXP: DECEMBRE
print(current_date.strftime("%b %d %Y"))
