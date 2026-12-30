from weight import AMINO_ACID_WEIGHTS
def weight_calculator(proteins):
    results = []
    for protein in proteins:
        sequence = protein["sequence"]
        length = len(sequence)

        total_weight = 0

        for amino_acid in sequence:
            total_weight += AMINO_ACID_WEIGHTS[amino_acid]
            
        molecular_weight = total_weight - (length - 1) * 18.015
        new_protein = protein.copy()
        new_protein["length"] = length
        new_protein["mw"] = round(molecular_weight, 2)
        results.append(new_protein)
    return results