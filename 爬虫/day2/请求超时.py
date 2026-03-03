import requests

url = 'https://www.google.com'
res = requests.get(url, timeout=2)
print(res)