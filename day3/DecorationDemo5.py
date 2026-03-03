import inspect


class Logging:
    level = None

    def __init__(self, level='INFO'):
        self.level = level

    def __call__(self, func):
        def wrapper(*args, **kwargs):
            print("{level}:enter function {func}()".format(level=self.level, func=func.__name__))
            func(*args, **kwargs)

        return wrapper


@Logging(level="INFO")
def say_hello(*args):
    print(args)


if __name__ == '__main__':
    # function1 = debug(say_hello)
    # function1()
    say_hello("zs", "ls")
    # say_goodBye()
