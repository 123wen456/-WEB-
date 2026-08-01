import socket

sk = socket.socket()

ip_port = ('127.0.0.1',8888)

sk.bind(ip_port)

sk.listen(10)

while True:

    print('正在等待接收数据......')
    msg = '接收成功'
    conn,adresss = sk.accept()
    conn.send(msg.encode('utf-8'))
    while True:
        data = conn.recv(1024)
        print('客户端：', data.decode('utf-8'))

        if data == 'exit':
            break

        conn.send('你说的是:'.encode('utf-8') + data)
