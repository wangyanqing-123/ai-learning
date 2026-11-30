scores = [88, 55, 70]

count = 0
for s in scores:
    count = 0
    if s >= 60:
       count += 1
print("陷阱版:", count)


def count_pass(scores):
    count = 0
    for s in scores:
        if s >= 60:
            count += 1
        return count

print("return 进循环版:", count_pass([88, 55, 70]))