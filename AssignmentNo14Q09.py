# Program that accept two numbers and return multiplication  of that using lambda : 


Num1=int(input("Enter the first number : "))
Num2=int(input("Enter the second number : "))

Multiplication=lambda Num1, Num2 : Num1 * Num2 
result=Multiplication(Num1,Num2)
print("Multilpication of two number is : ",result)
