# Bioinformatics Glossary — DNA → RNA → Protein

## Central Dogma Terms

**Complement** — Base-pairing rule between two nucleic acid strands: A–T, G–C (DNA); A–U, G–C (RNA). Not a standalone process; it is the physical matching that lets DNA strands pair and lets RNA polymerase copy a template.

**Template strand** — The DNA strand read by RNA polymerase during transcription. The mRNA produced is complementary to it (and antiparallel).

**Coding strand** — The DNA strand that has the same sequence as the mRNA (except T instead of U). It is not read directly by RNA polymerase.

**Transcription** — The process of copying a DNA template strand into mRNA. RNA polymerase pairs RNA nucleotides against the template (A→U, T→A, G→C, C→G). In eukaryotes: nucleus. In prokaryotes: cytoplasm/nucleoid.

**mRNA (messenger RNA)** — The RNA transcript that carries the coding sequence from DNA to the ribosome.

**Codon** — A triplet of mRNA nucleotides that specifies one amino acid (or a stop signal). Read 5′→3′.

**Translation** — The process of decoding mRNA into a polypeptide. Ribosomes read codons; tRNAs bring matching amino acids; peptide bonds form between them.

**Ribosome** — The molecular machine that performs translation. Composed of rRNA and proteins.

**tRNA (transfer RNA)** — Adapter molecule with an anticodon that base-pairs with an mRNA codon and carries the corresponding amino acid.

**Anticodon** — The triplet on tRNA complementary to an mRNA codon.

**Polypeptide / Protein** — The chain of amino acids produced by translation, which folds into a functional protein.

**Transcribe / transcribe()** — Biopython `Seq` method that returns a new `Seq` with T→U substitution only. Does not complement; does not mutate the original.

**Complement / complement()** — Biopython `Seq` method that returns the complementary strand (A↔T/G↔C) without transcribing to RNA.

**Reverse complement / reverse_complement()** — Biopython `Seq` method that complements and reverses the sequence.

**Translate / translate()** — Biopython `Seq` method that translates an RNA (or DNA) sequence into a protein string using the standard genetic code.

## Core Genomics

**Genome** — The complete set of an organism's genetic material, including all its genes and non-coding sequences.

**Genomics** — The study of an organism's entire genome: structure, function, and evolution.

**Gene Expression** — The process by which genetic information is used to produce a functional gene product, usually a protein.

## Variation & Inheritance

**SNP / Single Nucleotide Polymorphism** — A common genetic variation involving a single nucleotide change in a DNA sequence.

**Allele** — One of two or more variations of a gene at a specific locus on a chromosome.

**Frameshift Mutation** — A mutation from insertion or deletion of nucleotides that alters the reading frame of a sequence.

## Sequence Analysis

**Sequence Alignment** — The process of matching two or more sequences to identify regions of similarity or homology.

**Reading Frame** — The specific grouping of nucleotides into triplets during translation; influences the resulting protein sequence.

**Homologous** — Genes or sequences that share a common ancestor.

**Needleman-Wunsch** — Global sequence alignment algorithm; maximizes similarity end-to-end.

**Smith-Waterman** — Local sequence alignment algorithm; identifies the most similar segments within sequences.

**BLAST** — A widely used tool for comparing a query sequence against a sequence database to identify similarities.

**HMMER** — A tool for searching sequence databases using hidden Markov models.

## Omics Fields

**Genomics / Transcriptomics / Metagenomics** — Study of entire genomes / complete RNA transcripts / genetic material from environmental samples.

**GWAS** — Genome-wide association study; scans the genome for variations associated with traits or diseases.

**Pharmacogenomics** — Study of how genetic variations affect an individual's response to drugs.

**CRISPR-Cas9** — Gene-editing technology for precise modification of DNA.

**Epigenetics** — Heritable changes in gene expression or cellular phenotype caused by mechanisms other than DNA sequence changes.

## Data Formats

**FASTA** — Text-based sequence format: a header line starting with `>`, followed by the sequence data.

**GenBank** — Annotated DNA sequence database and file format with rich metadata and features.

**PDB** — Repository of 3D structural data (atomic coordinates) for biological macromolecules.

**GenBank / UniProt / Ensembl / KEGG** — Key biological databases for sequences, proteins, genomes, and pathways respectively.

## Biopython-Specific

**Seq object** — `from Bio.Seq import Seq`. Immutable sequence; methods return new `Seq` objects.

**Callable methods** — `transcribe()`, `complement()`, `reverse_complement()`, `translate()` must be called with `()`.
