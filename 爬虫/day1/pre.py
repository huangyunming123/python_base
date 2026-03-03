import requests

'''
 爬取数据的时候要注意编码集  F12 看页面的编码集
decode的作用是将其他编码的字符串转换成unicode编码，如str1.decode('gb2312')，表示将gb2312编码的字符串str1转换成unicode编码。
encode的作用是将unicode编码转换成其他编码的字符串，如str2.encode('gb2312')，表示将unicode编码的字符串str2转换成gb2312编码。
str_code = 'abc'
print(type(str_code))
print(str_code)
encode = str_code.encode('utf-8')
print(type(encode))
print(encode)
decode = encode.decode('utf-8')
print(type(decode))
print(decode)
'''

'''
安装依赖
pip install requests -i https://pypi/tuna.tsinghua.edu.cn/simple
'''

'''
百度案例
url = 'https://www.baidu.com'
response = requests.get(url)

print(f"status = {response.status_code}")  # 状态码
print(f"data = {response.content}")  # 当前网页源代码 （字节）
print(f"data = {response.text}")  # 网站返回页面源代码
print(f"data = {response.content.decode()}")
print("***" * 20)
print(f"data= {response.request.headers}")  # 请求头
print(f"data= {response.headers}")  # 响应头
print(f"data= {response.cookies}")  #
'''

# 笔趣阁
url = 'https://www.beqege.com/'
header = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
    ,
    'Cookie': 'Hm_lvt_aee414c80f8428eae3eaab28dda30d0a=1698044035; Hm_lpvt_aee414c80f8428eae3eaab28dda30d0a=1698044035; cf_clearance=DOXqukAN8rXMj7.bOhWWbghWQJLhG.C16mMLY6RMuKg-1698044113-0-1-221c8637.a3917682.403d3aa2-160.2.1698044035'
}

response = requests.get(url, headers=header)
#解决乱码
response.encoding = 'utf-8'
# print(response.text)
# print(response)
# print(response.cookies)
# print(response.request.headers.get('Cookie'))
# print(response.headers)
# print(response.request.headers)
