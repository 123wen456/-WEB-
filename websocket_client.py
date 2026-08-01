import asyncio
import websockets

async def send_message():

    # 定义连接地址
    # 此地址可以直接应用在网页中，让网页具备实时通信的功能。
    url = 'ws://192.168.12.124:8888'

    try:
        async with websockets.connect(url) as websocket:
            print('已连接服务器')

            while True:

                # 让用户输入发送一个消息
                message = input("请输入消息：")

                # 将消息发送给服务端
                await websocket.send(message)

                # 接收返回值
                response = await websocket.recv()

                print(f'服务端：{response}')
    except Exception as e:
        print(f'发送失败,错误信息：{e}')


if __name__ =="__main__":
    asyncio.run(send_message())