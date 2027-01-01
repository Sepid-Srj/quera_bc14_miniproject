from modules.m_parser_and_validator import pareser_and_validator
from modules.strands import generate_strands
from modules.m_orf_finder_and_translator import find_orfs
from modules.m_weight_calculator import weight_calculator
from modules.m_filter_and_annotator import filter_and_annotator
from modules.m_report_generator import report_generator
import sys

if __name__=="__main__":
    fasta= sys.stdin.read()
    records=pareser_and_validator(fasta)
    all_proteins=[]
    for record in records:
        sequence=record["sequence"]
        strands=generate_strands(sequence)
        forward=strands["forward"]
        reverse_complement=strands["reverse_complement"]
        orfs=find_orfs(forward,reverse_complement)
        proteins=weight_calculator(orfs)
        all_proteins.extend(proteins)
    filtered_proteins=filter_and_annotator(all_proteins)
    report=report_generator(filtered_proteins,proteins)
    print(report)
    
    