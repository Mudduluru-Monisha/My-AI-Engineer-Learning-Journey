num = int(input('Enter number: '))
original_num = num
fact=1
if num<0:
    print('Please enter non negative integer.')

elif num==0 or num==1:
    print(f'Factorial of {num} is 1')
    
else:
    while num!=0:
        fact=fact*num
        num=num-1
    print(f"Factorial of {original_num} is {fact}")
