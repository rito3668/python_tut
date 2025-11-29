import json

class JsonError(Exception):
    pass


def read_json(text:str)->dict:
    try:
        return json.loads(text)
    
    except json.JSONDecodeError as e:
        raise JsonError("Invalid JSON")
    



try:
    print(read_json('{"name":"rito"}'))

except JsonError as e:
    print("Error:", e)   # clean message, no traceback