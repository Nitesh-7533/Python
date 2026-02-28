year = int(input("Enter year:- "))

if year%100 == 0 and year%400 == 0:
      print("Its a leap year");
elif year % 100 !=0 and year %4==0:
      print("Its leap year");
else:
      print("Its a normal year");