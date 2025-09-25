# progam to check eligibility

#take age as input
age = int(input("enter your age: "))

#check vote eligibility:

if age >= 18:
    print ("eligibile to vote")

if age < 18:
    print ("not eligibile to vote")