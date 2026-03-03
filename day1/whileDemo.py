# num = 0
# print("向小美表白100次")
# while num < 100:
#     num += 1
#     print("小美我喜欢你 %d " % num)
import random

flag = True
count = 0
while flag:
    count += 1
    num = random.randint(1, 100)
    print(num)
    if num > 99:
        flag = False
print("一共猜测%d次" % count)
