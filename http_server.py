from flask import Flask
import json
import mysql_pooldb
import redis_poolcon

cursor = mysql_pooldb.cursor
redis_client = redis_poolcon.redis_client

app = Flask(__name__)


@app.route('/')
def home():
    keys = redis_client.keys('stu_info:*')

    # # 删除keys中所有值
    # keys = redis_client.keys('stu_info:*')
    # if len(keys)>0:
    #     # 删除所有值和单个变量不同，前面多个*
    #     redis_client.delete(*keys)

    # 判断 keys的长度=0，表示没有数据，需要从数据库获取
    if len(keys) == 0:
        sql = 'select * from student limit 7'
        cursor.execute(sql)
        result = cursor.fetchall()

        for row in result:
            # 定义redis变量名，作为列表的主键
            key = f'stu_info:{row['id']}'  # key值变为：stu_info:1...5
            # 定义redis的value值
            # 将row的值作为value的值，需要将row传转成json格式
            value = json.dumps(row)
            # 将每条数据逐行以string类型的变量存入redis
            redis_client.set(key, value)
            keys = redis_client.keys('stu_info:*')
        print('从数据库获取')
    else:
        print('从缓存中获取')

    # 从redis中逐行读取数据
    # 定义一个空列表，用来存储缓中的每行数据
    stu_list = []

    for key_i in keys:
        value = redis_client.get(key_i)  # redis_client.get('stu_info:1')
        # 将value的值从json格式转回原来字典类型
        value = json.loads(value)
        stu_list.append(value)

    return json.dumps(stu_list)

if __name__ == '__main__':
    app.run(
        port=8001
    )