# 第 8 课：文件读写
# 日期：2026-11-19
# 目标：把成绩存进文件、再从文件读回来；理解 open / read / write / with
#
# 规则：这里的代码都由你自己敲。卡住 10 分钟再问。

# ========== 一、课前复测：三种遍历（先写预测，别运行） ==========

# d = {"语文": 90, "数学": 85, "英语": 78}

# for x in d:
#     print("A:", x)

# for x in d.values():
#     print("B:", x)

# for k, v in d.items():
#     print("C:", k, v)

# 预测：
# A 打印 3 行，内容是：
# B 打印 3 行，内容是：
# C 打印 3 行，内容是：

# ========== 二、练习区（按课上顺序往下写） ==========
# line=input("输入姓名 成绩:")
# print("输入的是:",line)
# parts=line.split()
# print("拆分后:",parts)
# print("姓名:",parts[0])
# print("成绩:",parts[1])
# print(int(parts[1])+ 1)

#成绩单键盘输入版
def average(scores):
        total=0
        for s in scores.values():
            total+=s
        return total/len(scores)
def best_student(scores):
    best=0
    best_name=""
    for name,score in scores.items():
        if score>best:
           best=score
           best_name=name
    return best_name 
scores={}
for i in range(5):
    line=input("输入姓名 成绩:")
    parts=line.split()
    name=parts[0]
    score=int(parts[1])
    
    scores[name]=score
for name,score in scores.items():      
    print(name,score)    
print("平均分:", average(scores))
print("最高分同学:", best_student(scores))