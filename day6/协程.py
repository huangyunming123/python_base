import asyncio


async def fun():
    print("zzzlecc")
    await asyncio.sleep(1)
    print("end~")


# loop = asyncio.get_event_loop()
# loop.run_until_complete(fun())

# arr = [fun()]
# loop = asyncio.get_event_loop()
# loop.run_until_complete(asyncio.wait(arr))

async def main():
    arr = [asyncio.create_task(fun())]
    res = await asyncio.wait(arr)
    print(res)
asyncio.run(main())

# loop = asyncio.get_event_loop()
# fun_ = [loop.create_task(fun())]
# loop.run_until_complete(asyncio.wait(fun_))

# async def main():
#     arr = [fun()]
#     await asyncio.wait(arr)


# 老方法不推荐
# loop = asyncio.get_event_loop()
# loop.run_until_complete(main())
# asyncio.run(main())
