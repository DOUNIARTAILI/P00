import sys

def parser(s : str):
    """
    Split a string into a list of words separated by spaces.

    Args:
        s (str): The string to split.

    Returns:
        list: A list of words.
    """
    words = []
    word = ""

    for c in s:
        if c != ' ':
            word += c
        else:
            if word:
                words.append(word)
                word = ""

    if word:
        words.append(word)

    return words



def main(argv):
    """
    Validate arguments and display words longer than n characters.

    Args:
        argv (list): Command-line arguments containing a string
                     and an integer n.

    Raises:
        AssertionError: If the arguments are invalid.
    """
    assert len(argv) == 3 , "the arguments are bad"
    
    try:
        n = int(sys.argv[2])
    except ValueError:
        raise AssertionError("the arguments are bad")

    s = argv[1]
    assert all(c.isalpha() or c == ' ' for c in s), "the arguments are bad"
    words = parser(s)
    print("words :", words)
    greater_than_n = lambda word: len(word) > n

    result = [word for word in words if greater_than_n(word)]
    print(result)


if __name__ == "__main__" :
    try:
        main(sys.argv)
    except AssertionError as e:
        print(f"AssertionError: {e}") 

