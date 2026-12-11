import sys

NESTED_MORSE = {
    " ": "/ ",
    "A": ".- ",
    "B": "-... ",
    "C": "-.-. ",
    "D": "-.. ",
    "E": ". ",
    "F": "..-. ",
    "G": "--. ",
    "H": ".... ",
    "I": ".. ",
    "J": ".--- ",
    "K": "-.- ",
    "L": ".-.. ",
    "M": "-- ",
    "N": "-. ",
    "O": "--- ",
    "P": ".--. ",
    "Q": "--.- ",
    "R": ".-. ",
    "S": "... ",
    "T": "- ",
    "U": "..- ",
    "V": "...- ",
    "W": ".-- ",
    "X": "-..- ",
    "Y": "-.-- ",
    "Z": "--.. ",
    "0": "----- ",
    "1": ".---- ",
    "2": "..--- ",
    "3": "...-- ",
    "4": "....- ",
    "5": "..... ",
    "6": "-.... ",
    "7": "--... ",
    "8": "---.. ",
    "9": "----. ",
}
# Only the specified characters are removed from the right side.
# s = "000123000"
# print(s.rstrip("0")) => 000123

# Your dictionary values end with a space: Notice the extra space at the end.
# Using: return res.rstrip() changes it to: "... --- ..." 
# which matches the subject's expected output.

def incoded(mystring :str) -> str:
    res = ""
    for c in mystring.upper():
        assert c.isalnum() or c == " ", "the arguments are bad"
        res += NESTED_MORSE[c]
    return res.rstrip()

def main(argv):
    assert len(argv) == 2, "the arguments are bad"
    print(incoded(argv[1]))

if __name__ == "__main__":
    try:
        main(sys.argv)
    except AssertionError as e:
        print(f"AssertionError: {e}")