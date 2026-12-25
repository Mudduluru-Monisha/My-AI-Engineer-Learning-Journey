numbers = list(map(int, input("Enter numbers: ").split()))
reversed_list = []

for index in range(len(numbers)-1,-1,-1):
    reversed_list.append(numbers[index])

print(reversed_list)