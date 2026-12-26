nums = [10,20,30,40,50]
a = nums
nums.append(60)
a.append(100)
nums.insert(2,25)
nums.remove(40)
nums.extend([70,80])
nums.pop()
print(a,nums)