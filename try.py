try:
    x = int("1a")
except ValueError:
    print("Invalid number blud!")



def divide(a,b):
    if b==0:
        raise ZeroDivisionError("Division by zero not allowed")
    
    return a/b

try:
    print(divide(10,0))
except ZeroDivisionError as e:
    print("Error:", e)   # clean message, no traceback