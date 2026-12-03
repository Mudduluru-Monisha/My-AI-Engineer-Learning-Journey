original_num = int(input('Enter number: '))
num = abs(original_num)
sum=0
while num!=0:
    r=num%10
    num=num//10
    sum=sum+r
print(f'Sum of the digits of {original_num} is {sum}')
