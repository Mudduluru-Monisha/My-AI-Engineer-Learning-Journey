num = int(input('Enter a number: '))
a=0
b=1
if num==0:
    print('No terms to display')
elif num>0:
    for i in range(0,num):
        c=a+b
        print(a)
        a=b
        b=c
else:
    print("Enter non-negative integer")