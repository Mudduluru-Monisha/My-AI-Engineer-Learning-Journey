numbers = list(map(int, input("Enter numbers: ").split()))
total = 0
count = len(numbers)

if len(numbers) == 0:
    print('Invalid input')

else:
    maximum = numbers[0]
    minimum = numbers[0]
    
    for i in range(len(numbers)):
        if numbers[i] > maximum:
            maximum = numbers[i]

        if numbers[i] < minimum:
            minimum = numbers[i]

        total += numbers[i]

    average = total/count
    print(f'{minimum}, {maximum}, {total}, {count}, {average:.2f}')