num = int(input('Enter a number: '))
multiples = int(input('Choose no of multiples: '))

if multiples<=0:
    print('Invalid input')

for i in range(1,multiples+1):
    print(f'{num} x {i} = {num*i}')