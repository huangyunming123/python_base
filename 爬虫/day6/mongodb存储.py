from pymongo import MongoClient

client = MongoClient(host='127.0.0.1', port=27017)
# 创建不存在的数据库和集合
collection = client['mongo_data_info']['user_info']

# 插入单条数据
# res = collection.insert_one({"name": "xiaoming", "age": 10})

info_list = [{'_id': 2, 'name': '双双', 'age': 20}, {'_id': 3, 'name': '顾安', 'age': 22}]
collection.insert_many(info_list)

find = collection.find()
for i in find:
    print(i)