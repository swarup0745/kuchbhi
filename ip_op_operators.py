# # age = int(input("what is your age "))
# # print(f"how are you your age is {age}")


# # arithmatic operator
# # (+,-,*,/,//,%,**)

# print(int(30/6))
# print(20//10) # floar divison automatic divison ko int me conver kr deta hai 


# #  remender %
# print(30%6)
# print(26%5)

# # power **
# print(12**2)




# p = int(input("enter your prnciple "))

# r = float(input("enter your rate "))

# t = int(input("enter your time "))

# s = int(p*r*t)/100

# c = p*(1+(r/100))**t
# print(f"your {s}")
# print(f"your compount intrest{c}")
 
#  Q1
""" 
a = int(input("enter your first number: ")) 
b = int(input("enter your  second number: "))
print(a+b)

# Q2
a = int(input("enter your first number: ")) 
b = int(input("enter your  second number: "))
print(b-a)

# Q3
a = int(input("enter your first number: ")) 
b = int(input("enter your  second number: "))
print(a*b)

# Q4
a = int(input("enter your first number: ")) 
b = int(input("enter your  second number: "))
print(a/b)
"""
# a = int(input("enter your price "))
# b = int(input("enter your quantity "))
# print(f"total cost {a*b}")


# Q6
# sub_a = int(input("enter your marks "))
# sub_b = int(input('enter your marks '))
# sub_c = int(input("enter your marks "))
# print((sub_a+sub_b+sub_c)/3)

# Q7
# a = int(input("enter your number "))
# print(f"square is {a**2}")

# Q8
# a = int(input("enter total minutes "))

# b = (int(a/60))
# c = int(a%60)
# print(f"{b}hour {c} minutes")

# Q9
# a = int(input("enter your number "))
# print(f"your remainder is {a%5}")

# Q10
# a = int(input("enter your first number "))
# b = int(input("enter your second nummber "))
# print(a**b)

# assingment oprator 
# shorthand operators 
# (+=, -= , *=, %=, **= )



# comparison operator
# (== != < > >= <= )
# print(12==12)      #always ans in boolean
# print(12==12.01)   #always ans in true or false
# print(5>5)         #false

# logical operators 
# (and, or, not)

# and operator 
# -> all operators is must be true
# if any single false whole result will be false
# a = 10
# b = 20
# c = 30
# d = 5
# print(c>b and c>a and c>d)

# or
#  if even a single comaparison is true the whole resulkt will be true
# print(12!=12 or 34>6 or 78!=78 or 34 <78)

# not operator 
# this operator is covert true to false
# print(not 12==12)

# print((not 12!=45 or 12==34 or not bool(0) or (23==23 and 45!=34 and 34>89)))


# Q1
# a = int(input("enter your first number "))
# b = int(input("enter your second number "))
# print(a != b)

# Q2
# a = int(input("enter your number "))
# a += 10
# print(a)

# Q3
# a = int(input("enter your number "))
# a -= 10
# print(a)


# Q4
# a = int(input("enter your first number "))
# b = int(input("enter your second number "))
# print(a>=b)

# Q5
# a = int(input("enter your first number "))
# b = int(input("enter your second number "))
# print(a==b)

# print(7/2) # always return float
# print(7//2) #return direct value
# print(2**2) #

# print(6%2)
# print(7%2)

# number = 1025
# last_digit = number % 10
# print(last_digit)

# x = 10
# y = 20
# print(x>y)

# name = "raj singh"
# print(name[0:])
# print(name[::-1])

name= "anurag"
print(name.lower())
print(name.upper())
print(name.title())


name = 'anurag     '
print(name.strip())