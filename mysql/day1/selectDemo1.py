import pymysql

'''
fetone 后数据会往后移  应该就是游标的意思了

'''


def db_connect():
    db = pymysql.connect(host="t3790607p9.goho.co", port=28052, user="root", password="wjt666666.", db="myDB")
    cursor = db.cursor()
    execute = cursor.execute("select * from students")
    print(execute)
    # fetchall = cursor.fetchall()
    # print(fetchall)
    # fetchone = cursor.fetchone()
    # fetchone1 = cursor.fetchone()
    # print(f"result = {fetchone}")
    # print(f"result = {fetchone1}")
    fetchmany = cursor.fetchmany(12)
    print(f"result = {fetchmany}")
    db.close()


if __name__ == '__main__':
    db_connect()
