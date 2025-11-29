class UserError(Exception):
    pass



def validate_username(name:str)->str:
    if len(name)<3:
        raise UserError("Username must be at least 3 characters long")
    if not name.isalnum():
        raise UserError("Username must be alphanumeric")
    return name


try:
    print(validate_username("rito123"))
except UserError as e:
    print("Error:", e)
