# 第 14 课总结：菜单版成绩单 —— v10

日期：2026-11-30
文件：`lesson14/` 下 `student.py`、`gradebook.py`、`main.py`（菜单 + 增删改查）、`menu_demo.py`（菜单练习）、`exp.py`（count 实验）

## 一、课前复测（3 题，第 13 课尾巴）

| 题 | 结果 | 要点 |
|---|---|---|
| Q1 类属性 `s1.pass_line = 50` 后 `s2.pass_line` | ✅ | 60；自己身上没有就去类里借 |
| Q2 `__str__` 里用 print 不用 return | ✅ | 先打印名字，再 `TypeError: __str__ returned non-string (type NoneType)` |
| Q3 `count = 0` 和 `return count` 的位置 | ❌→✅ | 首答选 A（count 在 for 里），实验后改对为 C（两个都在 for 外） |

Q3 实验（`exp.py`，scores = [88, 55, 70]）：

- 陷阱版（count=0 在 for 里）：每圈先清零 → 只记最后一圈 → 输出 1
- return 进循环版：第一圈就 return → 后面两人没被看 → 输出 1
- 两个都是 1，**病因完全不同**；正确版输出 2

## 二、核心知识点

### 1. 菜单的本质

```python
while True:
    print("1 查看 2 添加 ... 0 退出")
    choice = input("请选择: ")
    if choice == "1":
        ...
    elif choice == "0":
        break
    else:
        print("没有这个选项")
```

- 菜单 = 一个 `while True`，反复问，**只有选 0 才 break**
- `input()` 返回**字符串**，所以比较要写 `choice == "1"`
- 去掉引号写 `choice == 1` → 永远为假 → **连 0 都退不出去**，只能 Ctrl+C（已实验验证）
- 规矩：input 拿回来统一当字符串用，前后保持一致

### 2. 每个功能一个函数

`show_all / add_student / find_student / query / edit_score / delete_student / save_book`，菜单只负责**接线**：

```python
elif choice == "4":
    edit_score(gb)
```

函数写好 ≠ 菜单能用，**必须手动把按钮接到函数上**（本课连续踩了两次：添加、删除）。

### 3. find_student：返回对象或 None

```python
def find_student(gb, name):
    for s in gb.students:
        if s.name == name:
            return s
    return None
```

- 找到 → `return s`（循环里，找到就停）
- 找不到 → 循环走完 → `return None`
- 调用方判断 `if s is None:`，是则提示没找到并 `return`

**return 放循环内还是外的判断标准：这件事需要把所有元素过一遍吗？**

| 函数 | 目标 | return 位置 |
|---|---|---|
| `pass_count` | 数完所有人 | 循环外 |
| `find_student` | 找到那一个 | 循环内 |

### 4. 添加：防错 + 取消

```python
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
```

- 取消用 `return` 不用 `break`：break 后还会执行 `gb.add(Student(name, score))`，但 name 未定义 → `NameError`
- 取消 = 整个函数不干了 = return

### 5. 修改：改属性

```python
s.score = int(input("新成绩: "))
```

- 改的是**对象属性**，等级不用动，`__str__` 里的 `grade_of()` 会重新算
- 88 → 95 后显示 `小明 95 A`

### 6. 删除：remove(对象)

```python
gb.students.remove(s)
```

- 先 `find_student` 找完，**出了循环再 remove**
- 不要一边 `for` 遍历列表一边 remove：列表缩水会跳过元素（经典坑，本课绕开）

### 7. 保存与启动

```python
def save_book(gb):
    gb.save(PATH)
    print("已保存到", PATH)
```

启动仍是第 13 课的「有档就读，无档就提示」：`try: gb.load(PATH) / except FileNotFoundError`。

## 三、本课踩的坑

1. **改错文件**：在 `menu_demo.py` 里把 `elif choice == "2":` 改成 `elif add_student(gb):` → 该文件没有 `gb`，一跑就 NameError。教训：**改代码前先看标签页是哪個文件**
2. **函数写了没接线**：添加、删除都先写了函数，但菜单还是旧的 `print("...还没做")`，运行时毫无反应
3. **接线接错**：第 5 项删除接成了 `edit_score(gb)`
4. **添加循环没有出口**：输 0 也退不出（0 也是格式错）→ 改成「直接回车取消」
5. **菜单输入数据**：在「请选择:」后面输 `小明 88` → 没有这个选项（菜单只认编号）
6. **缩进混用**：函数体 6 空格、菜单 14 空格，能跑但危险，应统一 4 的倍数
7. **student.py 标签带 U**（未保存改动），有改坏风险
8. **cmd 里提交信息含 `<`**：`-m "...<邮箱>"` 的 `<` 被 cmd 当成重定向，邮箱被吃掉 → 用 `git commit --amend -F 消息文件` 修复（本地提交、未 push 时可安全 amend）

## 四、v10 验收

```
读回存档: 2 人
小明 88 B
小红 55 E
```

添加 / 查看 / 查询（找到与没找到）/ 修改（88→95 变 A）/ 删除（删掉与不存在）/ 保存 / 重开读回，全部跑通。

## 五、收尾小测（5 题，填空版）5/5 ✅

| 题 | 考点 | 答案 |
|---|---|---|
| Q1 | 菜单接线 | `query` |
| Q2 | 找不到返回什么 | `None` |
| Q3 | 找不到就结束 | `return` |
| Q4 | 列表按对象删 | `remove` |
| Q5 | input 的类型 | 字符串 |

填空版对本题型有效（连续两课 5/5），以后小测继续用词库填空。

## 六、Git 首次独立提交（本课完成）

流程：`git status`（红=未暂存/绿=已暂存）→ `git add .` → `git commit` → `git push`。

- 本次提交：7 个文件、358 行；提交号 `2b0b483`；远端 main 已核对一致
- `.gitignore` 加了 `scores.json`（运行产生的数据不提交）
- 坑：cmd 把提交信息里的 `<` 当重定向 → `--amend -F 文件` 修复
- 原则：**未 push 的本地提交可 amend；已 push 的不要改历史**

## 七、待强化

1. **接线意识**：写完函数立刻去菜单接，再运行
2. **文件意识**：改之前看标签页；保存（Ctrl+S）再运行
3. `input()` 永远是字符串
4. 删除前先找、后删，不边遍历边删
5. 机制表达仍需主动口述（本课多次用「跑一下」代替讲过程）

## 八、下节课

1. 开头 3 分钟复测：① `find_student` 找不到返回什么 ② `edit_score` 找不到人为什么用 return 不用 break ③ 删除为什么先找后删
2. 新内容：`sorted(key=...)` 按分数排序 + 列表推导式（给 v10 加「按分数排名」功能，v11）
3. 作业：把 v10 完整流程自己跑一遍（添加→保存→退出→读回→修改→删除→保存），并按课上流程再提交一次小改动，练熟 `add / commit / push`
