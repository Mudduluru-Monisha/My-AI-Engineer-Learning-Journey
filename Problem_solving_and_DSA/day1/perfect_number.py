num = int(input('Enter a number: '))
total = 0

if num <= 0:
    print('Invalid input')

else:
    for i in range(1,(num//2) + 1):
        if num%i == 0:
            total += i

    if total == num:
        print(f'{num} is a perfect number')
    else:
        print(f'{num} is not a perfect number')