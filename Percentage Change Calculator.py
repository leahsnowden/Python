print("Hello!\nThis is a percentage change calculator. \nIncreasing your supply of apples from 10 apples to 20 is a 100% increase or change in your number of apples.\nUse this calculator when there is an “old” and “new” number or an “initial” and “final” value.\nA positive change is an increase in the percentage value while a negative change is a decrease in the percentage value.\nUse the percent change calculation when the order of the numbers matters; you have starting and ending values or an old number and a new number.\n")


def calculate_percent_change(old, new):
    if old == 0:
        return "Undefined (cannot divide by zero)"

    # Formula: ((New - Old) / |Old|) * 100
    change = ((new - old) / abs(old)) * 100
    return round(change, 2)

old = float(input("Initial Value: "))
new = float(input("New Value: "))

print(f"\nPercent Change: {calculate_percent_change(old, new)}%")
