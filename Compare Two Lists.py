print("Enter your text for List A line by line (Press Enter on an empty line to finish):")
lines = []
while True:
    line = input()
    if not line:  # Stops loop if the line is empty
        break
    lines.append(line)

list_a = lines
print(f"List A has {len(list_a)} rows")

print("Enter your text for List B line by line (Press Enter on an empty line to finish):")
lines = []
while True:
    line = input()
    if not line:  # Stops loop if the line is empty
        break
    lines.append(line)

list_b = lines
print(f"List B has {len(list_b)} rows")

differenceA = list(set(list_a) - set(list_b))
print(f"Elements in List A but not in List B: {differenceA}")

differenceB = list(set(list_b) - set(list_a))
print(f"Elements in List B but not in List A: {differenceB}")

symmetric_diff = list(set(list_a) ^ set(list_b))
print(f"Elements unique to either List A or List B: {symmetric_diff}")