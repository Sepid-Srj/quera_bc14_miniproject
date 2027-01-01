def filter_and_annotator(proteins):
    valid_proteins = []
    for protein in proteins:
        if protein["length"] >= 4 and 500 <= protein["mw"] <= 200000:
            valid_proteins.append(protein.copy())
    valid_proteins.sort(key=lambda protein: protein["mw"])

    for i in range(len(valid_proteins)):
        valid_proteins[i]["protein_id"] = f"BFG_{i + 1:03d}"
    return valid_proteins