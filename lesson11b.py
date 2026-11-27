class Student:
    pass_line=60
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def is_pass(self):
        return self.score>=self.pass_line
s1=Student("小明",88)
s2=Student("小红",55)
s3=Student("小刚",65) 
print(s1.is_pass(),s2.is_pass(),s3.is_pass())
Student.pass_line=70
print(s1.is_pass(),s2.is_pass(),s3.is_pass())

   