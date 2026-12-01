class Student:
    college="IMCC"

    @classmethod
    def change(cls,new_name):
        cls.college=new_name

Student.change("MGM")
print(Student.college)