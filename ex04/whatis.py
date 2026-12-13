import sys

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
