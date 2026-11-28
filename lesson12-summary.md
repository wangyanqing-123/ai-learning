# 第 12 课总结：模块 import + 拆文件

日期：2026-11-28
文件：lesson12/student.py（Student 类）、lesson12/gradebook.py（GradeBook 类）、lesson12/main.py（主程序 + 守卫）
演示文件已清理（lesson12_test.py、main2.py、hello_module.py、demo_import_hello.py、name_demo.py、__pycache__）

## 一、课前复测（3 题）

| 题 | 结果 | 要点 |
|---|---|---|
| Q1 `s2.pass_line` 为什么是 60 | ✅ | s2 自己没有，向类借；类里是 60 |
| Q2 `__str__` 用 print 不 return | ❌ | 答「打对象地址 + NameError」；实际先打 print 内容，再 `TypeError: __str__ returned non-string (type NoneType)`。对象地址只在「类里没有 __str__」时出现 |
| Q3 `count=0` 缩进进 for | ✅ | 「每次都从 0 开始」，篮子每圈新建 |

## 二、核心知识点

### 1. 一个 .py 文件 = 一个模块

- 文件名就是模块名：`student.py` → `import student`，**不带 `.py`**
- 拆文件目的：一个文件管一件事，改哪补哪，不互相打架

### 2. 两种 import 写法

```python
import student              # 搬整个工具箱；用时 student.Student
from student import Student # 只拿名字；用时 Student
```

- 只写 `import student` 却直接写 `Student(...)` → `NameError: name 'Student' is not defined. Did you mean: 'student'?`（实验确认）

### 3. 谁写名字，谁 import

- `main.py` 写了 `Student`、`GradeBook` → 两行 import 都要
- `gradebook.py` 全文没有 `Student` 这个词，只接收别人造好的对象 `s`（用 `s.score` / `s.is_pass()`）→ 不用 import
- 反例：GradeBook 里若写 `Student(name, score)` → 必须补 `from student import Student`，否则 NameError

### 4. import 会把模块从头到尾执行一遍

- 实验：`import hello_module` 时，模块顶层的 `print("hello_module 被加载了")` 自动执行
- 危险：主程序摊在顶层时，别人 `import main` 会触发整个输入循环

### 5. `__name__` 与守卫

| 运行方式 | `__name__` 的值 |
|---|---|
| `python main.py`（直接运行） | `"__main__"` |
| `import main`（被导入） | `"main"`（模块名） |

```python
if __name__ == "__main__":
    main()
```

- 效果验证：`python -c "import main"` 不向用户要输入 ✅

## 三、动手记录

- `student.py`：用户自己把完整 Student 类（含 is_pass / grade_of / __str__）搬过来 ✅
- `gradebook.py`：用户自己剪切 GradeBook 类，内容完整 ✅
- `main.py`：用户请求代改；加了 `def main():`、整体缩进 4 格、末尾加守卫，逻辑未改
- 实测输出（v8，与 v7 一致）：

```
小明 88 B
小红 92 A
小刚 75 C
小丽 60 D
小强 95 A
平均: 82.0
最高: 小强 95
及格: 5 / 5
```

## 四、收尾小测（4 题）

| 题 | 考点 | 结果 |
|---|---|---|
| Q1 import main 为何不跑输入循环 | 守卫条件为 False | ✅ |
| Q2 gradebook.py 为何不用 import | 谁写名字谁 import | ⚠️ 先说口号，追问后答出「用造好的对象 s」 |
| Q3 加 add_new 写 Student 会怎样 | NameError，加 import | ⚠️ 报错答对，修法追问后答出 |
| Q4 无守卫被 import 的现象 | 输入循环立刻跑起来、向你要 5 人 | ❌ 答「乱码」（把我这边终端编码问题当成了程序现象） |

## 五、待强化

1. **机制表达要完整句**：不能只喊口号，要说出「因为文件里没出现 Student 这个词」
2. **区分环境现象与程序行为**：终端乱码是 Windows 编码问题，不是代码逻辑
3. 旧知识隔天掉（`__str__` return、except 认脸）——每课开头坚持 3 分钟复测

## 六、本课作业

1. 重跑 `lesson12/main.py`，对着三个文件口头讲一遍：谁 import 谁、为什么
2. 给 `GradeBook` 加 `__str__`，打印成一张名册（可选）
3. 把成绩存入文件、再运行读回（复用第 8 课，可选）

## 七、下节课

标准库 `json` + 成绩单存档/读回（v9）：顺势练「import 标准库」，复习文件读写与异常处理。
课前 3 分钟复测：① `from` 与 `import` 的区别 ② 为什么 gradebook.py 不用 import ③ 守卫那行判断什么。
