original_num = int(input('Enter a number: '))
num = original_num
rev=0

if num<0:
    print('Enter a positive number')

else:
    while num!=0:
        digit = num % 10
        rev = rev*10 + digit
        num = num//10

    if rev == original_num:
        print(f'{original_num} is a palindrome')
    else:
        print(f'{original_num} is not a palindrome')