string = input('Enter a string: ').strip()
count = 1

if string == '':
    print(0)

else:
    for i in range(len(string)-1):
        if string[i].isspace() and not string[i+1].isspace():
            count+=1

    print(count)