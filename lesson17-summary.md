# 第 17 课总结：模糊查询与对齐输出 —— v13

日期：2026-12-03
文件：`lesson17/`（由 `lesson16/` 复制）
- `main.py`：改 `query`（模糊查询）、`show_all`（表头 + 对齐）、`show_ranking`（表头 + 对齐）、`show_stats`（f-string）
- `str_demo.py`：`in` 子串实验
- `f_demo.py`：f-string 宽度/对齐/小数实验
- `scores.json`：测试数据 4 人（小明 88 / 小红 92 / 小刚 75 / 小李 45）

## 一、课前复测（看代码说结果 + 填空写代码）

| 题 | 结果 | 要点 |
|---|---|---|
| Q1 `[s.name for s in gb.students if s.is_pass()]` | ✅ | 说出「小明 小红 小刚」，并答出盒子装 `s.name` |
| Q2 填空统计不及格人数 | ✅ | `[s for s in gb.students if s.score < 60]`，盒子装对象；也接受 `not s.is_pass()` |

第 16 课的「盒子装什么」这个点稳住了。

## 二、核心知识点

### 1. `in` 判断子串

```python
name = "小明"
"明" in name      # True  —— 单字：任意位置出现即可
"小明" in name    # True  —— 整体
"小红" in name    # False
"小" in name      # True
"明小" in name    # False —— 多字必须连续且顺序一致
```

- `in` 问的是「包不包含」，不是「等不等于」；`==` 才要求一模一样。
- 单字关键词：任意位置出现即可；多字关键词：必须是连续的一段，顺序一致。

### 2. `in` 右边是什么，决定怎么比

| 右边类型 | 意思 | 例子 |
|---|---|---|
| 字符串 | 是不是连续的一段（部分匹配） | `"明" in "小明"` → True |
| 列表 | 是不是列表里的某个整元素 | `"明" in ["小明","小红"]` → False |
| 字典 | 是不是某个键 | `"name" in d` → True |

`for s in gb.students` 里的 `in` 是「挨个拿」（遍历），不是判断——单独的表达式里才是判断。

### 3. 模糊查询

```python
def query(gb):
    keyword = input("要查谁: ")
    found = [s for s in gb.students if keyword in s.name]
    if len(found) == 0:
        print("没找到:", keyword)
        return
    for s in found:
        print(s)
```

- 结果可能是 0 个、1 个、多个 → 盒子必须装**列表**，不能再用 `find_student` 的单人返回。
- `find_student` 继续留给「修改 / 删除」用——那两个操作必须精确锁定一个人。
- 查询测试：`明` → 小明；`小` → 4 人（小李名字里也有「小」）；`红` → 小红。

### 4. f-string 格式化

```python
f"{name} 考了 {score} 分"     # {} 是坑，填变量的值
f"[{name:<5}]"                # 左对齐，总宽 5 格
f"[{score:>5}]"               # 右对齐
f"[{name:^5}]"                # 居中
f"{88 / 3:.2f}"               # 保留 2 位小数
```

- `f` = format；不加 `f` 时 `{name}` 原样打印。
- 对齐符号在**冒号后面**：`<` 左、`>` 右、`^` 居中；数字是总宽度，**不是补充空格数**。
- **宽度按字符个数算**，一个汉字算 1 个字符（屏幕上占 2 格）→ 3 字名会错位，后续再处理。
- `{score>4}`（少冒号）= 比较运算，打印 `True`；必须写 `{score:>4}`。

### 5. 表格输出

```python
def show_all(gb):
    if len(gb.students) == 0:
        print("（空成绩单，还没有学生）")
        return
    print("姓名    分数  等级")
    for s in gb.students:
        print(f"{s.name:<6}{s.score:>4}  {s.grade_of()}")

def show_ranking(gb):
    ranked = gb.ranking()
    if len(ranked) == 0:
        print("（空成绩单，还没有学生）")
        return
    print("排名  姓名    分数  等级")
    for i in range(len(ranked)):
        print(f"{i+1:>4}  {ranked[i].name:<6}{ranked[i].score:>4}  {ranked[i].grade_of()}")

def show_stats(gb):
    ...
    print(f"人数: {len(gb.students)}")
    print(f"平均: {gb.average():.1f}")
    print(f"最高: {gb.best()}")
```

- 表头一行写一次，数据行只放**值**（行里不要再写「名字」「分数」）。
- 表头在 `if` 结束、`for` 之前；放进 `if` 里或 `return` 后都是死代码。
- `.1f` 与 `round(x, 1)` 输出一致，但格式写在 f-string 里更统一。

## 三、v13 验收

- 查询：`明` → 小明；`小` → 4 人；`红` → 小红
- 查看：表头 + 4 行，分数个位对齐、等级成列
- 排名：表头 + 序号右对齐，小红 92 / 小明 88 / 小刚 75 / 小李 45
- 统计：人数 4 / 平均 75.0 / 最高 小红 92 A
- 保存 → 退出 → 重开：读回 4 人

## 四、本课踩的坑

1. `find_student(gb in name)`：`in` 方向写反（在名字里找成绩单对象），且模糊查询还沿用单人返回的老结构
2. `s.grade` 属性不存在；`s.grade_of` 漏括号 → 打印 `<bound method ...>` 地址；补 `()` 才对
3. 表头先被塞进 `if` 的空名单分支，又移到 `return` 之后（死代码）——缩进就是归属，要与 `for` 对齐、放在 `for` 前
4. `{ranked[i].score>4}` 少冒号 → 变成比较运算，打印 True
5. 数据行里多写「名字」「分数」四个字（表头的活）
6. 分数和等级之间用 `{...:<2}` 想加空格，方向错了——`<2` 只给等级自己补右边空格，中间要直接写两个空格
7. `"小" in gb.students` 把列表当字符串查 → 永远 False；应为 `"小" in s.name`
8. 预测回退：`"明" in "小明"` 答 False、`"明小"` 答 True（第 16 课讲过的对错又混了）
9. 居中 `^6` 算成左右各 3 格（总宽 8）——宽度是总字符数，2 字内容只能补 4 个空格

## 五、收尾小测（新方式：看代码说结果 + 填空，3 题）

| 题 | 正确答案 | 学生答 |
|---|---|---|
| Q1 `f"[{name:^6}]"`（name=小红） | `[  小红  ]`（左右各 2 空格） | ❌ 左右各 3 → 实验后 ✅ |
| Q2 `[w for w in ["小明","明明","小刚"] if "明" in w]` | `['小明', '明明']` | 先答 `"明" in "小明"` False ❌ → 拆字 + 回顾实验后 ✅ |
| Q3 填空 `[s for s in gb.students if "小" in ____]` | `s.name` | ❌ 填 `gb.students` → 讲列表 vs 字符串后 ✅ |

课后追问 `in` 用法：`"明" in ["小明","小红"]` → False、`"明" in "小明"` → True，能说清「列表按整员、字符串按一段」✅。

## 六、待强化

1. **`in` 右边的类型**：字符串查一段、列表查整员、字典查键——需要每天 3 分钟复述
2. f-string：宽度 = 总字符数；格式前必须有冒号；`^` 居中时多余空格给右边
3. 调用方法要带括号（`grade_of()`）
4. 表头 / 空名单守卫的缩进归属（4 格函数体、8 格 if 肚子里）
5. 预测仍会回退到旧印象，先拆解再下结论

## 七、作业

1. 补做第 16 课提交（本周一直没做）：
   ```
   git add lesson16 lesson16-summary.md
   git commit -m "lesson16: 及格名单与统计 v12"
   ```
2. 提交第 17 课：
   ```
   git add lesson17
   git commit -m "lesson17: 模糊查询与对齐输出 v13"
   git push
   ```
3. 每天 3 分钟，复述两件事：
   - `in` 右边是字符串 / 列表 / 字典，分别怎么比
   - `f"{x:>5}"`、`f"{x:<5}"`、`f"{x:^5}"` 空格补在哪边

## 八、下节课

1. 课前复测（看代码说结果 + 填空）：
   - `"明" in ["小明"]` 与 `"明" in "小明"` 分别是什么、为什么
   - `f"{88:>4}"` 输出什么
2. 新内容：字符串方法 `strip()` / `lower()` / `replace()` / `split()`，把查询做得更稳（去掉首尾空格、英文不区分大小写），升级 v14
