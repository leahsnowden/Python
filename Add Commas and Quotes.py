print("Enter your text line by line (Press Enter on an empty line to finish):")
lines = []
while True:
    line = input()
    if not line:  # Stops loop if the line is empty
        break
    lines.append(line)

print_this = ', '.join([f'"{item}"' for item in lines])
print(print_this)