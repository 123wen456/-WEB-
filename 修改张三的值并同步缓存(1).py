import mysql_pooldb
import redis_poolcon

conn = mysql_pooldb.conn
cursor = mysql_pooldb.cursor

redis_client = redis_poolcon.redis_client

info = input('请输入张三的姓名和性别，用空格隔开:')
info = info.split(' ')
print(info)
cursor.execute("update student set stu_name=%s,sex=%s where id=1",(info[0],info[1]))
if cursor.rowcount>0:
    cursor.execute("select * from student where id=1")
    result = cursor.fetchone()
    # 将读取结果存到redis哈希变量中
    redis_client.hset('张三', mapping=result)
    print('成功')
else:
    print('失败')
    conn.rollback()

conn.commit()