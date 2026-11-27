# 第 6 课总结：函数 def、参数与 return

日期：2026-11-10
文件：lesson6.py（测试时也用过 teat6.py）

## 一、核心知识点

### 1. 为什么需要函数

课程开头的问题：新程序也要评级，怎么办？答案 A「复制第 5 课那 6 行」的代价：

1. **改一处，漏一处**——标准从 90 改到 88，两个程序两套标准，不报错只算错（静默 bug）
2. **越复制越长**——6 行变 60 行
3. **复制的是结果，不是规则**——改的时候不知道哪几行是同一件事

函数的思路：**逻辑只写一次，装进盒子起个名字，谁要用就喊名字。**改标准只改盒子里那一处。

### 2. def 的格式

```python
def greet(name):              # ① 定义：教 Python 一个新动作
    print("你好", name)       # ② 函数体：缩进，属于这个动作

greet("小明")                  # ③ 调用：真正执行
greet("小红")
```

| 零件 | 含义 |
|---|---|
| `def` | define，固定写法 |
| `greet` | 函数名，自己起；小写+下划线，动词开头 |
| `(name)` | 参数，占位符 |
| `:` + 缩进 | 和 for/if 一样 |
| `greet("小明")` | 调用：喊名字 + 填真值 |

**定义 ≠ 执行。**只写 `def` 和函数体、不写任何调用，运行后屏幕没有任何输出。

### 3. 参数：按位置对号入座

```python
def introduce(name, age):
    print("我叫" + name + "，今年" + str(age) + "岁")

introduce("小明", 20)
```

- `name`、`age`：**形参**（定义时的占位符）
- `"小明"`、`20`：**实参**（调用时的真值）
- 对应规则：**第一个实参 → 第一个形参**，看位置不看名字。`introduce(20, "小明")` 不报错，只说荒唐话。

补充：

- `print("你好", name)` 用逗号，自动隔一个空格，类型随便
- `"你好" + name` 用加号，两边必须都是字符串，数字要先 `str()`
- `int(input())` 和 `str(age)` 是同一类转换

### 4. return 与 print（本课重点）

```python
def add_print(a, b):
    print(a + b)         # 喊一声给"人"看，函数结束后手里没东西

def add_return(a, b):
    return a + b         # 递一张纸给"程序"用，屏幕不显示
```

| | `print` | `return` |
|---|---|---|
| 结果给谁 | 屏幕前的人 | 调用它的那行代码 |
| 屏幕上显示 | 显示 | **不显示** |
| 函数的值 | 没有 → `None` | 就是你 return 的东西 |
| 能接着算 | 不能 | 能，`y = add_return(3, 4)` |

**逐行倒带** `x = add_print(3, 4)`：

1. 执行右边 `add_print(3, 4)`，`a=3`、`b=4`
2. `print(a+b)` → 屏幕出现 `7`
3. 没有 `return` → 这次调用的返回值自动是 `None`
4. `x = None`。`=` 只认返回值，不认屏幕上打印过什么

**口诀：想让人看见用 `print`，想让程序接着算用 `return`。**

比喻：`x = add_print(3, 4)` 像去 ATM 查余额——屏幕上显示了 7，但机器没吐钱，口袋 `x` 还是空的（`None`）。

验证结果：

```
print(type(add_print(3, 4)))    → <class 'NoneType'>
print(type(add_return(3, 4)))   → <class 'int'>
print(add_print(5, 6) + 1)      → 先打印 11，再 TypeError: 'NoneType' and 'int'
```

最后那条最能说明问题：**11 已经喊出来了，`None + 1` 还是崩了。**

### 5. return 一执行，整个函数立即结束

```python
def first_only(numbers):
    for n in numbers:
        return n          # ← 在第一圈里
    return "兜底"

print(first_only([10, 20, 30]))   # 10，不是 30；"兜底"永远轮不到
```

| 放在循环里的后果 |
|---|
| `print` | 每圈打印一次，循环照常转完 |
| `return` | **整个函数立刻结束**，剩下的圈数全部作废 |

不是"结束这一圈"，是"掀桌子走人"。

### 6. 函数调用可以直接当值用

```python
print(s, grade_of(s))
```

因为 `return` 交回了值，函数调用可以塞进任何要值的地方。如果 `grade_of` 里写的是 `print`，这行会打印 `88 None`——同一个坑。

### 7. 文件结构：函数区在上，主程序在下

```python
# ===== 函数区：只定义，不执行 =====
def average(scores): ...
def grade_of(score): ...
def count_pass(scores): ...

# ===== 主程序区：真正干活 =====
scores = []
...
```

Python **从上往下一行行执行**。执行到调用那行时，只看过它之前的内容。所以 `def` 必须写在调用之前，否则：

```
NameError: name 'grade_of' is not defined
```

### 8. 局部变量与命名

- 函数里的 `total` 和外面的 `total` 是两个独立变量，互不干扰（局部变量）
- **函数名不要和变量名重名。** `def max_score(scores)` 里又写 `max_score = 0`：能跑通（内部局部变量只在函数内有效），但函数内再也调用不到自己，读代码的人也会懵。改名 `best` 解决。这与第 5 课 `for scores in scores` 是同一类问题。

### 9. 毕业作品 v2：三个函数 + 主程序三件事

```python
def average(scores):
    total = 0
    for s in scores:
        total += s
    return total / len(scores)

def grade_of(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "E"

def count_pass(scores):
    pass_count = 0
    for s in scores:
        if s >= 60:
            pass_count += 1
    return pass_count

# 主程序：只负责录入、逐个显示、汇总
scores = []
for i in range(5):
    s = int(input("请输入成绩: "))
    scores.append(s)

for s in scores:
    print(s, grade_of(s))

print("你输入的成绩:", scores)
print("平均成绩:", average(scores))
print("及格人数:", count_pass(scores))
```

对比第 5 课：**同样的功能，主程序短了一半，评级标准只存在于一个地方。**

### 10. 三种错误速查

| 错误 | 意思 | 今天见过的例子 |
|---|---|---|
| `NameError` | 名字不存在（拼错 / 被删 / 定义在后面） | `name 'grade_of' is not defined` |
| `TypeError` | 类型不对 | `'NoneType' and 'int'`；`range` 不带括号 |
| `IndentationError` | 缩进不对（多出的一层没跟着冒号） | `unexpected indent`（第 10、24 行） |

读报错三步法：

1. 看**最后一行**：什么错、为什么
2. 看 `line N`：哪一行出事
3. 对照代码问：这一行的值是什么类型？这个名字定义过吗？

## 二、本课遇到的错误

### 1. 违反实验规则：擅自改题目
题目是 `x = add_print(3, 4)`，实际写成了 `x = add_return(3, 4)`。预测"7 7"对自己改过的代码成立，对原题不成立。
**验证时不能动题干**——结果不如预期，第一反应该是心算错了，不是把代码改成符合预期。

### 2. 逻辑错误：return 写进 for 循环
`average([88, 92, 75])` 得 `29.33`（= 88/3），`[60, 60, 60]` 得 `20.0`（= 60/3）。
第一圈 `total` 才等于 88，`return` 一执行函数就结束，92、75 没机会加。
修法：`return` 左移一格，和 `for` 对齐。

### 3. 复制第 5 课代码 → 全 A 静默 bug
主程序里保留了 `grade` 变量：第一个循环算评级，第二个循环只 `print(s, grade)`。
`grade` 只在第一个循环里更新，第二个循环一直用最后一圈留下的 `"A"`，五个人全 A，不报错。
修法：第二个循环调用 `grade_of(s)`，旧变量删掉。

### 4. NameError：删代码误删函数定义
删旧主程序时把 `grade_of` 的定义一起删了，第 40 行调用报 `name 'grade_of' is not defined`。
修法：Ctrl+Z 或重新定义；确认 `def` 都在调用之前。

### 5. IndentationError: unexpected indent（两次）
第 10 行、第 24 行都出现过。缩进不能凭空多出一层，必须紧跟在 `if:` / `for:` / `def:` 这样的冒号后面。

### 6. 函数名与变量名重名
`def max_score(scores)` 内又写 `max_score = 0`。能跑通，但函数自己调用不到自己，可读性差。改成 `best`。

### 7. 概念未稳固：收尾小测 Q2/Q3/Q5 首答全错
- Q2：没有 return 的函数，`x = 函数()` 里 x 是什么？答"不知道"，实际是 `None`
- Q3：return 在循环里会怎样？答"循环一次，调用一次"，实际是函数立即结束、只跑第一圈
- Q5：`a = double(5); b = show(5); print(a, b)` 答"10 10"，实际是 `10` 和 `10 None`

做实验（`x = no_return()` → None；`first_only([10,20,30])` → 10）后才修正。**下节课开头要复测。**

## 三、动手验证过的内容

- `greet` 定义一次、调用两次 → 你好 小明 / 你好 小红
- 只定义不调用 → 无输出
- `type(add_print(3, 4))` → NoneType；`type(add_return(3, 4))` → int
- `add_print(5, 6) + 1` → 先打印 11，再 TypeError
- `average` 三个测试：85.0 / 100.0 / 60.0（修正前 29.33 / 100.0 / 20.0）
- `grade_of` 边界值 95/90/89/60/59 → A A B D E
- `count_pass([88, 59, 60, 100, 0])` → 3
- 毕业作品 v2 输入 88 92 75 60 95 → B A C D A，平均 82.0，及格 5
- 实验 1 `x = no_return()` → 屏幕两行，x = None
- 实验 2 `first_only([10, 20, 30])` → 10，"兜底"未出现
- `max_score` 挑战：[88,92,75] → 92；[100] → 100；[59,60,60] → 60

## 四、养成的习惯

- **先预测，再运行**（每次运行前先说结果）
- **验证时不能改题目**（今天新立的规矩）
- **测试数据要能暴露问题**：`[100]` 单元素测不出循环内 return，`[88,92,75]` 一测就现原形
- **边界值必测**：90/89、60/59
- **读报错三步法**：最后一行 → 哪一行 → 对照代码
- **函数区在上，主程序在下**
- **命名分清身份**：函数用动词（`grade_of`、`count_pass`），变量用名词（`best`、`total`），绝不重名

## 五、自测（能答出来说明真懂了）

1. 只定义函数、不调用，运行后有输出吗？
2. 函数里只有 `print` 没有 `return`，`x = 函数()` 之后 x 是什么？
3. `return` 放在 `for` 循环体里，和放在循环外，结果差在哪？
4. `print` 和 `return` 各自适合什么场景？各举一例。
5. `NameError` 和 `TypeError` 分别代表什么问题？
6. 为什么 `def` 必须写在调用之前？
7. `def max_score(scores)` 里再写 `max_score = 0` 会发生什么？为什么能跑通但不该这么写？
8. 读代码说输出：

```python
def double(n):
    return n * 2

def show(n):
    print(n * 2)

a = double(5)
b = show(5)
print(a, b)
```

（答案：`10` 和 `10 None`）

## 六、下节课

- 开头先用 5 分钟复测 `return` 三问（Q2/Q3/Q8）
- 字典 `dict`：姓名 → 成绩，`{"小明": 88, "小红": 92}`
- 用字典改造成绩程序：不只知道"有哪些分"，还知道"这是谁的"
- 可选：`max_score` 再用 `best = scores[0]` 写一版，比较两种初始值
