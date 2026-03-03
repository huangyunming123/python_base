import asyncio
import time


async def others():
    print("start")
    res = await asyncio.sleep(2)
    print("end")
    return res


async def func():
    range_ = [asyncio.create_task(others()) for i in range(2)]
    done, pending = await asyncio.wait(range_)
    print(done)
    print(pending)



# asyncio.run(func())

aaa = 'z1zzlecczzz'
bbb = aaa.strip('z')
print(aaa)
print(bbb)