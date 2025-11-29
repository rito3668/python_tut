def safe_int(x):
    try:
        return int(x)
    except ValueError:
        return None
    
print(safe_int("2345"))
print(safe_int("abc"))