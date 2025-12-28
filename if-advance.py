#11.Greatest of Three Numbers

a = int(input("Enter a value: "))
b = int(input("Enter b value: "))
c = int(input("Enter c value: "))

if a > b and a > c:
    print("a is greater than b and c")

elif b > a and b > c:
    print("b is greater than a and c")

elif c > a and c > b:
    print("c is greater than a and b")

else :
    print("All numbers are equal or two numbers are same")


'''

#12.Grade System

Read marks and print:

A grade if ≥ 90

B grade if ≥ 75

C grade if ≥ 60

D grade if ≥ 35

Fail if < 35

'''

a = int(input("Enter marks: "))

if 100 < a :
    print("invalid marks")


elif a >= 90  :
    print("A grade")

elif a >= 75:
    print("B grade")

elif a >= 60:
    print("C grade")

elif a >= 35:
    print("D grade")

else:
    print("Fail")


#13.Leap Year Check

a = int(input("Enter year: "))

if a % 400 == 0 or (a % 4 == 0 and a % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")



'''
14. Simple Login System

Ask for:

username

password

If both are correct → print Login successful
Else → print Login failed
'''

username = input("Enter user name: ")
password = input("Enter password: ")

if username == "messi":
    if password == "goat":
        print("Login successful")
    else:
        print("Login failed")
else:
    print("Login failed")
     

#15.Divisible by 7


a = int(input("Enter number: "))

if a % 7 == 0:
    print("The number is divisible by 7")
else:
    print("The number is not divisible by 7")

