# 创建两个固定名称的文件：templates static
# 引入render_template
# 引入session库
# 引入跳转库
import time
import os
import urllib.request

from flask import Flask,render_template,request,session,redirect
# 引入自定义的文件
import mysql_pooldb
# 引入自定义的检测模块
import checkfunc
# 引入redis
import redis_poolcon

# 引入json
import json

# 创建游标对象
cursor = mysql_pooldb.cursor

# 创建缓存对象
redis_client = redis_poolcon.redis_client

app = Flask(
    __name__,
    # 相当于把static指到templates文件夹
    static_url_path='/'
)

# 设置session加密设置，从环境变量读取
app.secret_key = os.environ.get('SECRET_KEY', 'your-secret-key')


# 设置公共变量
school_name = '指针科技学院'

@app.route('/')
def home():
    # 单传值入
    # render_template('index.html'[,变量名=传值,变量名=传值])

    # 如何清除缓存
    # redis_client.delete('stu_name')
    # 先判断缓存中的值是否存，然后再删除
    # exists()是验证string类型变量是否存在
    # if redis_client.exists('stu_num'):
    #     redis_client.delete('stu_num')

    # 获取学校人数
    stu_num = redis_client.get('stu_num')

    # 如果缓存数据不存在，则从MYSQL数据库获取
    if stu_num is None:

        cursor.execute('select count(*) as num from student')
        res = cursor.fetchone() # res {'num':14}
        # 以字符串的形式存储缓存数据
        redis_client.set('stu_num',res['num'])
        stu_num = redis_client.get('stu_num')
        print('从数据库获取')
    else:
        print('从缓中获取')

    # 将缓存值进格式转换，防止中文出现乱码，也便于显示
    stu_num = stu_num.decode('utf-8')

    return render_template(
        'index.html',
        school_name = school_name,
        stu_num = int(stu_num)*100
    )

@app.route('/about')
def about():
    # print(checkfunc.checkUserCan(session.get('user'),session.get('pwd')))
    # 判断是否登录
    if session.get('user') is not None:
        # 判断用户的密码是否被修改过，如果没被修改则可以正常登录。
        if checkfunc.checkUserCan(session.get('user'),session.get('pwd')) == False:
            session.clear()
            return render_template('user.html')
    else:
        return render_template('user.html')

    # 从缓存中读取数据=====================================================


    # # 删除keys中所有值
    # keys = redis_client.keys('stu_info:*')
    # if len(keys)>0:
    #     # 删除所有值和单个变量不同，前面多个*
    #     redis_client.delete(*keys)
    # 获取存入的缓存列队名,取列表格式：redis_client.keys('变量名前辍:*')
    keys = redis_client.keys('stu_info:*')

    # 判断 keys的长度=0，表示没有数据，需要从数据库获取
    if len(keys)==0:
        sql = 'select * from student limit 5'
        cursor.execute(sql)
        result = cursor.fetchall()

        for row in result:
            # 定义redis变量名，作为列表的主键
            key = f'stu_info:{row['id']}'  # key值变为：stu_info:1...5
            # 定义redis的value值
            # 将row的值作为value的值，需要将row传转成json格式
            value = json.dumps(row)
            # 将每条数据逐行以string类型的变量存入redis
            redis_client.set(key, value)
            keys = redis_client.keys('stu_info:*')
        print('从数据库获取')
    else:
        print('从缓存中获取')

    # 从redis中逐行读取数据
    # 定义一个空列表，用来存储缓中的每行数据
    stu_list = []

    for key_i in keys:
        value = redis_client.get(key_i)  # redis_client.get('stu_info:1')
        # 将value的值从json格式转回原来字典类型
        value = json.loads(value)
        stu_list.append(value)


    return render_template('about.html', school_name=school_name,stu_info = stu_list)

@app.route('/login')
def login():
    # 此处的None开头字母要大写
    if session.get('user') is not None:
        # 判断用户的密码是否被修改过，如果没被修改则可以正常登录。
        if checkfunc.checkUserCan(session.get('user'),session.get('pwd')) == True:
            print('yes')
            return redirect('/about')
        else:
            print('no')
            session.clear()
            return render_template('user.html')
    else:
        return render_template('user.html')

@app.route('/login_out')
def login_out():

    # 清理session所有缓存
    session.clear()
    # 跳转到登录页
    return redirect('/login')

@app.route('/post_user',methods=['post'])
def post_user():
    username = request.form['username']
    pwd = request.form['pwd']

    # 登录验证
    result = checkfunc.checkUserLogin(username, pwd)

    if result == False:
        return '用户名密码错误'
    else:
        # 将username存入session
        session['user'] = username
        session['pwd'] = pwd

        # 获取session变量
        user = session.get('user')
        # return f'用户名：{user}   密码：{pwd}'
        # 如果登录成功，跳转到/about页面。
        return redirect('/about')

# HTTP的客户端，从服务端通过http接口获取数据
@app.route('/http_client')
def http_client():
    html_info = urllib.request.urlopen('http://127.0.0.1:5200')
    return render_template('http_client.html',stu_info = json.load(html_info))

# websocket客户端
@app.route('/chatroom')
def chatroom():
    return render_template('chatroom.html')

if __name__ == '__main__':
    app.run()