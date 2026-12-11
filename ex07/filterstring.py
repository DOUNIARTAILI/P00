import sys

def parser(s):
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



def main(argv) :
    assert len(argv) == 3 , "the arguments are bad"
    
    try:
        n = int(sys.argv[2])
    except ValueError:
        raise AssertionError("the arguments are bad")

    # only letters and spaces allowed
    s = argv[1]
    assert all(c.isalpha() or c == ' ' for c in s), "the arguments are bad"
    words = parser(s)
    greater_than_n = lambda word: len(word) > n
    # creates a function that:
    # takes a word
    # computes its length
    # returns True if its length is greater than n
    # otherwise returns False
    
    print("greater_than_n ", greater_than_n)
    result = [word for word in words if greater_than_n(word)]
    print(result)


if __name__ == "__main__" :
    try:
        main(sys.argv)
    except AssertionError as e:
        print(f"AssertionError: {e}") 


# if you write: assert int(sys.argv[2]), "the arguments are bad" then several things happen:
# py filterstring.py "Hello the World" abc
# Python must evaluate: int("abc")
# before it can even check the assertion. int("abc") raises: ValueError: invalid literal for int() with base 10: 'abc'
# This is not an AssertionError, so your outer handler: except AssertionError doesn't catch it.
# so You get the full traceback.

# This means using assert int(...) is not really checking the type, it's checking whether the converted value is non-zero.
# For example: assert int("3")     