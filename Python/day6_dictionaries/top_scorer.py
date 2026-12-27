marks = {
    "Anu": 78,
    "Ravi": 92,
    "Priya": 85,
    "Kiran": 89
}
top_marks = 0 
top_scorer = ''

for name,mark in marks.items():
    if mark>top_marks:
        top_marks = mark
        top_scorer = name

print(f'Top scorer: {top_scorer}\nMarks: {top_marks}')