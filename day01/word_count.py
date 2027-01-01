import sys
import string
from collections import Counter

if len(sys.argv) < 2:
    print("Usage: py word_count.py <file>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, encoding="utf-8") as f:
    text = f.read()

text = text.lower()
for p in string.punctuation:
    text = text.replace(p, "")

words = text.split()

counts = Counter(words)

print("Total words:", len(words))
for word, count in counts.most_common(10):
    print(word, count)