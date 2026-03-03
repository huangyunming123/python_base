import requests

url = 'https://webapi.qingting.fm/api/mobile/rank/hotSaleWeekly'
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
}

response = requests.get(url, headers=headers)
data = response.json()
print(data)