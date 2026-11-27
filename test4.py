import random
answer=random.randint(1,100)
guess=int(input("猜一个1-100的数字:"))
count=1
while guess!=answer:
  if guess>answer:
      print("太大了")
  if guess<answer:
      print("太小了")
  guess=int(input("请重新猜一个1-100的数字:"))
  count+=1
print("猜对了！你一共猜了", count, "次")
