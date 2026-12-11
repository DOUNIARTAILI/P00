import sys
import string

def parse_text(mystring: str):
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

# A tuple lets you group those related values into a single object and pass them around:
# results = parse_text(mystring)
# display_counters(results)
# Without a tuple, you'd need something like:
# total, upper, lower, punct, space, digit = parse_text(mystring)
# display_counters(total, upper, lower, punct, space, digit)

def displayCounters(results : tuple) :
    if len(results) != 6 :
        raise AssertionError("An error occured")
    print(f"The text contains {results[0]} characters:")
    print(f"{results[1]} upper letters")
    print(f"{results[2]} lower letters")
    print(f"{results[3]} punctuation marks")
    print(f"{results[4]} spaces")
    print(f"{results[5]} digits")

def main(argv):
    assert len(argv) <= 2, "more than one argument is provided"
    if len(argv) == 1:
        print("What is the text to count?")
        mystring = mystring = sys.stdin.readline()
    else:
        mystring = argv[1]
    # solution 1:
    displayCounters(parse_text(mystring))
    # solution 2 without using tuple:
    # total, upper, lower, punct, space, digit = parse_text(mystring)
    # print(f"The text contains {total} characters:")
    # print(f"{upper} upper letters")
    # print(f"{lower} lower letters")
    # print(f"{punct} punctuation marks")
    # print(f"{space} spaces")
    # print(f"{digit} digits")
    

if __name__ == "__main__":
    try:
        main(sys.argv)
    except AssertionError as e:
        print(f"AssertionError: {e}")

# On Linux/macOS, pressing Ctrl + D sends an EOF (End Of File) instead of a newline.
# $ python building.py
# What is the text to count?
# Hello World!<Ctrl+D>
# stores: ​‌
# "Hello World!"​‌
# without the trailing \n.
# Now the counts become:
# 12 characters total
# 1 space
# no extra newline counted as a space

# Why does the subject mention this?
# Because they expect you to use: sys.stdin.readline() instead of: input() 
# input() automatically removes the final newline, so you would never count it.