def report_generator(valid_proteins,results):
    if valid_proteins==[]:
        return "NO valid proteins found."
    
    sorted_proteins=sorted(valid_proteins,key=lambda x: x["mw"],reverse=True)       

    report=("=====BioForge Analysis Report=====\nID | Length | MW (kDa) | Strand\n")
    for protein in sorted_proteins:
        report+=(f"{protein["protein_id"]} | {protein["length"]} | {float(protein["mw"]/1000):.2f} | {protein["strand"]}")
    return report