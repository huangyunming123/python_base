import inspect


def debug():
    stack_ = inspect.stack()
    print(stack_[1][3])



def say_hello():
    debug()
    print("hello!")


def say_goodBye():
    debug()
    print("good bye!")


if __name__ == '__main__':
    # say_hello()
    # say_goodBye()
    print(type(say_hello))
