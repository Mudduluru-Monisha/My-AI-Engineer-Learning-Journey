string = input('Enter a string: ')
upper_count = 0
lower_count = 0

if string.strip() == '':
    print(f'Lower count:{lower_count}, upper count:{upper_count}')
else:
    for i in string:
        if i.isalpha() and i.isupper():
            upper_count += 1
        elif i.isalpha():
            lower_count += 1 
        else:
            pass
    print(f'Lower count:{lower_count}, upper count:{upper_count}')
