students = {
    "Anu": {"Math": 80, "Python": 90},
    "Ravi": {"Math": 95, "Python": 85},
    "Priya": {"Math": 70, "Python": 80}
}

report = {}

for name,marks in students.items():
    report[name] = {'total': sum(marks.values()), 'avg': ((sum(marks.values()))/len(marks))}

print(report)