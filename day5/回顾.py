# 使用成员变量的时候需要用global
"""
x = 1


def func2():
    global x
    x += 2
    return x


def func():
    global x
    x += 1
    return x


def func1():
    return x


print(func2())
print(func())
"""


# t1 = 1
def test():
    # t1 = 1  如果t1 在这也可以 只要是函数里边就可以
    t1 = 1

    def test1():
        t2 = 'a'
        # t1 = 1   如果t1 在这的话 nonlocal 跟 global 是一样的效果
        print('test1:%s' % (t2))

        def test2():
            nonlocal t2
            # global t1
            nonlocal t1
            t2 = 'abc'
            t1 += 1
            print(t2)

        test2()
        print(t2)
        print("t1=", t1)

    test1()
    print("修改后的t1=", t1)


test()
