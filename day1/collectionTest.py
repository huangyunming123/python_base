my_list = ["zs", "ls", "ww"]
"""
for i in my_list:
    print(i)
for i in range(0, len(my_list)):
    print(my_list[i])
print(my_list[0])
print(my_list[-1])
my_list[-1] = "zl"
print(my_list[-1])
my_list.insert(2, "ww")
print(my_list)
"""
# my_list.append("zl")

# my_list2 = ["zl", "tj", "zb", "cj"]
# my_list.extend(my_list2)
# my_list.insert(0,1)

# del my_list[0]
# my_list.remove('ww')

# my_list.clear()

# count = my_list.count("ww")
# print(count)
# index = my_list.index('ls')
# print(index)
# l = len(my_list)
# print(l)

# print(my_list)
# list = [21,25,21,23,22,20]
# list.append(31)
# lis2 = [29,33,30]
# list.extend(lis2)
# lastElement = lis2[-1]
# index = list.index(31)
# print(list)
# print(f"最后一个元素{lastElement}")
# print(f"31所在的位置是{index}")

#   #--------------------字符串
data1 = ["zs", "ls", "ww"]
data1.remove("zs")
print(data1)

data2 = [1, 3, 4, 2]
data2.sort()
print(data2)
data2.sort(reverse=True)
print(data2)
data3 = [1, 2, 3, 4]
data3.reverse()
print(data3)
