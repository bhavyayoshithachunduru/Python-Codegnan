#Print numbers from 1 to 10
"""for i in range(1,11):
    print(i)"""

#print numbers from 10 to 1
"""for i in range(10,0,-1):
    print(i)"""

#Print number from 1 to 50
"""for i in range(1,51):
    print(i)"""

#Print all even numbers between 1 and 100.
"""for i in range(0,101,2):
    print(i)"""

#Print all odd numbers between 1 and 100.
"""for i in range(1,102,2):
    print(i)"""

#Print multiples of 5 between 1 and 50.
"""for i in range(0,55,5):
    print(i)"""

#Print numbers divisible by both 3 and 5 from 1 to 100 
"""for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)"""

#Multiplication Table      
"""num=int(input("Enter Given Number:"))
for i in range(1,11):
    print(num,"*",i,"=",num*i)"""

#Print squares of numbers from 1 to 10.
"""for i in range(1,11):
    print(i**2)"""

#Print cubes of numbers from 1 to 10.
"""for i in range(1,11):
    print(i**3)"""

#Find the sum of numbers from 1 to N.
"""n=int(input("Enter number"))
total=0
for i in range(1,n+1):
    total+=i
    print(total)"""

#Find the sum of even numbers between 1 and N.
"""n=int(input("Enter Number"))
total=0
for i in range(0,n+1,2):
    total=total+i
    print(total)"""
#Find the sum of odd numbers between 1 and N.
"""n=int(input("Enter number:"))
total=0
for i in range(1,n+1,2):
    total+=i
    print(total)"""

#Count how many numbers are divisible by 3 between 1 and N
"""n=int(input("Enter number:"))
count=0
for i in range(1,n+1):
    if i%3==0:
        count+=1
print("Count=",count)"""

#Count positive, negative and zero values from a given set of numbers
"""n=[2,-6,0,4,-18,37,-14,12,7,-99,101,0,27]
positive=0
negative=0
zero=0
for i in n:
    if i>0:
        positive+=1
    elif i<0:
        negative+=1
    else:
        zero+=1
print("Positive:",positive)
print("Negative:",negative)
print("Zero:",zero)"""

#Find the largest number among N input numbers.
"""a=[1,2,3,4,5,6,7,8,9,0]
greater=a[0]
for i in a:
    if i>greater:
        greater=i
print(greater)"""

#Find the smallest number among N input numbers.
"""a=[2,3,4,5,6,7,8,1]
smaller=a[0]
for i in a:
    if i<smaller:
        smaller=i
print(smaller)"""

#Check whether a number is prime using a loop.

"""n=int(input("Enter Number:"))
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
if count==2:
    print("Prime")
else:
    print("Not Prime")"""
    
#Print all prime numbers between 1 and 100

"""for n in range(1,101,1):
    count=0
    for i in range(1,+n+1):
        if n%i==0:
            count+=1
    if count==2:
        print(i)"""

#Find the factorial of a given number.



#Find Duplicate elements
"""a=[1,7,6,5,4,3,2,1]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i] == a[j]:
            print(a[i])"""


#Remove Duplicates
"""a = [9,7,6,5,4,9,7,6]
b=[]
for i in a:
    count=0
    for j in a:
        if i == j:
            count+=1
    if count == 1:
        b+=[i]
print(b)"""

#name repeated words in dict with repeated words

"""a="yoshitha"
b={}
for i in a:
    if i in b:
        b[i] += 1
    else:
        b[i]=1
        
print(b)"""

#runtime
"""a=input("Enter a String:")
b={}
for i in a:
    if i in b:
        b[i]+=1
    else:
        b[i]=1
print(b)"""

#-------------------Using while--------------#

#Print numebrs from 1 to 10
"""i=1
while i<=10:
    print(i)
    i=i+1"""
#Print numebrs from 10 to 1
"""i=10
while i>=1:
    print(i)
    i=i-1"""
#print even numbers
"""i=0
while i<=100:
    print(i)
    i=i+2"""

#Print all odd numbers
"""i=1
while i<=100:
    print(i)
    i=i+2"""

#Print nultiples of 3:
"""i=1
while i<=100:
    if i%3==0:
        print(i)
    i=i+1 """ 

#Print numbers that are divisible by both 2 and 3
"""i=1
while i<=100:
    if i%2==0 and i%3==0:
        print(i)
    i+=1"""

#print squates from 1 to 10
"""i=1
while i<=10:
    print(i**2)
    i=i+1"""
#Print cubes from 1 to 10:
"""i=1
while i<=10:
    print(i**3)
    i=i+1"""


#-----------Patterns------------#

"""n=5
for i in range(n,0,-1):
    for j in range(n):
        print(j,end=" ")
    print()"""


"""for i in range(2):
    for j in range(10,4,-1):
        print(j,end=" ")
    print()"""
    
"""for i in range(3):
    for j in range(-1,-4,-1):
        print(j,end=" ")
    print()"""
    
"""for i in range(4):
    for j in range(2,9,2):
        print(j,end=" ")
    print()"""
    
"""for i in range(5):
    for j in range(10,1,-2):
        print(j,end=" ")
    print()"""
    
"""for i in range(3):
    for j in range(3,10,3):
        print(j,end=" ")
    print()"""

"""for i in range(3,10,3):
    for j in range(3):
        print(i,end=" ")
    print()"""


"""for i in range(5):
    for j in range(5,0,-1):
        print(j,end=" ")
    print()"""

#--------------Patterns Using While------------#
"""i=1
while i<=5:
    j=1
    while j<=5:
        print("*", end=" ")
        j+=1
    print()
    i+=1"""

"""i=1
while i<=5:
    j=1
    while j<=5:
        print(i,end=" ")
        j+=1
    print()
    i+=1"""

"""i=1
while i<=5:
    j=1
    while j<=5:
        print(j,end=" ")
        j+=1
    print()
    i+=1"""

"""i=5
while i>=0:
    j=5
    while j>=0:
        print(i,end=" ")
        j-=1
    print()
    i-=1"""

"""i=5
while i>=0:
    j=5
    while j>=0:
        print(j,end=" ")
        j-=1
    print()
    i-=1"""

"""n=int(input("Enter number:"))
for i in range(1,n+1):
    for j in range(1,11):
        print(i,"*",j,"=",i*j, end="\n")
    print("\n")"""


"""i=1
while i<=5:
    j=1
    while j<11:
        print(i,"*",j,"=",i*j, end="\n")
        j+=1
    print("\n")
    i+=1"""


"""n=int(input("Enter Number:"))
m=int(input("Enter Number2:"))
for i in range(n,0,-1):
    for j in range(m,0,-1):
        print(i,"*",j,"=",i*j, end="\n")
    print("\n")"""


"""for i in range(ord('A'), ord('Z')+1):
    print(chr(i), end=" ")"""
"""for i in range(65,91):
    print(chr(i),end=" ")
print()
for i in range(ord('a'), ord('z')+1):
    print(chr(i), end=" ")"""

"""for i in range(90,64):
    print(chr(i),end=" ")"""

"""x = "DevLopErS"
for i in x:
    if i.isupper():
        print(i, end=" ")"""

"""x = "DevLopErS"
for i in x:
    if i.isupper():
        print(i, end=" ")"""

"""n="DeVelOpERs"
i=0
while i<len(n):
    if n[i].islower():
        print(n[i].upper(),end="")
    if n[i].isupper():
        print(n[i].lower(),end="")
    i+=1"""

"""n="Coder"
i=len(n)-1
while i>=0:
    print(n[i],end="")
    i-=1"""

#palindrome or not
#anagram count without length integer element,palindrome,
