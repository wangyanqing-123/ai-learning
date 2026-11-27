#score=int(input("请输入分数:"))
#while score<0 or score>100:
    #print("输入不合法,请重新输入！")
    #score=int(input("请输入分数:"))
#if score>=90:
    #print("A")
#elif score>=80:
   #print("B")
#elif score>=70:
    #print("C")
#elif score>=60:
    #print("D")
#else:
    #print("E")

#猜数字游戏
import random

answer=random.randint(1,100)
count=1
guess=int(input("猜一个1-100的数字:"))
while guess!=answer:
    if guess>answer:   #if、if、guess、count 四个都是 while 的直接下级 → 全部 2 格 → 齐了
        print("太大了") # 两个 print 是 if 的下级 → 更深一层 → 它们彼此也是齐的
    else:
        print("太小了")
    guess=int(input("请重新猜一个1-100的数字:"))
    count+=1
print("恭喜你猜对了！你用了",count,"次")    
