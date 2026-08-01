'''
flask 是Python当前最流行的两人WEB框架之一
flask是第三方库，用之前需要手动安装
安装 ： pip install flask

WEB应用：
1、将一个项目应用发布到服务器上，然后通过http来进行访问
2、通过http协议可以实现客户端与终端的数据交互

TCP和HTTP的区别：
1、http是通用的
2、TCP通信协议基于双工通信（电话，要一直连接，除非一方主动关，成本高。单工：对讲机）
（所以如果不需要保持通信的实时准确性不用TCP，成本太大了）
3、http属于一次性半单工通信。只能客户端主动向服务器请求数据，省资源，访问完就关、
https://baidu.com

路由：
WEB应用：项目（文件夹）里面有多个程序（文件），发布在服务器上，通过..... .com（网址）访问
所以一个网址访问不现实，--->谁是首页
不同的地址是路由
WEB应用：将项目通过WEB服务进行发布，因为URL一次只能访问一个应用（文件）
        WEB项目需要指定首页，如果访问其他页面，需要通过更改URL地址
路由：
1、可以表示实际地址：URL的实际地址：xxx.com xxx.com/abc/1.jpg
2、可以用来虚拟地址：abc/1.jpg   xxx.com/aaa/1.jpg   aaa/1.jpg映射到abc/1.jpg
  把实际隐藏起来
'''
# 如果要接收get传值，需要引request
# 路由跳转 redirect 和url_for
from flask import Flask,request,redirect,url_for
# 创建框架
app = Flask(__name__)

# 设置首页的路由
@app.route('/')
def hello_world():
    # 将信息输出到网页上而不是控制台（print)
    return '<span style="color:blue;font-size:24px">这是首页</span>'

# 多路由设置
# 路由地址与你实际地址没有关系
@app.route('/news')
def new_info():
    with open('./demo.txt','r',encoding='UTF-8') as f:
        return f.read()

# 路由传值
# 类型：get post
# get传值：通过在URL的尾部添加？参数名=参数值&参数名=参数值
# 常规传值：https://127.0.0.1:5000/user?name=tom
@app.route('/user')
def user():
    # 获取get值传
    name = request.args.get('name')
    return name

# 伪静态传值方式
'''
常规传值：https://127.0.0.1:5000/user?name=tom
伪静态传值：https://127.0.0.1:5000/user/tom
伪静态 只需要传值就好了
'''
@app.route('/user2/<name>/<age>')
def user2(name,age):
    return f'name:{name},age:{age}'

# post传值
# 路由跳转
# @app.route('/goto')
# def go_demo():
#     return redirect('/news')
# url_for(函数名）
@app.route('/goto')
def go_demo():
    wd = request.args.get('name')
    if wd is not None:
        return redirect(f'https://baidu.com/s?wd={wd}')
    else:
        return redirect(url_for('new_info'))
# 独立运行时
if __name__=="__main__":
    app.run()
