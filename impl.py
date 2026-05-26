impls = []

with open("impl.csv") as file:
    for line in file:
        name, thing = line.rstrip().split(",")
        impl = {"name" : name, "thing" : thing}
        impls.append(impl)

for impl in impls:
    print(f"{impl['name']}'s best thing is {impl['thing']}")