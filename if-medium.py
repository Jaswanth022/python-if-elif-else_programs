#6.Read marks and print Pass if marks ≥ 35, otherwise Fail.

a= int(input("enter the marks:"))

if a < 0 or a > 100 :
    print("invalid marks")

elif a >= 35 :
    print("you passed the exam")

else:
    print("you failed  the exam")   


#7.Read a number and check whether it is divisible by both 3 and 5.


num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("The number is divisible by both 3 and 5")
else:
    print("The number is not divisible by both 3 and 5")


#8.Read age and check whether the person is eligible to vote (18+).

a= int(input("enter the person age:"))

if a >= 18 :
    print("person can vote")

else:
    print("person can't vote")

#9.Read temperature and display:
'''
Hot if > 30

Normal if 20–30

Cold if < 20    
'''

a = int(input("enter the temperature:"))

if a > 30 :
    print("the temperature is hot")

elif a >= 20 and a <= 30:
    print("the temperature is normal")

elif a < 20 :
    print("the temperature is cold")


#10.Read a number and check whether it is a three-digit number or not.
a= int(input("enter the value:"))

if a > 99 and a <= 999 :
    print("the number is 3 digit number")

else:
    print("the number is not 3 digit")