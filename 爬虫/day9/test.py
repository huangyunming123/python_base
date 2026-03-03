import requests
from bs4 import BeautifulSoup

# 目标网址
url = 'https://xyq.cbg.163.com/'

# 发送HTTP请求
response = requests.get(url)
# 解决中文乱码
response.encoding = 'gbk'
print(response)
# 解析HTML内容
soup = BeautifulSoup(response.text, 'html.parser')
print(soup.prettify())
# # 提取信息
# items = soup.find_all('div', class_='item')
#
# print(items)
# for item in items:
#     name = item.find('a').text
#     price = item.find('span', class_='price').text
#     print(f'物品名称：{name}，价格：{price}')
