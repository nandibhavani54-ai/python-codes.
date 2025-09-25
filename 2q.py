# program to check whether a given year is a leap year or not 
year = int(input("enter a year: "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Leap year")
        else:
            print("not a Leap year")
    else:
        print("Leap year")
else:
    print("not a Leap year")
    