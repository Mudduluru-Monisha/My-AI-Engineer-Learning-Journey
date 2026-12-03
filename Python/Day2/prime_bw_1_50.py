count = 0

for i in range(2,51):
    is_prime = True

    for j in range(2,i):
        if i%j==0:
            is_prime = False
    
    if is_prime==True:
        print(i, end=' ')
        count = count+1

print(f"There are {count} prime numbers in 1-50")