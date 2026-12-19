# Introduction to Bioinformatics — Course Reference

Source: `ug-bioinformatics course bundle/What is Bioinformatics.pdf` (lecture slides, 10/19/2023)

## What is Bioinformatics?

A multidisciplinary field at the intersection of biology and computer science. Computer science forms its backbone. It combines biology, computer science, and data analysis to manage, analyze, and interpret biological data.

**Significance across fields:**
- **Genomics** — sequencing, annotating, and analyzing genomes; critical for understanding genetic variation, evolution, and disease-related mutations
- **Proteomics** — identifying and classifying proteins, predicting function, understanding interactions
- **Structural Biology** — determining the 3D structures of biomolecules (proteins, nucleic acids)
- **Evolutionary Biology** — tracing evolutionary history using DNA sequence data
- **Systems Biology** — analyzing complex biological systems and their interactions as a whole
- **Pharmacogenomics** — tailoring drug treatments to individual genetic profiles

## Biological Fundamentals for Computer Scientists

**DNA** — the genetic material in all living organisms. Double-stranded helical structure with four nitrogenous bases: adenine (A), thymine (T), cytosine (C), guanine (G). The sequence of these bases carries genetic information coding for an organism's traits.

**RNA** — a nucleic acid similar to DNA but usually single-stranded. Bases: adenine (A), uracil (U), cytosine (C), guanine (G). Serves roles in protein synthesis and gene regulation.

**Proteins** — the workhorses of cells, from structure to catalyzing chemical reactions. Structure has four hierarchical levels: primary, secondary, tertiary, quaternary.

**Central Dogma of Molecular Biology:**
- DNA contains the instructions for an organism to develop, survive, and reproduce
- Genes in DNA encode protein molecules that carry out cellular functions
- **DNA replication** — making an identical copy of DNA
- **Transcription** — synthesis of RNA from a DNA template
- **Translation** — use of information in RNA to synthesize proteins
- Information flows in one direction: DNA → RNA → protein (or RNA directly to protein)

**Basic Genetics:**
- Mendel's laws: inheritance of traits; dominant/recessive alleles, Punnett squares
- **Genotype** (genetic makeup) → **Phenotype** (observable characteristics)
- **Mutations** — changes in DNA sequences; drive genetic diversity, disorders, and evolution

## Terminologies

- **Genome** — the complete set of an organism's genetic material, including all genes and non-coding sequences
- **Genomics** — the study of an organism's entire genome: structure, function, evolution
- **Genotype** — the genetic constitution of an individual, including specific variations
- **Phenotype** — observable characteristics or traits, influenced by genetics and environment
- **Gene** — a segment of DNA encoding a specific functional product, usually a protein
- **Allele** — one of two or more variations of a gene at a specific locus
- **Nucleotide** — basic building blocks of DNA/RNA: adenine, cytosine, guanine, thymine (DNA) or uracil (RNA)
- **DNA Sequencing** — determining the order of nucleotides in a DNA molecule
- **Polymerase Chain Reaction (PCR)** — technique to amplify a specific DNA segment
- **Homologous** — genes or sequences sharing a common ancestor
- **SNP** — single nucleotide polymorphism: a common single-nucleotide variation
- **Genetic Variation** — differences in DNA sequences among individuals/populations
- **Sequence Alignment** — matching two or more sequences to identify regions of similarity or homology
- **BLAST** — tool comparing a query sequence against a database to identify similarities
- **Phylogenetics** — study of evolutionary relationships among species/genes, shown as phylogenetic trees
- **Proteomics** — study of an organism's entire set of proteins, functions, and structures
- **Protein Structure Prediction** — predicting 3D structure from amino acid sequence
- **Genomic Database** — digital repository of genetic data, annotations, related information
- **Gene Expression** — process by which gene information is used to synthesize a functional product, usually a protein
- **Transcriptomics** — study of the complete set of RNA transcripts produced by an organism
- **Metagenomics** — analysis of genetic material recovered directly from environmental samples (may include DNA from multiple species)
- **Functional Annotation** — associating biological information with sequences to identify function of genes/proteins
- **Hidden Markov Model (HMM)** — statistical model used for sequence analysis and prediction
- **Variant Calling** — identifying genetic variations (SNPs, indels) from sequencing data
- **Biological Pathway** — series of interactions/reactions within a cell related to a specific function
- **Data Mining** — extracting useful patterns and knowledge from large biological datasets
- **Artificial Intelligence** — ML/deep learning techniques applied to bioinformatics problems
- **Epidemiology** — study of distribution/determinants of health-related states in populations
- **Phenome** — comprehensive set of phenotypic traits
- **Clinical Genomics** — application of genomics in clinical settings
- **GWAS** — genome-wide association study: scans the genome for variations associated with traits/diseases
- **CRISPR-Cas9** — gene-editing technology for precise DNA modification
- **Epigenetics** — heritable changes in gene expression caused by mechanisms other than DNA sequence changes
- **Biological Network** — representation of interactions between biological entities (e.g., proteins)

### Sequence-specific terminologies

- **Codon** — a triplet of nucleotides encoding a specific amino acid or stop signal (see `codons.md`)
- **Genetic Code** — rules mapping nucleotide sequences to amino acid sequences
- **Start Codon** — signals the start of translation (AUG)
- **Stop Codon** — terminates translation (UAA, UAG, UGA)
- **Anticodon** — three nucleotides in tRNA complementary to a codon
- **Translation** — protein synthesis from an mRNA template, via ribosomes and tRNA
- **Reading Frame** — the triplet grouping used to read a sequence; influences the resulting protein
- **Codon Table** — chart mapping codons to amino acids (see `codons.md`)
- **Frameshift Mutation** — insertion/deletion of nucleotides altering the reading frame

## Data Types and Sources

- **DNA sequences** — strings of nucleotides encoding genetic information; used for genetic variation, evolution, functional elements
- **RNA sequences** — usually single-stranded; roles in protein synthesis and gene regulation
- **Protein sequences** — primary structure of proteins; basis for functional analysis, structure prediction, drug discovery
- **3D structures** — structures of proteins/nucleic acids; essential for understanding shape and function
- **Functional data** — gene expression profiles, metabolic pathways; insights into gene/protein function

**Key databases:**
- **GenBank** — NCBI database of DNA sequences, genes, genomic data, metadata
- **UniProt** — global repository of protein sequences and functional information
- **Ensembl** — genome assemblies and gene annotations across species
- **KEGG** — pathways, disease, and functional information
- **PDB** — repository of 3D structural data for biological macromolecules

## Algorithms and Tools

**Sequence alignment:**
- **Needleman-Wunsch** — global alignment; finds best end-to-end alignment maximizing similarity; used to identify homologous regions
- **Smith-Waterman** — local alignment; identifies the most similar segments within two sequences; useful for conserved domains/motifs

**Sequence search:**
- **BLAST** — fast identification of database sequences similar to a query
- **HMMER** — searching sequence databases with hidden Markov models; useful for distant homologs and conserved protein domains

**Phylogenetic analysis:**
- Phylogenetic trees, multiple sequence alignment, inference methods (Maximum Likelihood, Bayesian)

**Popular software:** NCBI Tools, Bioconductor, EMBOSS

## Data Formats

- **FASTA** — text-based sequence format; header line starting with `>` followed by sequence data
- **GenBank** — annotated DNA sequences with rich metadata, annotations, and features
- **PDB** — atomic coordinates and structural information for macromolecules
- **Structured data** — machine-readable organized data (tables of genes, sequences, annotations)
- **Metadata** — source organism, publication references, experimental methods; provide context and reproducibility

## Challenges

1. **Big Data** — enormous genomic/transcriptomic/proteomic data volume; data integration; efficient analysis algorithms
2. **Algorithm accuracy** — alignment accuracy with noisy/incomplete data; minimizing false positives/negatives in gene prediction, variant calling, annotation; algorithm validation
3. **Ethics and privacy** — genomic privacy and misuse/discrimination; informed consent; data security; ethical research practices

## Case Studies

1. **Genome Sequencing and Assembly** — the Human Genome Project; bioinformatics assembles raw sequencing reads into a complete genome, identifying genes, regulatory elements, structural variations
2. **Protein Structure Prediction** — AlphaFold (DeepMind) predicts 3D structures from sequences with high accuracy using deep learning; pivotal for drug design and targeted therapies
3. **Drug Discovery and Pharmacogenomics** — targeted cancer therapies; identifying mutations driving cancer growth and matching targeted drugs; predicting individual drug response from genetic makeup