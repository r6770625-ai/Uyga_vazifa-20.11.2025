import datetime

year = 2018
month = 2


days_in_feb = (datetime.date(year, month + 1, 1) - datetime.timedelta(days=1)).day

print((year) , (month) , (days_in_feb))
