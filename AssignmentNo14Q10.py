# Program that accept 3 numbers anf return large number from them using procedural programming : 

def LargeNum():
    Num1=int(input("Enter first number : "))
    Num2=int(input("Enter second number : "))
    Num3=int(input("Enter third number : "))

    if Num1>Num2 and Num1>Num3:
        print("Num1 is large number ")

    elif Num2>Num1 and Num2>Num3:
        print("Num2 is large number ")

    else:
        print("Num3 is large number ")

LargeNum()