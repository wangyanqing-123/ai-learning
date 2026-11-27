# 第 6 课：函数 def
# 日期：2026-11-10
# 目标：定义函数 / 参数 / return / 把评级和统计封装成函数
#
# 规则：这里的代码都由你自己敲。卡住 10 分钟再问。

# ========== 练习区（按课上的顺序往下写） ==========


#def greet(name):
    #print("你好,"+name)
#greet("小明")
#greet("小红")    

#def add_print(a,b):
   # print(a+b)
#def add_return(a,b):
    #return a+b
#x=add_print(3,4)
#y=add_return(3,4)
#print("x=",x)
#print("y=",y) 

#def average(scores):
    #total=0
   # for s in scores:
      #total+=s
   # return total/len(scores)
#print(average([88,92,75]))
#print(average([100]))
#print(average([60,60,60]))     


def average(scores):
    total=0
    for s in scores:
        total+=s
    return total/len(scores)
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
def count_pass(scores):
    pass_count=0
    for s in scores:
        if s>=60:
            pass_count+=1
    return pass_count
scores=[]
for i in range(5):
    s=int(input("请输入成绩: "))
    scores.append(s)
for s in scores:
    print(s, grade_of(s))    
print("你输入的成绩: ",scores)
print("平均成绩: ",average(scores))
print("及格人数: ",count_pass(scores))
average([88, 92, 75])
grade_of(95)
count_pass([59, 60])


   

