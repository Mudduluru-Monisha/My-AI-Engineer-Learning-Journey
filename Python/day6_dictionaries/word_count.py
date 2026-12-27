sentence = input("Enter the sentence: ").lower()
list = sentence.split()
dictionary = {}

if sentence.strip() == '':
    print("Empty sentence")

else:
    for word in list:
        if word in dictionary:
            dictionary[word] += 1
        else:
            dictionary[word] = 1 

print(dictionary) # didn't know what to use to ignore punctuation

