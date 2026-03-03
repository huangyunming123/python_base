def my_range(n):
    i = 0
    print("nnn")
    while i < n:
        print("开始迭代", i)
        yield 123
        print("迭代完成", i)
        i += 1


my_ra = my_range(3)
next(my_ra)
next(my_ra)
# print(next(my_ra))
# print(next(my_ra))
# print(next(my_ra))
# print(next(my_ra))
