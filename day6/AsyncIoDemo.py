import time
import asyncio


async def fun(time, name):
    print('我是async任务...', name)
    # await fun2()
    await asyncio.sleep(time)
    print('我是async任务...', name, ' end')
    return "我是 ", name


async def fun2():
    print('我是async2任务...')
    # await asyncio.sleep(3)
    print('我是async2任务...end')
    return "我是 "


async def main():
    # task_1 = asyncio.create_task(fun(3, "task_1"))
    # task_2 = asyncio.create_task(fun(1, "task_2"))
    # task__ = [task_1, task_2]
    task__ = [fun(3, "task_1"), fun(2, "task_2")]
    done, pending = await asyncio.wait(task__, timeout=1.5) ## 3.8以后不建议这么用
    print(done)
    print(pending)
    # print(res1)
    # res2 = await task_2
    # print(res2)


async def test1():
    # task1 = asyncio.create_task(fun(3, "t1"))
    await fun(3, "t1")
    print("777")


asyncio.run(main())
