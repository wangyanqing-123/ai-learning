# 第 13 课总结：json 存档 —— 成绩单 v9

日期：2026-11-29
文件：`lesson13/student.py`（Student + student_to_dict / student_from_dict）、`lesson13/gradebook.py`（import json + save / load）、`lesson13/main.py`（try/except FileNotFoundError 分支）
演示文件已清理（test_json.py、test_json2.py、test_save.py、__pycache__、scores.json）

## 一、课前复测（3 题）

| 题 | 结果 | 要点 |
|---|---|---|
| Q1 from / import 的区别 | 半对 | 「只取名字 / 搬整个工具」答对；补问了写法：`Student("小明",88)` vs `student.Student("小明",88)`，补问后答对 |
| Q2 gradebook.py 为什么不用 import | ❌ | 答「文件出现了 gradebook」。实际理由：全文没有 `Student` 这个词，只用别人传进来的对象 `s` |
| Q3 守卫那行判断什么 | ❌ | 忘了 `__name__` 两种取值；补讲：直接运行 `"__main__"`、被 import 为模块名 |

## 二、核心知识点

### 1. txt 存档的毛病（第 8 课做法）

- 靠位置：`parts[0]` 是姓名、`parts[1]` 是分数，加字段就错位
- 类型要手动转：文件里都是字符串
- 名字不能带空格：`split()` 会多拆
- 没有标签：键名只在你脑子里

### 2. json 四函数

| 函数 | 方向 |
|---|---|
| `json.dumps(obj)` | 对象 → 字符串 |
| `json.loads(text)` | 字符串 → 对象 |
| `json.dump(obj, f)` | 对象 → 文件 |
| `json.load(f)` | 文件 → 对象 |

- 记忆法：**带 s 的跟字符串打交道**
- `indent=2` 让存档可读；`ensure_ascii=False` 中文原样存
- json 只认 `dict/list/str/int/float/bool/None`，**类型会保留**（`88` 回来还是 int，不用 `int()`）

### 3. 自定义对象不能直接存

```python
json.dumps(Student("小明", 88))
# TypeError: Object of type Student is not JSON serializable
```

解法：加一对转换函数（**顶格**，模块级）：

```python
def student_to_dict(s):
    return {"name": s.name, "score": s.score}

def student_from_dict(d):
    return Student(d["name"], d["score"])
```

- `to` = 去往（对象 → 字典）；`from` = 从…来（字典 → 对象）
- 对象取属性用**点**，字典取键用**方括号 + 引号**
- 等级不用存，是算出来的

### 4. GradeBook.save / load

```python
import json
from student import student_to_dict, student_from_dict

    def save(self, path):
        data = []
        for s in self.students:
            data.append(student_to_dict(s))
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self, path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        for d in data:
            self.students.append(student_from_dict(d))
```

- 第 12 课「gradebook.py 不用 import」今天变了：现在它写了 `student_to_dict` / `student_from_dict` 这两个名字 → 谁写名字谁 import，但**不是** import `Student`
- `load` 往 `self.students` 里装**对象**，不返回字典

### 5. main.py 分流：有存档就读，没有就录

```python
try:
    gb.load("scores.json")
    print("读回存档:", len(gb.students), "人")
except FileNotFoundError:
    ...输入 5 人...
    gb.save("scores.json")
```

- 第一次运行 `open("scores.json", "r")` 报 `FileNotFoundError`（Errno 2），被 except 接住 → 走录入分支
- 之后文件存在 → try 走通，except 跳过
- 程序判断的是**文件在不在**，不是「第几次运行」

## 三、本课踩的坑

1. **转换函数写进了类里**（缩进 4 格）→ `AttributeError: module 'student' has no attribute 'student_to_dict'`
   - 这是「缩进决定归属」：顶格 = 模块函数；类内 = 方法
   - 不是语法错，VS Code 不会标红线，只能看缩进
2. **lesson12/main.py 磁盘版本被改坏**（while/try 缩进乱、`for s in gb.students` 跑到 main 外）
   - `git status` 显示被修改过 → `git checkout -- lesson12/main.py` 从仓库恢复
3. **在错误的目录运行**：`D:\wang\ai-learning> python main.py` → `can't open file ...\main.py: [Errno 2]`
   - 这是 Python 找不到 main.py（程序没启动），和程序内部 `load` 的 FileNotFoundError 是两回事
4. **终端中文乱码**（`С��`）：Windows 终端编码问题，不是数据问题。用 `PYTHONIOENCODING=utf-8` 显示正常

## 四、v9 验证结果

第 1 次（无存档，输入 88/92/75/60/95）：

```
已存盘
小明 88 B
小红 92 A
小刚 75 C
小丽 60 D
小强 95 A
平均: 82.0
最高: 小强 95
及格: 5 / 5
```

第 2 次（有存档，零输入）：`读回存档: 5 人` → 结果完全一致。

## 五、收尾小测（5 题，填空版）

用户说「都不咋会」，改成从词库挑的**填空**形式，结果 **5/5**：

| 题 | 考点 | 答案 |
|---|---|---|
| Q1 | 谁写名字谁 import | `Student` |
| Q2 | 自定义对象不能序列化 | `TypeError` |
| Q3 | 文件不存在 | `FileNotFoundError` |
| Q4 | ensure_ascii=False | `\u5c0f\u660e` 转义形式 |
| Q5 | load 装回什么 | Student 对象 |

## 六、待强化

1. 知识点的**机制表达**（Q2 复测又把「文件里写了什么名字」答成「文件叫什么」）
2. 改代码前先看**缩进归属**；改完先 `python -c "import 模块"` 或跑一次再往下写
3. 运行前确认**当前目录**（`cd` 到文件所在目录）
4. 遇到报错先读结尾那一行（错误类型 + 文件 + 行号），再往上读

## 七、本课作业

1. 自己完整跑一遍：删 `scores.json` → 运行输入 → 再运行读回
2. 可选：存档文件内容手动改坏（比如删个逗号）再运行，看报什么错（预告：`json.JSONDecodeError`）
3. 可选：给 GradeBook 加 `find(name)` 按姓名查人

## 八、下节课

v9 加菜单交互（查看 / 查询 / 删除 / 修改 / 保存），把「存档」和「增删改查」连起来；顺带第一次自己 `git add / commit / push`。
课前复测：① 为什么 gradebook.py 现在要 import 两个函数 ② `json.dump` 和 `json.dumps` 的区别 ③ 第一次运行谁接住了 FileNotFoundError。
