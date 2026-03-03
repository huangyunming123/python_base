class Animal:
    name = "zzz"
    count = 0

    def __init__(self):
        Animal.count += 1

    @staticmethod
    def showTime():
        print("show time")


if __name__ == '__main__':
    # animal = Animal()
    # animal.name = "lecc"
    # print(animal.name)
    # animal2 = Animal()
    # print(animal2.name)
    # Animal.showTime()

    # animal1 = Animal()
    # animal2 = Animal()
    # animal1.name = "zzz1"
    # animal2.name = "zzz2"
    # animal1.count += 1
    # animal2.count += 1
    # Animal.count += 1
    # Animal.name = "zas"
    # print(Animal.name)
    # print(Animal.count)
    # animal = Animal()
    # print(animal.name)
    # animal.name = "sda"
    # print(animal.name)
    print(Animal.name)
