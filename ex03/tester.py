from NULL_not_found import NULL_not_found
Nothing = None
Garlic = float("NaN")
Zero = 0
Empty = ""
Fake = False
NULL_not_found(Nothing)
NULL_not_found(Garlic)
NULL_not_found(Zero)
NULL_not_found(Empty)
NULL_not_found(Fake)
print(NULL_not_found("Brian"))

# x = float("nan")

# print(x == x) => False
# Unlike normal numbers, NaN is never equal to itself.

# This follows the IEEE 754 floating-point standard.

# To check whether a value is NaN, use:
# import math

# x = float("nan")

# print(math.isnan(x)) => True

# Because NaN is a float, even though its value isn't a valid number.

# Remember:
# - type(float("nan")) → float
# - isinstance(float("nan"), float) → True
# - float("nan") == float("nan") → False
# - math.isnan(float("nan")) → True