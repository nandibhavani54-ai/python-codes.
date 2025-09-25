# Taking input from the user
num1 = int(input("Enter the first number (dividend): "))
num2 = int(input("Enter the second number (divisor): "))  
# Calculating quotient and remainder
quotient = num1 // num2
remainder = num1 % num2
 #Displaying the results
print(f"The quotient when {num1} is divided by {num2} is: {quotient}")
print(f"The remainder when {num1} is divided by {num2} is: {remainder}")