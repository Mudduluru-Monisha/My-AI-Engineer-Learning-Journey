numbers = list(map(int, input("Enter numbers: ").split()))
max1 = float('-inf')
max2 = float('-inf')

for current in numbers:
    if current > max1:
        max2 = max1
        max1 = current
    elif current > max2 and current != max1:
        max2 = current

if max2 == float('-inf'):
    print("The list doesn't contain enough distinct numbers")
else:
    print(f"Largest: {max1}\nSecond largest: {max2}")

    