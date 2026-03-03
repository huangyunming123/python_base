
def openFile():
    t = open("/Users/pengpei/Downloads/result.txt", "r")
    readline = t.read()
    print(readline)
    t.close()

def writeFile():
    t = open("/Users/pengpei/Downloads/result.txt", "a")
    t.write("\nzzzlecc")
    t.close()


writeFile()
openFile()