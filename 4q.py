import math

num = int(input("Eenter a number:"))
temp = num
total = 0

#While temp>0:
digit = temp % 10
total += math.factorial(digit)
temp //=10

if total == num:
       print(num, "is a Strong Number")
else:
    print(num, "is NOT a Strong Number")