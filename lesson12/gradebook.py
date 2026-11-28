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