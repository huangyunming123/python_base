import pymysql

'''
""""""
'''
def create_table():
    db = pymysql.connect(host="localhost", user="root", password="wjt666666.",db="myDB")


    cursor = db.cursor()


    sql = """create table employee (            
            first_name varchar(20) not null,            
            last_name varchar(20),            
            age int,            
            sex varchar(1),            
            income float,            
            create_time datetime
            );"""
    try:
        cursor.execute(sql)
    except Exception as e:
        print(e)
    finally:
        db.close()


if __name__ == '__main__':
    create_table()