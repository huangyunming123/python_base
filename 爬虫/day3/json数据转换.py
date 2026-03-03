import json

import requests

#
# url = 'http://www.cninfo.com.cn/new/disclosure'
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
# }
# form_data = {
#     'column': 'szse_latest',
#     'pageNum': 1,
#     'pageSize': 30,
#     'sortName': '',
#     'sortType': '',
#     'clusterFlag': 'true'
# }
# response = requests.post(url, headers=headers, data=form_data)
# print(response.json())
# response = response.content.decode()
# # 此时res 是unicode 编码
# # 转为json
# json_dict = json.loads(response)
# print(type(json_dict))
# print(json_dict)
# byte_date = json.dumps(json_dict)
# 字段转字符
# print(byte_date)

# dict = {'姓名': "武神赵子龙"}
# print(dict)
# 字典 转 json 不要用Asicll 编码  缩进为3
# dumps = json.dumps(dict, ensure_ascii=False, indent=3)
# json串转字典
# dict_data = json.loads(dumps)
# json_data = '{"a": 1}'
# print(type(json_data))
# load = json.loads(json_data)
# print(type(load))

if __name__ == '__main__':
    json_data = {
        "id": 1,
        "name": "萧十一郎"
    }
    with open('./测试文件.txt', 'w')as f:
        json.dump(json_data, f, ensure_ascii=False, indent=4)



