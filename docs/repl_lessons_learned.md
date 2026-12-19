# REPL Session Lessons — Mistakes vs. Correct Patterns

Captured from a live Python 3.15.2 REPL session (Biopython) on 2026-12-16.
Every entry below pairs the exact mistake with the error it produced, why it
happened, and the corrected command. Read the "Mistake → Fix" table first,
then work through the theory sections.

Working sequence used all session:

```python
dna = Seq('GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAG')
# len(dna) == 70
```

---

## Lesson 1 — A `str` is not a `Seq`

**Mistake:**

```python
dna = 'GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAG'
rna = dna.transcribe()      # AttributeError: 'str' object has no attribute 'transcribe'
dna_comp = dna.complement() # AttributeError: 'str' object has no attribute 'complement'
```

**Why:** plain Python strings (`str`) have string methods only. The biological
methods `complement`, `transcribe`, `reverse_complement`, and `translate` live
on Biopython's `Seq` class.

**Fix:**

```python
from Bio.Seq import Seq
dna = Seq('GTG...CAG')
rna = dna.transcribe()   # returns a NEW Seq; original untouched
```

**Corrected output from the session:**

```
>>> rna = dna.transcribe()
>>> rna
Seq('GUGCCAGCAGCCGCGGUAAUACGGAGGGUGCAAGCGUUAAUCGGAAUUACUGGG...CAG')
>>> print("Complement of dna:", dna.complement())
Complement of dna: CACGGTCGTCGGCGCCATTATGCCTCCCACGTTCGCAATTAGCCTTAATGACCCGCATTTCGCGTGCGTC
```

Related mistakes from the session:

| Mistake | Error | Fix |
|---|---|---|
| `from Bio.Seq import seq` | `ImportError: cannot import name 'seq' ... Did you mean: 'Seq'?` | `from Bio.Seq import Seq` (capital S — the class, not the module) |
| `dna.random()` | `AttributeError: 'Seq' object has no attribute 'random'` | no `Seq.random` method; check `dir(Seq)` for the real API |

---

## Lesson 2 — Methods are callables: always use `()`

**Mistake:** writing `dna.transcribe` without `()` (returns a bound method
object, not the sequence), the same trap as `print(kwadwo_asamoah)`:

```
>>> print(kwadwo_asamoah)
<function kwadwo_asamoah at 0x000001EF16AC2350>
>>> print("kwadwo_asamoah")
kwadwo_asamoah
```

**Rule:** `transcribe`, `complement`, `reverse_complement`, `translate`,
`upper`, `lower`, `replace` are methods — call them. A bare attribute prints
the function object. `print("dna")` prints the literal text `dna`;
`print(dna)` prints the sequence.

**Also:** `dna.complement()` on a `Seq` returns a new object. On a
`MutableSeq` you may pass `inplace=True`; on an immutable `Seq` it raises
`TypeError`.

---

## Lesson 3 — GC content the Biopython 1.88 way

**Mistake:** `import gc` (no such module in `Bio.SeqUtils`) — raises
`ImportError`/`ModuleNotFoundError`.

**Fix (verified in the session):**

```python
from Bio.SeqUtils import gc_fraction
gc_percent = gc_fraction(dna) * 100
print("GC%:", gc_percent)
```

```
GC%: 58.57142857142858
```

`gc_fraction` returns a fraction (0–1); multiply by 100 for percent.

---

## Lesson 4 — Count, replace: methods on the object, not free functions

**Mistake:** `count(dna, 'a')` and `replace(dna, 'a')`

```
NameError: name 'count' is not defined. Did you mean: 'round'?
```

**Why:** `count` and `replace` are string/`Seq` *methods*; there is no
builtin `count` in the global namespace (even after `from string import *`,
which only imports the module's public *constants*).

**Fix:**

```python
dna.count('A') + dna.count('a')   # case-insensitive total = 26
dna.replace('a', 'A')             # returns a new string
```

**`Seq.count()` requires an argument** — `dna.count()` raises `TypeError`;
always pass the subsequence: `dna.count("G")`. It counts non-overlapping
matches ("AAAA".count("AA") == 2); use `count_overlap("AA")` for 3.

**`replace()` rules that were hit the hard way:**

```python
dna.replace('c', 'C', 'a', 'A')       # TypeError: replace() takes at most 3 arguments (4 given)
dna.replace(('c', 'C'), ('a', 'A'))   # TypeError: argument 1 must be str, not tuple
dna.replace('g', 'G')                 # OK: one old value, one new value
```

- `replace(old, new, count?)` does one substitution only — no multi-pair table.
  To swap several letters, chain calls or reassign, or use `str.translate` / `maketrans`.
- Strings are immutable: `dna.replace('c', 'C')` printed a changed copy while
  `dna` itself was unchanged until `dna = dna.replace(...)`.
- One typo: `dna.replace ('g\n', 'G')` (a newline snuck into the old-string).

> **Full guide:** the long uppercase-conversion struggle (replace vs `upper()`,
> the missing reassignment, `MutableSeq` in-place, `maketrans`, case-sensitive
> counting) is documented in [case_conversion.md](case_conversion.md).

---

## Lesson 5 — `from string import *` imports constants, not functions

```
>>> from string import *
>>> ascii_uppercase("dna")     # TypeError: 'str' object is not callable
>>> print_uppercase("dna")     # NameError
>>> print.uppercase("dna")     # AttributeError: 'builtin_function_or_method' object has no attribute 'up'
```

`string` gives constants: `ascii_lowercase`, `ascii_uppercase`, `digits`,
`hexdigits`, `octdigits`, `punctuation`, `whitespace`, and the `Template`
class. To uppercase a sequence, call the object's own method:
`dna.upper()` (or `dna.replace('g','G')` for a single letter swap).

---

## Lesson 6 — Case sensitivity and typos: `NameError`

Python is case-sensitive; a single letter difference is a different variable.

| Typed | Error |
|---|---|
| `ambiguous_dna_alphabet` (after defining `ambiguos_dna_alphabet`) | `NameError ... Did you mean: 'ambiguos_dna_alphabet'?` |
| `kwadwoasamoah` | `NameError ... Did you mean: 'kwadwo_asamoah'?` |
| `uppercase`, `caps`, `font`, `sep`, `rna` before assignment | `NameError` |
| `def ambiguous_dna_alphabet ()` | `SyntaxError: expected ':'` — every `def` line ends with `:` |
| `complement of dna = dna.complement()` | `SyntaxError` — variable names cannot contain spaces; use `dna_comp = ...` |

Interactive help offered the right spelling each time — read the "Did you
mean" hint instead of re-typing the same wrong name.

---

## Lesson 7 — Indexing, slicing, and off-by-one

```python
len(dna)      # 70
dna[69]       # 'G'  <- last base is len-1
dna[70]       # IndexError: index out of range
dna[-1]       # 'G'  <- negative indices count from the end
dna[-69]      # 'T'
dna[2:1]      # Seq('')  <- start after end = empty slice, no error
dna[10:20]    # Seq('CCGCGGTAAT')
dna[10:-20]   # Seq('CCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTAC')
```

Integers index single characters (`'G'`); slices return new `Seq` objects.

---

## Lesson 8 — Using the `help()` utility correctly

```
>>> help(atgacgatagacataga)   # NameError — that is the VALUE, not a name
>>> help(ambiguous_dna_alphabet)
Help on function ambiguos_dna_alphabet in module __main__: ...
>>> help(dna)                 # "No Python documentation found for 'GT...'" (help searches names/values)
>>> help('import')            # topic text: the "import" statement docs
>>> help(BOOLEAN)             # help> topic: Boolean operations (topics are UPPERCASE)
```

- `help(object)` needs an existing object or a defined name.
- `help('topic')` searches topic/module docs (`'string'` opened the string
  module; `'import'` opened the import-statement docs). Strings like
  `'import string'` or `'anbiguos_dna_alphabet'` (misspelled) are not topics.
- Inside the interactive help prompt, topics are uppercase (`BOOLEAN`,
  `INTEGER`); typing `boolean` failed, `BOOLEAN` worked.
- A docstring (`"returns ..."` as the first line of a `def`) is what `help()`
  displays — it must live inside the function.

---

## Lesson 9 — REPL syntax traps

| Command | Error | Fix |
|---|---|---|
| `dna.replace('G', "a")dna` | `SyntaxError` — two expressions glued with no operator | separate statements |
| `a > b > c` line broken with `\` + stray `', 'A')` | `SyntaxError` / `False` confusion | write one comparison per line |
| `print ascii_uppercase("dna")` | `SyntaxError: Missing parentheses in call to 'print'` | `print(...)` — Python 3 has no print statement |
| `help(from)` / `help(import)` | `SyntaxError` — keywords are not expressions | `help('import')` |
| `from string import` | `SyntaxError: Expected one or more names after 'import'` | `import string` or `from string import Template` |
| `... ` continuation dots | expected `:` after `def`, blank line to end a block | press Enter twice after a block body |
| `EXIT` at the `>>>` prompt after leaving help | `NameError` | `exit()` or Ctrl+Z / Ctrl+D |

---

## Correct end-to-end script (the session, cleaned up)

```python
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

dna = Seq('GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAG')

print(len(dna))                      # 70
print(dna.count('A'), dna.count('C'), dna.count('G'), dna.count('T'))

rna = dna.transcribe()
comp = dna.complement()
print("mRNA:", rna)
print("complement:", comp)

gc_percent = gc_fraction(dna) * 100
print("GC%:", gc_percent)            # 58.5714...

# case conversion without rebuilding the string
print(dna.lower())
```

# Part 2 — Second REPL Session (callable/self, method names, SeqIO)

## Lesson 10 — `Seq()` needs its `data` argument

```
>>> print(Seq())
TypeError: Seq.__init__() missing 1 required positional argument: 'data'
```

**Why:** constructing a `Seq` requires the sequence text; the REPL has no
"current sequence" for an empty call to default to (your `seq` variable is a
separate name, not a default argument).

**Fix:**

```python
seq = Seq("GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAG")
# unknown contents, known length — the documented escape hatch:
undefined = Seq(None, 20)     # Seq(None, length=20); printing raises UndefinedSequenceError
```

## Lesson 11 — A `Seq` instance is not callable

```
>>> seq()                 # TypeError: 'Seq' object is not callable
>>> print(seq())          # TypeError: 'Seq' object is not callable
>>> seq(self)             # NameError: name 'self' is not defined
>>> seq.self()            # AttributeError: 'Seq' object has no attribute 'self'
```

Three distinct traps in one line family:

- `seq()` asks Python to *call the object*. Only classes/functions with a
  `__call__` method are callable; `Seq` is a read-only string-like object.
- `self` exists only **inside a class body** (it is the first parameter of
  each method). At the REPL there is no `self`.
- `self` is a parameter *name*, not an attribute — you never call
  `object.self()`.

**Fix:** `print(seq)` (prints the sequence) or `print(repr(seq))` for the
`Seq('...')` form.

## Lesson 12 — Method names have no dots inside them

```
>>> seq.back.transcribe      # AttributeError: 'Seq' object has no attribute 'back'
>>> seq.back.transcribe()    # AttributeError: 'Seq' object has no attribute 'back'
>>> seq.back_transcribe()    # OK
Seq('GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGG...CAG')
```

`back_transcribe` is ONE method name, not `back` → `.transcribe()`. Attribute
chaining only works when every step exists — run `dir(seq)` to see real names.

**Biology note:** `back_transcribe()` converts RNA → DNA (U becomes T). Your
sequence is DNA, so it returned unchanged — it is a no-op on DNA. To get the
opposite strand you want `seq.complement()` (and `complement_rna()` for RNA).

## Lesson 13 — The `\` line-continuation character

```
>>> print (seq\)
SyntaxError: unexpected character after line continuation character
```

A backslash must be the **last** character on the line to join the next line:

```python
dna = Seq("GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGG\
GCACGCAG")     # inside a quoted string it continues the literal — this works
```

`print (seq\)` puts `\` immediately before `)`, so nothing follows it to
continue — syntax error.

## Lesson 14 — Repeated mistake: off-by-one indexing

```
>>> dna[70]
IndexError: index out of range   # len(dna) == 70, last valid index is 69
```

## Lesson 15 — Turn a sequence into a FASTA record (the correct workflow)

This part of the session was right — it is worth keeping as a recipe:

```python
import sys
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

dna = Seq("GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAAGCGCACGCAG")
seq = SeqRecord(dna, id="mon_seq", description="my first written sequence")

SeqIO.write(seq, sys.stdout, "fasta")   # 1 = number of records written
```

Output:

```
>mon_seq my first written sequence
GTGCCAGCAGCCGCGGTAATACGGAGGGTGCAAGCGTTAATCGGAATTACTGGGCGTAAA
GCGCACGCAG
```

Reading the output:

- `>id description` — the FASTA header builds from `id` then `description`.
- Sequence lines wrap at **60 characters** (Biopython's default width).
- `SeqIO.write` returns the count of records written — `1` means one record
  went out.

Write to a file instead of the screen:

```python
SeqIO.write(seq, "mon_seq.fasta", "fasta")   # returns 1; file now holds the FASTA
```

`print("seq")` vs `print(seq)`: quotes print the literal text `seq`; without
quotes the variable's sequence prints.

> **Full guide:** reading and writing those FASTA files — `os.getcwd()`/
> `os.listdir()`, why `SeqIO.read` needs the file written to disk first
> (not `sys.stdout`), `read` vs `parse`, and `SeqRecord` attributes — is in
> [sequence_io_lesson.md](sequence_io_lesson.md).

---

## The habits to keep

1. Wrap raw sequence text in `Seq(...)` before using biological methods.
2. Call every method with `()`; store results — `Seq` is immutable.
3. `count`/`replace` are methods (`dna.count("G")`), never free functions.
4. Read the error's "Did you mean" and the traceback line number — they name
   the exact typo; spelling and capitalisation matter (`Seq` not `seq`).
5. GC content: `gc_fraction(dna) * 100` with Biopython 1.88.
6. Instances are not callable and have no `self`; that name lives inside the
   class body only.
7. Method names are single identifiers — `seq.back_transcribe()`, never
   `seq.back.transcribe()`; confirm names with `dir(seq)`.
8. A trailing `\` continues a line only when it is the final character.
9. Reuse the `Seq` + `SeqRecord` + `SeqIO.write(..., "fasta")` recipe to save
   or print real sequence files.