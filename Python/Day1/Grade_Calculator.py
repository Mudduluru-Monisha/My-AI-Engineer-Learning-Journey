name = input("Enter your name: ")
marks = int(input('Enter your marks: '))
if marks>=35 and marks<=100:
    if marks>=90 and marks<=100:
        print('Grade: A+')
    elif marks>=80:
        print('Grade: A')
    elif marks>=70:
        print('Grade: B')
    elif marks>=60:
        print('Grade: C')
    elif marks>=50:
        print('Grade: D')
    else:
        print('Grade: E')
    print('Result: Pass')

elif marks>=0 and marks<=35:
    print('Grade: F')
    print("Result: Fail")

else: 
    print('Invalid Error. Enter marks between 0 and 100')
