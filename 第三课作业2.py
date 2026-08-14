#■ □ 
from time import sleep
delay=float(input("请输入每格的加载时间（秒）："))
def process_bar(seconds,function):
    """
    :seconds: 每格的加载时间
    :function: 加载完成后执行的函数
    """
    for i in range(101):
        print("■"*i+"□"*(100-i),end="\r") #进度条
        sleep(seconds)
    return function(seconds)
def long_time(seconds):
    """
    :seconds: 每格的加载时间"""
    print(f"用时{seconds*100}秒")
process_bar(delay,long_time)
print("加载完成")