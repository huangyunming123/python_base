# set = {}
# #不定义数据是 map  定义了数据是set
# print(type(set))
#
# set = {1,2,3}
# print(type(set))
#
# num = 123
# print(type(str(num)))
#
# str = "123"
# print(type(int(str)))


list1 = ["zs", "ls", "ls", "ws"]

set1 = {"zs", "ls", "ww", "zl"}

dict1 = {"zs": 1, "ls": 2, "ww": 3, "zl": 4}
# print(set(list1))
# print(set(dict1))
# print(dict1)
# list12 = list1.copy()
# list1[0] = "zs1"
# print(list12)


my_set = {1, 2, 3, 4, 5}
yo_set = {1, 3, 4, 5, 7}

# discard 移除不存在的元素不会报错
# my_set.discard(6)
# my_set.remove(6)

# 差集  a有 b没有
# difference = my_set.difference(yo_set)
# print(difference)
# print(my_set)
# # a 移除b中含有的
# my_set.difference_update(yo_set)
# print(my_set)

# print(my_set.intersection(yo_set))
#  两个集合 独有的元素
# print(my_set.symmetric_difference(yo_set))

# my_set.symmetric_difference_update(yo_set)
# print(my_set)

# print(my_set.union(yo_set))
# my_set.update("1")
# print(my_set)

# def fun(m, *args, **kwargs):
#     print(type(m))
#     print(type(args))
#     print(type(kwargs))
#     print(kwargs["a"])
# fun(1, 2, 3, a=1, b=2)

"""
my_list = [1, 2, 3]
my_tuple = (1, 2, 3)
my_dict = {"a": 1, "b": 2, "c": 3}


def fun1(a, b, c):
    print(f"{a},{b},{c}")


fun1(*my_list)
fun1(*my_tuple)
fun1(**my_dict)

print(id(my_dict))
"""

method1 = lambda a, b: a + b
print(method1(*(1, 2)))

