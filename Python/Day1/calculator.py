num1 = float(input('Enter a number: '))
num2 = float(input('Enter a number: '))
operator = input('Enter operator: ')
if operator == "+":
    print(f'Result: {num1+num2}')
elif operator == "-":
    print(f'Result: {num1-num2}')
elif operator == "*":
    print(f'Result: {num1*num2}')
elif operator == "/":
    if num2==0:
        print('Cannot divide by zero')
    else:
        print(f'Result: {num1/num2}')
elif operator == "%":
    if num2==0:
        print('Cannot divide by zero')
    else:
        print(f'Result: {num1%num2}')
elif operator == "//":
    if num2==0:
        print('Cannot divide by zero')
    else:
        print(f'Result: {num1//num2}')
elif operator == "**":
    if num1==0 and num2<0:
        print('Zero cannot be raised to a negative power.')
    else:
        print(f'Result: {num1**num2}')
else:
    print('Invalid operator')
