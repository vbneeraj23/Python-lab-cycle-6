import  calendar
a=int(input("Enter the year"))
if(calendar.isleap(a)):
  print(a," is leap year")
else:
  print(a,"is not a leap year")