list1 = list(map(int,input("Enter the numbers: ").split()))
list2 = list(map(int,input("Enter the numbers: ").split()))
i = 0
j = 0
merged_list = []

while i < len(list1) and j < len(list2) :
    if list1[i] < list2[j]:
        merged_list.append(list1[i])
        i += 1
    else:
        merged_list.append(list2[j])
        j += 1

merged_list.extend(list1[i:])
merged_list.extend(list2[j:])

print(merged_list)



