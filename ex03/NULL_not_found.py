from typing import Any
def NULL_not_found(object: Any) -> int:
    print("object: ", object)
    print("type: ", type(object))
    if  object == None:
        print(f"Nothing : {object} {type(object)}")
        return 0
    # Check for NaN (only float where self-inequality holds)
    if type(object) == float:
        print(f"Cheese : {object} {type(object)}")
        return 0
    if type(object) == int and object == 0:
        print(f"Zero : {object} {type(object)}")
        return 0
    if type(object) == str and object == "":
        print(f"Empty : {object} {type(object)}")
        return 0
    if type(object) == bool and object is False:
        print(f"Fake : {object} {type(object)}")
        return 0
    print("Type not found")
    return 1