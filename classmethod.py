class A:
    school="jnkvv"
    def __init__(self,name):
        self.name=name

    @classmethod
    def schooldata(cls):
        cls.school="college of agricultural engineering Jabalpur"   
        # return (cls.school,self.name )
        return cls.school,self.name


a=A("shubham")
print(A.schooldata())