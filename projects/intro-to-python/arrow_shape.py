# Print an arrow shape using asterisks

for line in range(5):
    print(" " * (4 - line) + "*" * (2 * line + 1))
for line in range(4):
    print(" " * 4 + "*")
