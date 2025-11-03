
# mode 
# r - read
# w - write
# a - append
# x - create 
# t - text
# b - byte


# file = open(r"file.txt", 'r', encoding='utf-8')

# print(file.read())
# file.close()
# print(file.read())


# with open('file.txt', 'w') as file:
#     # print(file.read())
#     file.write('Helloo bro!')


# names = []
# heights = []

# with open('president_height.csv', 'r') as file:
#     data = file.readlines()
#     data.pop(0)
#     for each in data:
#         detail = each.split(',')
#         names.append(detail[1])
#         height = int(detail[2].strip('\n'))
#         heights.append(height)
        
# print(names)
# print(heights)


import os

# os.remove('file.txt')
# os.mkdir('Jerry')
# os.rmdir('Jerry')

# print(os.path.dirname(r'C:\sep_python\file.json'))


gradeA = []
gradeB = []

with open('student_grades.csv', 'r') as file:
    data = file.readlines()
    data.pop(0)
    # print(data)
    for each in data:
        score=int(each.split(',')[1])
        
        if score >=70 and score <= 100:
            gradeA.append(each)
        elif score >=60 and score < 70:
            gradeB.append(each)
            
# print(gradeA)

open('gradeA.csv', 'w')
open('gradeB.csv', 'w')
for data in gradeA:
    with open('gradeA.csv', 'a') as file:
        file.write(data)
        
for data in gradeB:
    with open('gradeB.csv', 'a') as file:
        file.write(data)
        
        