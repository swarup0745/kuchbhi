# two types of loops 
# 1 for lopp 
# 2 while loop

# ===========================
# for loop
# ===========================

# a = range(10,20)

# for var in a:
#     print("harsh")
'''
for i in range(1,1000):
    print("harsh")

'''
# 20 ->70
'''
for i in range (20,71):
    print(i)
    '''
# -20 -> 20
'''
for i in range (-20,21):
    print(i)
'''
# 80 -> -50
'''
for i in range (80,51,-1):
    print(i)
    '''
# 5 table
'''
for i in range (5,51,5):
    print(i)

'''
'''
a = int(input("enter ur number "))

for i in range(a,a*10+1,a):
    print(i)
    '''

#  strong number 145
# 1!  4!   5!
# 145

# Take an integer N as input and print all numbers from 1 to N.
'''
N = int(input("enter your number "))
for i in range(1,N):
    print(i)
    '''
# Q2. Print Numbers from N to 1
# Take an integer N as input and print numbers from N to 1.
'''
N = int(input("enter your number "))
for i in range(N,0,-1):
    print(i)
    '''
# Print Even Numbers
# Take an integer N as input and print all even numbers from 1 to N.
'''
n = int(input("enter your number "))
for i in range(1,n+1):
    if i%2==0:
        print(i)
    '''
# Print Odd Numbers
# Take an integer N as input and print all odd numbers from 1 to N.
'''
n = int(input("enter your number "))
for i in range(1,n+1):
    if i%2==1:
        print(i)
    '''

# Print Multiplication Table
# Take an integer N as input and print its multiplication table from 1 to 10.
'''
n = int(input("enter your number "))
for i in range(1,11):
    print(f"{n} * {i} = {n*i}")

'''
    

# accept an integer and print hello world n times
'''
n = int(input("enter your number " ))
for i in range(1,n+1):
    print(f"{i} hello world")
'''
# print natural number upto n
'''
N = int(input("enter your number "))
for i in range(1,N+1):
    print(i)
    '''
# revrse for loop print n to 1
'''
n = int(input("enter yoyr number "))
for i in range(n,0,-1):
    print(i)
'''
# take a number as input 
'''
n = int(input("enter your number "))
for i in range(1,11):
    print(f"{n} * {i} = {i*n}")
    '''

# sum up to n terms
'''
n = int(input("enter your number "))
sum = 0
for i in range(1,n+1):
    sum = sum + i
print(f"your sum till {n} is {sum}")
# factorial of number
'''
# factorial
'''
n  = int(input("enter your number "))
fact = 1
for i in range(1,n+1):
    fact = fact * i
print(f"your factorial of number {n} is {fact}")
'''

# print the sum of all the even and odd numbers in a range

'''
n = int(input("enter your number "))
even  = 0
odd = 0 
for i in range(1,n+1):
    if i%2==0:
        even = even + i
    else:
        odd = odd + i
print(f"your odd sum is {odd} your even sum is {even}")
'''

# print all the numbers which are either divisible by 3 or 5
'''

n = int(input("enter your number "))
for i in range(1,n+1):
    if i%3==0 or i%5==0:
        print(i)

        '''

# print all the factors of a number

'''
n = int(input("enter your number "))
for i in range(1,n+1):
    if n%i==0:
        print(i)
       
         '''

# Q6. Count Vowels in a String

# Take a string as input 
# and count how many vowels (a, e, i, o, u) are present in it.
# Check both lowercase and uppercase 
# vowels without using any string functions.
# Example:
# Input: "AbhiSHEK"
# Output:
# Total vowels: 3  (A, i, E)

'''
text = input("enter your number ")
count = 0
for i in text:
    if i in "AEIOUaeiou":
        count = count + 1
print(count)
'''

#     text = input("inter your name ")
# count = 0
# for i in text:
#     if i in "aeiouAEIOU":
#         count = count + 1
# print(count)


# print the sum of all the factors of a number 
'''
n = int(input("enter your number "))
sum = 0
for i in range(1,n+1):
    if n%i==0:
        sum = sum + i
print(sum)
'''

# accept a number and check it is perfect number or not

# 6 => 1+2+3 = 6 all the factors of 6
'''
n = int(input("enter your number "))
sum = 0
for i in range(1,n//2+1):
    if n%i == 0:
        sum = sum + i
if n == sum :
    print("perfect number ")
else:
    print("not perfect")
    '''
# ==================================
# Break, continue, else
# ==================================


# prime number question

n = int(input("enter your number "))
count = 0
for i in range(1,n+1):
    if n%i==0:
        count = count + 1
if count==2:
    print("prime number ")
else:
    print("not prime")
        

# Take an integer N as input and count how many numbers from 1 to N are divisible by 3.
'''
n = int(input("enter your number "))
for i in range(1,n+1):
    if i%3==0:
        print(f"{i} is divisible")
    else:
        print(f"{i} is not divisible")
'''

# Q2. Find the Largest Among N Numbers
# Take N numbers as input and determine the largest number among them.
'''
n1 = int(input("enter your first number "))
n2 = int(input("enter your second number "))
n3 = int(input("enter your third number "))
n4 = int(input("enter your fourth number "))

if n1>n2>n3>n4:
    print(f"{n1} is largest number")
elif n2>n1>n3>n4:
    print(f"{n2} is largest number")
elif n3>n4>n2>n1:
    print("{n3} is largest number ")
else:
    print(f"{n4} is largest number ")
'''

# =======================
# while loop
# =======================
'''
a = 0
while a < 11:
    print(a)
    a = a + 1 
    '''
'''
a = 10

while a >= 0:
    print(a)
    a = a - 1
'''
'''
a = int(input("enter your number "))
for i in range(1,a+1):
    print(i)
    if i == 6:
        break
'''
'''
for i in range(1,11):
    if i == 6:
        continue
    print(i)
    '''
# print each digit (reverse order)
# break a number into indivisual digits and print them strating from the last digit
'''
a  = 145
while a > 0:
    print(a % 10)
    a = a//10
    '''
# sum of digits
# add all the digit of a number (eg - 123 -> 1+2+3 -> 6)
'''
a = int(input("enter your number "))
s = 0
while a > 0:
    s = s + a % 10
    a = a//10

print(f"your sum of digit is {s}")
'''
# reverse a number 
# input a number and revrse its digits (eg- 123 -> 321)
'''
a = int(input("enter your number "))
rev = 0
while a > 0:
    rev = rev * 10 + a % 10
    a = a//10

print(f"your reverse number will be {rev}")

'''
# check your number is palindrome or not  #eg --> 1441
'''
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
    '''
# automorphic number eg --> 25 * 25 = 625 the last  digit is same
'''
a = int(input("enter your number "))
copy = a
square = a**2 #625
count = 0

while a > 0:
    count = count + 1
    a = a//10
extract = square % (10**count)

if extract == copy:
    print("your number is automorphic")
else:
    print("your number is not automorphic")
    '''


# approach 2 
'''
n = int(input("Please tell your number :- "))

for i in range(2,n//2+1):
    if n%i == 0:
        print("your number is composite")
        break
else:
    print("your number is prime")

'''

# HCF of 2 numbers 
'''
a = int(input("please tell your first number:- "))
b = int(input("please tell your second number:- "))
if a > b:
    for i in range(b,0,-1):
        if a%i ==0 and b%i ==0:
            print(f"HCF is {i}")
            break
else:
    for i in range(a,0,-1):
        if a%i ==0 and b%i ==0:
            print(f"HCF is {i}")
            break
'''

# LCM of 2 numbers 
'''

a = int(input("please tell your first number:- "))
b = int(input("please tell your second number:- "))
if a > b:
    for i in range(1,a+1):
        if a*i % b == 0:
            print(f"LCM is {a*i}")
            break
else:
    for i in range(1,b+1):
        if b*i % a == 0:
            print(f"LCM is {b*i}")
            break

'''
#  print all the strong number in a range (1 - n)
'''
a = int(input("enter your range "))

for j in range(1, a+1):
    n = j
    copy = n
    sum = 0

    while n > 0:
        z = n % 10
        fact = 1

        for i in range(1, z+1):
            fact = fact * i

        sum = sum + fact
        n = n // 10

    if sum == copy:
        print(copy)
'''
# print multiplication table 
'''
n = int(input("enter your number "))
i = 1
while n > 11:
    print(f"{n} * {i} = {n*i}")
    '''
# factorial of numbers
'''
n = int(input("enter your number "))
if n<0:
    print("fact is not defined")
else:
    fact = 1
    i = 1
    while i<=n:
        fact = fact * i
        i+=1
    print(fact)

'''
    #  take an integer n as input and calculate the product of all 
    # odd numbers from 1 to n
'''
n = int(input("enter your number "))
product = 1
i= 1
while i<=n:
    if i % 2!=0:
            product *=1
    i +=1

print(product)
'''

# keep taking integers as input from the user and keep adding
# them stop wehn the user enters 0 and 
'''
ans = 0
while True :
    n = int(input("enter your number:-  "))
    if n == 0:
        break 
    else:
        ans+=n
print(ans)
'''
# perfect number
''' 
n = int(input("Enter your number: "))
sum = 0

for i in range(1, n):
    if n % i == 0:
        sum = sum + i

if sum == n:
    print("Perfect Number")
else:
    print("Not a Perfect Number")
    
    '''

# creating game via if else
'''
n = int(input("enter your number "))
secret_number = 5
if n == 5:
    print("you won")
else:
    print("you loss")

'''
# creating game via for loop and while loop
'''
import random
secret = random.randint(1,100)

attempt = 0
guess = None

print('Guess the number between 1 and 100')

while guess != secret:
    guess = int(input("enter your guessed number "))
    attempt += 1

    if guess < secret:
        print('too low')
    elif guess > secret:
        print('too high!')
print('correct ! you guessed')
'''

#  head or tail game
'''
import random
score = 0
guess = input('"enter your haed or tail"(h/t) :- ')
while guess == random.choice(['h', 't']):
    score +=1
    print('correct',score)
    guess = input('head or tails? (h/t) :- ')
print('wrong ! game over',"final score",score)
'''
#  
'''
n = int(input("enter your number "))
d = int(input("enter your d"))
count = 0

while n>0:
    digit = n%10
    if digit == d:
        count += 1
    n = n//10
'''

'''
n = input("Enter a tex : ")
i =0
count = 0
while i < len(n):
    if n[i] in "aeiouAEIOU":
        count =count + 1
    i = i+1
print("Total vowels:",count)
'''

#  Q1. Weekly Rainfall

# The weather of a city is recorded for 7 days. Enter `R` for a rainy day and `N` for a dry day.

# Write a program to find the total number of rainy days and dry days.

# **Sample input:** R N N R R N R

# **Sample output:** Rainy = 4, Dry = 3

'''
rainy = 0
dry = 0
day = 1

while day <= 7:
    a = input(f"Day {day} (R/N): ")
    if a == "R":
        rainy += 1
        day += 1
    elif a == "N":
        dry += 1
        day += 1
    else:
        print("Invalid input! Sirf R ya N enter karein.")
        # yahan day += 1 nahi kiya, taaki galat input ka din dubara poocha jaaye
print(f"Rainy = {rainy}, Dry = {dry}")

'''

#  Q2. Exam Result Check

# A teacher enters the marks of 10 students. A student who scores 40 or more passes.

# Write a program to find how many students passed and how many failed.

# **Sample input:** 35 78 40 22 90 55 39 41 60 28

# **Sample output:** Passed = 6, Failed = 4
'''
passs = 0
fail = 0

for i in range(1,11):
    n = int(input("enter your marks "))
    if n > 40:
        passs = passs + 1
    else:
        fail = fail + 1
print(f"pass = {passs}")
print(f"fail = {fail}")

'''
# take an integer N as input and print its first and last digit
'''
n  =int(input("enter your number "))

f = n
l = n%10
while f>=10:
    f = f//10

print(f+l)
'''
# take an integer n as input reverse it and print the sum of the 
# original and the revrsed number
# eg  123 + 321 = 444 
# 1+3 2+2 3+1 = 444
'''
n = int(input("enter your number ")) 
copy = n
rev = 0

while copy>0:
    digit = copy%10
    rev = rev*10 + digit 
    copy = copy//10
print(n + rev)
'''

# armstrong number
'''
num = int(input("Enter a number: "))

temp = num
power = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** power
    temp = temp // 10

if total == num:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
    '''

# armstrong number from for loop
'''
n = int(input("Enter a number: "))

temp = n
digits = len(str(n))
total = 0

for i in str(n):
    total = total + int(i) ** digits

if total == temp:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")

    '''

### Q3. Daily Steps Tracker

# A person records their steps for 7 days.

# Write a program to find:

# - The total steps
# - The lowest steps recorded in a day
# - The number of days with 6000 or more steps

# **Sample input:** 5000 7200 6100 3000 8000 6000 4500

# **Sample output:** Total = 39800, Lowest = 3000, Goal days = 4
'''
lowest = 0
total = 0
goal_day = 0

for i in range(1,8):
    n = int(input("enter your steps "))
    if n > 6000:
        goal_day = goal_day + 1
    elif n > i:
        lowest = lowest + 1
    else:
        total = total + i
        
print(f"your goal day is {goal_day}")
print(f"your lowest streps are = {lowest}")
print(f"your total steps are {total}")

'''
# Q4. Petrol Pump Sales

# At a petrol pump, the litres of petrol filled by each vehicle are entered. Entries continue until the user enters '-1'.

# Write a program to find:

# - The number of vehicles
# - The total litres of petrol sold
# - The number of vehicles that filled more than 20 litres

# **Sample input:** 10 25 30 5 20 -1

# **Sample output:** Vehicles = 5, Total = 90 litres, More than 20 litres = 2

'''
vehicles = 0
total = 0
count = 0

while True:
    litres = int(input("Enter petrol litres (-1 to stop): "))

    if litres == -1:
        break

    vehicles = vehicles + 1
    total = total + litres

    if litres > 20:
        count = count + 1

print("Vehicles =", vehicles)
print("Total =", total, "litres")
print("More than 20 litres =", count)

'''

# Q5. Quiz Result

# A quiz has 10 questions. For each question, enter `C` for Correct or `W` for Wrong.

# Calculate the percentage and display whether the student passes (60% or more) or fails.

# **Sample input:** C W C C W C C C W C

# **Sample output:** Score = 70%, Pass

'''
correct = 0

for i in range(1, 11):
    n = input("Enter C for Correct or W for Wrong: ")

    if n == "c":
        correct = correct + 1

percentage = (correct / 10) * 100

if percentage >= 60:
    print("Score =", percentage, "%")
    print("Pass")
else:
    print("Score =", percentage, "%")
    print("Fail")
'''


### Q6. Daily Water Intake Goal

# A person needs to drink 3000 ml of water in a day. Each time they drink, 
# they enter the amount in ml. The loop continues until the total reaches 3000 ml or more.

# Write a program to find:

# - How many times they drank water
# - The total amount of water consumed
# - Print "Goal Achieved" at the end

# **Sample input:** 500 600 700 800 600

# **Sample output:** Times = 5, Total = 3200 ml, Goal Achieved

'''
times = 0 
total = 0

for i in range(1,10):
    n = int(input("enter your amount "))
    if times == n:
        times = times + 1
    else:
        totalo = total + i

print(f"times = {times}")
print(f"total = {total},Goal achieve")

'''

# take a number as input and and check wheather its dogits are in strickly increasing order from left to right
'''

n= int(input("enter your number "))
ans = "yes"
while n>=10:
    l = n % 10
    b = (n//10) % 10

    if b>= l:
        ans = "no"
    n = n//10

print(ans)

'''

# 11 Digits in Increasing Order

# Take an integer N as input and check whether its digits are in
# strictly increasing order from left to right.

# Example:
# Input: 1357
# Output: Yes
# (Explanation: 1 < 3 < 5 < 7)

# Input: 1337
# Output: No

"""

n = int(input("Enter a number:"))
ans = "yes"

while n>=10:
    l = n% 10
    b = (n//10) % 10
    
    if b>= l:
        ans = "no"
    n = n//10

print(ans)

"""
# Q12. Print Fibonacci Series up to N Terms
#
# Take an integer N as input and print the first N terms of the Fibonacci series.
# In Fibonacci series, each number is
# the sum of the previous two numbers (starts with 0, 1).
#
# Example:
# Input: 6
# Output:
# 0 1 1 2 3 5



# Q13. Find the Smallest Digit in a Number
#
# Take an integer N as input
# and find the smallest digit present in it.
#
# Example:
# Input: 64825
# Output: 2


