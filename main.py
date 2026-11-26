def read_dna_from_txt(file_path: str) -> dict[str, str]: # Reads FASTA-formatted DNA sequences into id: sequence
    sequences: dict[str, str] = {} # Create an empty dictionary for pairs
    current_id = "" # Create empty variable for the current ID
    with open(file_path) as f: # Open the file for reading
        for line in f:
            cleaned = line.strip() # Remove leading or trailing whitespace
            if not cleaned: # Skip blank lines
                continue
            if cleaned.startswith(">"):  # Check if this line is a FASTA header
                current_id = cleaned[1:] # Use the text after '>' as the sequence id
                sequences[current_id] = "" # Start a fresh empty sequence for this id
            else:
                sequences[current_id] += cleaned.upper() # Uppercase only the sequence bases
    return sequences


def substrings_of_length(sequence: str, length: int) -> set[str]: # Returns every substring of the given length in the sequence
    return {sequence[i:i + length] for i in range(len(sequence) - length + 1)} # Slide a window of this length across the sequence


def has_common_substring(sequences: list[str], length: int) -> str | None: # Returns a common substring of this length, or None if there is none
    shortest = min(sequences, key=len) # The answer can't be longer than the shortest sequence
    common = substrings_of_length(shortest, length) # All candidates of this length
    for sequence in sequences:
        common &= substrings_of_length(sequence, length) # Keep only the candidates that also appear in this sequence
        if not common: # Nothing is left, so no common substring of this length exists
            return None
    return min(common) # Return the alphabetically first one, so the output is the same on every run


def find_longest_common_substring(sequences: list[str]) -> str: # Binary search on the length of the longest common substring
    low, high = 1, len(min(sequences, key=len)) # Possible lengths: from 1 up to the length of the shortest sequence
    best = "" # Empty variable for the longest common substring found so far
    while low <= high:
        mid = (low + high) // 2 # Try the middle length
        found = has_common_substring(sequences, mid)
        if found: # A common substring of this length exists, so save it and try longer
            best = found
            low = mid + 1
        else: # No common substring of this length, so nothing longer exists either, try shorter
            high = mid - 1
    return best # Return the longest common substring


def main() -> None: # Runs the overall program: reads file, finds the longest common substring, prints result
    sequences = read_dna_from_txt("rosalind_lcsm.txt")
    print(find_longest_common_substring(list(sequences.values())))


if __name__ == "__main__": # Entry point of the code
    main()
