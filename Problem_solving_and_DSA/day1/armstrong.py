original_num = int(input('Enter a number: '))
num = original_num
total = 0
count = 0

if num < 0:
    print('Invalid input')

else:
    while num != 0:
        count += 1 
        num //= 10

    if count == 0:
        count = 1
    
    num = original_num

    while num != 0:
        r = (num % 10) ** count
        total = total + r
        num = num // 10

    if total == original_num:
        print(f'{original_num} is an armstrong number')
    else:
        print(f'{original_num} is not an armstrong number')