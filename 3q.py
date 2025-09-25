import math

num = int(input("Enter a number:"))
temp = num
total = 0

while temp> 0:
           digit = temp % 10
           total += math. factorial(digit)
           temp //= 10

if total == num:
          print(num, "is a Strong number")
else:
          print(num,"is NOT a strong number")