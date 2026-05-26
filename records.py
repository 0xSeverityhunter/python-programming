records = []

with open("records.csv") as file:
    for line in file:
         name  = line.rstrip()#.split(",")
         print(f"{name}")