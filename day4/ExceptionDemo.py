def test():
    try:
        a = 1 / 0
    except Exception as e:
        print("出异常了")
        print(e)
    else:
        print("无异常")
    finally:
        print("执行完成")


test()
