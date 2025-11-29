class Book:
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
    def is_big(self):
        if self.pages>300:
            return True
        else:
            return False
        
    
book = Book("hello","rito",400)
print(book.is_big())