string = input('Enter a string: ')
str1 = string.lower()
vowel_count = 0
consonant_count = 0

if str1.strip() == '':
    print(f'vowel count:{vowel_count}, consonant count:{consonant_count}')

else:
    for i in str1:
        if i .isalpha():
            if i in 'aeiou':
                vowel_count += 1 
            else:
                consonant_count += 1
        else:
            pass

    print(f'vowel count:{vowel_count}, consonant count:{consonant_count}')
