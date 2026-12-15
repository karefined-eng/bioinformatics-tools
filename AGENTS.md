# Bioinformatics Project Rules

## Biopython 1.88

- **GC content:** Use `from Bio.SeqUtils import gc_fraction` and multiply by 100 for percent. Do not import `gc` — it does not exist in Biopython 1.88's `Bio.SeqUtils`.

## Python / Biopython usage

- **Seq methods are callables:** `transcribe`, `complement`, and `reverse_complement` must be called with `()`. A bare attribute (e.g. `my_seq.transcribe`) returns a bound method object, not the result.
- **`Seq.count()` requires a `sub` argument:** `my_seq.count()` raises `TypeError`; use `my_seq.count("G")`.
- **Python is case-sensitive:** `my_seq1` ≠ `myseq1` — mismatched casing raises `NameError`.
- **Don't run shell commands inside the Python REPL:** `python3 align_test.py` and `python -c "..."` are `SyntaxError` inside `python`/REPL; run them at the OS prompt (`cmd`/PowerShell).
