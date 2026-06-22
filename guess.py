import random

def guess_game():
    number = random.randint(1, 100)
    times = 0

    print("我猜了一个1~100之间的数字，你来猜！")

    while True:
        guess = int(input("你猜是几？"))
        times = times + 1

        if guess > number:
            print("太大了")
        elif guess < number:
            print("太小了")
        else:
            print("猜对了！用了" + str(times) + "次")
            break

guess_game()
