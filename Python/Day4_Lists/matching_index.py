numbers = list(map(int, input("Enter the numbers: ").split()))
target = int(input('Enter the target number: '))
indices = []

for index in range(len(numbers)):
    if numbers[index] == target:
        indices.append(index)

print(indices)