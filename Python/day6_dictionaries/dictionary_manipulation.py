student = {
    "name": "Monisha",
    "age": 21,
    "course": "AI"
}

student['city'] = 'zimbabwe'
student.update({'age': 23, 'course': 'AI Engineering'})
print(student.get('phone_number','Not available'))
print(f'keys: {student.keys()}')
print(f'Values: {student.values()}')
print(f'key-value pairs: {student.items()}')
del student['city']
print(student)