# 元组 数组？ tuple


list = ()

list2 = ('zs', 'ls', 'ww')

list3 = tuple()
# print(list)
# print(list2)
# print(list3)

t4 = ("hello")
t5 = ("hello",)
# print(f"不加逗号是字符串{type(t4)}")
# print(f"加了逗号是元组{type(t5)}")

t6 = ((1, 2, 3), ("zs", "ls"))
# print(t6)
# print(t6[1][1])
# print(t6[1].count("zs"))
# print(t5.index("hello"))
# print(len(t6))

# for i in list2:
#     print(i)
"""
index = 0
while index < len(list2):
    print(list2[index])
    index+=1
"""
#  元组的内容无法修改 但是 如果内容是一个list  那么list 内容是可以修改的
# t7 = (1, 2, ["zs", "ls"])
# t7[2][0] = "zzz"
# print(t7)

q1 = (1, 2, 3)
print(q1)
print(type(q1))
