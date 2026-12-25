num = list(map(int,input('Enter numbers: ').split()))
even_list = []
odd_list = []

for i in num:
    if i%2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)

print(f'Even list: {even_list}, Odd list: {odd_list}')