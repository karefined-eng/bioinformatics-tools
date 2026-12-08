# Bioinformatics Learning Journal

**Source:** Rosalind.info — Bioinformatics Track  
**Folder:** `C:\Users\asamoah\bioinformatics` (personal playground)  
**Goal:** Document every mistake made, the fix, and the final solution per session.

---

## Session 1 — Counting DNA Nucleotides (Rosalind: "Counting DNA Nucleotides")

**Problem:** Given a DNA string `s` (max 1000 nt), return four space-separated integers counting occurrences of `A`, `C`, `G`, `T` in that exact order.

**Sample:** `AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC` → `20 12 17 21`

---

### Mistake 1 — Counting manually in the REPL, wrong output order

**What I did:** Started Python, created a `Bio.Seq.Seq` object, then ran `my_seq.count("A")`, `my_seq.count("T")`, `my_seq.count("G")`, `my_seq.count("C")` one at a time in the interactive shell.

**Why it was wrong:**
- Rosalind requires a *program* that reads a file and prints the answer — not manual REPL counting.
- I printed in order **A, T, G, C** but Rosalind requires **A, C, G, T**.
- My submission was marked Wrong because the order didn't match the spec: *"Four integers ... counting ... 'A', 'C', 'G', and 'T'"*.

**Dataset counts for this session:**
| Base | Count |
|------|-------|
| A | 209 |
| C | 221 |
| G | 210 |
| T | 207 |

**Final solution (correct order A C G T):**
```
209 221 210 207
```

**Correct program:**
```python
with open('rosalind_dna.txt') as f:
    s = f.read().strip()

print(s.count('A'), s.count('C'), s.count('G'), s.count('T'))
```

**Process / fix:** Submit a script (not REPL), read from file, strip whitespace, count each base, print space-separated in A → C → G → T order.

---

### Mistake 2 — Wrong method name and passing arguments to `.transcribe()`

**What I did:**
```python
my_seq.TRANSCRIBE("TCGGTATCG...")   # AttributeError: no attribute 'TRANSCRIBE'
my_seq.trancribe("TCGGTATCG...")     # AttributeError: 'trancribe' misspelled
```

**Why it was wrong:**
1. Method name is `.transcribe()` — all lowercase, spelled with an `s`.
2. `.transcribe()` takes **no arguments** — it acts on the sequence object itself. You don't pass the string again.
3. `Seq` objects are **immutable** — they cannot be changed in place. `.transcribe()` returns a *new* `Seq` object; it does not modify `my_seq`.

**Correct usage:**
```python
from Bio.Seq import Seq

my_seq = Seq("TCGGTATCGATGAATGTCAAACTAGCTCTTATGAGACGATGACAGCACATTCTGGCTTTTACGT...")

rna = my_seq.transcribe()      # returns a NEW Seq object, no arguments
print(rna)
```

**Key concept — Immutable:** Once `my_seq = Seq("...")` is created, its contents are locked. Methods like `.transcribe()`, `.reverse_complement()`, `.complement()` return new objects rather than changing the original.

---

## What else you can do with a DNA dataset (Bio.Seq)

| Operation | Method | What it does |
|-----------|--------|--------------|
| Count bases | `.count("A")` etc. | Occurrences of each base |
| Transcribe | `.transcribe()` | DNA → RNA (T → U) |
| Reverse complement | `.reverse_complement()` | Complementary strand, reversed |
| Complement | `.complement()` | Complementary strand only |
| Translate | `.translate()` | DNA/RNA → protein |
| GC content | `(G+C) / len(seq)` | Fraction of G and C bases |
| Length | `len(seq)` | Number of nucleotides |

---

## Course outline reference (Rosalind.info)

Track: "A Rapid Introduction to Molecular Biology" → String Algorithms → Bioinformatics fundamentals.

Future sessions will build on this file — each session gets its own section here listing mistakes, fixes, and final solutions.

---