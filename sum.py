import sys

if len(sys.argv) != 3:
    print("Error: Two arguments are required.")
    sys.exit(1)

try:
    arg1 = float(sys.argv[1])
    arg2 = float(sys.argv[2])
except ValueError:
    print("Error: Arguments must be numbers.")
    sys.exit(1)

result = arg1 + arg2

print(result)