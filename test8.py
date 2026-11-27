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