# Base Implementation 

# name = input("What is your name? ").strip()

# if "," in name:
#    last, first = name.split(", ?")
#    name = f"{first} {last}"
# print(f"Hello, {name}")


# Using regex 
# import re

# name = input("What's your name? ").strip()
# matches = re.search(r"^(.+), (.+)$", name)
# if matches:
#     last, first = matches.groups()
#     name = f"{first} {last}"

# print(f"hello, {name}")

# Syntactic sugar

import re

name = input("What's your name? ").strip()
matches = re.search(r"^(.+), ?(.+)$", name)
if matches:
    name = matches.group(2) + " " + matches.group(1)
print(f"hello, {name}")