import sys

data = sys.stdin.read().strip()
comp = {"A": "T", "T": "A", "C": "G", "G": "C"}
print("".join(comp[b] for b in data[::-1]))
