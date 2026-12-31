def report_generator(valid_proteins,result):
    if valid_proteins==[]:
        return "NO valid proteins found."
    
    sorted_proteins=sorted(valid_proteins,key=lambda x: x["MW"],reverse=True)       

    report=("=====BioForge Analysis Report=====\nID | Length | MW (kDa) | Strand\n")
    for protein in sorted_proteins:
        report+=(f"{protein["protein_ID"]} | {protein["length"]} | {float(protein["MW"]/1000,2)} | {result["strand"]}")
    return report