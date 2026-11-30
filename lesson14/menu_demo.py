while True:
    print("=== 成绩单 ===")
    print("1 查看")
    print("2 查询")
    print("0 退出")
    choice = input("请选择: ")
    if choice == "1":
        print("你选择了查看")
    elif  add_student(gb):
        print("你选择了查询")
    elif choice == "0":
        print("再见")
        break
    else:
        print("没有这个选项")
    
