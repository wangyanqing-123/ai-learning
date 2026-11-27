class Student:
      pass_line = 60

      def __init__(self, name, score):
          self.name = name
          self.score = score

s1 = Student("小明", 88)
s2 = Student("小红", 55)

print(Student.pass_line)    # ①
print(s1.pass_line)         # ②
print(s2.pass_line)         # ③

s1.pass_line = 50           # 注意这一句
print("--- 改 s1 之后 ---")
print(Student.pass_line)    # ④
print(s1.pass_line)         # ⑤
print(s2.pass_line)         # ⑥
print("**********")
Student.pass_line = 70
print(s1.pass_line)  
print(s2.pass_line)