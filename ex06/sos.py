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

def incoded(mystring: str) -> str:
    """
    Convert a string into Morse code.

    Converts each character to uppercase and replaces it with
    its corresponding Morse code representation using NESTED_MORSE.
    Each Morse code sequence is separated by a space.
    Removes trailing whitespace from the final result.

    Args:
        mystring (str): The string to encode into Morse code.

    Returns:
        str: The Morse code representation of the input string.

    Raises:
        AssertionError: If the string contains invalid characters.
        KeyError: If a character is not found in NESTED_MORSE.
    """
    res = ""
    for c in mystring.upper():
        assert c.isalnum() or c == " ", "the arguments are bad"
        res += NESTED_MORSE[c]
    return res[:-1]

def main(argv):
    """
    Validate arguments and print the encoded Morse code.

    Args:
        argv (list): Command-line arguments.

    Raises:
        AssertionError: If the number of arguments is incorrect.
    """
    assert len(argv) == 2, "the arguments are bad"
    print(incoded(argv[1]))

if __name__ == "__main__":
    try:
        main(sys.argv)
    except AssertionError as e:
        print(f"AssertionError: {e}")