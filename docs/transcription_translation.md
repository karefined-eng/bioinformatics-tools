# Transcription & Translation Walkthrough — Theory + Biopython Simulation

## Lesson Example

DNA template strand:
```
TCGGTGAATCTGTTTTGAT
```

## Step 1 — Complementation / Base Pairing

RNA polymerase reads the template strand and pairs RNA nucleotides against it:

| DNA template | RNA nucleotide |
|--------------|----------------|
| T | A |
| C | G |
| G | C |
| C | G |
| G | C |
| T | A |
| G | C |
| A | U |
| A | U |
| T | A |
| C | G |
| T | A |
| G | C |
| T | A |
| T | A |
| T | A |
| G | C |
| A | U |
| T | A |

## Step 2 — Transcription (DNA → mRNA)

Resulting mRNA (complement of template, T→U):

```
AGCCACUUAGACAAACUA
```

> **Biopython note:** `dna.transcribe()` alone only swaps T→U without complementing, giving `UCGGUGAAUCUGUUUGAU`. To match the slide, you must complement first, then transcribe: `dna.complement().transcribe()`.

## Step 3 — Translation (mRNA → Protein)

Ribosome reads mRNA in codons (triplets), 5′→3′:

| Codon | Amino acid | One-letter |
|-------|------------|------------|
| AGC | Serine | S |
| CAC | Histidine | H |
| UUA | Leucine | L |
| GAC | Aspartic acid | D |
| AAA | Lysine | K |
| CUA | Leucine | L |

**Resulting polypeptide:** `SHLDKL`

## Biopython Commands

```python
from Bio.Seq import Seq

dna = Seq("TCGGTGAATCTGTTTTGAT")

# Step 1+2: complement then transcribe to mRNA
rna = dna.complement().transcribe()
print(rna)    # AGCCACUUAGACAAACUA

# Step 3: translate mRNA to protein
protein = rna.translate()
print(protein)  # SHLDKL
```

## What Happens Physically

**Transcription:** DNA double helix unwinds locally. RNA polymerase binds the promoter, reads the template strand 3′→5′, and synthesizes mRNA 5′→3′ by forming phosphodiester bonds between ribonucleotides. The mRNA detaches and, in eukaryotes, exits the nucleus through nuclear pores.

**Translation:** The mRNA threads through a ribosome. tRNA molecules with matching anticodons enter the ribosome, each carrying its corresponding amino acid. The ribosome catalyzes peptide bonds between adjacent amino acids, releasing the tRNAs. The chain grows until a stop codon is reached, then folds into a functional protein.
