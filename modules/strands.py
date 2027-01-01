COMPLEMENT_MAP = {"A":"T","T":"A","C":"G","G":"C"}
COMPLEMENT_MAP["A"]
COMPLEMENT_MAP["T"]
COMPLEMENT_MAP["C"]
COMPLEMENT_MAP["G"]

def generate_strands(forward):
    complement_bases = []
    for base in forward:
        complement_bases.append(COMPLEMENT_MAP[base])

    complement = "".join(complement_bases)

    reverse_complement = complement[::-1]

    return {"forward": forward,"reverse_complement": reverse_complement}

