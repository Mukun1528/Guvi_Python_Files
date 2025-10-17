class student:
    def __init__(self,name,age,grade):
        self.name=name
        self.age=age
        self.grade=grade
    def get_mark(self):
        print("the employee name is",  self.name, "salary is", self.grade)
e1=student("mukun",21,375)
e2=student("ganesh",22,350)
e1.get_mark()
e2.get_mark()

