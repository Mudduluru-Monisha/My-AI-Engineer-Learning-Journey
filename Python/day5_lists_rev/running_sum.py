nums = list(map(int,input("Enter the numbers: ").split()))
sum = 0
cummulative_list = []

for num in nums:
    sum += num
    cummulative_list.append(sum)

print(cummulative_list)