# a = 688
# if a > 100:
#     print("a大于100")
# password=123456
# account=100
# account = (input("账号："))
# password = input("请输入密码：")
# if password == "123456" and account == "100":
#     print("ok")
# else:
#     print("账号或密码错误")

# num = float(input("请输入数值："))
# if num > 0:
#     print("正数")
# elif num < 0:
#     print("负数")
# else:
#     print("零")

# a = int(input("请输入第一条边长："))
# b = int(input("请输入第二条边长："))
# c = int(input("请输入第三条边长："))
# if a + b > c and a + c > b and b + c > a:
#     if a == b == c:
#         print("等边三角形")
#     elif a == b or a == c or b == c:
#         print("等腰三角形")
#     else:
#         print("普通三角形")
# else:
#     print("不可以构成三角形")

# num1=float(input("请输入第一个数："))
# num2=float(input("请输入第二个数："))
# oper = input("请输入运算符：")
# match oper:
#     case "+":
#         print("num1+num2=",num1+num2)
#     case "-":
#         print("num1-num2=",num1-num2)
#     case "*":
#         print("num1*num2=",num1*num2)
#     case "/"if num2 != 0:
#         print("num1/num2=",num1/num2)
#     case _:
#         print("不支持的运算符")

# i=0
# while i<5:
#     print(i)
#     i+=1

# total = 0
# i = 1
# while i <= 100:
#     if i % 2 == 0:
#         total += i
#     i += 1
# print("1-100之间偶数的和为：", total) 

# total = 0
# i = 1
# for i in range(1, 101):
#     if i % 2 == 0:
#         total += i
# print("1-100之间偶数的和为：", total)

# total = 0
# for i in range(1, 101):
#     if i % 2 != 0:
#         total += i
# print("1-100之间奇数的和为：", total)

# toal = 0
# for i in range(1, 101, 2):
#     toal += i
# print("1-100之间奇数的和为：", toal)

# total = 0
# for i in range(100, 501):
#     if i % 3 == 0:
#         total += i
# print("100-500之间能被3整除的数的和为：", total)


# m=int(input("请输入长度："))
# n=int(input("请输入宽度："))
# for j in range(n):

#     for i in range(m):
#         print("*" ,end="")
#     print()

# for i in range(1, 10):
#     for j in range (1,i+1):
#         print(f"{j}*{i}={i*j}",end="\t")
#     print()

# while True:
#     username = input("请输入用户名")
#     password = input("请输入密码")
#     if username == "" or password == "":
#         print("用户名或密码不能为空")
#         continue

#     if username == "admin" and password == "123456"or username == "root" and password == "123456"or username == "administrator" and password == "123456":
#         print("登录成功")
#         break
#     else:
#         print("用户名或密码错误")
import random
random_num = random.randint(1,100)
while True:
    num = int(input("请输入一个1-100之间的整数："))
    if num < random_num:
        print("猜小了")
    elif num > random_num:
        print("猜大了")
    else:
        print("猜对了！")
    break
print("随机数是：", random_num)
