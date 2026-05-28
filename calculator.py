def calculator() :
    a = float(input("enter first number : "))
    op = input("enter operator (= , + , - , * , / ): ")
    b= float(input("enter second number: "))

    if op == '+':
        print("Result: " , a + b)
    elif op == '-' :
        print("Result: ", a - b)
    elif op == '*' :
        print("Result : ", a * b)
    elif op == '/' :
        if b == 0:
            print("Error: we can't divide by zero ")
        else:
            print("Result : ", a / b)
    else :
        print("Error: Invalid operator ")

calculator()