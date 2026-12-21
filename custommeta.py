class Graduate:

    degree="B.TEC"   

class Custommeta(type):
    def __new__(cls,name,bases,artts):
        print(f"creating the class {name}")
        bases=(Graduate,)
        print(artts)
        return super().__new__(cls,name,bases,artts)

class Student(metaclass=Custommeta):
    school="servite" 



# print(type(Student))
# print(type(Graduate))    
print (Student().degree)