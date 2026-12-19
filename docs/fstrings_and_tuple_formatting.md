# f-Strings & Tuple Formatting in Python

A reference lesson captured from debugging Stage 1 of `cryptosporidium_nested_pcr_mastery.ipynb`.

## What Went Wrong

Given these four *Cryptosporidium* 18S rRNA primers and their GC percentages:

```python
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

my_seq1 = Seq('TTCTAGAGCTAATACATGCG')
my_seq2 = Seq('CCCATTTCCTTCGAAACAGGA')
my_seq3 = Seq('GGAAGGGTTGTATTTATTAGATAAAG')
my_seq4 = Seq('AAGGAGTAAGGAACAACCTCCA')

frac1 = gc_fraction(my_seq1)
frac2 = gc_fraction(my_seq2)
frac3 = gc_fraction(my_seq3)
frac4 = gc_fraction(my_seq4)

percent = frac1 * 100, frac2 * 100, frac3 * 100, frac4 * 100
```

These `print()` attempts fail:

```python
print("The respective GC percentages are", {percent:.2f})
print("The respective GC percentages are", {percent:.2f}%)
```

## Why It Failed (Two Separate Errors)

1. **`SyntaxError` — `{...}` is outside an f-string:**
   - Format expressions like `{value:.2f}` only work **inside** a string literal prefixed with `f` (e.g. `f"{value:.2f}"`).
   - Outside quotes, `{...}` tells Python to create a **set literal**, so `:.2f` (and `%`) are invalid syntax.

2. **`TypeError` — formatting a `tuple` instead of a number:**
   - Writing `percent = a, b, c, d` packs all four floats into a single `tuple`.
   - Even inside an f-string (`f"{percent:.2f}"`), Python cannot apply `:.2f` to a tuple and raises:
     ```
     TypeError: unsupported format string passed to tuple.__format__
     ```

## How to Format f-Strings Properly

### Single numeric value
```python
gc_pct = gc_fraction(my_seq1) * 100
print(f"SSU-F1 GC%: {gc_pct:.2f}%")
```
Output:
```text
SSU-F1 GC%: 40.00%
```

### Tuple of numbers — generator + `", ".join(...)`
Best when you have any number of values in a tuple or list:
```python
print("The respective GC percentages are:", ", ".join(f"{p:.2f}%" for p in percent))
```
Output:
```text
The respective GC percentages are: 40.00%, 47.62%, 26.92%, 45.45%
```

### Tuple of numbers — indexing each element
Simple and explicit when you know the exact count:
```python
print(f"The respective GC percentages are {percent[0]:.2f}%, {percent[1]:.2f}%, {percent[2]:.2f}%, {percent[3]:.2f}%")
```
Output:
```text
The respective GC percentages are 40.00%, 47.62%, 26.92%, 45.45%
```

### Named items — loop over a dictionary (or `zip`)
Clearer output when each number belongs to a specific primer:
```python
primers = {
    "SSU-F1": my_seq1,
    "SSU-R1": my_seq2,
    "SSU-F2": my_seq3,
    "SSU-R2": my_seq4,
}

for name, seq in primers.items():
    print(f"{name}: {gc_fraction(seq) * 100:.2f}%")
```
Output:
```text
SSU-F1: 40.00%
SSU-R1: 47.62%
SSU-F2: 26.92%
SSU-R2: 45.45%
```

## Quick Format-Specifier Cheat Sheet

| Specifier | Meaning | Example (`value = 47.619047`) | Result |
| :--- | :--- | :--- | :--- |
| `:.2f` | Fixed-point float, 2 decimal places | `f"{value:.2f}%"` | `47.62%` |
| `:.1f` | Fixed-point float, 1 decimal place | `f"{value:.1f}%"` | `47.6%` |
| `:.0f` | Rounded whole number | `f"{value:.0f}%"` | `48%` |
| `:.2%` | Multiplies by 100 automatically and adds `%` | `f"{0.47619:.2%}"` | `47.62%` |

Note on `:.2%`: pass the **raw fraction** from `gc_fraction(seq)` (e.g. `0.47619`), not `frac * 100`.

## Common Pitfalls

- **Forgetting the `f` prefix:** `print("{x:.2f}")` prints the literal text `{x:.2f}` instead of the number.
- **Putting `{...}` outside the quotes:** `print("GC:", {x:.2f})` causes a `SyntaxError`.
- **Formatting a collection directly:** `f"{percent:.2f}"` fails with `TypeError` when `percent` is a `tuple` or `list`; format each item individually.
- **Double-multiplying with `:.2%`:** `f"{gc_fraction(seq) * 100:.2%}"` prints `4761.90%` instead of `47.62%`.
