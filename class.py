class User:
    def __init__(self,name,email):
        self.name = name
        self.email = email
    def masked_email(self):
        return self.email.split('@')[0]+"@***"
    

user1 = User("Alice","alice@gmail.com")
print(user1.masked_email())