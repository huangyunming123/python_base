import re

import requests

url = 'https://www.77xsw.cc/fenlei/1_1/'
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
}
response = requests.get(url, headers=headers)
if 200==response.status_code:
    try:
        text = response.text
        findall = re.findall(r'class="sp_2"><a href="(.*?)"\s*.*?>(.*?)</a>', text)
        list = list()
        for item in findall:
            dict = {}
            dict['url'] = item[0]
            dict['name'] = item[1]
            list.append(dict)
        print(list)
    except Exception as e:
        print('获取小说信息失败 except=',e)
