# 第 5 课总结：for 循环、range 与列表

日期：2026-11-09
文件：lesson5.py

## 一、核心知识点

### 1. for 循环的格式

```python
for 变量名 in 可遍历对象:
    循环体（缩进）
```

| 零件 | 填什么 | 例子 |
|---|---|---|
| `for` + 变量名 | **自己起**的名，单数，表示"当前这一个" | `score` |
| `in` | 固定关键字 | `in` |
| 可遍历对象 | 一个"队伍"：`range(...)` 或列表 | `scores` |
| `:` + 缩进 | 冒号换行，循环体缩进 | — |

`for` 只做一件事：**从后面的队伍里，一个接一个取出来，放进前面的变量。**

**变量命名要区分单复数**：`for score in scores` 读作"对 `scores` 里的每个 `score`"。
写成 `for scores in scores` 不会报错（见下文错误 3），但会把列表名字覆盖掉，循环结束后 `scores` 变成最后一个元素的值。

### 2. range() 三步

```python
range(起点, 终点, 步长)     # 起点、步长可省略
```

| 写法 | 得到的数字 | 说明 |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | 只给终点，起点默认 **0** |
| `range(1, 6)` | 1 2 3 4 5 | 起点 1，终点 6 **不含** |
| `range(1, 6, 2)` | 1 3 5 | 步长 2 |
| `range(2, 11, 2)` | 2 4 6 8 10 | 偶数 |

**口诀：含头不含尾——想数到 n，终点就写 n + 1。**

`range` 不带括号不能遍历：`for x in range:` 报 `TypeError: 'type' object is not iterable`。`range` 是"类型"，`range(5)` 才造出队伍。

### 3. for 和 while 的区别

| | `while` | `for` |
|---|---|---|
| 靠什么停 | 条件变 False | 队伍取完 |
| 会死循环吗 | **会**（忘了改变量） | **不会**（队伍长度写死了） |
| 什么时候用 | 不知道要转几圈（"猜到对为止"） | **知道转几圈** |

`for x in range(1, 101)` 恰好转 100 圈，循环体里干什么都不影响圈数。

### 4. 累加器与计数器

```python
total = 0                       # ① 篮子归零（循环外！）
for score in scores:
    total += score              # ② 每圈把当前值加进篮子
print(total)

pass_count = 0                  # 计数器同理
for score in scores:
    if score >= 60:
        pass_count += 1
```

**`total = 0` / `pass_count = 0` 必须放在循环外**：
- 放循环外 → 一直攒，最后是总和 / 总人数
- 放循环体内 → 每圈开头清零，最后只剩"最后一圈加的那一个"（`total` 变 100、`pass_count` 变 1）

### 5. 列表 list

```python
scores = [88, 92, 75, 60, 95]   # 方括号 + 逗号
scores[0]        # 88   ← 下标从 0 开始
scores[4]        # 95   ← 最后一个 = 长度 - 1
len(scores)      # 5
scores.append(70)     # 末尾追加，长度自动变 6
scores[0] = 90        # 修改第 0 个
empty = []            # 空列表合法，靠 append 装东西
```

**合法下标范围永远是 `0` 到 `len(scores) - 1`。** 越界报 `IndexError: list index out of range`。

**遍历列表**：

```python
for score in scores:
    print(score)
```

每圈取出来的是**值**（88、92…），不是下标。

### 6. for + if 嵌套与缩进层级

```python
for score in scores:          # 第 0 层
    if score >= 90:           # 第 1 层：属于 for 的一圈
        grade = "A"           # 第 2 层：满足条件才执行
    print(score, grade)       # 第 1 层：每圈执行一次
```

- **第 0 层**：循环外，整个程序只执行一次
- **第 1 层**：每转一圈执行一次
- **第 2 层**：每次满足条件才执行

### 7. 除法：/ 与 //

```python
7 / 2       # 3.5    → / 是真除法，永远给小数
410 / 5     # 82.0   → 能除尽也带 .0
7 // 2      # 3      → // 整除，直接砍掉小数（不是四舍五入）
410 // 5    # 82
```

### 8. 毕业作品：输入成绩 → 列表 → 统计

```python
scores = []
total = 0
pass_count = 0

for i in range(5):
    s = int(input("请输入成绩："))
    scores.append(s)
    total += s

    if s >= 60:
        pass_count += 1

    if s >= 90:
        grade = "A"
    elif s >= 80:
        grade = "B"
    elif s >= 70:
        grade = "C"
    elif s >= 60:
        grade = "D"
    else:
        grade = "E"

    print(s, grade)                  # 循环体内：每人一行

print("你输入的成绩：", scores)
print("平均成绩：", total / len(scores))
print("及格人数：", pass_count)
```

三个通用思路：**输入 → 存进列表 → 遍历统计。**

## 二、本课遇到的错误

### 1. 逻辑错误：while 忘写 i += 1
无限打印 1，`Ctrl + C` 停（`KeyboardInterrupt`）。

### 2. 逻辑错误：range 尾端少一
`range(1, 10)` 求 1~10 的和，得到 **45** 而不是 55——10 被挡在门外。
检查方法：心算 55，实得 45，**差 10 = 最大那个数没进队**。

### 3. 概念误解：以为 for 会死循环
`total = 0` 缩进进循环体**不会**死循环，只是结果变成 100（最后一圈）。for 的圈数由队伍长度决定，与循环体内容无关。

### 4. 逻辑错误：for scores in scores 同名覆盖
能正常跑完（for 在循环开始前已从列表取得取数器，改名不影响取数），但**循环结束后 `scores` 变成 95**，不再是列表；再用 `for x in scores` 报 `'int' object is not iterable`。

### 5. SyntaxError/TypeError：range 不带括号
`for x in range:` → `TypeError: 'type' object is not iterable`。`range` 是类型，`range(5)` 才造出队伍。

### 6. 逻辑错误：手写死 5
`total / 5` 应写成 `total / len(scores)`。人数变了不会报错，只会算错（静默 bug）。

### 7. 逻辑错误：`if s > 90` 漏等号
90 分被评为 B。测试数据 88 92 75 60 95 里**没有 90**，bug 藏住了。

### 8. 逻辑错误：print 放在循环外
只打印了最后一圈的 `95 A`，前 4 人的评级白算。

### 9. IndentationError: unexpected indent（再次出现，新原因）
第 56 行已退回 0 层、把 for 的"房间"关了，第 59 行又想缩进到 1 层——**缩进不能凭空开始**，多出来的一层必须紧跟在某个冒号（`for:` / `if:` / `else:`）后面。
修法：把 `print` 挪回循环体内部（第 55 行之后）。

### 10. IndexError: list index out of range
`scores[5]` 越界：5 个元素，合法下标 0~4。

## 三、动手验证过的内容

- while 打印 1~5（死循环 → 补 `i += 1` → 修正）
- `range(1, 5)` 预测 → 1 2 3 4（含头不含尾）
- `range(5)` → 0~4；`range(2, 11, 2)` → 2 4 6 8 10
- 1~10 求和：45（错）→ 改 `range(1, 11)` → 55；再改 `range(1, 101)` → 5050
- `total = 0` 缩进进循环体 → 输出 100（不是死循环）
- `scores[5]` → IndexError
- `for score in scores` → 88 92 75 60 95
- 批量评级 → 88 B / 92 A / 75 C / 60 D / 95 A
- `append(70)` 后：平均分 80.0、及格人数 6
- 毕业作品输入 88 92 75 60 95 → 平均 82.0、及格 5、每人一行等级
- 输入 90 90 92 75 60 95 → 验证 90 评 A、平均 82.4

## 四、养成的习惯

- **先预测，再运行**（本课每次运行前都先说出结果）
- **让报错说话**：故意跑错代码，认识 TypeError / IndexError / IndentationError 长什么样
- **边界值必测**：90、60 这种 `>=` 交界处的数，亲手输一次
- **心算核对**：45 vs 55，一眼定位到"终点少写一位"
- **实验优先于老师的话**：`for scores in scores` 实际能跑通，纠正了老师的错误说法
- **能算出来的不写死**：`len(scores)` 而不是 `5`
- **别重复自己**：同样的 print 不必写 5 遍

## 五、自测（能答出来说明真懂了）

1. `range(1, 6)` 有哪些数？`range(6)` 从几开始？
2. `for` 为什么不会死循环？什么时候该用 `while`？
3. `total = 0` 放在 `for` 里面，求 1~100 会输出什么？为什么？
4. `scores = [88, 92, 75, 60, 95]`，合法下标范围是多少？`scores[len(scores)]` 会怎样？
5. `for x in scores:` 里，x 拿到的是下标还是值？
6. `82.0` 和 `82` 有什么区别？想要 `82` 怎么改？
7. `print` 缩进在 `for` 里 vs 外，输出有什么区别？
8. `for scores in scores:` 跑完后，`scores` 变成什么？为什么能跑通？
9. 累加器的 `total = 0` 为什么必须在循环外？

## 六、下节课

- 函数 `def`：参数、返回值
- 把"评级"和"统计"封装成函数，消除重复代码
- 之后再学字典 `dict`（姓名 → 成绩）
