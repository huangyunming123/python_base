from redis import Redis

if __name__ == '__main__':
    try:
        redisClient = Redis(host='localhost', port=6379, password='', db=0)
        v1 = redisClient.get('k1')
        print(v1)
        redisClient.set('k2', 'v2')
        keys = redisClient.keys()
        print(keys)
    except Exception as e:
        print(e)
