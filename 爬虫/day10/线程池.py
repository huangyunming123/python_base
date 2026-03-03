import time
from concurrent.futures.thread import ThreadPoolExecutor


def get_data(num):
    time.sleep(3)
    print(num)


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        for page in range(3):
            submit = pool.submit(get_data, page)
            print(submit.done())