# 记账本 v2 — Python + MySQL
import pymysql

# 连上数据库
db = pymysql.connect(
    host="localhost",
    user="root",
    password="123456",
    database="account_book",
    charset="utf8mb4"
)
cursor = db.cursor()

# 主菜单
while True:
    print("\n===== 记账本 v2 =====")
    print("1. 记一笔支出")
    print("2. 记一笔收入")
    print("3. 查看所有账单")
    print("4. 看统计")
    print("5. 删除一笔")
    print("6. 退出")

    选 = input("你想干嘛？")

    # 记一笔
    if 选 == "1" or 选 == "2":
        名称 = input("叫什么？")
        金额 = float(input("多少钱？"))
        类型 = "收入" if 选 == "2" else "支出"

        sql = "INSERT INTO bills (name, amount, bill_type) VALUES (%s, %s, %s)"
        cursor.execute(sql, (名称, 金额, 类型))
        db.commit()
        print("记好了！")

    # 查看所有
    elif 选 == "3":
        cursor.execute("SELECT id, name, amount, bill_type, created_at FROM bills ORDER BY created_at ASC")
        数据 = cursor.fetchall()
        if not 数据:
            print("还没有账单~")
        else:
            print(f"\n{'ID':<4} {'名称':<12} {'金额':<10} {'类型':<6} {'时间'}")
            print("-" * 50)
            for id, name, amount, bill_type, created_at in 数据:
                print(f"{id:<4} {name:<12} {amount:<10} {bill_type:<6} {created_at}")

    # 看统计
    elif 选 == "4":
        cursor.execute("SELECT bill_type, COUNT(*), SUM(amount) FROM bills GROUP BY bill_type")
        统计 = cursor.fetchall()
        for 类型, 笔数, 总额 in 统计:
            print(f"{类型}: {笔数}笔, 共{总额}元")

        cursor.execute("SELECT SUM(amount) FROM bills WHERE bill_type='收入'")
        总收入 = cursor.fetchone()[0] or 0
        cursor.execute("SELECT SUM(amount) FROM bills WHERE bill_type='支出'")
        总支出 = cursor.fetchone()[0] or 0
        print(f"\n总收入: {总收入}元")
        print(f"总支出: {总支出}元")
        print(f"结余: {总收入 - 总支出}元")

    # 删除一笔
    elif 选 == "5":
        id删 = input("要删除的ID是多少？")
        cursor.execute("DELETE FROM bills WHERE id = %s", (id删,))
        db.commit()
        print(f"删掉了ID={id删}")

    elif 选 == "6":
        print("拜拜~")
        break
    else:
        print("输 1~6 啊喂")

cursor.close()
db.close()
