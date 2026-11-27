# 第 7 课总结：字典 dict

日期：2026-11-13
文件：lesson7.py

## 一、课前复测：return（第 6 课遗留）

```python
def pick(scores):
    for s in scores:
        if s >= 60:
            return s
    return 0
```

- `pick([59, 72, 88])` → 72，`pick([59, 58])` → 0，两题都答对 ✅
- 关键：`return 0` 是**循环跑完之后**才执行
- 陷阱题（`return 0` 缩进进循环）：首答"打印两行 0 和 72" ❌ → 探针实验（`print("进入循环", s)` 只出现一次）后明白：**return 一执行，整个函数立刻结束**，第二轮循环根本不会发生
- `return 0` 退回 for 外面 → 72 ✅

结论：return 模型这次真正打通，但**是靠实验打通的，不是靠推理**。

## 二、核心知识点

### 1. 为什么需要字典

列表靠**位置**找（`scores[0]`），字典靠**键**（`scores["小明"]`）。

```python
scores = {"小明": 88, "小红": 92, "小刚": 75}
```

大括号、`键: 值`、逗号分隔。`"小明"` 是键（key），`88` 是值（value）。

| | 列表 | 字典 |
|---|---|---|
| 靠什么找 | 位置（第 0 个） | 键（名字） |
| 写法 | `scores[0]` | `scores["小明"]` |
| 找不到时 | IndexError | **KeyError** |

### 2. 查

```python
print(scores["小红"])   # 92
print(scores[0])        # KeyError: 0 —— 字典不认识 0 这个"人"
```

### 3. 有则改，无则增（本课重点）

```python
scores["小明"] = 95   # 键已存在 → 改，旧的 88 被覆盖
scores["小李"] = 66   # 键不存在 → 增，排到最后
```

一句话规则：**赋值 = 先找键；找到就改，找不到就新建。**
同一个键只能有一个值，不会出现两个"小明"。

### 4. 删、判断、数个数

```python
del scores["小刚"]        # 整个键值对一起删（del = delete）
"小红" in scores          # True —— 注意：in 只查键，不查值
len(scores)               # 键值对的个数
```

### 5. 三种遍历

```python
for name in scores:                      # 拿到「键」
    print(name, scores[name])

for s in scores.values():                # 拿到「值」
    print(s)

for name, score in scores.items():       # 两个都拿（解包）
    print(name, score)
```

记忆点：**字典的 for 默认走键**；要值用 `.values()`；两个都要用 `.items()`。

### 6. 代码结构

> **函数 → 数据 → 使用**（函数定义在最上面，数据其次，循环和打印在下面）

- 函数不能缩进进循环体里（会每轮重复定义；空字典时函数根本不存在）
- 每层缩进固定 **4 个空格**，同一层必须完全一致
- 移动整行后用 `Tab` / `Shift+Tab` 调整，别用空格键一格一格删

### 7. 毕业作品 v3：成绩单（字典版）

```python
def grade_of(score):        # 第 6 课的函数，原样复用
    ...                     # 90/80/70/60 → A/B/C/D/E

def average(scores):        # 参数是字典
    total = 0
    for s in scores.values():
        total += s
    return total / len(scores)

def best_student(scores):   # 同时记分数和人名
    best = 0
    best_name = ""
    for name, score in scores.items():
        if score > best:
            best = score
            best_name = name
    return best_name

scores = {"小明": 88, "小红": 92, "小刚": 75, "小美": 60, "小李": 45}

for name, score in scores.items():
    print(name, score, "分", "等级:", grade_of(score))

print("平均分:", average(scores))
print("最高分同学:", best_student(scores))
```

运行结果：

```
小明 88 分 等级: B
小红 92 分 等级: A
小刚 75 分 等级: C
小美 60 分 等级: D
小李 45 分 等级: E
平均分: 72.0
最高分同学: 小红
```

## 三、本课错误清单

| 错误 | 报错/现象 | 原因与改法 |
|---|---|---|
| `for name in scores.items()` 用一个变量 | `KeyError: ('小明', 88)` | items() 给的是整对，要用 `for name, score in ...` 两个变量接 |
| `for s in scores: total += s` | `TypeError: unsupported operand type(s) for +=: 'int' and 'str'` | 字典直接 for 拿到的是键（字符串），要 `.values()` |
| def 缩进进 for 里 | 能跑但每轮重复定义 | 函数定义移到最上面 |
| def 紧跟 for 后面 | `IndentationError: expected an indented block after 'for'` | for 的下一行必须是缩进的循环体 |
| 数据写在 for 后面 | 先使用后定义 | 顺序：函数 → 数据 → 使用 |
| 缩进 5/3/6/13 空格混用 | `IndentationError: unindent does not match any outer indentation level` | 每层统一 4 空格 |
| return 留在 for 里 | 只算第一个人就返回（老问题再现） | return 退回 for 外面 |
| `unterminated string literal` | SyntaxError | 引号或括号少配一个 |

## 四、收尾小测（5 题）

| 题 | 考点 | 结果 |
|---|---|---|
| Q1 `"语文" in d` / `90 in d` | in 只查键 | ✅ True / False |
| Q2 `for x in d: print(x)` | 默认遍历键 | ❌ 答成 90 85（应为 语文、数学） |
| Q3 `for name, score in d.items(): print(name, score)` | items 解包 | ❌ 只答了 90（应为 `语文 90`） |
| Q4 改 + 增 | 有则改无则增 | ✅ 内容对，格式应为 `{'语文': 95, '英语': 100}` |
| Q5 `d["数学"]` 键不存在 | KeyError | ✅ 报错 |

实验（`for x in d` vs `for k, v in d.items()`）后确认：x 拿到键、k/v 分别拿键和值。

## 五、待强化 / 下节课安排

1. **字典的 for 默认取键**首答错、实验后改对——和第 6 课 return 一模一样的模式：**靠实验，不靠推理**。下节课开头先复测三种遍历（`for x in d`、`.values()`、`.items()`）。
2. 代码结构（函数/数据/使用、缩进层级）仍多次出错，下节课写代码前先口头说一遍结构。
3. 下一课：**文件读写**（`open` / `read` / `write` / `with`），把成绩单存进文件、再读出来算平均。

## 六、课后小作业（下次课前完成）

把毕业作品 v3 改成**键盘输入版**：

- 先输入 5 个同学，每人一行：`姓名 成绩`（用 `input().split()` 或两次 `input()`）
- 存进字典，注意用 `int()` 转分数
- 最后自动打印名单、平均分、最高分同学

自己写，卡住 10 分钟再问。
