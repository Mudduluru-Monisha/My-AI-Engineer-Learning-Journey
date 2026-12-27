students = {
    "Anu": "A",
    "Ravi": "B",
    "Priya": "A",
    "Kiran": "C",
    "Sneha": "B"
}
grades = {}
for name,grade in students.items():
    if grade in grades:
        grades[grade] = grades[grade].extend(name) #messed up here
    else:
        grades[grade] = [name]
print(grades)