# 第 15 课总结：排名功能 —— v11

日期：2026-12-01
文件：`lesson15/` 下 `sort_demo.py`（排序练习）、`student.py`、`gradebook.py`（加 `ranking()`）、`main.py`（加 `show_ranking` + 菜单第 7 项）

## 一、课前复测（3 题，第 14 课尾巴）

| 题 | 结果 | 要点 |
|---|---|---|
| Q1 `find_student` 找不到返回什么 | ✅ | 找到返回对象，找不到返回 `None` |
| Q2 `edit_score` 找不到人为什么用 return 不用 break | ⚠️ 半对 | 首答只到「break 结束循环」；实验后补全两条：① 那句 `return` 在循环外，写 break 直接 `SyntaxError: 'break' outside loop`；② 就算在循环里，break 后函数继续跑，`s.score` 对 `None` → `AttributeError` |
| Q3 删除为什么先找后删 | ✅ | 「C 从第 3 位被顶到第 2 位，游标已走过」——意思正确，术语从「重叠」纠正为「前移/顶上」 |

## 二、核心知识点

### 1. sorted()

```python
sorted(scores)                    # 默认升序（小 → 大），返回新列表
sorted(scores, reverse=True)      # 降序
```

- `sorted()` **返回新列表，原列表不变**（学生答对了这一点）
- 默认是**升序**，不是降序（预测时答错，且把 92 看成 95 造成「重复的 95」）

### 2. 对对象排序：给 key

直接 `sorted(students)`：

```
TypeError: '<' not supported between instances of 'Student' and 'Student'
```

Python 不知道两个 Student 谁大谁小。`key=` 指定「拿什么比」：

```python
sorted(students, key=lambda s: s.score)
sorted(students, key=lambda s: s.score, reverse=True)
```

`lambda s: s.score` = 一行的无名函数，等价于 `def get_score(s): return s.score`。

### 3. 打印列表会显示对象地址

```python
print(sorted(students))   # [<student.Student object at 0x...>, ...]
```

- `__str__` 只管**单个对象**的显示；打印**整个列表**时 Python 对元素用 `__repr__`，Student 没写 `__repr__` → 默认地址
- 地址不是乱码，是「对象的默认名片」
- 想显示内容：`for s in ranked: print(s)`（走 `__str__`）

### 4. 列表推导式

```python
names = [s.name for s in ranked]      # 对每个 s 取 s.name，组成新列表
```

等价于：

```python
names = []
for s in ranked:
    names.append(s.name)
```

读法：`[表达式 for 变量 in 列表]`。

### 5. v11 实现

`gradebook.py`（数据层，只返回）：

```python
def ranking(self):
    return sorted(self.students, key=lambda s: s.score, reverse=True)
```

`main.py`（显示层）：

```python
def show_ranking(gb):
    ranked = gb.ranking()
    if len(ranked) == 0:
        print("（空成绩单，还没有学生）")
        return
    for i in range(len(ranked)):
        print(i + 1, ranked[i])
```

菜单加「7 排名」并接线。

## 三、本课踩的坑

1. **保存冲突**：我这边写过文件、VS Code 缓冲较旧 → 「文件的内容较新」，点「覆盖」以编辑器版本为准
2. **变量名写错**：`score = [...]` 但下面用 `scores` → `NameError: name 'scores' is not defined`
3. **故意报错的第 10 行没注释**：`sorted(students)` 先炸，后面写对的 11、12 行没机会执行——异常=当场死亡
4. **ranking 写成了打印**：方法里 `for ... print(s)` 没有 return → 返回 None，调用方 `len(None)` 会 TypeError；且数据层不应负责显示
5. **`for i in ranked: ranked[i]`**：`for i in 列表` 拿的是元素（Student），不是下标 → 应 `for i in range(len(ranked))`
6. **空名单选 7 没输出**：`range(0)` 不循环，不报错——「没反应」先查数据是不是空的
7. **把对象地址当乱码**：`<student.Student object at 0x...>` 是正常文本，不是编码乱码

## 四、v11 验收

- 添加 小明 88 / 小红 92 / 小刚 75 → 选 7：1 小红 92 A / 2 小明 88 B / 3 小刚 75 C
- 选 6 保存 → 已保存 scores.json
- 退出重开 → 读回存档 3 人 → 选 7 排名一致
- 程序外核对：`g.load('scores.json')` 后 `[str(s) for s in g.ranking()]` = `['小红 92 A', '小明 88 B', '小刚 75 C']`

## 五、收尾小测（5 题，词库填空）3/5

| 题 | 考点 | 答案 | 学生答 |
|---|---|---|---|
| Q1 | sorted 默认顺序 | 升序 | ✅ |
| Q2 | 对象直接排序报错 | TypeError | ✅ |
| Q3 | key= 的作用 | 比较依据 | ❌ 答成 append |
| Q4 | 列表推导的老办法 | append | ❌ 答成 比较依据 |
| Q5 | range(len()) 里 i 是什么 | 下标 | ✅ |

Q3/Q4 两个词**答反了**（词都认识，位置对错）。需追问确认是「会但填错」还是「真分不清」。

## 六、待强化

1. **return vs print 的职责**：数据层返回，显示层打印
2. `for x in 列表`（元素）vs `for i in range(len(列表))`（下标）
3. 读报错先看**最后一行**；前面故意留的错会挡住后面的代码
4. 「没输出」先查数据是否为空，别急着说程序坏了
5. 机制表达仍需完整句（Q2 只答一半）

## 七、下节课

1. 开头复测：① `key=` 的作用 ② `for i in ranked` 和 `range(len())` 的区别 ③ ranking 为什么必须 return
2. 新内容：**带条件的列表推导** `[s.name for s in gb.students if s.is_pass()]`，给菜单加「8 及格名单」，再做「9 统计概览」（人数/平均/最高）
3. 作业：自己跑一遍 v11 完整流程；按上次流程 `git add / commit / push` 提交 lesson15（补上第 14 课安排的 git 练习）
