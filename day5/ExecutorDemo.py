import time
from concurrent.futures._base import as_completed, wait
from concurrent.futures.thread import ThreadPoolExecutor


def getHtml(time_attr):
    time.sleep(time_attr)
    print(f"get page {time_attr} success ")
    return time_attr


executor = ThreadPoolExecutor(max_workers=2)
"""
# 通过submit提交需要执行的函数到线程池中，并且submit是立即返回对象不会堵塞
submit1 = executor.submit(getHtml, 1)
submit2 = executor.submit(getHtml, 3)

print("submit1是否完成", submit1.done())
# 运行中的任务无法取消
print("submit2任务取消", submit2.cancel())
print("submit2是否完成", submit2.done())
print("submit1 返回结果", submit1.result())
print("submit2 返回结果", submit2.result())
"""
time_attr_list = [1, 2, 1, 1]
all_task = [executor.submit(getHtml, time_attr) for time_attr in time_attr_list]
print(type(all_task))
# as_completed 先返回执行完成的任务
for future in as_completed(all_task):
    data = future.result()
    print(f"get page {data}")

## 精简写法 result 阻塞
# for data in executor.map(getHtml, time_attr_list):
#     print(f"data:{data}")


# ======================

# list_ = [executor.submit(getHtml, time_arr) for time_arr in time_attr_list]
# # 等待执行完成后 主线程才继续执行
# wait(list_)
#
# print('主线程执行')