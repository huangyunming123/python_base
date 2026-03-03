# 你配置的代理服务器 URL 使用的是 https:// URL 在某些情况下可能会导致连接失败。原因是某些代理服务器不支持直接从客户端到目标服务器建立安全的 TLS/SSL 连接。实际上，对于 HTTPS 请求，代理服务器经常使用 CONNECT 方法将客户端与目标服务器之间建立隧道。这个隧道对应的是明文的 HTTP 协议。
#
# 当然，可以使用https与代理服务器建立链接，但前提是代理服务器支持https协议，否则就会请求出错。
#
# 正确设置示例如下：
#
# proxies = {
#     'http': 'http://127.0.0.1:7890',
#     'https': 'http://127.0.0.1:7890'
# }
# 自行替换上面的ip和端口为你的代理服务器ip。我们都使用http协议与代理服务器建立链接就不会出错了。
import requests

url = 'https://dev.kdlapi.com/testproxy'
# url = 'http://httpbin.org/ip'
proxy = {
    'http': 'http://182.106.136.218:40003',
    'https': 'http://182.106.136.218:40003'
}
headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
    ,
    'Cookie': 'Hm_lvt_aee414c80f8428eae3eaab28dda30d0a=1698044035; Hm_lpvt_aee414c80f8428eae3eaab28dda30d0a=1698044035; cf_clearance=DOXqukAN8rXMj7.bOhWWbghWQJLhG.C16mMLY6RMuKg-1698044113-0-1-221c8637.a3917682.403d3aa2-160.2.1698044035'
}
try:
    res = requests.get(url=url, headers=headers, proxies=proxy)
    print(res)
except Exception as e:
    print(e)
