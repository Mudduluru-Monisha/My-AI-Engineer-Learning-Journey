dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 5, 'c': 15, 'd': 40}

merged_dict = {}

for key in dict1:
    if key in dict2:
        merged_dict[key] = dict1[key] + dict2[key]
    else:
        merged_dict[key] = dict1[key]

for key in dict2:
    if key not in merged_dict:
        merged_dict[key] = dict2[key]

print(merged_dict)