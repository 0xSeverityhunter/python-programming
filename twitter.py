# url = input("URL: ").strip()

# username = url.replace("https://x.com/", "")
# print(f"username: {username}")


# # More optimization with "removeprefix()"
# url = input("URL: ").strip()

# username = url.removeprefix("https://x.com/", "")
# print(f"username: {username}")

# Implementing regular expressions

# import re

# url = input("URL: ").strip()

# username = re.sub(r"^(https?://)?(www\.)?x\.com/", "", url)
# print(f"Username : {username}") 

import re

url = input("URL: ").strip()



if matches := re.search(r"^https?://(?: www\.)?x.com/([a-z0-9_]+)$", url, re.IGNORECASE):
    print(f"Username:", matches.group(1))
else:
    print("Some error occured")