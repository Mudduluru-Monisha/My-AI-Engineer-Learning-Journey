nums = list(map(int, input("Enter the numbers: ").split()))

if not nums:
    print("Longest segment: []")
    print("Length: 0")
else:
    current_segment = [nums[0]]
    longest_segment = [nums[0]]

    for i in range(1, len(nums)):
        if nums[i] > nums[i-1]:
            current_segment.append(nums[i])
        else:
            current_segment = [nums[i]]

        if len(current_segment) > len(longest_segment):
            longest_segment = current_segment.copy()

    print("Longest segment:", longest_segment)
    print("Length:", len(longest_segment))