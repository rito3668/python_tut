class FileReadError(Exception):
    pass


def read_file(path:str)->str:
    try:
        with open(path,'r') as f:
            data = f.read()
            if not data.strip():
                raise FileReadError("File is empty!")
            
    except FileNotFoundError:
        raise FileReadError(f"File not found: {path}")
    

try:
    content = read_file("drillA.py")
    print(content)
except FileReadError as e:
    print("Error:", e)   # clean message, no traceback