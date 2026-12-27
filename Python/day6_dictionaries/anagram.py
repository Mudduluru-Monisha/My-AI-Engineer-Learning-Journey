words = input("Enter the words: ").split()

groups = {}

for word in words:
    key = ''.join(sorted(word))

    if key in groups:
        groups[key].append(word)
    else:
        groups[key] = [word]

print(list(groups.values()))
