import time

from retrying import retry

num = 1


@retry(stop_max_attempt_number=3)
def test():
    global num
    print(num)
    num += 1
    time.sleep(1)
    for i in 100:
        print('i', i)


if __name__ == '__main__':
    try:
        test()
    except Exception as e:
        print('出现异常')
        print(e)
    else:
        print('没有异常')
    # print('i%d' % (2,))
