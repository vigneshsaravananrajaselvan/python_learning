max_marks = 0
top_student = ""
for i in range(2):
    data = input().split('#')
    name = data[0]
    total = int(data[1]) + int(data[2]) + int(data[3])
    if total > max_marks:
        max_marks = total
        top_student = name
print(top_student)