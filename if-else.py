#1.Read a number and check whether it is positive or negative.
a= int(input("enter the number:"))

if a > 0:
    print("the number is positive")

else:
    print("the number is negative")

    

#2.Read a number and check whether it is even or odd.

a= int(input("enter the number:"))

if a % 2 == 0:
    print("the number is even")

else:
    print("the number is odd")


#3.Read a number and check whether it is greater than 100 or not.


a= int(input("enter the number:"))

if a > 100 :
    print("the number is greater than 100")

else:
    print("the number is not greater than 100")

#4.Read two numbers and print the largest number.    


a = int(input("Enter a value: "))
b = int(input("Enter b value: "))

if a > b:
    print("a is greater than b")
elif b > a:
    print("b is greater than a")
else:
    print("Both numbers are equal")


#5.Read a number and check whether it is a multiple of 5.

a= int(input("enter the value:"))

if a % 5 == 0 :
    print("the number is divisible by 5")

else:
    print("the number is not divisible by 5")
