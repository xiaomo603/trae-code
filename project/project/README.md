# 前后端分离项目示例

这是一个用于教学演示的前后端分离最小可运行项目，面向大学生 AI 编程/vibe coding 小白。

## 技术栈

- 前端：Vue 3 + Vite（JavaScript）
- 前端请求库：axios
- 后端：Python FastAPI + uvicorn
- 数据库：SQLite + SQLAlchemy ORM
- 密码加密：bcrypt
- CORS 处理：已配置

## 项目结构

```
project/
  frontend/         # 前端项目
  backend/          # 后端项目
  README.md         # 项目说明
```

## 后端接口

### 基础接口

- **GET /health**：健康检查，返回 `{"status":"ok"}`
- **POST /chat**：聊天接口，接收 `{"message": "<string>"}`，返回 `{"reply": "<string>"}`
  - 规则：如果 message 为空或全是空格，返回 "请输入内容"；否则返回 "小落收到：" + message

### 用户认证接口

- **POST /register**：用户注册
  - 请求：`{"username": "<string>", "password": "<string>", "email": "<string>"}`
  - 响应：`{"message": "注册成功", "user_id": <int>, "username": "<string>"}`
  - 错误：用户名已存在返回 400

- **POST /login**：用户登录
  - 请求：`{"username": "<string>", "password": "<string>"}`
  - 响应：`{"message": "登录成功", "user_id": <int>, "username": "<string>", "email": "<string>"}`
  - 错误：用户名或密码错误返回 401

## 前端功能

### 登录/
- 用户名、注册页面密码、邮箱（可选）输入框
- 登录和注册模式切换
- 登录成功后保存用户信息到 localStorage
- 支持退出登录

### 聊天页面（需登录）
- 顶部显示当前用户名和退出按钮
- 中间消息列表：显示用户和机器人的消息气泡
- 底部输入框 + 发送按钮
- 发送流程：
  1. 先把用户消息加入列表
  2. 调用后端 /chat 接口
  3. 把返回的 reply 加入列表
- 状态提示：
  - 请求中：按钮禁用并显示"发送中..."
  - 请求失败：显示错误提示

## 数据库说明

### 数据库类型
- 使用 SQLite（轻量级，无需额外安装）
- 数据库文件：`backend/app.db`

### 用户表 (users)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键，自增 |
| username | String(50) | 用户名（唯一） |
| password_hash | String(255) | 加密后的密码 |
| email | String(100) | 邮箱（可选，唯一） |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

### 相关文件

- `backend/models.py` - 数据库模型定义
- `backend/database.py` - 数据库连接配置

## 如何启动

### 1. 启动后端

1. 进入后端目录：
   ```bash
   cd backend
   ```

2. 创建并激活虚拟环境：
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

4. 运行后端服务：
   ```bash
   python main.py
   ```

   服务将在 http://localhost:8000 启动

   首次启动会自动创建 `app.db` 数据库文件

### 2. 启动前端

1. 进入前端目录：
   ```bash
   cd frontend
   ```

2. 安装依赖：
   ```bash
   npm install
   ```

3. 启动前端开发服务器：
   ```bash
   npm run dev
   ```

   服务将在 http://localhost:5173 启动

## 教学要点

本项目涵盖以下数据库教学知识点：

1. **ORM 模型定义** - 使用 SQLAlchemy 定义数据模型
2. **数据库连接** - SQLite 配置与连接
3. **密码加密存储** - 使用 bcrypt 加密
4. **CURD 操作** - 注册（INSERT）、登录（SELECT）
5. **唯一约束** - 用户名、邮箱唯一性
6. **数据验证** - Pydantic 模型验证

## 常见问题排查

### 接口 404
- 检查后端服务是否正在运行
- 检查前端请求的 URL 是否正确
- 查看后端终端是否有请求日志

### CORS 错误
- 检查后端是否配置了 CORS 中间件
- 查看浏览器控制台的错误信息

### 422 错误
- 检查前端发送的数据格式是否正确
- 确保发送的是 JSON 格式

### 500 错误
- 查看后端终端的错误信息
- 检查后端代码是否有逻辑错误
- 检查数据库文件是否正常

### 其他问题
- 检查网络连接
- 确认前端和后端的端口是否正确
- 查看浏览器控制台和后端终端的详细错误信息
