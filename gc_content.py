import sys
from Bio.Seq import Seq


def gc_fraction(seq):
    return (seq.count("G") + seq.count("C")) / len(seq)


def gc_percent(seq):
    return gc_fraction(seq) * 100


def parse_fasta(text):
    records = []
    current_id = None
    current_parts = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if current_id is not None:
                records.append((current_id, "".join(current_parts)))
            current_id = line[1:]
            current_parts = []
        else:
            current_parts.append(line.upper())
    if current_id is not None:
        records.append((current_id, "".join(current_parts)))
    return records


def main():
    text = sys.stdin.read()
    best_id = None
    best_gc = -1.0
    for header, dna in parse_fasta(text):
        seq = Seq(dna)
        g = gc_percent(seq)
        if g > best_gc:
            best_gc = g
            best_id = header
    print(best_id)
    print(f"{best_gc:.6f}")


if __name__ == "__main__":
    main()
