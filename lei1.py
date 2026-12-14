class Student:
    def __init__(self,name,age,score):
        self.name = name
        self.age = age
        self.score = score

    def show_info(self):
        print(self.name,self.age)

    def is_pass(self):
        if self.score >= 60:
            print("Ture")
        else:
            print("False")


stu1 = Student("Lili",18,60)
stu2 = Student("lihua",19,59)


stu1.show_info()
print(stu1.is_pass())
stu2.show_info()
print(stu2.is_pass())
stu2.show_info()
