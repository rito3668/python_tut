class todolist:
    def __init__(self):
        self.tasks=[]

    def add(self,task):
        self.tasks.append(task)

    def remove(self,task):
        if task not in self.tasks:
            print("notfound!")
            return 
        self.tasks.remove(task)

    def count(self)->int:
        return len(self.tasks)
    def search(self,keyw:str):
        return [t for t in self.tasks if keyw.lower() in t.lower()]
    
    def clear(self):
        self.tasks=[]