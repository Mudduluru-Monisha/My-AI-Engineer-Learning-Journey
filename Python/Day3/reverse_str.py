string = input('Enter a string: ')
str1 = ""
if string == "":
    print("")
else:
    for i in range(len(string)-1,0,-1):
        str1 = str1 + string[i]

    str1 = str1 + string[0]
    print(str1)

