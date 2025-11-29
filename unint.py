from typing import Union

class ParseError(Exception):
    pass


def parse_value(v: Union[int, str]) -> int:
    # Case 1: already an int
    if isinstance(v, int):
        return v

    # Case 2: string that can be converted
    if isinstance(v, str):
        s = v.strip()

        # Allow negative numbers
        if s.startswith('-'):
            if s[1:].isdigit():
                return int(s)
            else:
                raise ParseError(f"Invalid numeric string: '{v}'")

        # Normal digits
        if s.isdigit():
            return int(s)

        # If nothing matches → bad string
        raise ParseError(f"Invalid numeric string: '{v}'")

    # Other types (float, list, etc.)
    raise ParseError(f"Unsupported type: {type(v)}")
print(parse_value(10))        # 10
print(parse_value("42"))      # 42
print(parse_value("-15"))     # -15
print(parse_value("   7  "))  # 7
try:
    print(parse_value("hello"))
except ParseError as e:
    print("Error:", e)   # clean message, no traceback

