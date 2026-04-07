def calculator():
    print("Simple Calculator")
    print("1.Add  2.Subtract  3.Multiply  4.Divide")

    choice=int(input("enter your choice: "))
    a=int(input("Enter First number: "))
    b=int(input("Enter Second number: "))
    
    if choice==1:
        return f'Result: {a+b}'
    elif choice==2:
        return f'Result: {a-b}'
    elif choice==3:
        return f'Result: {a*b}'
    elif choice==4:
        if b!=0:
            return f'Result: {a/b}'
        else:
            return f'{"Cnnot divided by zero"}'
    else:
        return f'{"Invalid choice"}'

print(calculator())
