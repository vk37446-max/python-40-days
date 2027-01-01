import sys

if len(sys.argv) < 2:
    print("Usage: py word_count.py <file>")
    sys.exit(1)

filename = sys.argv[1]
print("File:", filename)