class Test:
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(1)

    def __aexit__(self, exc_type, exc_val, exc_tb):
        print(2)

    def __enter__(self):
        print(3)

    def __aenter__(self):
        print(4)


with Test() as test:
    pass
