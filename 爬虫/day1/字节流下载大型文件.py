import requests

'''
使用字节流下载大文件  
'''

url = 'https://www.baidu.com'

response = requests.get(url, stream=True)  # 并不会直接请求

with open('static/1.html', 'wb') as f:
    content = response.iter_content(chunk_size=100)  # 此时才会去发请求
    for chunk in content:
        f.write(chunk)
