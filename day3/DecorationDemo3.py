import inspect


def debug(func):
    def proxy(*args, **kwargs):
        # print(type(args))
        print("please ", args[0], " say hello ")
        func()

    return proxy


@debug
def say_hello(*args, **kwargs):
    # print(type(args))
    # print(type(kwargs))
    # print(args[1])
    # print(kwargs["name"])
    print("hello!")


@debug
def say_goodBye():
    print("good bye!")


if __name__ == '__main__':
    # function1 = debug(say_hello)
    # function1()
    say_hello("zs", "ls", name="ww")
    # say_goodBye()
