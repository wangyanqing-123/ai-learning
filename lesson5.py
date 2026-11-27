#i=1
#while i<=5:
 # print(i)
 # i+=1


#for i in range(5):
 # print(i) 

#print("----")  

#for i in range(2,11,2):
 # print(i)

#total=0
#for i in range(1,101):
#total = total + i
#右边的 total 是之前攒下的，加上本圈的 i，把新总数存回
#total。每转一圈篮子就重一点。
#print(total)  

#scores=[88,92,75,60,95]
#pass_count=0
#for score in scores:
 #   if score>=60:
 #       pass_count+=1
#print("及格人数:",pass_count)  

#scores=[88,92,75,60,95]
#total=0
#scores.append(70)
#for score in scores:
 #   total+=score
#print("平均成绩:",total/len(scores))


scores=[]
total=0
pass_count=0
for i in range(5):
    s=int(input("请输入成绩: "))
    scores.append(s)
    total+=s
    if s>=60:
        pass_count+=1
    if s>=90:
       grade="A"
    elif s>=80:
       grade="B"
    elif s>=70:
       grade="C"
    elif s>=60:
       grade="D"
    else:
       grade="E"
    print(s,grade)
print("你输入的成绩: ",scores)
print("平均成绩: ",total/len(scores))
print("及格人数: ",pass_count)
  




    





  
  
