class Student:
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def is_pass(self):
      return self.score>=60
    def grade_of(self):
        if self.score>=90:
            return "A"
        elif self.score>=80:
            return "B"
        elif self.score>=70:
            return "C"
        elif self.score>=60:
            return "D"
        else:
            return "E"
    def __str__(self):                         
      return self.name + " " + str(self.score) + " " + self.grade_of()

students = [Student("小明", 88), Student("小红", 95), Student("小刚", 55)]
for s in students:
    print(s)           

