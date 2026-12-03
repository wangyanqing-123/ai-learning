# 第 16 课总结：及格名单与统计 —— v12

日期：2026-12-02
文件：`lesson16/`（由 `lesson15/` 复制）
- `gradebook.py`：新增 `passing_students()`
- `main.py`：新增 `show_passing()`（菜单 8）、`show_stats()`（菜单 9）

## 一、课前复测（3 题，第 15 课尾巴）

| 题 | 结果 | 要点 |
|---|---|---|
| Q1 `key=` 的作用 | ⚠️ 半对 | 方向对（"Python 不知道谁大谁小，key 用来比较"），漏了去掉后的 `TypeError: '<' not supported between instances of 'Student' and 'Student'` |
| Q2 `for s in ranked` vs `range(len())` | ❌→✅ | 首答"不知道"；用 `['小红','小明','小刚']` 跑实验后讲清：`s` 是元素、`i` 是下标；要序号必须用 `range(len())` |
| Q3 `ranking()` 为什么必须 return | ❌ | 答成"return 整个函数结束"（副作用），不是"把结果递出去给调用方"。实验：打印版 `result = None` → `len(None)` 报 `TypeError` |

## 二、核心知识点

### 1. 带条件的列表推导

```python
[x for x in scores if x >= 60]        # 预测 [88, 72, 95, 60] ✅
[s for s in gb.students if s.is_pass()]        # 对象列表
[s.name  for s in gb.students if s.is_pass()]  # 名字列表 ['小明','小红','小刚']
[s.score for s in gb.students if s.is_pass()]  # 分数列表 [88, 92, 75]
```

读法：`[要装的表达式 for 每个元素 in 列表 if 条件]`

- 最前面的表达式**决定盒子里装什么**
- `if` 卡的是 for 拿到的**每个元素**，不满足就跳过
- 等价于 for + if + append 三步

### 2. return vs print（重点复现）

实验证明：

```python
result = ranking_print(names)   # 名字打印出来了，但 result 是 None
len(result)                     # TypeError: object of type 'NoneType' has no len()
```

- `return` 两个作用：① 结束函数 ② **把结果递出去**
- 只 print 不 return → 调用方拿到 `None`
- 数据层（gradebook）返回，显示层（main）打印
- 一句话：**打印是给人看的，return 是给程序用的**

### 3. 空名单守卫的顺序

```python
def show_stats(gb):
    if len(gb.students) == 0:
        print("（空成绩单，还没有学生）")
        return
    print("人数:", len(gb.students))
    print("平均:", round(gb.average(), 1))
    print("最高:", gb.best())
```

- `average()` 空名单 → `total / 0` → `ZeroDivisionError`
- `best()` 空名单 → `self.students[0]` → `IndexError`
- 所以**先查空再计算**，和 show_all / show_ranking 同一个套路
- 已有方法直接复用，不要重写（拼零件，不造轮子）

## 三、v12 实现

`gradebook.py`（数据层，一行推导）：

```python
def passing_students(self):
    return [s for s in self.students if s.is_pass()]
```

`main.py`：

```python
def show_passing(gb):
    passing = gb.passing_students()
    if len(passing) == 0:
        print("（空成绩单，还没有及格学生）")
        return
    for s in passing:
        print(s)

def show_stats(gb):
    if len(gb.students) == 0:
        print("（空成绩单，还没有学生）")
        return
    print("人数:", len(gb.students))
    print("平均:", round(gb.average(), 1))
    print("最高:", gb.best())
```

菜单接线三件套：函数 + `elif choice == "8"/"9"` + 菜单文字。

## 四、验收

- 4 人 小明 88 / 小红 92 / 小刚 75 / 小李 45
- 选 8 → 小明 88 B / 小红 92 A / 小刚 75 C（小李被筛掉）
- 选 9 → 人数 3 / 平均 85.0 / 最高 小红 92 A
- 空名单选 9 → （空成绩单，还没有学生），不崩
- 语法检查、`import main` 通过

## 五、本课踩的坑

1. `show_passing` 的 for 后面多写了 ` else:`（缩进 1 格）→ `IndentationError: unindent does not match any outer indentation level`；且该 else 没有可配对的 if
2. 菜单文字漏加「8 及格学生」——有 elif 但用户看不见入口（第 14 课的老毛病：接线三件套）
3. `average()` 空名单会 `ZeroDivisionError`，`best()` 空名单会 `IndexError`——守卫必须在前
4. 词库题连续第二次**位置答反**（上次 key/append，这次对象列表/每个元素）

## 六、收尾小测（5 题词库）3/5

| 题 | 正确答案 | 学生答 |
|---|---|---|
| Q1 推导式返回什么 | 及格学生对象列表 | ❌ 每个元素（与 Q2 对调） |
| Q2 if 卡谁 | 每个元素 | ❌ 及格学生对象列表（与 Q1 对调） |
| Q3 只 print 不 return | None | ✅ |
| Q4 空名单 average() | ZeroDivisionError | ✅ |
| Q5 返回对象的原因 | 全部信息（分数、等级） | ✅ |

追踪填空：要「分数列表」时把 `s.score` 填成了 `s.name`。

**学生自述（重点）**：问"是真分不清还是没读题"，明确选 **B —— 心里确实分不清，凭眼熟填**。

## 七、教学调整（从本课起执行）

1. **停用词库题**，复测改为：
   - 看代码说结果（输出/报错）
   - 填空写代码（给半行补完整）
2. 每类题先问「盒子是什么、盒子里装什么」
3. 本周每天 5 分钟三句式朗读 + 说结果：
   ```python
   [s for s in gb.students if s.is_pass()]
   [s.name for s in gb.students if s.is_pass()]
   [s.score for s in gb.students if s.is_pass()]
   ```
4. 概念题先实验后解释（本课 Q2/Q3 都是实验后才通）

## 八、待强化

1. **列表推导的「盒子 vs 内容」**——反复出错，需要每日 5 分钟
2. return 的"递出去"作用（不是"结束函数"）
3. 填代码前回题目找关键词（问分数就 `.score`）
4. 接线三件套：函数 / elif / 菜单文字
5. 机制表达仍偏短句，要完整说

## 九、作业

1. 打开 `lesson16/`，完整跑一遍：
   添加 3 人 → 选 8 看及格名单 → 选 9 看统计 → 选 6 保存 → 退出 → 重开验证读回
2. 自己完成 git 提交（照第 14/15 课流程）：
   ```
   git add lesson16 lesson16-summary.md
   git commit -m "lesson16: 及格名单与统计 v12"
   git push
   ```
3. 每日 5 分钟三句式（见上）

## 十、下节课

1. 复测（不再用词库）：
   - 看代码说结果：`[s.name for s in gb.students if s.is_pass()]`
   - 填空：统计「不及格人数」的推导式怎么写
2. 新内容：字符串方法 + f-string 格式化（按名字模糊查询、对齐输出），可能升级为 v13
