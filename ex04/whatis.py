import sys
# The sys module allows us to access command-line arguments using sys.argv.



if len(sys.argv) > 2:
    msg = "AssertionError: more than one argument is provided"
    print(msg, file=sys.stderr)
    sys.exit(1)

if len(sys.argv) == 2 :
    try:
        n = int(sys.argv[1])
    except ValueError:    
        msg = "AssertionError: argument is not an integer"
        print(msg, file=sys.stderr)
        sys.exit(1)
    if n % 2 == 0:
        print("I'm Even.")
    else :
        print("I'm Odd.")

# When you execute: python3 whatis.py 14
# Python stores the arguments in a list: sys.argv = ["whatis.py", "14"]
# Convert the argument into an integer
# Command-line arguments are always received as strings.
# For example, "14" is a string, not an integer.

# int() converts it into an integer.

# If conversion fails (for example, "Hi!"), Python raises a ValueError, which we catch and replace with the required AssertionError.