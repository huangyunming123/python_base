# with open('./学生信息.csv','r')as f:
#     print(f.read())
import csv

head = ['班级', '姓名', '年龄']

rows1 = [['爬虫vip1班', '顾安', '18'], ['爬虫vip2班', '泊川', '19']]
rows = [
    {
        "class_name": "爬虫vip1班",
        'name': '顾安',
        'age': 18
    },
    {
        "class_name": "爬虫vip2班",
        'name': '泊川',
        'age': 19
    }
]
# with open('./data.csv', 'w') as f:
#     fcsv = csv.writer(f)
#     fcsv.writerow(head)
#     fcsv.writerows(rows1)
with open('./data.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
with open('./data.csv', 'r') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)