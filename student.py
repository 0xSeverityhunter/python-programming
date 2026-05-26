# def main():
#     name, house = get_student()
#     print(f"{name} is from {house}")

# def get_student():
#     name = input("Enter name: ")
#     house = input("Enter house: ")
#     return name, house

# if __name__ == "__main__":
#     main()

# Unpacking a Tuple (They are immutable btw)

# def main():
#     student = get_student()
#     print(f"{student[0]} is from {student[1]}")

# def get_student():
#     name = input("Enter name: ")
#     house = input("Enter house: ")
#     return (name, house)

# if __name__ == "__main__":
#     main()

# Using a Dict and introducing the Padma check
# def main():
#     student = get_student()
#     if student['name'] == "Padma":
#         student['house'] = 'Ravenclaw'
#     print(f"{student['name']} is from {student['house']}")

# def get_student():
#     student = {}
#     student['name'] = input("Enter name: ")
#     student['house'] = input("Enter house:")
#     return student

# if __name__ == "__main__":
#     main()

# Introducing classes

# class Student:
#     ...

# def main():
#     student = get_student()
#     print(f"{student.name} is from {student.house}")

# def get_student():
#     student = Student()
#     student.name = input("Enter name: ")
#     student.house = input("Enter house:")
#     return student

# if __name__ == "__main__":
#     main()

# Specializing even further with __init__ and raising Errors with the 'raise' keyword

# class Student:
#     def __init__(self, name, house):
#         if not name:
#             raise ValueError('Missing name')
#         if house not in ['Hufflepuff', 'Slytherin', 'Gryffindor', 'Ravenclaw']:
#             raise ValueError('Invalid house')
#         self.name = name
#         self.house = house


# def main():
#     student = get_student()
#     print(f"{student.name} is from {student.house}")

# def get_student():
#     name = input("Enter name: ")
#     house = input("Enter house:")
#     return Student(name, house)

# if __name__ == "__main__":
#     main()

# Using the '__str__' method 
class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise ValueError('Missing name')
        if house not in ['Hufflepuff', 'Slytherin', 'Gryffindor', 'Ravenclaw']:
            raise ValueError('Invalid house')
        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} is from {self.house}"
    
    def charm(self):
        match self.patronus:
            case "Stag":
                return "🦌"
            case "Otter":
                return "🦦"
            case "Jack Russell Terrier":
                return "🦈"
            case _:
                return "🪄"

def main():
    student = get_student()
    print("Expecto Patronum!")
    print(student.charm())

def get_student():
    name = input("Enter name: ")
    house = input("Enter house:")
    patronus = input("Patronus: ")
    return Student(name, house, patronus)

if __name__ == "__main__":
    main()