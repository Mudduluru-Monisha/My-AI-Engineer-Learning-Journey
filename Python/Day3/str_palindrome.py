string = input('Enter a string: ')
str1 = string.strip().lower()
str2 = ""

if string == "" or string.isspace():
    print('Invalid input')

else:
    for i in range(len(str1)-1,0,-1):
        str2 += str1[i]

    str2 += str1[0] 

    if str2 == str1:
        print(f'{string} is a palindrome')
    else:
        print(f'{string} is not a palindrome')
