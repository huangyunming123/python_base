class Father(object):
    def __init__(self):
        self.id = "1"
        self.name = "一号机"
        print("初始化父类")

    def fly(self):
        print("i can fly")


class Child(Father):
    def __init__(self):
        print("初始化子类")
        super().fly()

    def fly(self):
        print("child can fly")


child = Child()
child.fly()
