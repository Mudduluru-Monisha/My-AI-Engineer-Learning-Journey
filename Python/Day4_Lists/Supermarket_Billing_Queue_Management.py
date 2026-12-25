""" Problem statement
You are developing a simple queue management system for a supermarket. 
Every customer entering the billing queue is assigned an integer token number.

The supermarket cashier needs a program to manage customers in the queue based on different situations.

Sometimes a new customer joins the queue, a priority customer needs to be placed at a specific position, 
a customer decides to leave without billing, or the cashier completes billing for a particular customer.

Your responsibility is to develop a Python program that handles all these situations using list operations. """

tokens = list(map(int,input("Enter customer tokens: ").split()))
operation = input('Enter operation: ').lower()

if operation == 'append':
    token = int(input('Enter customer token: '))
    tokens.append(token)
    print(f'Updated queue: {tokens}')

elif operation == 'insert':
    index = int(input("Enter index: "))

    if index > len(tokens) or index < 0:
        print("Invalid index")
    else:
        token = int(input("Enter customer token: "))
        tokens.insert(index,token)
        print(f'Updated queue: {tokens}')

elif operation == 'remove':
    token = int(input("Enter customer token: "))

    if token not in tokens:
        print("Customer not found")
    else:
        tokens.remove(token)
        print(f'Updated queue: {tokens}')

elif operation == 'pop':
    index = int(input("Enter index: "))

    if index<0 or index>=len(tokens):
        print('Invalid index')
    else:
        popped_value = tokens.pop(index)
        print(f'Updated queue: {tokens}, removed {popped_value}')

else:
    print("Enter a valid operation")

