string = input("Enter a string: ")
character = input("Enter a character: ")
occurence = 0

if character == '' or len(character)>1:
    print('Invalid Character')

else:
    for i in string:
        if i == character:
            occurence += 1 
        else:
            pass
    print(f'Occurence of {character} in {string} is {occurence}')


