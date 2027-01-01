# BioForge: Genetic Data Analysis Pipeline

BioForge is a Python program that takes a single FASTA record, cleans and analyzes it, and produces a readable report of candidate proteins. It is a bioinformatics mini-project for the Python Alpha QBC14 course and needs no specialized libraries.

## Pipeline Stages

The output of each stage is the input of the next.

| #   | Stage             | Task                                                                      |
| --- | ----------------- | ------------------------------------------------------------------------- |
| 1   | Parse & Validate  | Check the input, convert to uppercase and keep only `A`, `T`, `C` and `G` |
| 2   | Strands           | Build the reverse complement strand                                       |
| 3   | ORF Finder        | Find ORFs in six reading frames and translate them into proteins          |
| 4   | Weight            | Calculate the length and molecular weight of each protein                 |
| 5   | Filter & Annotate | Filter the proteins and assign IDs                                        |
| 6   | Report            | Sort by molecular weight and build the text report                        |

## Core Rules

- **ORF:** starts at an `AUG` codon and ends at the first stop codon (`UAA`, `UAG` or `UGA`) in the same frame. Incomplete ORFs are discarded, and overlapping ORFs within a frame are not recorded.
- **Molecular weight:** the sum of the amino acid weights minus `18.015 × (n - 1)`, where `n` is the number of amino acids.
- **Filter:** length of at least 4 and weight between 500 and 200,000 Da (inclusive).
- **IDs:** `BFG_001`, `BFG_002`, and so on.

## How to Run

The program requires Python 3:

```bash
git clone <repository-url>
cd <repository-folder>
python main.py
```

## Sample Input and Output

Input:

```text
>demo
AGCT NNN ATGAAA GCATTTGGGTAG GTC
```

Output:

```text
======= BioForge Analysis Report =======
ID | Length | MW (kDa) | Strand
BFG_001 | 5 | 0.55 | forward
```

## Invalid Input and Empty Results

| Case                | Message                    |
| ------------------- | -------------------------- |
| Invalid FASTA input | `Invalid FASTA input.`     |
| No valid proteins   | `No valid proteins found.` |

## Repository Structure

```text
miniproject/
├── docs/                            # flowcharts (PDF) and presentation (PowerPoint)
├── __init__.py
├── main.py                          # entry point, connects the pipeline stages
├── m_parser_and_validator.py        # stage 1: Parse & Validate
├── strands.py                       # stage 2: Strands
├── m_orf_finder_and_translator.py   # stage 3: ORF Finder
├── m_weight_calculator.py           # stage 4: Weight
├── m_filter_and_annotator.py        # stage 5: Filter & Annotate
├── m_report_generator.py            # stage 6: Report
├── codon_map.py                     # codon table
├── weight.py                        # amino acid weight table
├── .gitignore
├── LICENSE
└── README.md
```

## Limitations

This is a simplified educational model. Its output is only a prediction and does not prove that a real protein exists or functions.
