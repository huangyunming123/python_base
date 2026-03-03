'''
如果想要获取一个大型网站的数据 需要24小时一直不停抓数据 可能早餐你电脑的ip被封

http代理 访问https 会用本机ip 去访问
'''
import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
}
# proxies = {
#     # 使用自己定义的ip地址去访问目标网站 从而达到隐藏自己本机真实ip的功能
#     'http': '219.150.218.21:25155',
#     # ,
#     'https': '219.150.218.21:25155'
# }
# url = 'https://www.baidu.com'
# res = requests.get(url, proxies=proxies, timeout=3)
# print(res)
ip = '49.86.66.119',
port = 23743
username = 'd2231907848'
password = 'vusq1zp0'

# proxies = {
#     'http': f'http://{ip}:{port}',
#     'https': f'https://{ip}:{port}'
# }
proxy_ip = '183.237.194.145:28436'
proxies = {
    "http": "http://%(user)s:%(pwd)s@%(proxy)s/" % {"user": username, "pwd": password, "proxy": proxy_ip},
    "https": "http://%(user)s:%(pwd)s@%(proxy)s/" % {"user": username, "pwd": password, "proxy": proxy_ip}
}
localIp = 'http://httpbin.org/ip'

response = requests.get(localIp, timeout=3, headers=headers, proxies=proxies)
print(response.text)

