# Bioinformatics Project Rules

## Documentation Rule — Capture Teaching/Debugging Conversations

When a user asks about core bioinformatics theory (transcription, translation, complementation, codons, genetic code, central dogma) OR a Biopython debugging session produces a worked example (commands, input, output, theory explanation), save it for later reference:

- Create or append to `docs/` markdown files: `glossary.md`, `codons.md`, `transcription_translation.md`, etc.
- Include: theory explanation, step-by-step walkthrough, the exact Biopython commands, inputs, outputs, and common pitfalls (case sensitivity, callable methods, complement-before-transcribe).
- Do not let these conversations go undocumented; treat them as reusable reference material.

## Biopython 1.88

- **GC content:** Use `from Bio.SeqUtils import gc_fraction` and multiply by 100 for percent. Do not import `gc` — it does not exist in Biopython 1.88's `Bio.SeqUtils`.
- **Melting temperature (`Tm_NN`):** Import from `Bio.SeqUtils.MeltingTemp` (`from Bio.SeqUtils.MeltingTemp import Tm_NN`).

## Python / Biopython usage

- **Seq methods are callables:** `transcribe`, `complement`, and `reverse_complement` must be called with `()`. A bare attribute (e.g. `my_seq.transcribe`) returns a bound method object, not the result.
- **`Seq.count()` requires a `sub` argument:** `my_seq.count()` raises `TypeError`; use `my_seq.count("G")`.
- **Python is case-sensitive:** `my_seq1` ≠ `myseq1` — mismatched casing raises `NameError`.
- **Don't run shell commands inside the Python REPL:** `python3 align_test.py` and `python -c "..."` are `SyntaxError` inside `python`/REPL; run them at the OS prompt (`cmd`/PowerShell).
- **f-strings and tuple formatting:** Put `{value:.2f}` inside an f-string (`f"..."`), never as a bare `{...}` outside quotes (`SyntaxError`). Format each item of a tuple individually (e.g. `", ".join(f"{p:.2f}%" for p in percent)`), not the whole tuple (`TypeError: unsupported format string passed to tuple.__format__`).
- **Prefer explicit step-by-step code over compressed loops:** When writing or explaining learning code, use explicit step-by-step variables rather than compressed `dict` + `for`-loop patterns unless the user asks for a loop.
