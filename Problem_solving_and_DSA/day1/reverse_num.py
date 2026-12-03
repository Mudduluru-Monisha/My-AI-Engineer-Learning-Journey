original_num = int(input('Enter a number: '))
num = abs(original_num)
rev = 0
while num != 0:
    r = num % 10
    rev = rev*10 + r
    num = num//10

if original_num<0:
    rev=rev*-1

print(rev)