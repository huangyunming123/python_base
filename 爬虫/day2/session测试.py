import requests

# url = 'https://www.baidu.com'
# kw = {
# }
# res = requests.get(url)
# print(dict(res.cookies))#强转
# reqCookie = res.request.headers.get("Cookie")
# print(reqCookie)
# print(res.headers.get("Cookie"))

url = 'https://www.baidu.com'
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
}

sessions = requests.Session()
res = sessions.get(url, headers=headers)
print('第一次请求的请求头', res.request.headers)
print('第一次请求的响应头', res.headers)
print('第一次请求的cookie', res.request.headers.get('Cookie'))
#将Cookie jar 转为dict
print('服务器设置的cookie', requests.utils.dict_from_cookiejar(res.cookies))
# print('服务器设置的cookie简单获取', res.cookies)
# print(res.cookies.get('BAIDUID'))
# print(res.cookies.get('BIDUPSID'))
# print(res.cookies.get('PSTM'))
res2 = sessions.get(url)
print('第二次请求给带上的cookie', res2.request.headers.get('Cookie'))
