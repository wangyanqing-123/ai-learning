try:
    int("八十八")
except ValueError:
    print("抓到了")
class Student:
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def __str__(self):
        return self.name+" "+str(self.score)    
s=Student("小明",88)
print(s)

    
