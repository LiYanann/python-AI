# t1 = (10,20,30,15,20,46,10)
# print(type(t1))  # <class 'tuple'>
# print(t1[0])  # 10
# print(t1[1:-1:1])  # 20
# print(t1.count(20))  # 2
# print(t1.index(20))  # 1
# t1 = (10,20,30,15,20,46,10)
# a,b,c,d,e,f,g = t1
# print(a,b,c,d,e,f,g)  # 10 20 30 15 20 46 10
# first, *middle, other,last = t1
# print(first)  # 10
# print(middle)  # [20, 30, 15, 20,
# print(last)
# a=10
# b=20
# c=30
# a,b,c=c,b,a
# print(a)
# 学号改为字符串，每行末尾加逗号
student = (
    ("01", "lili", 85, 92, 36),
    ("02", "lihua", 96, 92, 91),
    ("03", "www", 80, 92, 66)
)

for s in student:
    total = s[2] + s[3] + s[4]
    # 写法1：字符串拼接
    print("总分：" + str(total))
    # 写法2（更推荐）：格式化输出
    # print(f"总分：{total}")