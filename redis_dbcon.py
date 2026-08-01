'''
我们用的是redis 5.0.14.1
安装redis库的时候，需要指定版本，否则会安装到6.0，产生不兼容，
安装命令：pip install redis==5


redis获取的值都是二进制格式的，所以输出值前会有以b
'''
import redis

# 创建连接
redis_client = redis.StrictRedis(
    # 必填项
    host='127.0.0.1',
    port=6379,
    db=0
)

if __name__=='__main__':
    redis_client.set('username','zhangsan')

    username = redis_client.get('username')
    print(username)