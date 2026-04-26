a = int(input("Enter electicity bill in numbers(electric units): "))

if a <= 50:
    print("cost_per_unit = 2.60 and tax is 25")
    unit = 2.60
    tax = 25
elif a <= 100:
    print("cost_per_unit = 3.25 and tax is 35")
    unit = 3.25
    tax = 35
elif a <= 200:
    print("cost_per_unit = 5.26 and tax is 45")
    unit = 5.26
    tax = 45
else:
    print("cost_per_unit = 8.45 and tax is 75")
    unit = 8.45
    tax = 75
bill = (unit*a) + tax

print("The electricity bill is:", bill)

