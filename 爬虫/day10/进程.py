from multiprocessing.context import Process

# args = (,)一个参数也得加个, 号
# process = Process(target='', args=(,))
# process.daemon=True
'''
守护进程 可以防止子进程卡死

计数器  可以让主进程 立即释放  线程也支持
'''