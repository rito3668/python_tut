from typing import Dict,Any

def user_summary(name:str,age:int)->Dict[str,Any]:
    return {
        "name":name,
        "age":age,
        "adult":age>=18
    }