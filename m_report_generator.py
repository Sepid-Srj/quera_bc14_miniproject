def report_generator(output5):
    if output5==[]:
        return "NO valid proteins found."
    
    sorted_proteins=sorted(output5,key=lambda x: x["MW"],reverse=True)        
    report=("=====BioForge Analysis Report=====\nID | Length | MW (kDa) | Strand\n")
    for protein in sorted_proteins:
        report+=(f"{protein["protein_ID"]} | {protein["length"]} | {float(protein["MW"]/1000,2)} | {protein["strand"]}")
    return report