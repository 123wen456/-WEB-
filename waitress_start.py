
import gevent.monkey
gevent.monkey.patch_all()

from waitress import serve
# 从app.py 引用app对象。
from app import app

if __name__ == '__main__':
    # 使用gevent worker进行异步处理
    # threads: 线程数，通常设置为CPU核心数 * 2 + 1
    # connection_limit: 最大连接数
    serve(
        # 要启动的对象
        app,
        host='localhost',
        port=8000,
        threads=4,
        channel_timeout=30,
        cleanup_interval=30,
        _quiet=True
    )

