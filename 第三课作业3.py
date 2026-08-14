from random import randint
HIGH_NUMBER = int(input("请输入最大整数："))
LOW_NUMBER = int(input("请输入最小整数："))
if LOW_NUMBER >= HIGH_NUMBER:
    print("输入错误，最小整数必须小于最大整数！") #最小整数必须小于最大整数
else:
    number = randint(LOW_NUMBER, HIGH_NUMBER)
    guess = LOW_NUMBER-1
    times = 0
    a = LOW_NUMBER
    b = HIGH_NUMBER
    while guess != number:
        if guess < number: #猜的数字小了
            a = guess
            guess = ( a+b ) // 2 #二分法
            times =times+1
            print(f"我猜的数字是：{guess} ,太小了  这是我猜的第{times} 次")
        else: #猜的数字大了
            b = guess
            guess = ( a+b ) // 2 #二分法
            times =times+1

            print(f"我猜的数字是：{guess} ,太大了  这是我猜的第{times} 次")
    else:
        print(f"我猜对了！这个数字是{guess}，我一共猜了{times}次！")
        