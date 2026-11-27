# 第 7 课：字典 dict
# 日期：2026-11-13
# 目标：用字典存"姓名 → 成绩"；查、改、增、删；遍历
#
# 规则：这里的代码都由你自己敲。卡住 10 分钟再问。

# ========== 练习区（按课上的顺序往下写） ==========

# def pick(scores):
#     for s in scores:
#         print("进入循环,s=",s)
#         if s>=60:
#             return s
#         return 0
# print(pick([59,72,88]))

# scores={"小明":88,"小红":92,"小刚":75}
# for name,score in scores.items():
#   print(name,"考了",score,"分")

def grade_of(score):
        if score>=90:
           return"A"
        elif score>=80:
            return"B"
        elif score>=70:
            return"C"
        elif score>=60:
            return"D"
        else:
            return"E"  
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
scores = {"小明": 88, "小红": 92, "小刚": 75, "小美": 60, "小李": 45}
for name,score in scores.items():          
    print(name,score,"分","等级:",grade_of(score))    
print("平均分:", average(scores))
print("最高分同学:", best_student(scores))

