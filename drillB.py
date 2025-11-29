class AgeError(Exception):
    pass


def set_age(age):
    if age<0:
        raise AgeError("Age can't be negative!")
    
    return age



try:
    print(set_age(-1))
except AgeError as e:
    print("Error:", e)   # clean message, no traceback