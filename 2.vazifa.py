import time
from datetime import date


ts = time.time()


current_date = date.fromtimestamp(ts)

print("Timestamp:", ts)
print("Sana:", current_date)
