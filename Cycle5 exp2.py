import  time
import datetime
now=datetime.datetime.now()
print("The  current date and time is",now)
print("the current year",now.year)
print("the current month of the year",now.month)
print("the current week number of the year",now.isocalendar().week)
print("the weekday of the week",now.strftime("%A"))
print("day of the year",now.strftime("%j"))
print("day of the month",now.day)
print("day of the week",now.isoweekday())