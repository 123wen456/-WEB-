import gevent
import time

# 引入一个gevent的补丁，猴子补丁，可以实现任务列表的并发功能
from gevent import monkey

# 启用猴子补丁，实现列表的并发效果。
monkey.patch_all()

# 创建测试函数
def work(msg):

    for i in range(10):
        print(i,msg)
        time.sleep(1)


# 获取开始时间
start_time = time.time()

# 创建任务队列
w1 = gevent.spawn( work,'我是一号，请等待我1秒' )
w2 = gevent.spawn( work,'我是二号，请等待我1秒' )
w3 = gevent.spawn( work,'我是三号，请等待我1秒' )

# 启动并等待任务完成
gevent.joinall( [w1,w2,w3] )

# 获取执行完成之后的时间
end_time = time.time()

print(end_time - start_time)