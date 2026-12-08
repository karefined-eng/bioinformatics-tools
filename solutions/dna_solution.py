import sys

data = sys.stdin.read().strip()
print(data.count("A"), data.count("C"), data.count("G"), data.count("T"))
