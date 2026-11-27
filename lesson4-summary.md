# 第 4 课总结：逻辑运算与 while 循环

日期：2026-11-08
文件：lesson4.py

## 一、核心知识点

### 1. 逻辑运算符 and / or / not

| 运算符 | 中文 | 规则 |
|---|---|---|
| `and` | 而且 | 两边**都** True 才 True，一个 False 就 False |
| `or` | 或者 | **一个** True 就 True，两个都 False 才 False |
| `not` | 不是 | 取反：True 变 False，False 变 True |

```python
5 > 3 and 2 > 4      # True and False → False
5 > 3 or  2 > 4      # True or  False → True
not (5 > 3)          # not True → False
```

### 2. 输入合法性校验（守卫模式）

```python
score = int(input("请输入分数："))

if score < 0 or score > 100:      # ① 挡住坏的
    print("输入不合法！")
else:                             # ② 剩下的都是好的
    # 正常处理
```

**选择 and 还是 or 的口诀：**

- 用 `and` → 描述"所有要求同时满足" = **合法**条件
  - `score >= 0 and score <= 100`
  - 两个比较符是带等号的 `>=` / `<=`
- 用 `or` → 描述"任一处越界" = **排除**条件
  - `score < 0 or score > 100`
  - 两个比较符是不带等号的 `<` / `>`

为什么非法条件不能写成 `score < 0 and score > 100`：**一个数不可能同时小于 0 又大于 100**，这个条件永远是 False，等于没有门卫。

> 🔖 Python 糖：合法条件也可写 `0 <= score <= 100`（Python 独有）。

### 3. while 循环骨架

```python
i = 1                 # ① 准备（循环外，只执行一次）
while i <= 3:         # ② 每次进循环前检查
    print(i)          # ③ 循环体
    i += 1            # ④ 改变量，让条件终会变 False
```

执行顺序：检查 → 执行 → 回到顶部 → 再检查 …… 直到条件为 False。

- **循环体执行多次，不是一次。** 打印语句在体内，就会打印多行。
- **变量在圈与圈之间共享，不会被重置。** 第 2 圈用的 `i` 是第 1 圈留下的。
- **顺序影响结果**：`i += 1` 在 `print` 前 → 打印 2 3 4；在 `print` 后 → 打印 1 2 3。

### 4. 死循环

循环体里不改变被检查的变量 → 条件永远 True → 无限输出。

```python
i = 1
while i <= 3:
    print(i)          # 忘了 i += 1 → 无限打印 1
```

终止办法：终端里按 **Ctrl + C**（报 `KeyboardInterrupt`，不是 bug）。

### 5. 反复询问模式（while 的真实用途）

```python
score = int(input("请输入分数："))        # 循环外先问一次
while score < 0 or score > 100:
    print("输入不合法，请重新输入！")
    score = int(input("请输入分数："))    # 循环体内再问一次

# 走出循环 → score 必然合法，下面不用再校验
if score >= 90:
    ...
```

**为什么输入写两次**：第一行让 `while` 的条件"有东西可查"；循环体内那次负责把变量改掉，让循环有出口。

**循环结束后不用再判断合法性**：能出来，就说明已经合法。

### 6. import 与 random

```python
import random                     # 把"随机"工具箱搬进来
answer = random.randint(1, 100)   # 1~100 随机整数，含两端
```

`import` 只是"取工具"，Python 不会自动把所有工具箱都塞给你。

### 7. 猜数字游戏（综合运用）

```python
import random

answer = random.randint(1, 100)
count = 1                                          # 第一次猜已经发生，算 1 次

guess = int(input("猜一个1-100的数字："))

while guess != answer:
    if guess > answer:
        print("太大了")
    else:
        print("太小了")                            # 循环条件保证不相等，else 即"太小"

    guess = int(input("请重新猜一个1-100的数字："))
    count += 1

print("恭喜你猜对了！你用了", count, "次")
```

**计数差一的陷阱**：`count` 初始必须是 1，因为第一次输入在循环外，`count += 1` 只在循环体里执行，管不到第一次。

## 二、本课遇到的错误

### 1. IndentationError: expected an indented block after 'else'
`else:` 名下没有任何缩进的代码。`else:` 是标题，下面必须有正文。想留空可写 `pass`。

### 2. IndentationError: unindent does not match any outer indentation level
缩进退到了"不存在的楼层"（如同层代码有的缩 4 格、有的缩 2 格）。

### 3. IndentationError: unexpected indent
多缩进了一格，和上一行对不齐。

### 4. SyntaxError: unterminated string literal
字符串右引号漏了，引号必须成对。

### 5. SyntaxError: invalid syntax（Perhaps you forgot a comma?）
把中文说明（"就够了"）写进了引号外面。**引号外只能有 Python 语法：逗号、括号、变量名。**

### 6. KeyboardInterrupt
按了 Ctrl + C 强停死循环。不是错误，是紧急刹车。

### 7. 逻辑错误：死循环
`while score < 0 or score > 100:` 循环体里没有重新输入 → 永远出不去。

### 8. 逻辑错误：计数差一
`count = 0` 且只在循环里 +1 → 第一次猜没被计数（实际 4 次报 3 次）。

## 三、动手验证过的内容

- 成绩程序加校验（守卫模式）：`-10`、`200` 拦住；`50→E`、`90→A`、`89→B`、`60→D`、`59→E`
- 反复询问：连续输入 `-10`、`200`、`85`，只输出一次 `B`
- 笔算并验证循环：`i=1; while i<=3: i+=1; print(i)` → 2 3 4（三行）
- 猜数字游戏完整一局：10 次猜测，程序报"10 次"，一致

## 四、养成的习惯

- 先预测输出，再运行验证
- 边界值必测（首猜即中、连续非法输入）
- 报错当老师：读文件名、行号、错误类型，再定位
- 死循环时 Ctrl + C 求生
- 数数和循环的"圈"要对齐核对（实际次数 vs 程序报的次数）

## 五、自测（能答出来说明真懂了）

1. `5 > 3 and 2 > 4` 和 `5 > 3 or 2 > 4` 分别是什么？为什么？
2. 判断"分数不合法"为什么用 `or` 不用 `and`？
3. `while` 循环体里忘记改计数器会发生什么？怎么停？
4. 为什么第一次输入要放在循环**外面**？
5. 猜数字里 `count` 为什么从 1 开始？从 0 会怎样？
6. `import random` 的 `import` 是什么意思？
7. 循环结束后，还需要再写 `if score < 0 or score > 100` 吗？为什么？

## 六、下节课

- `for` 循环与 `range()`
- 列表 `list`（存一组数）
- 用 `for` 批量处理成绩（一次算 5 个人的等级）
