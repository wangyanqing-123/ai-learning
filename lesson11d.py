class Student:
      count = 0                        

      def __init__(self, name, score):
          self.name = name
          self.score = score
          Student.count += 1
          self.no = Student.count      # 把当前人数当学号，存进对象

s1 = Student("小明", 88)
s2 = Student("小红", 55)
print(s1.no, s2.no, Student.count)