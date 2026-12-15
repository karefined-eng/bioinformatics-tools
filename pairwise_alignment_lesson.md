# Pairwise Sequence Alignment with Biopython

Biopython's `Bio.Align` module provides the `PairwiseAligner` class for computing pairwise alignments between two biological sequences (DNA, RNA, or protein).

## Setup

```python
from Bio.Align import PairwiseAligner

aligner = PairwiseAligner()
```

## Alignment Mode

The aligner supports two modes:

```python
aligner.mode = "global"   # Needleman-Wunsch: aligns full length of both sequences
aligner.mode = "local"    # Smith-Waterman: aligns best-matching sub-region
```

- **Global**: every residue in both sequences is aligned; ends are penalized with gaps.
- **Local**: finds the highest-scoring aligned sub-region; unaligned ends are free.

## Scoring

Configure match, mismatch, and gap scores:

```python
aligner.match_score = 2       # score for a match (default 1)
aligner.mismatch_score = -1   # score for a mismatch (default 0)
aligner.open_gap_score = -5   # cost to open a gap
aligner.extend_gap_score = -1 # cost to extend an existing gap
```

A gap penalty scheme where opening is more expensive than extending (affine gap penalty) is typical for biological sequences.

## Running an Alignment

```python
alignments = aligner.align(target_sequence, query_sequence)
```

`align()` returns an `Alignments` object (a list-like container). Index into it to get individual `Alignment` objects:

```python
alignment = alignments[0]   # best-scoring alignment
```

Example from the session:

```python
alignments = aligner.align("AAACAAA", "AAAGAAA")
len(alignments)   # 2  (multiple alignments may share the same optimal score)
```

## Inspecting an Alignment Object

### String representation

`print(alignment)` shows a formatted alignment with match indicators:

```
target            0 AAAC-AAA 7
                  0 |||--||| 8
query             0 AAA-GAAA 7
```

- Columns show target / match-line / query.
- Numbers are the start/end coordinates of each aligned block.
- `|` marks matches; `-` marks mismatches or gaps.

### Rows

Each row is one sequence (target is row 0, query is row 1):

```python
alignment[0]   # target sequence string (with gaps)
alignment[1]   # query sequence string (with gaps)
```

Accessing a row index that doesn't exist raises `IndexError`:

```python
alignment[2]   # IndexError: row index out of range
```

Only two rows exist for a pairwise alignment.

### 2D access

```python
alignment[0, :]   # full target row as a string
```

### Indices

`alignment.indices` is a NumPy array of shape `(2, L)` where `L` is the aligned length. `-1` marks a gap position in that sequence:

```python
alignment.indices
# array([[  0,   1,   2, ..., 920, 921, 922],
#        [  0,   1,   2, ..., 896, 897,  -1]], shape=(2, 966))
```

### Coordinates

`alignment.coordinates` is a NumPy array of shape `(2, N)` giving the original sequence coordinates for each aligned column:

```python
alignment.coordinates
# array([[  0,  32,  32, ...],
#        [  0,  32,  33, ...]])
```

Values repeat across gap columns and `-1` indicates a gap.

### Length

```python
len(alignment)      # aligned length (number of columns)
alignment.length    # same as len(alignment)
```

### Aligned blocks

`alignment.aligned` returns a NumPy array of shape `(2, B, 2)` listing contiguous aligned blocks (start, end) for each sequence:

```python
alignment.aligned
# array([[[  0,  32],
#         [ 32,  36],
#         ...]],
#       [[[  0,  32],
#         [ 33,  37],
#         ...]])
```

## Example Output from Session

The session aligned two long genomic sequences (target ~923 bp, query ~898 bp) producing a 966-column alignment with many gaps and mismatches, typical of homologous but divergent sequences.

A shorter illustrative alignment:

```
target            0 ------A--A---ACA---A--A-------------------------------------
                  0 ------|--|---|||---|--|-------------------------------------
query             0 GGGGGGAGCATGTACAGCTAGCAGACCTTTTCGCGCGTACGCATTTGGGAGGAGCGGCAT
```

This shows a mostly-ungapped query aligned against a target where only a few positions match.

## Common Pitfalls

- `alignment.indicies` is a typo; the correct attribute is `alignment.indices`.
- `aligner.align()` may return multiple equally-scored alignments; use `alignments[0]` for the best.
- `alignment[2]` raises `IndexError` — pairwise alignments have exactly 2 rows.
- Formatting very large alignments with `print()` can be interrupted (`KeyboardInterrupt`) due to the cost of computing the pretty format.

## Typical Workflow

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
