class Er(Exception):
    pass

def safe_devide(a,b):
    if b==0:
        raise Er("Division by zero is not allowed!")
    return a/b

try:
    print(safe_devide(10,0))
except Er as e:
    print("Error:", e)   # clean message, no traceback