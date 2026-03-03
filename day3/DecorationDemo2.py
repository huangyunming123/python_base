import inspect


def debug(func):
    def proxy(*args, **kwargs):
        stack_ = inspect.stack()
        print(stack_[1][3])
        print(args[0], kwargs["name"])
        return func()

    return proxy


def say_hello():
    print("hello!")
    return 2


def say_goodBye():
    print("good bye!")


if __name__ == '__main__':
    function1 = debug(say_hello)
    function_ = function1(1, name="zs")
    print(function_)
