import requests
from lxml import etree

url = 'https://movie.douban.com/subject/1292052/comments?status=P'
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
}

response = requests.get(url, headers=headers)
select = etree.HTML(response.content)
xpath = select.xpath("//div[@id='comments']//div[@class='comment']")
for item in xpath:
    print(item.xpath("./p/span/text()"))
