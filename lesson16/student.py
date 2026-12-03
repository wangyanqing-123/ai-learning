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
def student_to_dict(s):
    return{"name":s.name,"score":s.score}  
def student_from_dict(d):
    return Student(d["name"],d["score"])
    

