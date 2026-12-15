# Study Notes — Biopython `Seq` Objects & Pairwise Alignment

Source: terminal session (PowerShell REPL), Biopython 1.88, `C:\Users\asamoah\bioinformatics`
Conventions follow `AGENTS.md`.

---

## 1. `Bio.Seq.Seq` objects

### Create a Seq object
```python
from Bio.Seq import Seq

dna = Seq("AGTTAGCTAGGAG")
len(dna)          # 13
dna               # Seq('AGTTAGCTAGGAG')
```

### Case methods — they return a NEW Seq (immutable)
```python
my_seq.lower()    # Seq('gggg...tcc')  new object
my_seq.upper()    # Seq('GGGG...TCC')  new object
```
`Seq` objects are **immutable** — methods never modify the original in place.

### `count()` REQUIRES a `sub` argument
```python
my_seq.count()           # TypeError: missing 1 required positional argument: 'sub'
my_seq.count("A")        # 216
my_seq.count("AA")       # 35
my_seq.count("ACTG")     # 4
gc = my_seq.count("G") + my_seq.count("C")
```

### Membership / slicing / concatenation
```python
'A' in my_seq        # True
'AT' in my_seq       # True
combined = my_seq1 + my_seq   # new Seq object
```

### String formatting (f-strings preferred)
```python
firstname = "kwadwo"
lastname = "Asamoah"
fullname = f"{firstname} {lastname}"   # 'kwadwo Asamoah'
```
Avoid: `print ("Number of As" =, a_count)` → `SyntaxError` (assignment `=` inside a call).

### Common faults & fixes
| Fault | Error | Fix |
|-------|-------|-----|
| `my_name = karefined` (no quotes) | `NameError` | `my_name = "karefined"` |
| `combined_sequence = dna1` (undefined) | `NameError` | define `dna1` first, or use defined vars |
| `firstname=kwadwo` (no quotes) | `NameError` | `firstname="kwadwo"` |
| `from Bio.Seq import seq` | `ImportError` | `from Bio.Seq import Seq` (case-sensitive) |
| `my_seq.count()` | `TypeError` | `my_seq.count("A")` |
| `len(13)` | `TypeError: object of type 'int' has no len()` | `len(dna)` |
| `gc/len(13)` | `TypeError` | `gc/len(dna)` |
| `my_seq1` vs `myseq1` | `NameError` | Python is case-sensitive — match exact spelling |

---

## 2. GC content

### Manual calculation (from session)
```python
gc = my_seq.count("G") + my_seq.count("C")
length = len(my_seq)
gc_percent = gc / length * 100      # float, e.g. 52.546...
int(gc_percent)                     # 52  (truncates)
```

### Biopython 1.88 preferred way (per `AGENTS.md`)
```python
from Bio.SeqUtils import gc_fraction   # do NOT import `gc` — it does not exist
gc_percent = gc_fraction(seq) * 100
```

### Fault
```python
gc_content = gc/len(13) * 100   # TypeError: int has no len()
```
Fix: `gc_content = gc / len(dna) * 100`.

---

## 3. `Bio.Align.PairwiseAligner`

### Setup & mode
```python
from Bio.Align import PairwiseAligner

aligner = PairwiseAligner()
aligner.mode = "global"    # Needleman-Wunsch — full length of both sequences
aligner.mode = "local"     # Smith-Waterman — best sub-region
```

### Scoring scheme
```python
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -1
```

### Run alignment
```python
alignments = aligner.align(target_seq, query_seq)   # Alignments object (list-like)
len(alignments)          # number of equally-scored alignments
alignment = alignments[0]  # best-scoring alignment
```

### Inspect an alignment
```python
print(alignment)
# target            0 AAAC-AAA 7
#                   0 |||--||| 8
# query             0 AAA-GAAA 7

alignment[0]   # target row (with gaps)
alignment[1]   # query row (with gaps)
alignment[2]   # IndexError — pairwise alignments have exactly 2 rows

len(alignment)           # aligned length (columns)
alignment.indices        # (2, L) NumPy array, -1 marks a gap
alignment.coordinates    # (2, N) original sequence coordinates per column
alignment.aligned        # (2, B, 2) contiguous aligned blocks (start, end)
```

### Typical workflow
```python
from Bio.Align import PairwiseAligner

aligner = PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 1
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -0.5

alignments = aligner.align(seq1, seq2)
best = alignments[0]

print(best)
print("Aligned length:", len(best))
print("Target row:", best[0])
print("Query row:", best[1])
print("Index array:", best.indices)
print("Coordinate array:", best.coordinates)
print("Aligned blocks:", best.aligned)
```

### Faults
| Fault | Error | Fix |
|-------|-------|-----|
| `alignment.indicies` | `AttributeError` | `alignment.indices` (correct spelling) |
| `alignment[2]` | `IndexError` | use `alignment[0]` or `alignment[1]` only |
| `align()` returns multiple alignments | — | index `alignments[0]` for best |
| Huge `print(alignment)` | `KeyboardInterrupt` (slow formatting) | inspect parts instead of printing whole |

---

## 4. REPL vs script (per `AGENTS.md`)
- Run shell commands at the OS prompt (`cmd`/PowerShell), **not** inside the Python REPL:
  - `python align_test.py` → run in PowerShell, not `>>>` REPL.
- `python -c "..."` is a `SyntaxError` inside the REPL; run it at the OS prompt.

---

## 5. Quick reference card

| Task | Correct code |
|------|--------------|
| Count base A | `seq.count("A")` |
| GC percent | `gc_fraction(seq) * 100` (from `Bio.SeqUtils`) |
| Length | `len(seq)` |
| Transcribe | `seq.transcribe()` (no args, new object) |
| Reverse complement | `seq.reverse_complement()` |
| Lower/Upper | `seq.lower()`, `seq.upper()` (new objects) |
| Global alignment | `aligner.mode = "global"` |
| Best alignment | `aligner.align(s1, s2)[0]` |
| Alignment rows | `aln[0]`, `aln[1]` |
