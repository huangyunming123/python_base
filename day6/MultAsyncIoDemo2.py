import asyncio
import time


async def others1():
    print("start")
    res = await asyncio.sleep(4)
    print("end")
    return "res1"


async def others2():
    print("start")
    res = await asyncio.sleep(2)
    print("end")
    return "res2"


async def others3():
    print("start")
    res = await asyncio.sleep(3)
    print("end")
    return "res3"


async def func1():
    range_ = [others1(), others2(), others3()]
    # 设置超时时间 超时的就不管了  done 表示已完成  pending 表示超时 还未完成的
    done, pending = await asyncio.wait(range_, timeout=4)
    print(done)
    print(pending)


async def func2():
    range_ = [others1(), others2(), others3()]
    #全部执行完才返回
    gather = await asyncio.gather(*range_)
    print(gather)


asyncio.run(func2())
