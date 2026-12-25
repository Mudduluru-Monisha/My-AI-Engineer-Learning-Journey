str1= input('Enter a string: ')
str2= input('Enter a string: ')
is_anagram = True

if str1.strip() == '' or str2.strip() == '':
    print('Invalid input')

else:
    for i in str2.lower():
        if i not in str1.lower() and i != ' ':
            is_anagram = False
    
    if is_anagram == True:
        print('Anagram')
    else:
        print('Not Anagram')
