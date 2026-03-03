import inspect


def Logging(level):
    def debug(func):
        def proxy(*args, **kwargs):
            print("please ", args[0], " say hello ")
            return func()
        return proxy
    return debug


@Logging(level="INFO")
def say_hello(*args, **kwargs):
    print("hello!")


if __name__ == '__main__':
    # function1 = debug(say_hello)
    # function1()
    say_hello("zs", "ls", name="ww")
    # say_goodBye()
