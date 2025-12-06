from datetime import date, time, datetime

today=date.today()
print("The date today is ",today)

currenttime=datetime.now()
print("The current time is ",currenttime)

print("Date Components: ",today.year, today.month, today.day)
