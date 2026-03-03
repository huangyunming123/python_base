# """
int_num = 1

print(type(int_num), int_num)

_das = 123

name = "zs"
print("java" + name)

print("java" + str(_das))
# 百分号可以起到占位作用 s 表示字符串  所以就不用转了
print("java%s" % _das)

print("java%s,python%s" % (_das, name))

year = 2022
score = 255.666

print("java", year)
print("java%d" % year)

print("----------")
# m.n m不够就不生效  够了就在前面补充空格 m是包括小数点在内的长度
print("salary%d" % score)
print("salary%4d" % score)
print("salary%6d" % score)

print("salary%4.2f" % score)
print("salary%9.2f" % score)
print("salary%.2f" % score)


name = "zzz"
age = 28
print("姓名" + name + "年龄" + str(age))
print("姓名type%s" % type(name))
print("年龄type%s" % type(age))
# """
# print("-------format 快速格式化------")
# #   f"xxx {} xxx {} "
# name = "传智播客"
# year = 2016
# price = 19.9
# print(f"我是{name},成立于：{year}年，股价{price}")

str = "zzzleccwjthym"

# print(str[2])
# print(str[3:5])
# for i in range(1, 10, 2):
#     print(i)
# index = str.index("hym")
# print(index)
"""
myStr = "  zzz lecc hym love zzz  "
split = myStr.split(" ")
print(split)


def getSplit(myStr):
    # 去除空格
    myStr = myStr.strip()
    split = myStr.split(" ")
    return split


split1 = getSplit(myStr)
print(split1)
"""

str1 = "123zzz321"
# count = str1.count("12")
# print(count)
# 去除头尾的1、2、3 注意不是123 所以321 也能去除
# split = str1.strip("123")
# print(split)
# replace = str1.replace("zzz", "lecc")
# print(replace)
# str_0 = str1[0]
# print(str_0)
# str_ = str1[-1]
# print(str_)
# print(str1.strip("123"))
# print(str1.rfind("1"))
# print(str1.count("1", 0, len(str1)))
# print(str1.partition("zzz"))
# str3 = "welcome to www.tulingxueyuan.com \n...: thank you \n...: good good study day day up\n...: "
# print(str3.splitlines())
# # 是否全是字符
# print(str1.isalpha())
# # 是否全是数字
# print(str1.isdigit())
# isalnum 全是数字或字符
# s0 = "-"
# s1 = ["zzz", "lecc"]
# # 将字符串拼在数组后面组成一个新的字符串
# join = s0.join(s1)
# print(join)


# print(str[0:5:2])
# print(str[1])

