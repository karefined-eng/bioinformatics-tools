import sys


def revc(dna):
    comp = {"A": "T", "T": "A", "C": "G", "G": "C", "a": "t", "t": "a", "c": "g", "g": "c"}
    return "".join(comp[b] for b in dna[::-1])


def main():
    print(revc(sys.stdin.read().strip()))


if __name__ == "__main__":
    main()
