# 第 8 课总结：文件读写

日期：2026-11-19
文件：fileio.py（lesson8.py 里是补做的键盘输入作业）

## 一、课前复测：三种遍历（第 7 课遗留）

```python
d = {"语文": 90, "数学": 85, "英语": 78}
for x in d:            # A
for x in d.values():   # B
for k, v in d.items(): # C
```

- A、B 全对 ✅（默认取键 / `.values()` 取值，已稳定）
- C 答成字典字面量 `"语文": 90, ...` ❌ → 运行后看到实际是 `C: 语文 90`
- 关键：`print(k, v)` 是把两个值用空格隔开依次打印，**冒号和大括号只属于字典字面量写法**
- 补做的键盘输入作业 v4：5 人输入 → 字典 → 平均 **85.8**、最高分 **西红柿** ✅

## 二、核心知识点

### 1. 为什么需要文件

程序里的数据住在**内存**，程序一结束就没了（用户亲答：不在了，都是我重新输入的）。
文件把数据写到**硬盘**上，程序关了还在，下次运行再读回来。

> 内存 = 草稿纸，硬盘 = 档案柜。

### 2. 三步走：打开 → 读/写 → 关闭

```python
with open("scores.txt", "w", encoding="utf-8") as f:
    f.write("小明 88\n")
    f.write("小红 90\n")
```

- `open(文件名, 模式, encoding="utf-8")`：`encoding="utf-8"` 防 Windows 中文乱码，固定带上
- 模式：`"w"` 写（**打开即清空**，不存在则新建）；`"r"` 只读；`"a"` 追加（未展开）
- `\n` 换行符；不写会把两次 write 挤成同一行
- `with` 自动关闭文件：不管正常结束还是中途报错都会关，不用写 `f.close()`
- 为什么必须 close：缓冲区的数据要 close 时才真正落盘；不 close 数据可能丢、文件被占用

### 3. write 只收字符串

```python
f.write(88)                                # ❌ TypeError: write() argument must be str, not int
f.write(str(88))                           # ✅
f.write(name + " " + str(score) + "\n")    # ✅ 字典里的 score 是 int，必须 str()
```

对比：`print(88)` 会自动把 88 变 "88"；`write` 一点忙不帮。`"小明 88\n"` 不用 int()，因为**带引号就已经是字符串**，里面的 88 只是文字。

### 4. 读：`f.read()` vs `for line in f`

```python
with open("scores.txt", "r", encoding="utf-8") as f:
    content = f.read()        # 一个字符串（str），行与行之间藏着 \n
```

```python
scores = {}
with open("scores.txt", "r", encoding="utf-8") as f:
    for line in f:                 # 文件对象可以逐行遍历，每轮给一行 "小明 88\n"
        parts = line.split()       # 按空白切，回车也算空白 → ["小明", "88"]
        scores[parts[0]] = int(parts[1])
```

### 5. 写回：字典 → 文件

```python
scores = {"小明": 88, "小红": 90, "小刚": 75}

with open("scores.txt", "w", encoding="utf-8") as f:
    for name, score in scores.items():
        f.write(name + " " + str(score) + "\n")
```

完整链路：**键盘/字典 → 文件 → 读回 → 字典 → 函数 → 结果**。

### 6. 执行顺序决定读到什么（本课高光问题）

程序「先读后写」跑两次，输出不同：

| 运行 | 运行前文件 | 打印 | 运行后文件 |
|---|---|---|---|
| 第 1 次 | 2 人（上次遗留） | 2 人，平均 89.0 | 3 人 |
| 第 2 次 | 3 人 | 3 人，平均 84.333… | 3 人（不变） |

第 3 次起稳定不变。文件是档案柜，读到的是**上一次关门时留下的东西**。
84.333… 是浮点数除不尽，正常。

## 三、本课错误清单

| 错误 | 报错/现象 | 原因与改法 |
|---|---|---|
| 输入 `小明88` 中间没空格 | `IndexError: list index out of range` | split 没东西可切，列表只有 1 个元素 |
| `line = int(input(...))` | `ValueError: invalid literal for int() with base 10: '小明 88'` | int() 要求整串都是数字，必须先 split 再对成绩转 |
| `f.write(78)` | `TypeError: write() argument must be str, not int` | write 只收字符串，用 `str()` |
| `open(..., "r")` 后 write | `io.UnsupportedOperation: not writable` | 只读模式不能写，模式要用 `"w"` |
| 新代码行多缩进 | `IndentationError: unexpected indent` | 缩进要有"主人"（上一行以冒号结尾），`Shift+Tab` 退回去 |

## 四、收尾小测（2/5）

| 题 | 考点 | 结果 |
|---|---|---|
| Q1 `"w"`/`"r"` 含义、`"w"` 对已有文件 | 清空重建 | 半对：读写分清 ✅，「w 会清空」没答出 |
| Q2 `f.write(88)` 报什么错、怎么改 | write 只收 str | ✅ TypeError + str(88) |
| Q3 `f.read()` 的类型、行靠什么分 | str、`\n` | ❌ 不会（终端里明明打印过 `<class 'str'>`） |
| Q4 为什么用 `with` | 自动 close、异常也关 | ❌ 不会 |
| Q5 先写后读，跑两次结果一样吗 | 执行顺序 | ❌ 答"会变"，实际不变（每次先写同样内容再读） |

结论：**再次验证「靠实验不靠推理」**——亲眼跑过的现象记得住，没跑过的概念题靠猜。

## 五、待强化 / 下节课安排

1. 概念题要能说出来：`"w"` 清空、`with` 的意义、read 返回 str。下节课开头复测。
2. 下一课：**异常处理 try / except**（今天撞的 ValueError、TypeError、IndexError 全用得上）。
3. 写代码前继续先口头过一遍结构：函数 → 数据 → 使用。

## 六、课后小作业（下次课前完成）

把两条线接起来：

1. 键盘输入 5 个人（`姓名 成绩`）→ 存进字典
2. **写文件**（`"w"` + `str(score)` + `\n`）
3. 再运行一次（注释掉输入/写文件部分，或写两个文件），**读文件** → 字典 → 打印名单、平均分、最高分

自己写，卡住 10 分钟再问。
