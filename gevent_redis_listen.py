import mysql_pooldb
import redis_poolcon
# 引入json
import json

import gevent
from gevent import monkey
monkey.patch_all()


conn = mysql_pooldb.conn
cursor = mysql_pooldb.cursor

redis_client = redis_poolcon.redis_client

def listen_stu_num():
    while True:
        # 重新设置学生人数的缓存
        if redis_client.exists('stu_num'):
            redis_client.delete('stu_num')

        cursor.execute('select count(*) as num from student')
        res = cursor.fetchone()  # res {'num':14}
        # 以字符串的形式存储缓存数据
        redis_client.set('stu_num', res['num'])

        print( '学生数量更新完成', redis_client.get('stu_num') )

        # 用gevent的时间监控
        gevent.sleep(10)

def listen_stu_list():
    while True:
        # 重新设置学生列表的缓存
        # # 删除keys中所有值
        keys = redis_client.keys('stu_info:*')
        if len(keys) > 0:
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

        print('学生列表缓存更新完成')
        # 用gevent的时间监控
        gevent.sleep(10)


# 创建监听任务
work_stu_name = gevent.spawn(listen_stu_num)
work_stu_list = gevent.spawn(listen_stu_list())

# 启动并等待协程任务
gevent.joinall(  [work_stu_name,work_stu_list] )