# 第 9 课总结：异常处理 try / except

日期：2026-11-20
文件：lesson9.py（毕业作品 v5 也追加在这个文件里；test8.py 原版未动）

## 一、课前复测：第 8 课概念题（4/4 通过）

- `with` 的意义：自动关闭 ✅，补上缺的半句——**中途报错也会关**（不用 with 时，异常一抛 `f.close()` 就被跳过）
- `f.read()` 返回 `str`，行靠 `\n` 区分 ✅
- 先写后读跑两次结果一样，原因：每次先写同样内容再读 ✅
- `"w"` 打开已有文件会清空 ✅（上次半对，这次对了）

## 二、核心知识点

### 1. 异常 = 当场死亡

实验：第 1 行 print、第 2 行 `int("小明 88")`、第 3/4 行 print。实际只打印第 1 行，程序死亡，后面全部不执行。

读 Traceback：**从下往上看**——最后一行 = 错误类型 + 原因；往上 `File ..., line N` = 出事地点。

### 2. try / except 结构

```python
try:
    可能出事的代码
except ValueError:
    出事之后怎么办
```

- 没出事：try 跑完，except **整块跳过**（实验：`int("88")` → 打印"转换成功"，"抓到了"不出现）
- 出事：try 从出错行**立刻中断**，它后面的代码全部作废 → 跳 except → except 跑完，程序继续往下活

### 3. except 认脸：只接同名类型

"脸" = 报错类型（Traceback 最后一行冒号前那个词）。

| 现场 | 错误类型 | except ValueError 接吗 |
|---|---|---|
| `"小明88".spilt()`（拼错） | AttributeError | ❌ 死 |
| `"小明88".split()` 后 `parts[1]` | IndexError | ❌ 死 |
| `except (ValueError, IndexError):` | — | ✅ 两张都接 |

- 括号 + 逗号 = 一次登记多张脸
- `except Exception:` 是万能网，连拼写错误都吞掉，程序"活着"但结果是错的——现阶段不用

### 4. 重输循环（防弹衣）

```python
while True:
    line = input("输入姓名 成绩:")
    try:
        parts = line.split()
        name = parts[0]
        score = int(parts[1])
        break
    except (ValueError, IndexError):
        print("格式不对，要像这样：小明 88")
```

`while True` 是死循环，`break` 是唯一出口。

**break 必须在 try 内、`int(parts[1])` 之后**：只有三行全部成功、程序走到它才 break。放 try 外面 → 输对输错都 break，重输失效；而且输错那轮 `score` 没赋值，后面一用就 NameError（报错在后面，根子在前面）。

### 5. 毕业作品 v5（成绩单 + 防错）

- `for i in range(5):` 里套 `while True + try/except + break`
- `scores[name]=score` 放在 try 内、break 前 → 脏数据进不了字典
- 写文件 → 读回 → 平均分、最高分同学
- 实测：小明88 小张78 小王96 章的85 小可98 → 平均 **89.0**、最高 **小可** ✅

批注：
1. 文件名用了 `scores.txt`（任务要求 scores9.txt），覆盖了旧数据——文件名就是数据的地址
2. 读回文件塞回同一个字典是"重复劳动"，无害；读回真正有意义的场景是另起程序验证数据还在

## 三、本课错误清单

| 错误 | 报错/现象 | 原因与改法 |
|---|---|---|
| 整行 `int("小明 88")` | ValueError: invalid literal for int() | 先 split 再对成绩单独 int() |
| `spilt` 拼错 | AttributeError: 'str' object has no attribute 'spilt'（Did you mean: 'split'?） | 看报错建议，改回 split |
| break 夹在 try 与 except 之间 | SyntaxError: expected 'except' or 'finally' block | try 块后必须紧跟 except，中间不能插语句 |
| break 缩进 1 格 | IndentationError: unindent does not match any outer indentation level | 缩进必须对齐某一层开头（4 格，与 line=input 对齐） |

## 四、收尾小测（3.5/5）

| 题 | 考点 | 结果 |
|---|---|---|
| Q1 try 第 2 行出错，第 3 行还跑吗 | 中断 + 跳 except | ✅ 不跑，跳 except |
| Q2 NameError vs `(ValueError, IndexError)` | 认脸不匹配 | ✅ 会报错（接不住，程序死） |
| Q3 输入 `小明 八十八` | ValueError 且能接住 | ❌ 没懂"脸"=错误类型；结论也反了（实际接得住） |
| Q4 输入 `小明` | IndexError 且能接住 | ✅ |
| Q5 输错的人会进字典吗 | 赋值行位置 | 结论 ✅ 理由 ❌：说"靠 break"；实际靠 `scores[name]=score` 在 int 之后——出错就走不到它。break 只负责"输错不退出" |

## 五、待强化 / 下节课

1. **机制要能说出来**：Q5 再次暴露"结论对、过程说不清"。练法：对任何一段代码，用"先跑哪行 → 出错跳哪 → 哪行永远轮不到"讲一遍。
2. 下节课：**类（class）入门**——把"数据 + 函数"打包成对象。
3. 课前复测：break 位置的作用、except 认脸、`with` 的完整意义。

## 六、本课作业

已完成：毕业作品 v5（5 人输入防错 → 写文件 → 读回 → 平均/最高），跑通。
可选挑战（未做）：`scores9.txt` 不存在时，`open(..., "r")` 报什么错？用哪张脸接？（FileNotFoundError）
