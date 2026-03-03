from datetime import datetime

import pymysql


def insert():
    db = pymysql.connect(host="localhost", user="root", password="wjt666666.", db="myDB")
    cursor = db.cursor()
    sql = "insert into employee(first_name,last_name,age,sex,income,create_time)values" \
          "('%s','%s','%d','%s','%d','%s')" % ('小', '王', 22, '男', 30000, datetime.now())

    try:
        cursor.execute(sql)
        db.commit()
        print("插入成功")
    except Exception as e:
        db.rollback()
        print(f"插入失败回滚，原因是{e}")
    finally:
        db.close()


if __name__ == '__main__':
    insert()
