# Base Implementation of a .csv file reading
# with open("students.csv") as file:
#     for line in file:
#         row = line.rstrip().split(",")
#         print(f"{row[0]} is in {row[1]}")

# 2nd degree implenmentation wrt the student impl.
# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         print(f"{name} is in {house}")

#For a sorted impl
# students =[]

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         students.append(f"{name} is in {house}")

# for student in sorted(students):
#     print(student)


#
# students =[]

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {}
#         student["name"] = name
#         student["house"] = house
#         students.append(student)

# for student in students:
#     print(f"{student['name']} is in {student['house']}")


# For a sorted impl in a dict 
# students =[]

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {"name" : name, "house": house}
#         students.append(student)

# def get_name(student):
#     return student["name"]

# def get_house(student):
#     return student["house"]
# #I'm choosing to use get_house as the sorting key here
# for student in sorted(students, key=get_house, reverse=True):
#     print(f"{student['name']} is in {student['house']}")

# Same thing as above but with the "lambda" keyword
# students =[]

# with open("students.csv") as file:
#     for line in file:
#         name, home = line.rstrip().split(",")
#         student = {"name" : name, "home": home}
#         students.append(student)

# for student in sorted(students, key=lambda student: student["name"], reverse=True):
#     print(f"{student['name']} is from {student['home']}")

# Using csv's reader for grammatical commas
# 

# #Using csv.DictReader
# import csv

# students =[]

# with open("students.csv") as file:
#    reader = csv.DictReader(file)
#    for row in reader:
#        students.append({"name": row["name"], "home": row["home"]})

# for student in sorted(students, key=lambda student: student["name"], reverse=True):
#     print(f"{student['name']} is from {student['home']}")

# Writing to a .csv file using writer
# import csv

# name = input("What's your name ? ")
# home = input("What's your home? ")

# with open("student.csv", "a") as file:
#     writer = csv.writer(file)
#     writer.writerow([name, home])

# Writing to a .csv file using DictWriter
import csv

name = input("What's your name ? ")
home = input("What's your home? ")

with open("student.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})