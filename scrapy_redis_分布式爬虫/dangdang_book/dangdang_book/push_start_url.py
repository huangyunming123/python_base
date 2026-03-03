

# redis 一开始爬取的地址 因为start_url 被注释掉了
from redis import Redis

redis_client = Redis()

redis_client.lpush('dangdang_book:key', 'https://search.dangdang.com/?key=python&act=input&page_index=1')
redis_client.close()