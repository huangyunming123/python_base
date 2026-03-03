import json

stu_info = {
    'name': '铭',
    'age': 28
}
# with open('测试文件.txt','w')as f:
#     json.dump(stu_info,f,ensure_ascii=False,indent=4)

with open('测试文件.txt', 'r')as f:
    load = json.load(f)
    print(load)
