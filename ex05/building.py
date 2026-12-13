import sys
import string

def parse_text(mystring: str):
    """
    Analyze a string and count its different character types.

    Counts uppercase letters, lowercase letters, punctuation marks,
    spaces, and digits in the given string.

    Args:
        mystring (str): The string to analyze.

    Returns:
        tuple: A tuple containing six integer values in the following order:
            - Total number of characters
            - Number of uppercase letters
            - Number of lowercase letters
            - Number of punctuation marks
            - Number of whitespace characters
            - Number of digits
    """
    c_upper = 0
    c_lower = 0
    c_punct = 0
    c_digit = 0
    c_space = 0
    for c in mystring :
        if c.isupper() :
            c_upper += 1
        elif c.islower() :
            c_lower +=1
        elif c.isdigit() :
            c_digit += 1
        elif c.isspace() :
            c_space +=1
        elif c in string.punctuation:
            c_punct += 1
    return len(mystring), c_upper, c_lower, c_punct, c_space, c_digit


def displayCounters(results: tuple):
    """
    Display the character counts returned by parse_text().

    Takes a tuple containing six character counts and prints
    each result in a readable format.

    Args:
        results (tuple): A tuple of six integers returned by parse_text().

    Raises:
        AssertionError: If the tuple does not contain exactly six elements.

    Returns:
        None: The function prints the results without returning a value.
    """
    if len(results) != 6 :
        raise AssertionError("An error occured")
    print(f"The text contains {results[0]} characters:")
    print(f"{results[1]} upper letters")
    print(f"{results[2]} lower letters")
    print(f"{results[3]} punctuation marks")
    print(f"{results[4]} spaces")
    print(f"{results[5]} digits")

def main(argv):
    """
    Handle command-line arguments and execute the character counter.

    Checks that no more than one text argument is provided.
    If no argument is given, prompts the user to enter text
    through standard input.

    Calls parse_text() to count the characters and
    displayCounters() to display the results.

    Args:
        argv (list): Command-line arguments, including the script name.

    Raises:
        AssertionError: If more than one text argument is provided.

    Returns:
        None: The function displays the results without returning a value.
    """
    assert len(argv) <= 2, "more than one argument is provided"
    if len(argv) == 1:
        print("What is the text to count?")
        mystring = mystring = sys.stdin.readline()
    else:
        mystring = argv[1]

    displayCounters(parse_text(mystring))
    
    

if __name__ == "__main__":
    try:
        main(sys.argv)
    except AssertionError as e:
        print(f"AssertionError: {e}")

