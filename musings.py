import sys
import random

students = ["Divine", "Hermione", "Harry", "Idolo", "Neil", "Malfoy"]

student = input("Enter student's name ")

match student:
    case "Divine":
        print(students[2])
    case _:
        print(random.choice(students))