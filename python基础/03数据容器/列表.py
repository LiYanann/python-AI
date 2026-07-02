# s = [1,2,3,4,5]
# s.append(6)
# print(s)
# s.pop(1)
# print(s)
# s.sort()
# print(s)
# s.reverse()
# print(s)


# num_list = []
# for i in range(10):
#     num = int(input("请输入一个数字："))
#     num_list.append(num)
# print("你输入的数字列表为：", num_list)
# num_list.sort()
# print("排序后的数字列表为：", num_list)
# print("列表中的最大值为：", num_list[-1])
# print("列表中的最小值为：", num_list[0])
# print("列表中的平均值为：", sum(num_list) / len(num_list))

# num_list1 = [19,55,23,78,12,34,56,89,90,11]
# num_list2 = [5,6,7,8,9,10,12,34,56]
# for num in num_list2:
#     num_list1.append(num)
# print("合并后的列表为：", num_list1)
# new_list = []
# for num in num_list1:
#     if num not in new_list:
#         new_list.append(num)
# print("去重后的列表为：", new_list)

# num_list1 = [19,55,23,78,12,34,56,89,90,11]
# num_list2 = [5,6,7,8,9,10,12,34,56]
# # for num in num_list2:
# #     num_list1.append(num)
# #jie
# num_list=[*num_list1,*num_list2]
# print("合并后的列表为：", num_list)
# new_list = []
# for num in num_list:
#     if num not in new_list:
#         new_list.append(num)
# print("去重后的列表为：", new_list)

# num_list1 = [19,55,23,78,12,34,56,89,90,11]
# num_list2 = [5,6,7,8,9,10,12,34,56]
# num_list = num_list1 + num_list2
# print("合并后的列表为：", num_list)
# new_list = []
# for num in num_list:
#     if num not in new_list:
#         new_list.append(num)
# print("去重后的列表为：", new_list)

# num_list1 = []
# for i in range(1,21):
#     num_list1.append(i**2)
# print("1-20之间的平方数列表为：", num_list1)


# #列表推导式：[要插入的值 for 变量 in 可迭代对象]
# num_list2 = [i**2 for i in range(1,21)]
# print("1-20之间的平方数列表为：", num_list2)

#列表推导式：[要插入的值 for 变量 in 可迭代对象 if 条件]
num_list = [19,55,23,78,12,34,56,89,90,11]
new_list = [i**2 for i in num_list if i % 2 == 0]
print("列表中偶数的平方数列表为：", new_list)