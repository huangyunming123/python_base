from collections.abc import Iterator

# nums = [11, 22, 33, 44]

"""
print(type(nums))

num_iter = iter(nums)

print(type(num_iter))

print("nums", isinstance(nums, Iterator))

print("nums_iter", isinstance(num_iter, Iterator))
"""


# i = iter(nums)
# # print(i)
# # print(next(i))
# # print(next(i))
# # print(next(i))
# # print(next(i))
# try:
#     next(i)
#     next(i)
#     next(i)
#     next(i)
#     next(i)
# except Exception:
#     print("完成")
# finally:
#     print("OK")
"""
class Teacher(object):
    def __init__(self):
        self.data = []
        self.index = 0

    def __iter__(self):
        return self

    def addTeacher(self, item):
        self.data.append(item)

    def __next__(self):
        if (self.index < len(self.data)):
            res = self.data[self.index]
            self.index += 1
            return res
        else:
            self.index = 0
            raise StopIteration


teacher = Teacher()
teacher.addTeacher("zd")
teacher.addTeacher("ls")
teacher.addTeacher("ww")
for item in teacher:
    print(item)
"""
def my_range(n):
    print('开始迭代...')
    i = 0
    while i < n:
        print('迭代中...')
        res = yield '返回值w'
        i += 1
        print('迭代结束...',res)


# my_range = my_range(3)
# print(type(my_range))
# print(next(my_range))
for i in my_range(2):
    print(i)
# print(next(my_range))
# print(next(my_range))
