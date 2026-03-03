import asyncio


async def work():
    print(1)
    await asyncio.sleep(1)
    print(2)
    return 123


# task任务与future任务需要 await 才能获得返回值
async def main():
    res = await asyncio.ensure_future(work())
    print(res)


asyncio.run(main())
