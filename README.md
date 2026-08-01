# 分布式系统课程项目

基于 Python Flask + MySQL + Redis 构建的分布式 Web 应用，涵盖数据库连接池、Redis 缓存、WebSocket 实时通信、TCP Socket 编程、Nginx 负载均衡等内容。

## 技术栈

| 分类 | 技术 |
|------|------|
| Web框架 | Flask |
| 数据库 | MySQL + DBUtils 连接池 + PyMySQL |
| 缓存 | Redis (单机 + 连接池) |
| 实时通信 | WebSocket (websockets 库) |
| 底层通信 | TCP Socket |
| 负载均衡 | Nginx 反向代理 |
| 进程管理 | Supervisor |
| WSGI服务器 | Waitress |

## 项目结构

```
├── app.py                    # Flask 主应用（Redis缓存+Session登录）
├── mysql_dbcon.py            # MySQL 单连接方式
├── mysql_pooldb.py           # MySQL 连接池方式（DBUtils）
├── redis_dbcon.py            # Redis 单连接方式
├── redis_poolcon.py          # Redis 连接池方式
├── checkfunc.py              # 登录验证模块
├── wsgi.py                   # WSGI入口
├── waitress_start.py         # Waitress 生产服务器启动
├── socket_server.py          # TCP Socket 服务端
├── socket_client.py          # TCP Socket 客户端
├── websocket_server.py       # WebSocket 服务端
├── websocket_client.py       # WebSocket 客户端
├── gevent_demo.py            # Gevent 协程示例
├── http_server.py            # HTTP 服务端示例
├── templates/                # Flask 模板（index/about/chatroom等）
├── static/                   # 静态文件（CSS/图片）
├── supervisor/               # Supervisor 进程管理配置
└── 前九节课/                 # Python 基础课程笔记
```

## 快速启动

```bash
# 1. 设置环境变量
export DB_HOST=localhost
export DB_USER=root
export DB_PASSWORD=your_password
export DB_NAME=abc
export SECRET_KEY=your-secret-key

# 2. 安装依赖
pip install flask pymysql dbutils redis websockets gevent waitress

# 3. 启动应用
python app.py
```

## 核心功能

- **数据库连接池**：DBUtils 管理 MySQL 连接，防止连接数爆炸
- **Redis 缓存策略**：读数据先查 Redis → 未命中查 MySQL → 回写 Redis
- **Session 登录**：Flask Session 实现用户认证，login_out 主动清除
- **WebSocket 聊天室**：基于 `websockets` 库实现多客户端实时通信
- **TCP Socket**：自定义 socket 通信，支持数据传输与服务端响应
- **Nginx 负载均衡**：配合 Waitress 多进程实现请求分发
- **Supervisor 进程守护**：自动重启崩溃的服务，统一管理多个进程
