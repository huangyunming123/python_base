import inspect


class Logging:
    func = None

    def __init__(self, func):
        self.func = func

    # def __call__(self, *args, **kwargs):
    #     return self.func(*args, **kwargs)


#
# @Logging
def say_hello(*args, **kwargs):
    print(args)
    print(kwargs)
    print("hello!")


if __name__ == '__main__':
    # function1 = debug(say_hello)
    # function1()
    # say_hello("zs", "ls", name="ww")
    # say_goodBye()
    logging = Logging(say_hello)
    l = Logging(None)
    print(l.func)
    print(logging.func)

