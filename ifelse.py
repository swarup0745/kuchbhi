# control flow statements
# if else
# loops
# functions
'''
age = int(input("enter your age"))

if age>=18:
    print("yes you can vote ")
else:
    print("you cannot vote ")
'''
# take two number a and b and find the greater number
'''
a = int(input("enter first number "))
b = int(input("enter your second number "))

if a>b:
    print(f"{a}a is greater than b{b}")
elif a == b:
    print(f"{a} is equal to {b}")
else:
    print(f"{b} is greater than {a}")
'''

# 10 kurkure
# 20 chocobar
# 100 momos
# 500 party
"""
money = int(input("tell your note value: "))
if money==10:
    print("kurkure")
elif money==20:
    print("chocobar")
elif money==100:
    print("momos")
else:
    print("party")
    """
# Take input of a number and check whether it is even or odd.
'''

num = int(input("enter your number "))
if num % 2 == 0:
    print("even number")
else:
    print("odd number")

num = int(input("enter your number "))
if num == 1%0
'''
# Take input of a number and check whether it is positive or negative.
'''
a = int(input("enter your number "))
if a>=1:
    print("postive")
elif a<=1:
    print("negative")
else:
    print("number is zero")
    '''
# Take input of two numbers and print the greater number.
'''
a = int(input("enter your first number "))
b = int(input("enter your second number "))
if a>b:
    print(f"{a} is greater than {b}")
else:
    print(f"{b} is greater than {a}")
'''
# Take 3 int inputs from user and check and print the result.
	# all are equal
	# any of two are equal
	# no numbers are equal
	# ( use and or )
"""
a = int(input("enter your first number "))
b = int(input("enter your secon number "))
c = int(input("enter your third number "))

if a==b and b==c:
    print("all are eqaul")
elif a==b or b==c or c==a: 
    print("two numbers are same")
else:
    print("no one equal")
    """
# Take marks as input. If marks are 40 or more, print Pass, otherwise print Fail.
'''
marks = int(input("enter your marks"))
if marks >= 40:
    print("pass")
else:
    print("fail")
'''
# Take input of a number and check whether it is zero or not.
'''
a = int(input("enter your number "))
if a == 0:
    print("your number is 0")
else:
    print("your number is not 0")
    '''
# gen = input("enter your gender")

# if gen=="m":
#     print("good morning sir")
# else:
#     print("good morning mam")


# ===========================
# unique code
# ===========================
'''
print(ord("A")) #unique code 
print(ord("a"))

'''
# Take input of a number and check whether it is even or odd.
'''
num = int(input("enter your number "))
if num%2==0:
    print("your number is even")
elif num==0:
    print("your number is zero")
else:
    print("your number is odd")
'''
# QQQ
'''
age = int(input("enter your age "))
if age<18:
    print('after',18-age,"year you are eligible for vote")
else:
    print("you can vote")
'''

# user = input('enter your age ')

# if user >= 18:
#     print("you can vote")
# else:
#     print("you can't vote")

# year = int(input('tell your year '))
# if year %100==0 and year %400==0:
#     print("leap year")
# elif year %400 ==0:
#     print("leap year")
# else:
#     print("not a leap year")


# Q1
'''

year = int(input("enter your year "))
if year % 4 == 0:
    print("leap year")
elif year % 100 ==0:
    print("not a leap year")
elif year % 400 == 0:
    print("leap year")
'''
    # 2
'''
if (year % 4 ==0 and year % 100 != 0) or (year % 400 == 0):
    print("leap year")
else:
    print("not a leap year")
    '''
'''
hour = int(input("enter your hour "))
if hour < 0 or hour > 23:
    print("invalid hour")
elif hour >= 5 and hour <= 11:
    print("good morning")
elif hour >= 12 and hour <=16:
    print("good afternoon")
elif hour >= 17 and hour <=20:
    print("good evening")
else:
    print("good night")
    '''
'''
a = int(input ("enter your first number "))
b = int(input ("enter your second number "))
c = int(input ("enter your third number "))
if a==b and b==c and a==c:
    print("all are equal")
elif a > b and a>c:
    print(f"{a} is greatest number")
elif b > a and b>c :
    print(f"{b} is greatest number")
else:
    print("c is greatest")
'''
'''

username = input("enter your username ")
password = int(input("enter your passwoord "))
if username == "admin" and password == 1234:
    print("wrong password")
elif password == "anything" and username == "4321":
    print("anything else")
else:
    print("login successful")

'''
'''

graduation_percentage = int(input("enter your percentage "))
years_of_exp = int(input("enter your experience "))
tech_score = int(input("enter your t score "))

if graduation_percentage>=60:
    print("selected from first condition")
elif years_of_exp > 2 and tech_score>60:
    print("selected from second condition")
elif years_of_exp < 2 and tech_score>80:
    print("selected from third condition")
else:
    print("rejected")
'''

'''
marks = float(input("Enter  graduation score " ))
experience = int(input('Enter EXP..'))
score = int(input('Enter technical score out of 100'))

if marks >=60:
    if experience >=2:
        
        if  score >=60:
            print('selected reason : 2 years+ and tech. score above 60')
        else:
            print('Rejected did not the  condition')
    else:
        
        if score >=80:
            print('Selected reason is good tech.. score 80 abov..')
        else:
            print('Rejetced')
            
else:
    print("Rejected : reason is low  Graduation marks")
'''

