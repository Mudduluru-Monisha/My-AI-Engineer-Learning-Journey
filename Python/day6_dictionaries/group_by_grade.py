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
        grades[grade].append(name)
    else:
        grades[grade] = [name]
print(grades)