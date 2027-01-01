# Module 3 : ORF finder and


from data.codon_map import CODON_MAP


def find_orfs(forward, reverse_complement):
    reshte = []

    reshte_dna = {"forward": forward, "reverse": reverse_complement}

    for name_reshte, tavali_dna in reshte_dna.items():
        tavali_rna = tavali_dna.replace("T", "U")

        for frame in range(3):
            protein = ""
            start = None

            for i in range(frame, len(tavali_rna) - 2, 3):

                codon = tavali_rna[i : i + 3]

                if start is None:
                    if codon == "AUG":
                        start = i
                        protein = CODON_MAP[codon]
                else:
                    amino_asid = CODON_MAP[codon]

                    if amino_asid == "STOP":
                        reshte.append(
                            {
                                "sequence": protein,
                                "strand": name_reshte,
                                "start_pos": start,
                            }
                        )
                        start = None
                    else:
                        protein += amino_asid

    return reshte
