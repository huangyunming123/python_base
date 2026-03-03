import requests

'''
Caused by SSLError
    当前报错可能有三种原因:
        1.网站证书过期
        2.url链接编写错误
        3.python环境出现问题
            3.1.检查当前环境中的urllib3的版本
                macOS系统中的urllib3版本控制在1.26
                windows系统中的urllib3版本控制在1.25
        pip install urllib3==版本号会覆盖原有版本

'''
url = 'https://chinasoftinc.com/'
res = requests.get(url, verify=False)
print(res)
