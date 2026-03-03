import datetime

now = datetime.datetime.now()
print(now)
strftime = datetime.datetime.strftime(now(), "%Y-%m-%d")
print(strftime)
# month_start = datetime.datetime(strftime.year, strftime.month, 1)
# print(month_start.strftime("%Y-%m-%d"))
