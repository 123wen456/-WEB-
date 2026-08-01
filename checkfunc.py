import mysql_pooldb
import pymysql.cursors
# 引入日志
import logging
import logging.config

# 引入request
from flask import request

# 配置日志文件
logging.config.fileConfig('logging.conf')
# 创建日志对象
logger = logging.getLogger('applog')

conn = mysql_pooldb.conn
cursor = mysql_pooldb.cursor

# 定义一个事务校验函数
# 用来验证数据库操作是否正确
# 如果有错误会记录日志和客户羰的IP地址
def DBCatchError(func):
    def wrapper(*args,**kwargs):
        try:
            print('这是检测过程')
            # 强制执行事务
            conn.begin()
            print('开始执行登录验证')
            res = func(*args,**kwargs)
            return res
        except pymysql.MySQLError as e:
            # 将报错信息存入日期
            logger.debug(e)
            # 记录客户IP地址
            client_ip = request.remote_addr
            logger.debug(f'{client_ip} 传入了')

            # 撤消之前的操作
            if conn:
                conn.rollback()

            return False
        finally:
            # 当函数运行完成之后
            conn.commit()

            # if cursor:
            #     cursor.close()
            #
            # if conn:
            #     conn.close()

    return wrapper


# 检测用户登录
@DBCatchError
def checkUserLogin(username,pwd):
    cursor.execute('select * from student where s_name=%s and s_age=%s', (username, pwd))
    result = cursor.fetchone()

    '''
    缓存：就是一种记录一些临时数据的文件或是数据库。
    用途：存储临时数据，降低数据库服务器的压力；记录一些临时信息，便于用记操作。
    
    缓存的分类：
    1、即时缓存：session，当应用运行时生效，关闭之后就失效了。
    2、本地缓存：cookie，将临时数据存放到客户端，可以设置过期时间。
    3、服务器缓存：redis(非关系型数据库)，将临时数据库存到服务器，供客户端进行调用。 
    '''

    if result is None:
        return False
    else:
        return True

# 验证用户密码是否没改，如果改了则登录不生效
@DBCatchError
def checkUserCan(user,pwd):
    cursor.execute('select * from student where s_name=%s ', (user))
    result = cursor.fetchone()
    # 通过查询用户名，获取用户的密码值
    if str(result['s_age']) == str(pwd):
        return True
    else:
        return False
