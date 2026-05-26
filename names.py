# To write to a file 
#name = input("What's your name? ")

#with open("names.txt", "a") as file:
#      file.write(f"{name}\n")


# To read files 
# with open("names.txt", "r") as file:
#     lines = file.readlines()

# for line in lines:
#     print("hello,", line.rstrip())


# More syntactic way to read files
# with open("names.txt", "r") as file:
#     for line in file:
#         print("hello, ", line.rstrip())


# To sort out before output
# names = []

# with open("names.txt") as file:
#     for line in file:
#         names.append(line.rstrip())

# for name in sorted(names):
#     print(f"hello, {name}")


# More syntactic way to sort out before output

# with open("names.txt") as file:
#     for line in sorted(file):
#         print("hello, ", line.rstrip())

names = []

with open("names.txt") as file:
     for line in file:
         names.append(line.rstrip())

for name in sorted(names, reverse=True):
     print(f"hello, {name}")
















