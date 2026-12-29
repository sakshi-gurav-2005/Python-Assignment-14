# Program that accepts two numbers and return large number using lambda : 


Num1=int(input("Enter first number : "))
Num2=int(input("Enter second number : "))

ChkGreater=lambda Num1, Num2 : "Num1 is large number " if Num1>Num2 else "Num2 is not a large number"
result=ChkGreater(Num1,Num2)
print(result)
