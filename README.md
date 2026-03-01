### Biofastq_utils
A small Python library for working with nucleotide sequences and FASTQ data.

The project demonstrates object-oriented design (abstraction and polymorphism)
for sequence manipulation and uses Biopython for FASTQ processing.

## Features

### 1. Object-Oriented Sequence Model

Implements a hierarchy of biological sequence classes:

- `BiologicalSequence` — abstract base class defining the common interface
- `NucleicAcidSequence` — base class for DNA and RNA
- `DNASequence` — DNA-specific implementation (includes transcription)
- `RNASequence` — RNA-specific implementation
- `AminoAcidSequence` — protein sequence representation

Supported operations:

- `len(sequence)`
- indexing and slicing
- alphabet validation
- complement
- reverse
- reverse complement
- DNA → RNA transcription
- molecular weight calculation (proteins)

### 2. FASTQ Filtering with Biopython

`fastq_processing.py` provides:

- Filtering by GC content
- Filtering by sequence length
- Filtering by average Phred+33 quality
- Support for interval bounds or single upper-bound value

### convert_multiline_fasta_to_oneline

Converts a FASTA file with multi-line sequences into canonical two-line format:
- One header line starting with >
- One full concatenated sequence line
Useful for normalizing FASTA files before downstream processing.

### parse_blast_output

Parses BLAST pairwise TXT output and extracts the best-hit description for each query.
- Extracts one description per query
- Sorts results alphabetically
- Writes results to a text file (one description per line)

### Requirements
Python 3.10+
External dependencies: biopython>=1.86

### Installation
Copy the module files to your project and import them.

### Structure
biofastq_utils/

sequences.py # OOP biological sequence classes
fastq_processing.py # FASTQ filtering using Biopython
bio_files_processor.py contains parse_blast_output(), convert_multiline_fasta_to_oneline()
requirements.txt
README.md

### Usage example:

Protein sequence
```python
from sequences import AminoAcidSequence

protein = AminoAcidSequence("MKT")

print(len(protein))
print(protein.molecular_weight())
```
FASTQ filtering
```python
from fastq_processing import filter_fastq

filtered = filter_fastq(
    input_fastq="input.fastq",
    output_fastq="filtered.fastq",
    gc_bounds=(20, 80),
    length_bounds=(50, 150),
    quality_threshold=30
)
```