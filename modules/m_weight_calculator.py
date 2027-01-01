from data.weight import AMINO_ACID_WEIGHTS

def weight_calculator(proteins):
    results = []
    for protein in proteins:

        sequence = protein["sequence"]
        strand = protein["strand"]
        start_pos = protein["start_pos"]
        length = len(sequence)

        total_weight = 0

        for amino_acid in sequence:
            total_weight += AMINO_ACID_WEIGHTS[amino_acid]
        peptide_bonds = length - 1
        molecular_weight = total_weight - (peptide_bonds * 18.015)
        new_protein = {
            "sequence": sequence,
            "strand": strand,
            "start_pos": start_pos,
            "length": length,
            "mw": round(molecular_weight, 2)
        }

        results.append(new_protein)
    return results