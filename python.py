#Nested conditions
a=int(input()) #Week Day
if a in [1,2]:
    print("Week Start")
elif a in [3,4,5]:    
    print("Midweek")
elif a in [6,7]:    
    print("Weekend")

a=int(input()) #Denominations
b=a//100
c=a%100//50
d=((a%100)%50)//20
e=(((a%100)%50)%20)//10 
print("100 Notes:"+" "+str(b))
print("50 Notes:"+" "+str(c))
print("20 Notes:"+" "+str(d))
print("10 Notes:"+" "+str(e))


#Loops
n=int(input()) #cubes of numbers
for i in range(1,n+1):
    i=i**3
    print(i)

n=int(input()) #Average of N numbers
b=0
for i in range(1,n+1):
    b=b+i 
    c=b/n
print(c)

m=int(input()) #Sum of n numbers
n=int(input())
total=0
for i in range(m,n+1):
    total=total+i
print(total) 

m=int(input()) #Sum of even numbers
n=int(input())
previous_sum=0
for i in range(m,n+1):
    if i%2==0:
        previous_sum=previous_sum+i 
print(previous_sum) 

m=int(input()) #Product of Odd numbers
n=int(input())
previous_product=1 
for i in range(m,n+1):
    if i%2!=0:
        previous_product=previous_product*i 
print(previous_product)  

n=int(input()) #Factorial
factorial=1
for i in range(1,n+1):
    factorial=factorial*i 
print(factorial)  

a=input() #Reverse the characters
for i in reversed(a):
    print(i)

n=int(input()) #Power of numbers
m=int(input())
b=0
for i in range(n):
    b=n**m
print(b)   

n=input() #Armstrong Number
b=len(n)
total=0
for i in n:
    total=total+(int(i)**b)
if total==int(n):
    print("Armstrong Number")
else:
    print("Not an Armstrong Number") 

n=int(input()) #Factors of number
for i in range(1,n+1):
    if n%i==0:
        print(i)

n=int(input()) #Perfect Number
total=0
for i in range(1,n):
    if n%i==0:
       total=total+i
if total==n:
    print("Perfect Number")
else:
    print("Not a Perfect Number")

n=int(input()) #Greatest amoung of N numbers 
c=n
for i in range(n):
    number=int(input())
    if number>c:
        c=number
print(c)        
        

    


#Patterns
n=int(input()) #solid rightangle triangle
for i in range(1,n+1):
    print("* "*i)

a=int(input()) #Square
for i in range(a):
    print("* "*a)

n=int(input())
for i in range(1,n+1):
    if (i==n):
        print("+ "*i)
    else:
        print("* "*i)

n=int(input()) #Inverted rightangled triangle
for i in range(n):
    print(("* ")*(n-i))

n=int(input()) #Two rightangled triangle
for i in range(1,n+1):
    print("* "*i)
for i in range(n):
    print("* "*(n-i))
