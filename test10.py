class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_pass(self):
        return self.score >= 60

s = Student("小明", 88)
print(s.is_pass())

s2 = s
s2.score = 100
print(s.score)
print('----------------')
class Student:
      def __init__(self, name, score):
          print("self 的门牌:", id(self))
          self.name = name
          self.score = score

s = Student("小明", 88)
print("s 的门牌:", id(s))