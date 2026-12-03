from student import Student
from gradebook import GradeBook

PATH = "scores.json"


def show_all(gb):
    if len(gb.students) == 0:
        print("(空成绩单，还没有学生)")
        return
    print("姓名    分数  等级")
    for s in gb.students:
        print(f"{s.name:<6}{s.score:>4}  {s.grade_of()}")
def  add_student(gb):
      while True:
          line = input("输入 姓名 成绩（直接回车取消）: ")
          if line.strip() == "":
              print("已取消添加")
              return
          try:
              parts = line.split()
              name = parts[0]
              score = int(parts[1])
              break
          except (ValueError, IndexError):
              print("格式不对，要像这样：小明 88")
      gb.add(Student(name, score))
      print("已添加:", name, score)     


def find_student(gb, name):
    for s in gb.students:
        if s.name == name:
            return s
    return None


def query(gb):
    key = input("要查谁: ")
    found=[s for s in gb.students if key in s.name]
    if len(found) == 0:
        print("没找到:", key)
    else:
        for s in found:
            print(s)
def edit_score(gb):
      name = input("要改谁: ")
      s = find_student(gb, name)

      if s is None:
          print("没找到:", name)
          return

      while True:
          try:
              s.score = int(input("新成绩: "))
              break
          except ValueError:
              print("成绩要输入数字")

      print("已修改:", s)  
def delete_student(gb):
      name = input("要删谁: ")
      s = find_student(gb, name)

      if s is None:
          print("没找到:", name)
          return

      gb.students.remove(s)
      print("已删除:", name)   
def save_book(gb):
      gb.save(PATH)
      print("已保存", PATH)      


def main():
    gb = GradeBook()
    try:
        gb.load(PATH)
        print("读回存档:", len(gb.students), "人")
    except FileNotFoundError:
        print("没有存档，先添加学生吧")

    while True:
        print("=== 成绩单 ===")
        print("1 查看  2 添加  3 查询  4 修改  5 删除  6 保存 7 排名 8 及格学生 9 统计 0 退出")
        choice = input("请选择: ")

        if choice == "1":
            show_all(gb)
        elif choice == "2":
            add_student(gb)
        elif choice == "3":
            query(gb)
        elif choice == "4":
            edit_score(gb)
        elif choice == "5":
            delete_student(gb)
        elif choice == "6":
            save_book(gb) 
        elif choice == "7":
            show_ranking(gb)
        elif choice == "8":
            show_passing(gb)
        elif choice == "9":
            show_stats(gb)
        elif choice == "0":
              print("再见")
              break
        else:
              print("没有这个选项")
def show_ranking(gb):
    ranked = gb.ranking()
    if len(ranked) == 0:
        print("（空成绩单，还没有学生）")
        return
    print("排名  姓名    分数  等级")    
    for i in range(len(ranked)):
        print(f"{i+1:>4}  {ranked[i].name:<6}{ranked[i].score:>4}  {ranked[i].grade_of()}")
def show_passing(gb):
    passing = gb.passing_students()
    if len(passing) == 0:
        print("（空成绩单，还没有及格学生）")
        return
    for s in passing:
        print(s)
def show_stats(gb):
    if len(gb.students) == 0:                    
          print("（空成绩单，还没有学生）")
          return
    print(f"人数: {len(gb.students)}")          
    print(f"平均: {gb.average():.1f}")  
    print(f"最高: {gb.best()}")         


if __name__ == "__main__":
    main()