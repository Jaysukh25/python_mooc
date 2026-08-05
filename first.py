# -*- coding: utf-8 -*-
"""
Created on Wed Jul 29 16:52:27 2026

@author: Sarvaiya jaysukh
"""

student = int(input("Enter number of student : "))

for i in range(student):

    print("\n-------------------------------------------")
    print("Enter Detail of Student", i + 1)
    print("---------------------------------------------")

    Roll_no = input("Enter Roll No:")
    Name = input("Enter the Name:")
    Age = input("Enter the Age:")

    s1 = int(input("Enter the 1 Subject Marks:"))
    s2 = int(input("Enter the 2 Subject Marks:"))
    s3 = int(input("Enter the 3 Subject Marks:"))
    s4 = int(input("Enter the 4 Subject Marks:"))
    s5 = int(input("Enter the 5 Subject Marks:"))

    marks = s1 + s2 + s3 + s4 + s5

    percentage = marks * 100 / 500

    print("=============================================")
    print("Roll_No:", Roll_no)
    print("Name:", Name)
    print("Age:", Age)
    print("Marks:", marks)
    print("Percentage:", percentage)

    print(f"My name is {Name}")

    if s1 >= 40 and s2 >= 40 and s3 >= 40 and s4 >= 40 and s5 >= 40:
        print("Result: Passed")
    else:
        print("Result: Fail")