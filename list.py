# multiple elements are store in ones a sequence known as list

#  in built data structure
# 1 list
# 2 tuple
# 3 set
# 4 dictionary
'''
l = [12,13,14,15,16,17,18,19]
print(l)
'''

# superpower of list

# 1 heterogeneous nature

# a list can store anykind of data type at the same time 
'''
a = [12,34.2,"hello",[1,2,3],True,(1,2,3)]
'''
# 2 ordered
'''
a = [1,2,3,4,5,6,7,8,9]
print(a[0:3:1])
'''

# 3 mutable  --> can change any element in a list
'''
a=[10,30,30,40,50]

a[1] = 20
print(a)
'''

# duplicates 
# list can store upicates items
'''
a = [1,1,1,1,1,1,1,1,1]
print(a)
'''

# list traversing
'''
a  = [10,20,30,40,50,60]
'''
# method 1 -> traversing over elements
'''
for i in a:
    print(i)
'''
# method 2 --> iterating over index 
'''
for i in range(5):                   # for i in range(len(a)):
    print(f"{i} --> {a[i]}")             # print(f"{i} --> {a[i]}")
'''
# append 
'''
a = [10,29,30,40,50]
a.append("hello")
print(a)
'''
# clear
'''
a = [10,29,30,40,50]
a.clear("hello")
print(a)
'''
#  copy 


# count
'''
a = [10,10,20,30,40,50,10,49,20,40 ]
print(a.count(10))
'''

# extend
'''
a = [10,29,30,40,50]
a.extend([1,2,3,4,5])
print(a)
'''
'''
a = [10,29,30,40,50]
a.extend(range(100,1001,100))
print(a)
'''

# index
'''
a = [10,29,30,40,50]
a.index([0])
print(a)
'''
# a = [10.30,40,50]
# a = [10.30,40,50]



# pop
'''
a = [10,20,30,40]
a.pop(2)
print(a)
'''
# remove

'''
a = [10,20,30,40]
a.remove(10)
print(a)
'''

# reverse5

'''
a = [10,20,30,40]
a.reverse()
print(a)
'''

# sort
'''
a = [3,13,4,5,6,3,2,45,4]
a.sort()
print(a)
'''
# reverse a list without using reverse
 
'''
a = [1,2,3,4,5,5,6,6,87,8]

for i in range(len(a)-1,-1,-1):
    print(a[i])
    '''

# create a reverse list using a new list

'''
a = [1,2,3,4,5,5,6,6,87,8]
b = []
for i in range(len(a)-1,-1,-1):
    b.append(a[i])
print(b)
'''

# check palindrome

'''
a = [20,30,40,30,20]
b = []
for i in range(len(a)-1,-1,-1):
    b.append(a[i])
if a == b:
    print("palindromic list")
else:
    print("not a palindromic list")
    '''

# palindrome  

'''
a = [10,20,30,30,20,10]
v = len(a)-1
for i in range(0,len(a)//2):
    if a[i] == a[v]:
        v = v - 1 
    else:
        print("not a palindrome ")
        break
else:
    print("palindrome")
    '''
# print mean of digits
'''
m = [1,2,3,4,5]
n = len(m)
sum = 0 
for elem in list:
    sum += elem
print(f"mean is{sum/n}")
'''

# remove duolicates
'''
num = [1,2,3,4,4,5,5,5,6,7]
res = []
for n in num:
    if n not in res:
        res.append(n)
print(res)
''' 