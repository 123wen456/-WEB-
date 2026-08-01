import time

import mysql_pooldb
import redis_poolcon

# 引入json
import json

conn = mysql_pooldb.conn
cursor = mysql_pooldb.cursor

redis_client = redis_poolcon.redis_client

while True:

    # 重新设置学生人数的缓存
    if redis_client.exists('stu_num'):
        redis_client.delete('stu_num')

    cursor.execute('select count(*) as num from student')
    res = cursor.fetchone()  # res {'num':14}
    # 以字符串的形式存储缓存数据
    redis_client.set('stu_num', res['num'])


    # 重新设置学生列表的缓存

    # # 删除keys中所有值
    keys = redis_client.keys('stu_info:*')
    if len(keys)>0:
        # 删除所有值和单个变量不同，前面多个*
        redis_client.delete(*keys)

    sql = 'select * from student limit 5'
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
    # 每一分钟重设一次缓存
    print('aaa')
    time.sleep(10)