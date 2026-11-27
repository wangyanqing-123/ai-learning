# 第 11 课总结：类进阶（__str__、类属性、多类协作）

日期：2026-11-25
文件：review-lessons1-10.md（复习单）、review_test.py（复习实验）、lesson11.py（__str__ 实验）、lesson11b.py（预测题）、lesson11c.py（类属性/阴影实验）、lesson11d.py（计数器/学号）、lesson11e.py（毕业作品 v7）

## 一、课前复习（1–10 课自测，6.5/10）

| 题 | 结果 | 要点 |
|---|---|---|
| Q1 input 类型/转小数 | ✅ | str、float() |
| Q2 if/elif 顺序 | ✅ | 输出 B，第一个 True 命中后跳出整条链（不是跳出函数） |
| Q3 非法判断用 or | ✅ | `and` 永远 False |
| Q4 range 求和/累加器位置 | ⚠️ | `range(1,11)` 改对；漏了 45/55；`total=0` 必须在循环外 |
| Q5 print vs return | ⚠️ | 区别答对；`return` 在循环里 → 第一圈就结束整个函数 |
| Q6 字典遍历 | ⚠️ | x 是键 ✅；`x.value()` 不存在，要 `d.values()` / `d.items()` |
| Q7 文件 w 模式/write 类型 | ❌ | w 打开即清空；write 只收 str → `str(88)` |
| Q8 except 认脸/break 位置 | ❌ | 脸是 **ValueError**、**接得住**；break 必须在 try 内 int 之后（第 3 次错） |
| Q9 类 vs 对象 | ✅ | 模具/实物，数据各一份 |
| Q10 self. / 无 __str__ 输出 | ❌ | NameError `Did you mean: 'self.score'?`；无 __str__ 打 `<__main__.Student object at 0x...>` |

实验确认（review_test.py）：

- `int("八十八")` 被 `except ValueError` 接住后 → 只打「抓到了」，**ValueError 三个字不会出现**（没被接住才打印）
- 类里没有 `__str__` → `print(s)` 打 `<__main__.Student object at 0x...>`；加 `__str__` 后打 `小明 88`

## 二、核心知识点

### 1. `__str__`：对象自我介绍

- `print(s)` 时 Python 找对象的 `__str__`：有 → 用它的**返回值**显示；没有 → 默认 `<__main__.Student object at 0x...>`
- 必须 **return 一个字符串**；写成 `print(...)` 不 return → 先打出内容，再 `TypeError: __str__ returned non-string (type NoneType)`
- 数字拼字符串要 `str(self.score)`

### 2. 类属性 vs 实例属性

```python
class Student:
    pass_line = 60          # 类属性：类里面、方法外面；全场 1 份
    def __init__(self, name, score):
        self.name = name    # 实例属性：每人一份
        self.score = score
```

- **取属性的规则：先看对象自己有没有 → 有就用自己的 → 没有才去类里借。**
- 3 个学生：`pass_line` 只有 **1 份**（类身上）；`name`/`score` 各 3 份（6 个实例属性）
- `s1.pass_line = 50` **不是改类**，是在 s1 身上新造一份，**盖住**类的 60（阴影 shadow）：
  - 实验输出：`Student` 60、`s1` 50、`s2` 60
- `Student.pass_line = 70` 才是改类那张纸：没自己那份的对象下次读都变（s1 仍是 50，s2 变 70）

### 3. 类属性的用途：全班共用计数器 / 自动学号

```python
class Student:
    count = 0
    def __init__(self, name, score):
        self.name = name
        self.score = score
        Student.count += 1
        self.no = Student.count
```

- 两个学生 → `s1.no=1`、`s2.no=2`、`Student.count=2`
- 必须写 `Student.count += 1`；写 `self.count += 1` 会掉进阴影陷阱（类上永远 0）

### 4. 两个类协作：GradeBook 管理 Student

- 分工：`Student` 管一个人；`GradeBook` 管一群人（像花名册）
- `self.students = []`、`add(student)`、`average()`、`best()`、`pass_count()`
- `best()` 返回 **Student 对象**（不是分数/名字）：调用者要什么都能 `b.name` / `b.score` / `b.grade_of()`
- `pass_count()` 用 `s.is_pass()` 而不是写死 `s.score >= 60`：**及格标准是 Student 自己的知识**，改及格线时 GradeBook 不用动

### 5. 毕业作品 v7 输出（实测）

输入 小明 88 / 小红 92 / 小刚 75 / 小丽 60 / 小强 95：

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

## 三、本课错误清单

| 错误 | 报错/现象 | 原因与改法 |
|---|---|---|
| 只用 GradeBook，没把 Student 类放进文件 | `NameError: name 'Student' is not defined` | 名字先定义后使用；把 class Student 复制到文件最上方 |
| `self.students.apprnd(...)` | `AttributeError: 'list' object has no attribute 'apprnd'` | 拼写：append |
| 加新方法时把 `pass_count` 弄丢 | `AttributeError: 'GradeBook' object has no attribute 'pass_count'` | 方法要留在类里面，和 def 同级 |
| `def best_student` 缩进不对 | `IndentationError: unindent does not match...` | 类里方法统一 4 格 |
| `count=0` / `return count` 缩进进 for | 及格数显示 0 或 1（只数到最后一人/第一人） | 第 5 课老坑「篮子放门口」：`count=0` 和 `return` 都要和 `for` 同级 |
| `best=0` 只记分数/名字 | 拿不到对象其他信息 | `best = self.students[0]`，比较 `s.score > best.score`，返回对象 |

## 四、收尾小测（2/5）

| 题 | 考点 | 结果 |
|---|---|---|
| Q1 类属性/实例属性份数 | pass_line 1 份、self.score 每人一份 | ⚠️ 半对（漏了实例属性那半） |
| Q2 `s1.pass_line=50` 后 Student/s2 是几 | 阴影不影响类和别人 | ❌ 答 60/50，正确 60/60；追问「s2 为何借类」后答对 |
| Q3 `__str__` 用 print 不 return | TypeError: returned non-string (NoneType) | ❌ 忘（昨天还答对过） |
| Q4 `best()` 为何返回对象 | 信息完整、调用者按需取 | ❌ 不会 |
| Q5 pass_count 数成 1 的原因 | return 缩进进循环 | ✅ |

## 五、待强化 / 下节课

1. **类属性规则仍靠实验不靠推理**：Q2 刚做完实验仍答错，「先自己→后借类」要能直接说出来
2. **旧知识隔天就掉**：`__str__` return vs print（Q3）、except 认脸（复习 Q8）——不是没学过，是没复述
3. **设计理由表达**：为什么返回对象、为什么用 `is_pass()`（Q4）
4. 下节课：**模块 import + 拆文件**——把 `Student` 放进 `student.py`、`GradeBook` 放 `gradebook.py`、主程序 `main.py` 里 `from student import Student`
5. 课前 3 分钟复测：① s2 为什么借类 ② `__str__` 用 print 报什么错 ③ `count=0` 放哪

## 六、本课作业

已完成：毕业作品 v7（输入防错 → GradeBook 管理 5 人 → 每人 `__str__` 输出 + 平均/最高/及格）。

可选挑战（未做，建议下次课前热手）：
1. 把成绩存进文件、再运行读回统计（复用第 8 课 open/with）
2. 给 `GradeBook` 加 `__str__`，打印成一张漂亮的名册

## 七、明日 3 分钟热手

1. 重跑 `lesson11c.py`，看 `60 50 60`，口头说出每个数的来源
2. 口头说：`__str__` 里用 print 不 return，`print(s)` 会怎样
3. 口头说：`pass_count` 的 `count=0` 和 `return` 该放哪
