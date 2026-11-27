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

class GradeBook:
      def __init__(self):
          self.students = []
      def add(self,student):
          self.students.append(student)
      def average(self):
          total=0
          for s in self.students:
              total+=s.score
          return total/len(self.students)
      def best(self):
            best=self.students[0]
            for s in self.students:
                if s.score>best.score:
                   best=s                 
            return best
      def pass_count(self):
         count=0
         for s in self.students:
             if s.is_pass():
                  count+=1
         return count
gb = GradeBook()
for i in range(5):
    while True:
        line = input("输入: 姓名 成绩 ")
        try:
              parts = line.split()
              name = parts[0]
              score = int(parts[1])
              break
        except (ValueError, IndexError):
              print("格式不对，要像这样:小明 88")
    gb.add(Student(name, score))

for s in gb.students:
    print(s)

print("平均:", round(gb.average(), 1))
b = gb.best()
print("最高:", b.name, b.score)
print("及格:", gb.pass_count(), "/", len(gb.students))


