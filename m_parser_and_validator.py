def pareser_and_validator(fasta):
    
    if type(fasta)!=str or fasta==str():
        return None
    lines=fasta.splitlines()
    if not lines[0].startswith(">"):
        return None
    header=lines[0][1:].strip()
    if header==str():
        return None
    raw_sequence="".join(lines[1:]).upper()
    clean_sequence=str()
    for char in raw_sequence:
        if char ==">":
            return None
        if char in "ATCG":
            clean_sequence+=char
    if clean_sequence== str():
        return None
    forward=({"id":header,"sequence":clean_sequence})
    return forward    