original_num = int(input('Enter the number: '))
num = abs(original_num)

count = 0 

if num == 0:
    print(f'There is 1 digit in 0')

else:
    while num!=0:
        r = num%10
        count = count+1
        num = num//10
    print(f'There are {count} digits in {original_num}')