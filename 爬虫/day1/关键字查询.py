import requests

url = 'https://www.baidu.com/s'
kw = {'wd': 'python'}
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'}
response = requests.get(url, params=kw, headers=headers)
print(response.url)  # 请求的url
# print(response.text)
print(response.content.decode())