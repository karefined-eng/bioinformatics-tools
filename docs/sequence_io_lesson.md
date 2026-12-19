# Working with Files — `os.listdir`, Writing and Reading FASTA with `SeqIO`

Lesson from the REPL session on 2026-12-17. Every command and output below was
run and verified with the installed Biopython before writing.

## Your code, walked through

```python
import os
print(os.listdir())                        # Lists files in your current folder

saved = SeqIO.read("mon_seq.fasta", "fasta")
print(saved.id, saved.description, len(saved))
```

Two independent jobs:

1. `os.listdir()` — see what is in the current working directory.
2. `SeqIO.read(...)` — load a FASTA file back into a `SeqRecord`.

---

## Step 1 — Know WHERE you are before listing

`os.listdir()` with **no argument lists the current working directory** —
wherever the REPL was started from. Launched from `C:\Users\asamoah\bioinformatics`,
it lists that project folder, not your home folder.

```python
os.getcwd()                    # where am I?  -> 'C:\\Users\\asamoah\\bioinformatics'
sorted(os.listdir())           # same list, alphabetical (nicer to read)
os.listdir("datasets")         # list a specific folder instead
os.listdir(".")                # explicit "." = current folder
```

`os.listdir()` returns a Python **list**, so `print(os.listdir())` prints
`['file1', 'file2', ...]` — filenames only, no sizes or types. To check for one
file:

```python
"mon_seq.fasta" in os.listdir()    # True/False
```

On Windows, paths can use forward slashes too — `"datasets/ls_orchid.fasta.txt"`
works the same as backslashes.

---

## Step 2 — The file must exist first

**The trap in this session:** earlier you ran

```python
SeqIO.write(seq, sys.stdout, "fasta")    # printed to the SCREEN — no file created
```

so `mon_seq.fasta` was never written. Reading it then fails:

```
>>> SeqIO.read("mon_seq.fasta", "fasta")
FileNotFoundError: [Errno 2] No such file or directory: 'mon_seq.fasta'
```

Write it to a file first (the second argument is a *filename*, not `sys.stdout`):

```python
SeqIO.write(seq, "mon_seq.fasta", "fasta")   # returns 1 = records written
```

`sys.stdout` → screen; a filename string → a file on disk.

---

## Step 3 — Reading: `SeqIO.read` vs `SeqIO.parse`

```python
saved = SeqIO.read("mon_seq.fasta", "fasta")
```

- **`SeqIO.read`** — expects **exactly one** record in the file.
  - Missing file → `FileNotFoundError` (shown above).
  - Two or more records → `ValueError: More than one record found in handle`.
- **`SeqIO.parse`** — returns a generator, works for any number of records:

```python
for record in SeqIO.parse("two.fasta", "fasta"):
    print(record.id, len(record))
```

---

## Step 4 — The `SeqRecord` you get back

```python
type(saved)                 # <class 'Bio.SeqRecord.SeqRecord'>
saved.id                    # 'mon_seq'
saved.description           # 'mon_seq my first written sequence'
len(saved)                  # 70   <- the sequence length
saved.seq                   # Seq('GTGCCAGCAGCCGCGGTAATACGGAGGG...GCAG')
```

**Surprise to know:** `saved.description` is the **entire header line**
(`id` plus your description text), not just the description you passed to
`SeqRecord`. When you wrote the file, the header became
`>mon_seq my first written sequence`, and on read-back Biopython puts the whole
header into `description`.

`len(saved)` works because a `SeqRecord`'s length is its sequence length. The
sequence itself lives in `saved.seq` — a `Seq` object, so every biological
method is available on it:

```python
saved.seq.upper()          # uppercase
saved.seq.complement()     # complement
saved.seq.transcribe()     # RNA
saved.seq.translate()      # protein
```

---

## The full working recipe (run in this order)

```python
import os
import sys
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

# 1. confirm where you are and what is there
print(os.getcwd())
print(sorted(os.listdir()))

# 2. build the record and WRITE it to a real file
dna = Seq("GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAG")
seq = SeqRecord(dna, id="mon_seq", description="my first written sequence")
SeqIO.write(seq, "mon_seq.fasta", "fasta")     # returns 1

# 3. read it back
saved = SeqIO.read("mon_seq.fasta", "fasta")
print(saved.id, saved.description, len(saved))   # mon_seq mon_seq my first written sequence 70

# 4. prove the roundtrip is lossless
print(saved.seq == dna)      # True
```

## Pitfalls checklist

| Pitfall | Symptom | Fix |
|---|---|---|
| Only printed to stdout earlier | `FileNotFoundError` on read | `SeqIO.write(rec, "mon_seq.fasta", "fasta")` |
| `SeqIO.read` on a multi-record file | `ValueError: More than one record found in handle` | use `SeqIO.parse(...)` in a loop |
| REPL started elsewhere | `FileNotFoundError` / empty `listdir()` | `os.getcwd()`; pass an explicit path |
| Expecting `description` to be only your text | header text re-appears | it is the full `>id description` line |
| Calling `len()` on something unexpected | depends | `len(saved)` = sequence length; `len(saved.seq)` is identical |