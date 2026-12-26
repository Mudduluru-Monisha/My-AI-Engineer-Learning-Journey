nums = list(map(int,input("Enter the numbers: ").split()))
unique_list = []

for num in nums:
    if num not in unique_list:
        unique_list.append(num)

print(unique_list)