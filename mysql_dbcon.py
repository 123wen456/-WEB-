# 引入数据库模块 pymysql
import pymysql
import os
# 引用下面的模块，方便设置cursorclass
# import pymysql.cursors

# 创建数据库链接
conn = pymysql.connect(
    # 必填项
    host=os.environ.get('DB_HOST', 'localhost'),
    user=os.environ.get('DB_USER', 'root'),
    password=os.environ.get('DB_PASSWORD', 'your_password'),
    # 指定要连接数据
    database=os.environ.get('DB_NAME', 'abc'),

    # 非必填写
    port=3306,
    # autocommit 这项不建议设置成自动，默认是手动
    # autocommit=False,
    # 设置游标数据集格式为字典类型
    cursorclass=pymysql.cursors.DictCursor
)

# 切换数据库
# conn.select_db('test')

# 创建游标，是用来操作数据库
# 游标默认获取的数据集是元组格式
# 需要将默认改成字典类型
# cursor执行操作默认是手动提交，所以在执行操作后，需要手动提交数据
cursor = conn.cursor()

if __name__=="__main__":
    pass
    # 执行SQL语句
    # cursor.execute('select * from student where is_del=0')
    #
    # 条件查询
    # username = 'admin'
    # pwd = '123'
    # 下面语句极为危险建方用
    # sqlStr = f'select * from student where id={userid}'
    # 注入式写法
    # sql = 'select * from student where user="admin" and password=" 123 " or 1<2 or a="  " '
    # 如果用户输入：123 " or 1<2 or a=" 则绕登录验证
    # 以下写法具备防SQL注入的推荐写法
    # sqlStr = f'select * from student where user = %s and password = %s'
    # cursor.execute(sqlStr,(username,pwd))
    #
    # # 插入
    # sql = 'insert into student(stu_name,sex)values("张三","男")'
    # cursor.execute(sql)
    # # 手动提交
    # conn.commit()
    #
    # 修改和删除
    # sql = 'update student set stu_name ="张一二" where id= 1 '
    # 删除语句在项目开发中基本或是很少使用。
    # sql = 'delete from student where id in (6,7,8)'
    # sql = 'update student set is_del =1 where id in(6,7,8) '
    # cursor.execute(sql)
    # conn.commit()
    #
    # 接收返回值
    # result = cursor.fetchall() # 获取所有结果
    # cursor.fetchone() # 从结果集取第一条
    # cursor.fetchmany(size=int)
    # for i in result:
    #     print(i['id'])
    #
    # 批量执行
    # 1、通过循环执行
    # for i in range(10):
    #     sql = 'insert into student(stu_name,sex)values("张三","男")'
    #     cursor.execute(sql)
    # conn.commit()
    # 2、通过cursor.executemany(sql语句,数据集)
    # 定义一个列表
    # data = []
    # for i in range(10000):
    #     data.append( ('张三','男') )
    # sql = 'insert into student(stu_name,sex)values(%s,%s)'
    # cursor.executemany(sql,data)
    # 等同于：
    # insert into student (stu_name,sex)VALUES('张三','男')，
    # ('张三','男')，
    # ('张三','男')，
    # ('张三','男')，
    # ('张三','男')
    #
    # 分批处理
    # size = 100
    # for i in range(0,len(data),size):
    #     # 通过切片法来取数据
    #     # i=0 stepdata = data[0:100] 0-99
    #     # i=100 stepdata = data[100:200] 100-199
    #     stepdata = data[i:size+i]
    #     sql = 'insert into student(stu_name,sex)values(%s,%s)'
    #     cursor.executemany(sql, stepdata)
    #     conn.commit()