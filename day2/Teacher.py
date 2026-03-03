from day2.Cat import Cat


class Teacher:
    def __init__(self, name, sex):
        self.__name = name
        self.__sex = sex
        self.__stu = None

    def get_name(self):
        return self.__name

    def get_sex(self):
        return self.__sex

    def set_name(self, name):
        self.__name = name

    def set_sex(self, sex):
        self.__sex = sex

    def add_stu(self, stu):
        self.__stu = stu

    def getStu(self):
        return self.__stu


teacher = Teacher("zzz", "女")
teacher.set_name("zzz")
stu = Cat(1, "小叮当")
teacher.add_stu(stu)
teacher.getStu().say()
