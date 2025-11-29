class ValidationError(Exception):
    pass

class Product:
    def __init__(self,name:str,price:float):
        if not name.strip():
            raise ValidationError("Product name can't be stripped!")
        if price<0:
            raise ValidationError("Price can't be negative!")
        
        self.name = name
        self.price = price

    def info(self):
        return f"{self.name} - ${self.price}"
    

p1 = Product("rito",10)