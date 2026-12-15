from Bio.Align import PairwiseAligner

# Sequences from your guide
seq1 = "CACTGTA"
seq2 = "CATGTTA"

# Initialize aligner
aligner = PairwiseAligner()
aligner.mode = "global"  # Change to "local" for Smith-Waterman

# Set custom scoring scheme from the PDF
aligner.match_score = 3
aligner.mismatch_score = 1
aligner.open_gap_score = -1
aligner.extend_gap_score = -1

# Perform alignment
alignments = aligner.align(seq1, seq2)

# Print the top-scoring alignments
print(f"Optimal Score: {alignments.score}\n")
for alignment in alignments:
    print(alignment)