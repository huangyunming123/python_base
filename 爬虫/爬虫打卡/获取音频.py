import re

import requests

url = ["https://downsc.chinaz.net/Files/DownLoad/sound1/202303/y1646.mp3",
       "https://downsc.chinaz.net/Files/DownLoad/sound1/202303/y1645.mp3",
       "https://downsc.chinaz.net/Files/DownLoad/sound1/202303/y1643.mp3",
       "https://downsc.chinaz.net/Files/DownLoad/sound1/202303/y1642.mp3",
       "https://downsc.chinaz.net/Files/DownLoad/sound1/202303/y1641.mp3"]
for data in url:
    split = data.split('/')
    response = requests.get(data, stream=True)
    with open(f'./static/{split[-1]}', 'wb') as f:
        content = response.iter_content(chunk_size=100)
        for chunk in content:
            f.write(chunk)
# for data in url:
#     findall = re.findall('/.{1,5}\.mp3', data)
#     print(findall)
