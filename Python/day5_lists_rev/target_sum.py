nums = list(map(int,input("Enter the numbers: ").split()))
target = int(input("Enter the number: "))
target_sum_list = []

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j] == target:
            if [nums[i],nums[j]] not in target_sum_list and [nums[j],nums[i]] not in target_sum_list:
                target_sum_list.append([nums[i],nums[j]])

print(target_sum_list)