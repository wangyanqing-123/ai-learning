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
students=[]
for i in range(5):
  while True:
    line=input("输入: 姓名 成绩")
    try:
        parts=line.split()
        name=parts[0]
        score=int(parts[1])  
        
        break
    except (ValueError, IndexError):
        print("格式不对，要像这样:小明 88")
  students.append(Student(name,score))
print(len(students))   
for student in students:
    print(student.name,student.score,student.grade_of())    
total=0
for student in students:
    total+=student.score
average=total/len(students)
print("平均成绩:",round(average,1))
best=students[0]
for student in students:
    if student.score>best.score:
        best=student
print("最高分同学:",best.name,best.score)
count=0
for student in students:
    if student.is_pass():
        count+=1
print("及格人数:",count,"/",len(students))
    
