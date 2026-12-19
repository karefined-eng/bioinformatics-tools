# Changing Case — Lowercase ↔ Uppercase for `str` and `Seq`

## The problem you hit

In the REPL you kept typing, one letter at a time:

```python
dna.replace('g', 'G')
dna.replace('c', 'C')
dna.replace('t', 'T')
```

Each call printed an all-uppercase-looking result, but the very next line:

```python
>>> dna
'AtgAcgAtAgAcAtAgAGTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGT...'
```

still had lowercase letters. Two things were going on:

1. **`replace()` does not modify the original.** Python strings and Biopython
   `Seq` objects are *immutable* — methods return a **new** object and leave
   the original untouched. Watching the printed copy was fine; the variable
   `dna` never changed because you never assigned the result back.
2. **One letter per call is the wrong tool.** `replace(old, new)` swaps a
   single substring. Four calls (a, c, g, t) is a slow way to uppercase, and
   `replace` also replaces *occurrences everywhere*, which is fine here but
   wrong the moment you want any other kind of remap.

## The fix: `upper()` (and reassignment)

`str` and `Seq` both have `upper()` / `lower()` methods that convert every
character at once:

```python
dna = 'AtgAcgAtAgAcAtAgAGTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATC'

dna = dna.upper()      # <-- the assignment is the part that was missing
dna
# 'ATGACGATAGACATAGAGTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATC'
```

Works identically on a Biopython sequence:

```python
from Bio.Seq import Seq
seq = Seq('atgAcgATAg')

seq.upper()
# Seq('ATGACGATAG')

seq
# Seq('atgAcgATAg')   <- original unchanged: Seq is immutable too

seq = seq.upper()     # reassign to keep the result
seq
# Seq('ATGACGATAG')
```

**Rule of thumb:** if a method returns a value you want to keep, assign it:
`dna = dna.upper()`.

## All the ways to change case (verified outputs)

```python
from Bio.Seq import Seq, MutableSeq

s = Seq('atgAcgATAg')
```

| Goal | Command | Result |
|---|---|---|
| Uppercase a `Seq` | `s.upper()` | `Seq('ATGACGATAG')` |
| Lowercase a `Seq` | `s.lower()` | `Seq('atgacgatag')` |
| Keep the result | `s = s.upper()` | `s` is now `Seq('ATGACGATAG')` |
| Uppercase a `str` | `dna = dna.upper()` | plain string, uppercased |
| Swap in place (`MutableSeq` only) | `m.upper(inplace=True)` | `MutableSeq('ATGACG')` |
| Remap arbitrary letters | `s.translate(...)` / `str.maketrans('atgc','ATGC')` | see below |

Verified in this session's Python:

```
>>> s = Seq('atgAcgATAg')
>>> s.upper()
Seq('ATGACGATAG')
>>> s
Seq('atgAcgATAg')                       # original untouched
>>> m = MutableSeq('atgAcg')
>>> m.upper(inplace=True)
MutableSeq('ATGACG')
```

Note: `inplace=True` only works on `MutableSeq`. On an immutable `Seq` it
raises `TypeError` — reassign instead (`s = s.upper()`).

### Remapping letters that are not just case (translate)

When the swap is not simple upper/lower — e.g. IUPAC ambiguity codes — use
`translate` with a `maketrans` table:

```python
table = str.maketrans('atgc', 'ATGC')
'atgc'.translate(table)     # 'ATGC'
```

`str.maketrans(from, to)` builds the mapping; `translate` applies it and
returns the new string. This is also the right tool if you ever need to
convert T↔U for RNA.

### The slow way (chained replace) — works, but don't

```python
s.replace('a', 'A').replace('t', 'T').replace('c', 'C').replace('g', 'G')
# Seq('ATGACGATAG')  <- correct, because each result feeds the next call
```

This succeeds because you **chained** the calls so each replacement operates on
the previous result and the final value is returned. Your session's version
kept calling `replace` without chaining or reassigning, so every result was
printed and immediately discarded.

## Where case actually matters

**Counting is case-sensitive** — this is why your `count` attempts confused
you:

```python
dna.count('A') + dna.count('a')    # 26 — add both cases manually
dna.upper().count('A')             # cleaner: normalize once, count once
```

**Membership tests are case-sensitive** (`'n' in Seq('atgacgatag')` is `False`
while `'a' in ...` is `True`) — normalize before testing:

```python
'A' in seq.upper()    # True
```

**GC content does not care** — `gc_fraction` handles both cases:

```
>>> from Bio.SeqUtils import gc_fraction
>>> gc_fraction(Seq('atgacgATcg'))    # 0.5
>>> gc_fraction(Seq('ATGCGC'))        # 0.6666...
```

so you never need to uppercase a sequence just to compute GC%.

**Before writing files** — FASTA/GenBank convention is uppercase. Normalize
before handing a sequence to `SeqRecord`:

```python
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio import SeqIO
import sys

seq = SeqRecord(Seq('atgAcgATAg').upper(), id="mon_seq", description="normalized")
SeqIO.write(seq, sys.stdout, "fasta")
# >mon_seq normalized
# ATGACGATAG
```

Sequences read from files arrive exactly as stored, so `.upper()` on import is
the easiest way to normalize mixed-case input.

## Checklist

1. Want all caps? `dna = dna.upper()` — one method, one assignment.
2. Method returned something you like? Assign it (`seq = seq.upper()`).
3. Swapping non-case letters? `str.maketrans` + `translate`.
4. Need to mutate? `MutableSeq(...).upper(inplace=True)`.
5. Counting or membership after normalization: `seq.upper().count('A')`,
   `'A' in seq.upper()`.