words = list(map(str,input('enter the words: ').split()))
list1 = []

for i in range(len(words)):
    for j in range(i+1,len(words)):
        if sorted(words[i]) == sorted[words[j]]:
            list1.append(words[i])