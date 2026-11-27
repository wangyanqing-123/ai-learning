# print("第1行执行")
# try:
#     score=int("88")
#     print("转换成功:",score)
# except ValueError:
#     print("抓到了！转换失败，但程序还活着")    
# print("第3行执行")
# print("第4行执行")

# try:
#     parts="小明88".split()
#     name=parts[1]
#     score=int(parts[0])
#     print("转换成功:",score)
# except (ValueError, IndexError):
#     print("抓到了！转换失败，但程序还活着")    


#实战：输错了就重输
#以前你的成绩单，用户手一滑输成 小明88，整个程序当场死亡。现在给输入买保险：
# while True:
#     line=input("输入姓名 成绩:")
#     try:
#         parts=line.split()
#         name=parts[0]
#         score=int(parts[1])
#         break 
#     except (ValueError, IndexError):
#         print("格式不对，要像这样:小明 88")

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
  while True:
    line=input("输入: 姓名 成绩")
    try:
        parts=line.split()
        name=parts[0]
        score=int(parts[1])  
        scores[name]=score 
        break
    except (ValueError, IndexError):
        print("格式不对，要像这样:小明 88")
with open("scores.txt", "w", encoding="utf-8") as f:
     for name, score in scores.items():
          f.write(name + " " + str(score) + "\n")
with open("scores.txt","r",encoding="utf-8") as f:
    for line in f:
        parts=line.split()
        scores[parts[0]]=int(parts[1])
for name,score in scores.items():
    print(name,score)    
print("平均分:", average(scores))
print("最高分同学:", best_student(scores))            



      