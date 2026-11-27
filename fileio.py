# f=open("scores.txt","w",encoding="utf-8")
# f.write("小明 88\n")
# f.write("小红 90\n")
# f.write(str(78))
# f.close()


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
with open("scores.txt","r",encoding="utf-8") as f:
    for line in f:
        parts=line.split()
        scores[parts[0]]=int(parts[1])
for name,score in scores.items():
    print(name,score)    
print("平均分:", average(scores))
print("最高分同学:", best_student(scores))

scores = {"小明": 88, "小红": 90, "小刚": 75}
with open("scores.txt", "w", encoding="utf-8") as f:
     for name, score in scores.items():
         f.write(name + " " + str(score) + "\n")
        
