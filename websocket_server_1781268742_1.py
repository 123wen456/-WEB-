# 引入异步模块
import asyncio
# 引入websocket模板，需要安装：pip install websockets
import websockets
'''
python 实现websocket应用的主要原理依赖的异步，在定义函数时，可以调用asynic构成异步编程的核心语法。
await是用来实现异步等待的关键字，在执行一些函数或是对象时，通过await可以实现异步任务。
'''
# 引用数据库
import mysql_pooldb
# 引入正则表式
import re
cursor = mysql_pooldb.cursor

# 用协程定义函数,通过async可以让函数实现类似gevent的效果
async def echo(websocket):
    print('用户端已连接')
    # 通过测试来验证传入websocket对象是否有效
    try:
        async for message in websocket:
            print(f'接收值为：{message}')
            # 可以通过message的值，做相应操作，比如查询、添加等操作。
            #===================================================

            # 定义一个返回给客户端的值
            user_rev = ''
            # 定制匹配规则：
            # (.*?)在吗？ 表示如果能匹配上“XXX在吗？”,取(.*?)里值，相当于把XXX取出来
            info_check = '(.*?)在吗'
            # 将规则转成RE支持格式
            re_txt = re.compile(info_check)
            # 应用RE对指定的数据进行信息匹配
            username = re_txt.findall(message)
            print(message)
            print(username)
            if len(username) > 0:
                username = username[0]


                sql = f"select * from student where s_name = '{username}' "
                cursor.execute(sql)
                res = cursor.fetchone()
                if res is not None:
                    user_rev = res['s_name']+'在家，你有什么事吗？'
                else:
                    user_rev ='你所找的人不存在'
            else:
                info_check = '.*?有.*?钱|.*?借.*?'
                # 将规则转成RE支持格式
                re_txt = re.compile(info_check)
                # 应用RE对指定的数据进行信息匹配
                username = re_txt.findall(message)

                if len(username) > 0:
                    user_rev = '您所拨打电话已关机'
                else:
                    user_rev = 'ok'

            # ===========================================================

            response = f'{user_rev}'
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