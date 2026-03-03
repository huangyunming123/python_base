import threading
import time
import uuid

import requests


def getImage(url):
    get = requests.get(url)
    print(type(get))
    content = get.content
    uuid_uuid = uuid.uuid1()
    replace = str(uuid_uuid).replace("-", "")
    res = replace[3:10]
    time.sleep(1)
    with open("/Users/pengpei/Downloads/" + res + ".png", 'wb') as f:
        f.write(content)
        print("下载完成")
    return content


url_list = [
    'http://pic.bizhi360.com/bbpic/98/10798.jpg',
    'http://pic.bizhi360.com/bbpic/92/10792.jpg',
    'http://pic.bizhi360.com/bbpic/86/10386.jpg'
]
if __name__ == '__main__':
    for i in url_list:
        thread = threading.Thread(target=getImage, args=(i,))
        thread.start()
