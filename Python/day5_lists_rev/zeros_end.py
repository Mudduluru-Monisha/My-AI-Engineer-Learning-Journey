nums = list(map(int,input("Enter the numbers: ").split()))

for index in range(len(nums)):
    if nums[index] == 0:
        num = nums.pop(index)
        nums.append(num)

print(nums)