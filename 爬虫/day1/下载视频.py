import requests

url = 'https://www.douyin.com/aweme/v1/play/?video_id=v0300fg10000ckpl23bc77ubq15kvlrg&line=0&file_id=e1143a651d374f04b574f5950e75dd0b&sign=f076c9857390bb9887aa9eddef69070a&is_play_url=1&source=PackSourceEnum_DOUYIN_WEB_NEW_PAGE'

response = requests.get(url, stream=True)  # 并不会直接请求
total_Length = int(response.headers.get('Content-Length'))
with open('./static/抖音.mp4', 'wb') as f:
    content = response.iter_content(chunk_size=100)  # 此时才会去发请求
    write_length = 0
    for chunk in content:
        write_length += f.write(chunk)
        print("下载进度: %02.2f%%" % (100 * write_length / total_Length))
