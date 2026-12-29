# Program that accept two numbers and return addition of that using lambda : 

Num1=int(input("Enter the first number : "))
Num2=int(input("Enter the second number : "))

Addition=lambda Num1, Num2 : Num1 + Num2 
result=Addition(Num1,Num2)
print("Addition of two number is : ",result)
