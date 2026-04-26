import sys

count = len(sys.argv)
print("=== Command Quest ===")
print(f"Program name: {sys.argv[0]}")
if count < 2:
    print("No arguments provided!")
else:
    print(f"Arguments received: {count - 1}")
    i = 1
    for n in sys.argv[1:]:
        print(f"Argument {i}: {n}")
        i += 1
print(f"Total arguments: {count}")
