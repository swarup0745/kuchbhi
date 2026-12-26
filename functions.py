'''
a = 121
b = 355
d = 689
c = 727

a = int(input("enter your number "))
rev = 0
copy = a
while a > 0:
    rev = rev * 10 + a % 10
    a = a//10
if rev == copy:
    print("your number is palindrome")
else:
    print("sorry your number is not a palindrome")

#  this is not valid because this code is work only on variable (a).
'''
# ==================
# inbuild function
# ==================
# eg
# print()
# input
# int


# ======================
# user define function
# ======================
'''
def hello():
    print("hello how are you?")
hello()
'''
'''

def palindrome(a):   # a is the parameter 
    
    rev = 0
    copy = a
    while a > 0:
        rev = rev * 10 + a % 10
        a = a//10
    if rev == copy:
        print("your number is palindrome")
    else:
        print("sorry your number is not a palindrome")

a = 121
b = 355
d = 689
c = 727


palindrome(a)
palindrome(b)
palindrome(c)
palindrome(d)
'''


# you can have multiple arguments and arguments
'''
def addition(a,b,c):
    print(f"your 3 number sum is {a+b+c}")
    addition(12,12,12)
'''

# types of arguments/parameters
# 1 positional arguments
'''
def info(name,age,number,email):
    print(f"your name is {name}")
    print(f"your name is {age}")
    print(f"your name is {number}")
    print(f"your name is {email}")
    '''

    # situation 1 -> you have to provide age before name

    # you have default/keywords arguments
'''
    info("akarsh" , 23 , email= "aghssghj" , number = 451781)

'''
    # you cannot use any positional argument after keyword arguments
    



    # 2 situation -> you don't have the numbers of one student

# here you can use default parameters 
'''
def info(name,age,email,number = None):
    print(f"your name is {name}")
    print(f"your age is {age}")
    print(f"your number is {number}")
    print(f"your email is {email}")
'''
'''
info("harsh",23,"swarumahajan@gmail.com",1234567890)'''

# after default parameters you cannot write normal parameters 



   
# stack memory 







# return keyword
'''
def hello():
    print("how are you")   # return ke baad koi bhi line execute nhi hoti it is like break
    return "how are you"
    return "what is your name "
print(hello())
'''

# print numbers from 1-500
def count(n):
     if n ==501:
         return None
        print(n)
    count(n+1)

count(1)