# Finding a Shared Motif

## OVERVIEW
This program finds a **longest common substring** (shared motif) of a collection of DNA strings given in FASTA format.
It is a solution to the **"Finding a Shared Motif"** Rosalind problem **(ID: LCSM)**. The tool is simple, efficient, and ideal for practicing sets, binary search, and file handling in Python.

---

## FEATURES
- Reads <u>up to 100 DNA strings</u> in FASTA format from a text file (`rosalind_lcsm.txt`)
- Handles sequences that are <u>split across several lines</u>
- Uses <u>binary search on the length</u> and <u>set intersection</u>, so it finishes in a fraction of a second even on the largest datasets
- Always prints the <u>same answer on every run</u> (the alphabetically first one, if several exist)
- Clean, well-commented code with proper functions and type hints

---

## ⚠️ IMPORTANT NOTE
> <u>**!!!Please put the input file with name rosalind_lcsm.txt in the same folder as the code, otherwise you will receive an Error File Not Found!!!**</u>

---

## EXAMPLE
**Input** (rosalind_lcsm.txt):
```
>Rosalind_1
GATTACA
>Rosalind_2
TAGACCA
>Rosalind_3
ATACA
```
**Output:**
```
AC
```
- `TA` and `CA` are also correct answers. Rosalind accepts any longest common substring.

---

## HOW IT WORKS
1. Reads the FASTA file into a dictionary `{id: sequence}`, joining wrapped lines together
2. Takes the **shortest** sequence, because the answer can't be longer than it
3. To check a length `L`: collects every substring of length `L` from the shortest sequence into a set, then keeps only those that also appear in every other sequence (set intersection)
4. Uses **binary search** on `L`, from 1 to the length of the shortest sequence:
   - If a common substring of length `L` exists, saves it and tries longer
   - If not, tries shorter
   - This works because if a common substring of length `L` exists, its first `L-1` letters are common too
5. Prints the longest common substring found

**Worked example** (shortest sequence = `ATACA`, lengths 1 to 5):
```
L = 3: ATACA → {ATA, TAC, ACA}
       ∩ GATTACA → {TAC, ACA}
       ∩ TAGACCA → {}             ✗ try shorter
L = 1: {A, C, T} common            ✓ try longer
L = 2: ATACA → {AT, TA, AC, CA}
       ∩ GATTACA → {AT, TA, AC, CA}
       ∩ TAGACCA → {TA, AC, CA}   ✓ try longer
Search ends → longest length is 2 → print AC
```

---

## TECHNOLOGIES USED
- **Python**
- **TXT File** (FASTA format)
