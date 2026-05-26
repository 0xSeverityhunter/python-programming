# Basic impl

# email = input("What is your email? ").strip()

# if "@" in email:
#     print("Valid")
# else:
#     print("Invalid")

# Lil more complex

# email = input("What is your email? ").strip()

# username, domain = email.split("@")

# if username and domain.endswith("edu"):
#     print("Valid")
# else:
#     print("Invalid")


# Using the regex library for filters

# import re 

# email = input("What is your email? ").strip()
# if re.search(r"^.+@.+\.edu$", email):
#     print("Valid")
# else:
#     print("Invalid")

# Going in-depth into the use of regex

import re

email = input("What's your email? ").strip()

# if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.eu$", email):
if re.search(r"^\w+@\w+\.(com|edu|org|gov)$", email):

    print("Valid")
else:
    print("Invalid")