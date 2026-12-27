string = input("Enter the string: ").strip()
freq = {}
no = 0

for i in string:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for letter,count in freq.items():
    if count == 1:
        print(letter)
        break

else:
    print("No unique character")