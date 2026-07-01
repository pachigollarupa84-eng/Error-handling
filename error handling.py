#error handling 
'''1. Syntax error - compilation error
    2. Runtime error - during execution time - value,name error
    3. Logical error - error in logic (it can't visible)  '''
#1.Syntax error - mistake at building
'''for i in range(10):  #correct code
    print(i)'''

'''for i in range(10)
    print(i)'''
    
'''for i in range(10)
    print(i'''

'''for i in range(10):
print(i)'''

'''for i in range(10:
    print(i)'''

'''print("python)
print(python")
print("python"
pint("python")'''

#2.Runtime error - miskate while the program
'''a=int(input("Enter a value"))   #taking float value instead of int or 20/0 or taking string instead of int 
b=int(input("Enter b value"))
print(a//b)'''

'''print(10/0)
print(123123/0)'''

'''x=int("abcd")
print(x)'''

'''x=complex("lathasri")
print(x)'''

'''a=[1,2,3,4,5,6,7,8,9]
print(a[67])
print(a[20])''' 


#3.logical error - thinking/logic mistake
'''a=10   #correct code
if a>5:
    print("True")'''

'''a=10    
if a<5:  #false statement so logic is error
    print("True")'''

'''marks=[80,69,98,50,87]
avg=sum(marks)/10  #logic error it is - sum(marks)/no of marks 
print(avg)'''

'''length=5
breadth=4
area=2*(length+breadth) #logic error it is - legth * breadth
print(area)'''

#TASK
#1.Write a program that takes two numbers from the user and prints their sum
'''name=input("Enter your name: ")  #runtime error 
marks=list(map(int,input("Enter 5 subject marks: ").split(" ")))  #Taking str
print(f" Your name is {name}")
print(f"Your marks is {marks}")
print("Sum of marks: ",sum(marks))
print("Average of marks: ",sum(marks)/5)'''

#2.Write a program that takes a number from user and prints whether it is even or odd
'''n=int(input("Enter your number: ")) #logic error
if n==2:       #it is n%2==0
    print("Even Number")
elif n!=2:
    print("Odd Number")'''












































