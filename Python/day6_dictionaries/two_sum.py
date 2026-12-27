nums = list(map(int,input("Enter the numbers: ")))
target = int(input("Enter the target number: "))

seen = {}

for index, num in enumerate(nums):
    required = target - num

    if required in seen:
        print([seen[required], index])
        break

    seen[num] = index

else:
    print("No pair found")