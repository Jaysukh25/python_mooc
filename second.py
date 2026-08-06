# -*- coding: utf-8 -*-
"""
Created on Thu Aug 6 09:10:27 2026

@author: Sarvaiya jaysukh
"""

# Step 1 : Create Lists
names = []
marks = []

# Step 2 : Store 10 Students Name and Marks
for i in range(10):
    print(f"\nEnter Details of Student {i+1}")

    name = input("Enter Student Name : ")
    mark = int(input("Enter Student Marks : "))

    names.append(name)
    marks.append(mark)

# Display Marks List
print(f"\nMarks List : {marks}")

# Step 3 : Convert List into Tuple
marks_tuple = tuple(marks)

print(f"Marks Tuple : {marks_tuple}")

# Step 4 : Store Student Names and Marks in Dictionary
students = {}

for i in range(10):
    students[names[i]] = marks[i]

print(f"\nStudent Dictionary : {students}")

# Step 5 : Find Highest, Lowest and Average Marks
highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

print(f"\nHighest Marks : {highest}")
print(f"Lowest Marks : {lowest}")
print(f"Average Marks : {average}")

# Step 6 : Display Students Scoring Above Average
print("\nStudents Score Above Average:")

for name, mark in students.items():
    if mark > average:
        print(f"{name} : {mark}")

# Step 7 : Remove Duplicate Marks using Set
unique_marks = set(marks)

print(f"\nUnique Marks : {unique_marks}")