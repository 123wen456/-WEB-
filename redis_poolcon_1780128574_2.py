'''
我们用的是redis 5.0.14.1
安装redis库的时候，需要指定版本，否则会安装到6.0，产生不兼容，
安装命令：pip install redis==5


redis获取的值都是二进制格式的，所以输出值前会有以b
'''
import redis

# 引入json
import json

# 创建一个数据库连接池
pool = redis.ConnectionPool(
    host = '127.0.0.1',
    port = 6379
)

import mysql_pooldb

cursor = mysql_pooldb.cursor

# 创建连接
redis_client = redis.Redis(connection_pool=pool)

if __name__=='__main__':
    # 字符串类型实例
    # 定义列表变量
    # redis_client.set('username','zhangsan')
    #
    # # 获取字符串变量
    # username = redis_client.get('username')
    # 如果想以正常格式（非二进制格式）输出的话，需要用decode('utf-8')进行转码
    # print(username.decode('utf-8'))

    # 过期时间
    # redis_client.expire('变量名',时间【秒】)
    # redis_client.expire('username',2)
    # time.sleep(3)
    # print(redis_client.get('username'))

    # 哈希类型实例（字典类型）
    # 定义哈希变量
    # redis_client.hset('hash_key',mapping={'姓名':'张三','性别':'男','年龄':18})
    # 获取哈希变量

    # user = redis_client.hget('hash_key','姓名')
    # 如果想以正常格式（非二进制格式）输出的话，需要用decode('utf-8')进行转码
    # print(user.decode('utf-8'))

    # 删除缓存值
    # redis_client.delete('张三')

    # 在读mysql数据库数据之前，要先验证缓存中是否有值
    # stu_name = redis_client.hget('张三', 'stu_name')
    #
    # # 如果缓存中没有值，则从数据库中获取
    # if stu_name is None:
    #
    #     # 从mysql数据库读取数据，添加到缓存中
    #     # 一般习惯用哈希类型存储
    #     cursor.execute("select * from student where id=1 ")
    #     # 哈希类型一次只能存储mysql中一行数据
    #     result = cursor.fetchone()
    #     # 将读取结果存到redis哈希变量中
    #     redis_client.hset('张三',mapping=result)
    #
    #     # 重新赋值
    #     stu_name = redis_client.hget('张三', 'stu_name')
    #     print('从数据库取值')
    # else:
    #     print('从缓存中取值')
    # 无论上面结果如何，都输出要打印值
    # print(stu_name.decode('utf-8'))
    # print(redis_client.hget('张三', 'sex').decode('utf-8'))
    # print(redis_client.hget('张三', 'age').decode('utf-8'))

    # # ==========================================================
    # # 获取哈希变量中的所有值
    # zhangsan = redis_client.hgetall('张三') # 此时取出的字典类型的值都是二进制类型，需要转换
    # print(zhangsan)
    # # 用字典推导式对数据进行转
    # zhangsan = { k.decode('utf-8') : v.decode('utf-8')  for k,v in zhangsan.items()  }
    # print(zhangsan)
    # # ==========================================================

    # # ==========================================================
    # # 从数据库取一个值 ：count()  sum(),用string类型
    # cursor.execute('select count(*) as num from student')
    # res = cursor.fetchone()  # res {'num':14}
    # # 以字符串的形式存储缓存数据
    # redis_client.set('stu_num', res['num'])
    # stu_num = redis_client.get('stu_num')
    # # ==========================================================
    # # 如果从数据库取一组值，用哈希类型
    # cursor.execute("select * from student where id=1 ")
    # # 哈希类型一次只能存储mysql中一行数据
    # result = cursor.fetchone()
    # # 将读取结果存到redis哈希变量中
    # redis_client.hset('张三', mapping=result)
    # # 重新赋值
    # stu_name = redis_client.hget('张三', 'stu_name')
    # # ==========================================================

    # ***redis如何存储mysql里面的fetchall()多条数据*****=============
    cursor.execute("select * from student limit 5")
    res = cursor.fetchall()
    print(res)

    # 通过循环将读取数据逐条存入redis缓存中
    for row in res:
        # 定义redis变量名，作为列表的主键
        key = f'stu_info:{row['id']}' # key值变为：stu_info:1...5

        # 定义redis的value值
        # 将row的值作为value的值，需要将row传转成json格式
        # {'id': 1, 'stu_name': '张一二', 'sex': '女', 'age': 18, 'is_del': 0}
        value = json.dumps(row)

        # 将每条数据逐行以string类型的变量存入redis
        redis_client.set(key,value)

    # 循环结束之后，缓存新增的变格式
    # stu_info:1 ='{xxxxxxx}'
    # stu_info:2 ='{xxxxxxx}'
    # stu_info:3 ='{xxxxxxx}'
    # stu_info:4 ='{xxxxxxx}'
    # stu_info:5 ='{xxxxxxx}'

    # ***如何从redis里读取多条数据*****==================================

    # 从redis中逐行读取数据
    # 1、获取存入的缓存列队名,取列表格式：redis_client.keys('变量名前辍:*')
    keys = redis_client.keys('stu_info:*')
    stu_list = []

    for key_i in keys:
        value = redis_client.get(key_i) # redis_client.get('stu_info:1')
        # 将value的值从json格式转回原来字典类型
        value = json.loads(value)

        # print('key',key_i,'value',value)

        stu_list.append(value)

    print(stu_list)
    # ***redis如何存储mysql里面的fetchall()多条数据*****=============