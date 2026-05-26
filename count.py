#def count_by(x, n):
outcomes = []

x = int(input("What's x? "))
n = int(input("What's n? "))
    
for i in range(n):
    outcome = x * n
    outcomes.append(outcome)
    n = n - 1

sorted_number = sorted(outcomes)
print(sorted_number)