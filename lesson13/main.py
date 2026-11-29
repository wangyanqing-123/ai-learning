from student import Student
from gradebook import GradeBook


def main():
    gb = GradeBook()

    try:
        gb.load("scores.json")
        print("读回存档:", len(gb.students), "人")
    except FileNotFoundError:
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
        gb.save("scores.json")
        print("已存盘")

    for s in gb.students:
        print(s)

    print("平均:", round(gb.average(), 1))
    b = gb.best()
    print("最高:", b.name, b.score)
    print("及格:", gb.pass_count(), "/", len(gb.students))


if __name__ == "__main__":
    main()
