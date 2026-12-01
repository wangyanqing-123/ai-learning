scores = [88,92,75,60,95]
print("原列表:", scores)
print("排序后:", sorted(scores))#默认升序
print("再打印原列表:", scores)
print("从大到小:", sorted(scores, reverse=True))


from student import Student
students = [Student("小明", 88), Student("小红", 92), Student("小刚", 75)]
#print(sorted(students))
print(sorted(students, key=lambda s: s.score))
print(sorted(students, key=lambda s: s.score, reverse=True))

ranked = sorted(students, key=lambda s: s.score, reverse=True)
for s in ranked:
    print(s)

names = [s.name for s in ranked]
print(names)
