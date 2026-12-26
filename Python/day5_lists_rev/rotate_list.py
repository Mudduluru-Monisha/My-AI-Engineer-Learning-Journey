list1 = list(map(int,input("Enter the numbers: ").split()))
k = int(input("Enter the number: "))

if k > len(list1):
    k = k % len(list1) 

while k != 0:
    pop_num = list1.pop()
    list1.insert(0,pop_num)
    k -= 1

print(list1)