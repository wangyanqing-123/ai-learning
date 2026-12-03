name="小明"
score=88
print(f"{name}考了{score}分")
print(f"[{name:<5}]")
print(f"[{score:>5}]")
print(f"[{name:^5}]")
print(f"{88/3:.2f}")

s = f"{name:>6}"
print(f"[{s}]")
print(len(s))

n2 = "小红"
t = f"{n2:^6}"
print(f"[{t}]")
print(len(t))