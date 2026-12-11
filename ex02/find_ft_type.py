from typing import Any
# Any means that the function can accept any type of object: list, tuple, string, integer, dictionary, etc.

# def all_thing_is_obj(object: Any) -> int:
#     if isinstance(object, list):
#         print(f"List : {type(object)}")
#     elif isinstance(object, tuple):
#         print(f"Tuple : {type(object)}")
#     elif isinstance(object, set):
#         print(f"Set : {type(object)}")
#     elif isinstance(object, dict):
#         print(f"Dict : {type(object)}")
#     elif isinstance(object, str):
#         print(f"{object} is in the kitchen : {type(object)}")
#     else:
#         print("Type not found")
#     return 42

def all_thing_is_obj(object: Any) -> int:
    if type(object) == list:
        print(f"List : {type(object)}")
    elif type(object) == tuple:
        print(f"Tuple : {type(object)}")
    elif type(object) == set:
        print(f"Set : {type(object)}")
    elif type(object) == dict:
        print(f"Dict : {type(object)}")
    elif type(object) == str:
        print(f"{object} is in the kitchen : {type(object)}")
    else:
        print("Type not found")
    return 42





