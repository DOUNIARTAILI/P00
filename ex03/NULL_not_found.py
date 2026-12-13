from typing import Any

def NULL_not_found(object: Any) -> int:

    match object:
        case None:
            print(f'Nothing: {object} {type(object)}')
            return 0
        case float(NaN):
            print(f'Cheese: {object} {type(object)}')
            return 0
        case False:
            print(f'Fake: {object} {type(object)}')
            return 0
        case 0:
            print(f'Zero: {object} {type(object)}')
            return 0
        case '':
            print(f'Empty: {object} {type(object)}')
            return 0
        case _:
            print('Type not Found')
            return 1