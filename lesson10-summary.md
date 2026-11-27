# 第 10 课总结：类（class）入门

日期：2026-11-21
文件：lesson10.py（毕业作品 v6）、test10.py（实验）

## 一、课前复测（3 题）

- Q1 break 位置：首答「输对输错都失效」——结论沾边、机制说不清。追问后完整说对：break 在 try 前 → 第一轮必退出；输错那轮 int 没跑、score 未赋值 → 后面 NameError ✅
- Q2 except 认脸：答「接不住、当场死」——与第 9 课 Q3 同款错误。实验：`print(int("八十八"))` → 最后一行 `ValueError: invalid literal for int()...`；改 try/except ValueError → 打印「抓到了」。结论：脸 = 最后一行冒号前的词，`ValueError` 接得住 ⚠️→实验纠正
- Q3 with 的完整意义：只记得「自动关闭」，提示「read 报错时 close 跑不跑」后补出「报错也会关」✅

## 二、核心知识点

### 1. 类 = 把「数据 + 方法」打包

- 旧做法：字典存数据，函数在外面判断——数据和行为分居两地
- 新做法：类把两者装进同一个对象
- **类 = 模具/图纸**（`class Student` 只描述学生长什么样）
- **对象 = 按模具造出的实物**（`s1 = Student("小明", 88)`），同款但互相独立
- 类名首字母大写（约定）

### 2. 四个零件

```python
class Student:
    def __init__(self, name, score):   # 造对象时自动跑一次，装数据
        self.name = name
        self.score = score

    def is_pass(self):                 # 方法：第一个参数是 self
        return self.score >= 60

s1 = Student("小明", 88)               # 按模具造对象；self 不用传
print(s1.name, s1.is_pass())           # 属性；调用方法括号为空
```

- `self` 规律：**点号前面是谁，self 就是谁**。`s1.is_pass()` 时 Python 自动把 `s1` 作为第一个参数塞给 `self`
- 每个对象有自己的一份属性：改 `s1.score` 不影响 `s2.score`

### 3. 一份代码，多份数据

`is_pass` 只定义一次：`s1.is_pass()` 时 self=s1 → 读 88 → True；`s2.is_pass()` 时 self=s2 → 读 55 → False。

### 4. 方法里必须 `self.` 取数据

```python
def is_pass(self):
    return score >= 60      # NameError: name 'score' is not defined. Did you mean: 'self.score'?
```

`__init__` 的参数 `score` 只是局部变量（过客），方法里看不见；数据住在对象身上，必须 `self.score`。

### 5. 对象装进列表 + 统计（毕业作品 v6）

```python
students = []
for i in range(5):
    while True:
        line = input("输入: 姓名 成绩")
        try:
            parts = line.split()
            name = parts[0]
            score = int(parts[1])
            break
        except (ValueError, IndexError):
            print("格式不对，要像这样:小明 88")
    students.append(Student(name, score))   # while 外、for 内 → 脏数据进不了列表
```

- 遍历：`for student in students:` → `student.name` / `student.score` / `student.grade_of()`
- 最高分：`best = students[0]`，`if student.score > best.score: best = student`。**best 必须存对象**——存 0 会 `AttributeError: 'int' object has no attribute 'score'`，且拿不到 `.name`
- 平均：`round(total / len(students), 1)`；及格：`if student.is_pass(): count += 1`

## 三、本课错误清单

| 错误 | 报错/现象 | 原因与改法 |
|---|---|---|
| 类定义被整段注释（IDE「注释代码」） | `NameError: name 'Student' is not defined` | `#` 后内容 Python 完全无视；检查定义是否被注释/缩进错/写在调用之后 |
| `best = 0` | `AttributeError: 'int' object has no attribute 'score'` | 数字没有 `.score`/`.name`；best 存对象 `students[0]` |
| 方法里写 `score` | `NameError: name 'score' is not defined. Did you mean: 'self.score'?` | 数据在对象身上，写 `self.score` |
| `print(student)` | `<__main__.Student object at 0x...>` | 打印了对象本身（内存地址）；打属性：`student.name` 等；`__str__` 可自定义（挑战） |
| 缩进 2 格/4 格混用 | 本次能跑但嵌套深易数错 | 统一 4 格 |

## 四、收尾小测（5 题）

| 题 | 考点 | 结果 |
|---|---|---|
| Q1 `int("八十八")` 的脸与接住 | ValueError 认脸（复测第 9 课坑） | ✅ 脸 ValueError、接得住 |
| Q2 `class Student` 与 `s1/s2` 关系 | 类 vs 对象 | ⚠️ 说成「袋子装东西」——类不是容器；纠正：类是模具、对象是按图造出的独立实物 |
| Q3 `s1.is_pass()` 不传 self 为何不报错 | self 机制 | ✅ 提示后说清：self=s1，Python 自动传，点号前是谁 self 就是谁 |
| Q4 改 s1.score 影响 s2 吗 | 对象独立 | ✅ 不影响，各有一份 |
| Q5 方法里漏 `self.` | NameError 读 Traceback | 猜行号 ❌ → 实验后 ✅：NameError，数据在对象身上 |

## 五、待强化 / 下节课

1. **机制表达仍要「挤牙膏」**：Q1/Q3/Q5 都要追问/实验才完整。继续练「先跑哪行 → 出错跳哪 → 哪行轮不到」
2. **类/对象关系**（模具 vs 实物）需再巩固
3. **输出格式意识**：print 前想「这行给谁看」——本课出现多打 True、打印对象地址
4. 下节课：类进阶——`__str__`、类属性 vs 实例属性、多个类协作（如 `GradeBook` 管理 `Student` 列表），巩固「列表 + 对象」

## 六、本课作业

已完成：毕业作品 v6 类版成绩单（键盘输入 5 人防错 → Student 对象列表 → 每人姓名/分数/等级 + 平均/最高/及格人数）。

- 实测 1：88/98/65/59/75 → 平均 77.0、最高小王 98、及格 4/5 ✅
- 实测 2：88/78/66/75/59 → 平均 73.2、最高小明 88、及格 4/5 ✅

可选挑战（未做）：
1. `__str__`：让 `print(student)` 显示 `小明 88 B`
2. 成绩单存文件再读回（复用第 8 课 open/with）

## 七、课后追问（同日，test10.py）

- 「s 不是自己写进去的吗」：`s = Student(...)` 先算右边（Python 造对象）再存名字；`s` 是标签不是对象
- 「造出来的新对象是谁」：对象本身没有名字，只有内存地址；`s2 = s` 是同一对象贴两个标签，改 `s2.score` 后 `s.score` 也是 100
- 「self 是造的对象吗」：是。Python 先造空对象 → 自动调 `__init__` 把新对象塞给 self → 装修完交给 s。实验 `print(id(self))` 与 `print(id(s))` → **2778655836880 = 2778655836880**，同一个对象
- 本课待强化补充：缩进「阶梯」（class 0 → def 4 → 方法体 8）；名字先定义后使用；IDE「注释代码」会把整段代码注释掉
