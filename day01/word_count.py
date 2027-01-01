import sys
import string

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

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

top = sorted(counts.items(), key=lambda item: item[1], reverse=True)

print("Total words:", len(words))
for word, count in top[:10]:
    print(word, count)