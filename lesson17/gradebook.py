import student
import json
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
      def save(self,path):
          data=[]
          for s in self.students:
              data.append(student.student_to_dict(s))
          with open(path,"w",encoding="utf-8") as f:
             json.dump(data,f,ensure_ascii=False,indent=2)
      def load(self,path):
          with open(path,"r",encoding="utf-8") as f:
              data=json.load(f)
              for d in data:
                  self.students.append(student.student_from_dict(d))
      def ranking(self):
          return sorted(self.students, key=lambda s: s.score, reverse=True)
      def passing_students(self):
         return [s for s in self.students if s.is_pass()]       
     
