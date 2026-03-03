class Cat:
    tool_num = 1

    def __init__(self, id, name):
        print("我是猫哥初始化的方法")
        self.id = id
        self.name = name

    def say(self):
        print(f"大家好我叫{self.name}")

    def create(self):
        self.tool_num += 1

    @staticmethod
    def staticMethod():
        print("static method")

    @classmethod
    def classMethod(cls):
        print("static classmethod")


class Student:
    @staticmethod
    def __init__():
        print("学生类初始化方法")


#
# cat = Cat("1", "小叮当")
# stu = Student()
# cat.stu = stu
# cat.say()
# print(cat.stu)
# cat1 = Cat(1, 2)
# cat1.create()
# print(cat1.tool_num)
# print(Cat.tool_num)
# Cat.tool_num = 3
# cat2 = Cat(1, 2)
# print(cat2.tool_num)
# cat3 = Cat(1, 2)
# cat3.create()
# print(cat3.tool_num)
Student()