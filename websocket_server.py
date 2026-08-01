# 引入异步模块
import asyncio
# 引入websocket模板，需要安装：pip install websockets
import websockets
'''
python 实现websocket应用的主要原理依赖的异步，在定义函数时，可以调用asynic构成异步编程的核心语法。
await是用来实现异步等待的关键字，在执行一些函数或是对象时，通过await可以实现异步任务。
'''

# 用协程定义函数,通过async可以让函数实现类似gevent的效果
async def echo(websocket):
    print('用户端已连接')
    # 通过测试来验证传入websocket对象是否有效
    try:
        async for message in websocket:
            print(f'接收值为：{message}')

            # 可以通过message的值，做相应操作，比如查询、添加等操作。

            response = f'Echo:{message}'
            await websocket.send(response)
    except:
        print('客户端连接失败')

# 定义主函数
async def main():
    async with websockets.serve(echo,host='192.168.12.124',port=8888):
        print('服务端连接地址：ws://192.168.12.124:8888')
        await asyncio.Future() # 通过asyncio来执行websockets服务，Future()表示永久执行

if __name__=='__main__':
    # 通过asyncio来执行main()这个函数
    asyncio.run(main())