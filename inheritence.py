class father:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def show(self):
            print("name:",self.name)
            
class mother:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def display(self):
            print("age:",self.age)

class child(father,mother):
    def show(self):
            print("name:",self.name)
            print("age:",self.age)

f=father("john",50)
m=mother("jane",45)
c=child("jack",20)

print(f.show())
print(m.display())
print(c.show())