"""这是
一条
诈骗
短信"""
is_new=input("您是否为新用户，回答 是 或 否 ")
money=float(input("您要充值的金额")) #输入充值金额
if money >= 10000: 
    gift=10000
    total=gift+money
elif money>= 5000:
    extra=money*0.2
    gift=500
    total=money+extra+gift
elif money>=3000:
    extra=money*0.18
    total=extra+money
elif money>=1500:
    extra=money*0.15
    total=money+extra
if is_new == "是":#用户是新或老用户
    gift=money*0.1
    total=total+gift
    age="新"
else:
    age="老"

print(f"尊敬的{age}客户，您好！您充值的金额是{money}元，实际到账{total}元！")