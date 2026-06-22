# 记账本
账单 = []  # 一个空列表，用来存每一笔

while True:
    print("\n===== 记账本 =====")
    print("1. 记一笔")
    print("2. 查看所有")
    print("3. 看总花了多少")
    print("4. 退出")
    
    选择 = input("你想干嘛？")
    
    if 选择 == "1":
        名称 = input("买了啥？")
        金额 = input("多少钱？")
        账单.append({"名称": 名称, "金额": int(金额)})
        print("记好了！")
    
    elif 选择 == "2":
        for 笔 in 账单:
            print(笔["名称"], "-", 笔["金额"], "元")
    
    elif 选择 == "3":
        总数 = 0
        for 笔 in 账单:
            总数 += 笔["金额"]
        print("总共花了：", 总数, "元")
    
    elif 选择 == "4":
        print("拜拜~")
        break
    
    else:
        print("输 1~4 啊喂")

