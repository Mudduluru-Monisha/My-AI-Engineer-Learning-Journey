nums = list(map(int,input("Enter numbers: ").split()))
positive_list = []
negative_list = []
even_list = []

for num in nums:
    if num % 2 == 0:
        even_list.append(num)
    if num>0:
        positive_list.append(num)
    else:
        negative_list.append(num)

print(f'positive list: {positive_list}\nnegative list: {negative_list}\neven list: {even_list}')