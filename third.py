# Student Marks Analysis - Function Based Approach


# Subject names


subjects = ("Cyber Security", "Science", "English", "Java", "Hindi")

student_list = []



# FUNCTION 1: Calculatr grade

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


# FUNCTION 2: Input student details


def add_student():

    roll = int(input("Enter Roll No : "))
    name = input("Enter Name : ")

    marks = []

    for subject in subjects:

        mark = int(input(f"Enter {subject} Marks : "))
        marks.append(mark)

    total = sum(marks)
    percentage = total / len(subjects)

    grade = calculate_grade(percentage)

    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    return student



# FUNCTION 3: Display student records


def display_students():

    print("\n--------STUDENT RECORDS-------------")

    for student in student_list:

        print(
            f"Roll: {student['roll']} | "
            f"Name: {student['name']} | "
            f"Total: {student['total']} | "
            f"Percentage: {student['percentage']:.2f}% | "
            f"Grade: {student['grade']}"
        )


# FUNCTION 4: Class avarage


def class_average():

    total = sum(
        student["percentage"]
        for student in student_list
    )

    return total / len(student_list)



# FUNCTION 5: Highest Score


def highest_scorer():

    highest = max(
        student["total"]
        for student in student_list
    )

    print("\n--------- HIGHEST SCORER --------")

    for student in student_list:

        if student["total"] == highest:

            print(
                student["name"],
                "-",
                student["total"]
            )



# FUNCTION 6: Lowest Score

def lowest_scorer():

    lowest = min(
        student["total"]
        for student in student_list
    )

    print("\n--------- LOWEST SCORER ----------")

    for student in student_list:

        if student["total"] == lowest:

            print(
                student["name"],
                "-",
                student["total"]
            )



# FUNCTION 7: whole class avarage


def above_average_students():

    avg = class_average()

    print("\n----------- ABOVE CLASS AVERAGE -------------")

    for student in student_list:

        if student["percentage"] > avg:

            print(
                student["name"],
                "-",
                student["percentage"]
            )



# FUNCTION 8: Fail student 


def failed_students():

    print("\n------------- FAILED STUDENTS -------------")

    found = False

    for student in student_list:

        if any(mark < 35 for mark in student["marks"]):

            print(student["name"])
            found = True

    if not found:
        print("No student failed.")



# FUNCTION 9: Grade Dictionary

def grade_dictionary():

    result = {}

    for student in student_list:

        grade = student["grade"]

        result.setdefault(grade, []).append(
            student["name"]
        )

    return result


# FUNCTION 10: Alphabetics names arrange


def alphabetical_names():

    # Original student_list remains unchanged

    names = [
        student["name"]
        for student in student_list
    ]

    sorted_names = sorted(names)

    print("\n----------- ALPHABETICAL NAMES ------------")

    for name in sorted_names:
        print(name)



# FUNCTION 11: Second Highest scrore


def second_highest():

    highest = float("-inf")
    second = float("-inf")

    for student in student_list:

        total = student["total"]

        if total > highest:

            second = highest
            highest = total

        elif highest > total > second:

            second = total

    print("\n------------- SECOND HIGHEST -----------")

    if second == float("-inf"):

        print("Second highest scorer not available.")

    else:

        for student in student_list:

            if student["total"] == second:

                print(
                    student["name"],
                    "-",
                    second
                )


# FUNCTION 12: Highest Average Subject


def highest_average_subject():

    subject_averages = []

    for i in range(len(subjects)):

        total = sum(
            student["marks"][i]
            for student in student_list
        )

        average = total / len(student_list)

        subject_averages.append(average)

    highest = max(subject_averages)

    index = subject_averages.index(highest)

    print("\n------------------ HIGHEST AVERAGE SUBJECT ------------")

    print(
        subjects[index],
        "- Average:",
        f"{highest:.2f}"
    )



# FUNCTION 13: Duplicate names


def duplicate_names():

    seen = set()
    duplicates = set()

    for student in student_list:

        name = student["name"].strip().lower()

        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)

    print("\n---------- DUPLICATE NAMES --------------")

    if duplicates:

        for name in duplicates:
            print(name)

    else:

        print("No Duplicate")



# MAIN PROGRAM


number_of_students = int(
    input("Enter Number of Students: ")
)


# Input students

for i in range(number_of_students):

    print(f"\n===== STUDENT {i + 1} =====")

    student = add_student()

    student_list.append(student)


# Display Records

display_students()


# Class Average

avg = class_average()

print("\n------------ CLASS AVERAGE ----------------")

print(f"{avg:.2f}%")


# Highest

highest_scorer()


# Lowest

lowest_scorer()


# Above Average

above_average_students()


# Failed Students

failed_students()


# Grade Dictionary

print("\n------------ GRADE DICTIONARY ----------------")

print(grade_dictionary())


# Alphabetical Names

alphabetical_names()


# Second Highest

second_highest()


# Highest Average Subject

highest_average_subject()


# Duplicate Names

duplicate_names()