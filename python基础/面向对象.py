

# # class Car:
# #     pass
# # c1 = Car()
# # c1.car_name = "Toyota"
# # c1.car_color = "Blue"
# # c1.car_year = 2020

# # print(c1.__dict__)

# class Car:
#     wheels = 4
#     doors = 4
#     engine = True
#     seats = 4
#     airbags = True
#     tax_rate = 0.15
#     def running(self):
#         print("Car is running.")
#     def __str__(self):
#         return "This is a car."
#     def __init__(self, name, color, year,price):
#         #实例属性
#         self.car_name = name
#         self.car_color = color
#         self.car_year = year
#         self.car_price = price
#         self.wheels = 3
#     def running(self):
#         print(f"{self.car_name} is running.")
#     def total_price(self,discount,rate):
#         return self.car_price * discount+self.car_price * rate
#     def __str__(self):
#         return f"{self.car_name} is {self.car_color} and was made in {self.car_year}. It costs ${self.car_price}."
#     def __enter__(self, other):
#         return self.car_price==other.car_price
#     def __lt__(self, other):
#         return self.car_price < other.car_price

# c1 = Car("Toyota", "Blue", 2020, 2000000)
# c2 = Car("Honda", "Red", 2019, 1500000)
# # print(c1.__dict__)
# # print(c2.__dict__)
# # c1.running()
# # c2.running()
# # print(c1.total_price(0.9, 0.2))
# # print(c2.total_price(0.8, 0.1))
# # print(c1.__str__())
# # print(c2.__str__())
# # print(c1==c2)
# # print(c1 < c2)
# print(c1.wheels)
# print(c1.doors)
# print(Car.wheels)

"教务系统"
class Student:
    def __init__(self, name,chinese,math,english):
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english

    def __str__(self):
        return f"{self.name}的成绩是{self.chinese},{self.math},{self.english}"
    
    def update_score(self, chinese=None, math=None, english=None):
        if chinese is not None:
            self.chinese = chinese
        if math is not None:
            self.math = math
        if english is not None:
            self.english = english


if __name__ == "__main__":
    s1 = Student("张三", 85, 90, 78)
    print(s1)
    s1.update_score(chinese=88, math=92)

class EduManagement:
    system_name = "教务系统"
    system_version = "1.0"
    system_author = "教务处"
    def __init__(self):
        self.students_list = []
    def add_student(self, student):
        name = input("请输入学生姓名：")
        if student.name in [s.name for s in self.students_list]:
            print("学生已存在")
            return
        chinese = int(input("请输入语文成绩："))
        math = int(input("请输入数学成绩："))
        english = int(input("请输入英语成绩："))
        if 0<chinese<=100 and 0<math<=100 and 0<english<=100:
            student = Student(name, chinese, math, english)
            self.students_list.append(student)
            print("学生添加成功")
        else:
            print("添加失败")

    def update_student(self, student):
        name = input("请输入学生姓名：")
        if student.name == name:
            print("成绩为：{}")
        chinese = int(input("请输入语文成绩："))
        math = int(input("请输入数学成绩："))
        english = int(input("请输入英语成绩："))
        if 0<chinese<=100 and 0<math<=100 and 0<english<=100:
            student.update_score(chinese=chinese, math=math, english=english)
            print("学生信息更新成功")
        else:
            print("更新失败")

    def remove_student(self, student):
        name = input("请输入学生姓名：")
        for student in self.students_list:
        if student.name == name:
            self.students_list.remove(student)
    def get_student(self, name):
        for student in self.students_list:
            if student.name == name:
                return student
    def get_all_students(self):
        return self.students_list
    
