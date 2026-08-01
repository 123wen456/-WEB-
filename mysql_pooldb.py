# 安装dbutils： pip install dbutils
# 引入数据库连接池的模块
from dbutils.pooled_db import PooledDB
import pymysql
import os

# 创建数据库连接池对象
pool = PooledDB(
    # 必填项
    # 指定数据库类
    creator=pymysql,
    # 数据库连接方式
    host = os.environ.get('DB_HOST', 'localhost'),
    user = os.environ.get('DB_USER', 'root'),
    passwd = os.environ.get('DB_PASSWORD', 'your_password'),
    db = os.environ.get('DB_NAME', 'abc'),

    # 连接池中允许最大的连接数
    maxconnections= 100,
    # 启动时创建的空连接数
    mincached= 5,
    # 连接池中最大空连接的数量
    maxcached= 10,
    # 如果没有可用连接时(超出maxconnections的值)，是否阻塞并等待
    blocking= True,

    # 可选项
    port = 3306,
    # 设置字典格式
    cursorclass = pymysql.cursors.DictCursor
)

# 创建数据库连接
conn:pymysql.Connection = pool.connection()
# 创建游标
cursor = conn.cursor()
