# 第 1–10 课复习单

用途：2026-11-25 上课前花 30–40 分钟自测复习，再继续第 11 课。

## 怎么用

1. **先合上资料**，做下面「十道自测题」，每题写下答案（10 分钟）
2. 对照答案，圈出错题（5 分钟）
3. **只回看错题**对应的课次要点（15 分钟）
4. 上课时先报错题，我们从错题开讲

---

## 一、十课一句话

| 课 | 主题 | 一句话 |
|---|---|---|
| 1 | 环境与第一个程序 | print 输出、变量、input 输入 |
| 2 | 类型与报错 | `str` / `int` / `float`；`input()` 永远返回 str；`+` 的行为由类型决定；Traceback 从下往上读 |
| 3 | 条件判断 | `True`/`False` 大写；`=` 赋值、`==` 比较；if/elif 遇到第一个 True 就跳出整条链；else 只是兜底 |
| 4 | 逻辑与 while | 校验非法用 `or`；while 靠改变量停下；死循环 Ctrl+C；反复询问模式 |
| 5 | for / range / 列表 | range 含头不含尾；累加器 `total = 0` 放循环外；下标从 0 起；`append` 追加 |
| 6 | 函数 | def 只是定义、调用才执行；return 交出值、print 只是显示；return 立即结束整个函数；先定义后调用 |
| 7 | 字典 | 键值对；有则改、无则增；`in` 只查键；三种遍历 |
| 8 | 文件读写 | `open(文件名, 模式, encoding="utf-8")`；`"w"` 一打开就清空；write 只收 str；`with` 出错也会关 |
| 9 | 异常处理 | try/except 两分支；except 认「脸」= 错误类型；`while True` + try 里 break |
| 10 | 类入门 | 类 = 模具，对象 = 实物；`__init__` 造对象时装数据；self = 点号前面那个；每个对象一份数据 |

---

## 二、最容易踩的 12 个坑

**类型**
1. `input()` 拿回来是文字，算数前要 `int()` / `float()`
2. `"22" + 1` → TypeError；`int("3.14")` → ValueError（要 `float()`）

**判断**
3. `if/elif` 顺序要从窄到宽，写反不报错但结果全错
4. 判断非法用 `or`（`score < 0 or score > 100`），用 `and` 永远 False

**循环**
5. `total = 0` 缩进进循环体 → 每圈清零，最后只剩最后一圈
6. `range(1, 10)` 数不到 10，想数到 n 终点写 n+1
7. `break` 必须在 `try` 里、`int()` 之后，否则输错也退出

**函数**
8. `return` 写进 for 循环体 → 第一圈就结束整个函数
9. 函数定义区在上面，主程序在下面，否则 NameError

**字典 / 文件**
10. `for x in d:` 拿到的 x 是**键**不是值；要值用 `.values()`，要键值用 `.items()`
11. `"w"` 模式打开就清空原文件；`f.write(88)` → TypeError，要 `str(88)`

**类**
12. 方法里漏 `self.` → NameError `Did you mean: 'self.score'?`；`__str__` 要 **return 字符串**，用 print 会 `TypeError: __str__ returned non-string`

---

## 三、十道自测题（先自己做，答案在后面）

**Q1（第 2 课）** `input()` 返回什么类型？用户输入 `1.75`，要当小数用该调哪个函数？

**Q2（第 3 课）** 等级判断写成：

```python
if score >= 80:
    print("B")
elif score >= 90:
    print("A")
```

输入 `95` 会输出什么？为什么？

**Q3（第 4 课）** 判断「分数不合法」（小于 0 或大于 100），为什么只能用 `or` 不能用 `and`？

**Q4（第 5 课）** 用 `range(1, 10)` 求 1 到 10 的和，结果是多少？怎么改才对？`total = 0` 应放在循环里还是循环外？

**Q5（第 6 课）** 函数里 `print(score)` 和 `return score` 有什么区别？如果把 `return` 写在 for 循环体里，循环会怎样？

**Q6（第 7 课）** `d = {"小明": 88}`，写 `for x in d:` 时 `x` 拿到的是什么？想打印出 `88` 怎么写？

**Q7（第 8 课）** 对已存在的文件用 `open("a.txt", "w")` 打开，原内容会怎样？接着写 `f.write(88)` 会发生什么？

**Q8（第 9 课）** `int("八十八")` 报什么错？`except ValueError` 能接住吗？`break` 为什么要写在 `try` 里面、`int()` 之后？

**Q9（第 10 课）** `class Student` 和 `s1 = Student("小明", 88)` 分别是什么？执行 `s1.score = 100` 之后，`s2.score` 会变吗？为什么？

**Q10（第 10–11 课）** 方法里写 `score >= 60` 而不是 `self.score >= 60` 会报什么错？`print(s)` 不加 `__str__` 会打出什么？加了之后呢？

---

## 四、答案

**A1** `str`（文字）；用 `float()` 转小数。

**A2** 输出 **B**。从上往下查，`95 >= 80` 先命中，执行完就跳出整条链，后面的 `elif` 不看。

**A3** 一个数不可能同时小于 0 又大于 100，`and` 条件永远 False，等于没有门卫；`or` 表示任一处越界就算非法。

**A4** 得到 **45**（`range` 不含尾，10 没进队）；改成 `range(1, 11)`，得 55。`total = 0` 放**循环外**，否则每圈清零。

**A5** `print` 只是显示出来，函数返回 `None`；`return` 把值交给调用处。`return` 写在循环体里 → 第一圈就结束整个函数，后面的循环不会跑。

**A6** `x` 拿到的是**键**（`"小明"`）。要值：`for v in d.values():`；键值都要：`for k, v in d.items():`。

**A7** `"w"` 一打开就把原文件**清空**；`f.write(88)` 报 `TypeError`，因为 write 只收字符串，要写 `f.write(str(88))`。

**A8** 报 `ValueError: invalid literal for int() with base 10: '八十八'`；`except ValueError` **接得住**（脸 = 冒号前那个错误类型）。`break` 若放在 try 外，输错那一轮 `int()` 没跑、`score` 没赋值，break 却照样执行，后面用 `score` → `NameError`。

**A9** `class Student` 是**模具/图纸**，`s1` 是按图纸造出的**实物（对象）**。`s1.score = 100` 后 **`s2.score` 不变**——同一张图纸造出的两个独立实物，各装各的数据。

**A10** 报 `NameError: name 'score' is not defined. Did you mean: 'self.score'?`；不加 `__str__` 时 `print(s)` 打出 `<__main__.Student object at 0x...>`；加了 `__str__` 后打出它的**返回值**（如 `小明 88 B`）。

---

## 五、复习完，第 11 课从哪接

已经学完的：`__str__`（lesson11.py 输出验证过 `小明 88 B / 小红 95 A / 小刚 55 E`）。

明天从这两题开始：

```python
class Student:
    pass_line = 60

    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_pass(self):
        return self.score >= Student.pass_line

s1 = Student("小明", 88)
s2 = Student("小红", 55)

print(s1.is_pass(), s2.is_pass())    # 猜：？

Student.pass_line = 70
print(s1.is_pass(), s2.is_pass())    # 猜：？
```

然后写 `GradeBook` 类，把前面的 Student 列表管理起来 → 毕业作品 v7。
