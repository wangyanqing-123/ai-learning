# def no_return():
#       print("我只喊了一声")

# def first_only(numbers):
#       for n in numbers:
#           return n
#       return "兜底"

# print("--- 实验 1 ---")
# x = no_return()
# print("x =", x)

# print("--- 实验 2 ---")
# print(first_only([10, 20, 30]))

# def max_score(scores):
#     best=0
#     for s in scores:
#         if s>best:
#             best=s
#     return best
# print(max_score([88, 92, 75]))   
# print(max_score([100]))           
# print(max_score([59, 60, 60]))  

# def pick(scores):
#     for s in scores:
#         if s>=60:
#             return s
#     return 0
# print(pick([59,72,88]))
def announce(score):
    print("你的分数是:",score)  
    return score+10
x=announce(80)
print(x)    
