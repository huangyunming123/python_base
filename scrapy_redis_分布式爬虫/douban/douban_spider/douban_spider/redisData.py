from redis import Redis

redis = Redis()

redis.lpush('top250:key', 'https://movie.douban.com/top250')
