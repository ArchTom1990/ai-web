# ai web

一个基于Flask的智能聊天报告系统，集成了通义千问大语言模型，提供流式对话和报告生成功能。

## 功能特性

- 🤖 **智能对话**：集成通义千问大语言模型，支持高质量的对话交互
- 📡 **流式响应**：基于Server-Sent Events的流式输出，提供实时对话体验
- 🌐 **RESTful API**：提供标准的REST API接口，便于集成和扩展
- 🔐 **用户认证**：支持用户登录、登出和会话管理
- 📊 **报告生成**：智能生成聊天分析和报告

## 技术栈

### 后端框架
- **Flask** - 轻量级Web框架
- **Flask-RESTful** - REST API扩展
- **Flask-Login** - 用户会话管理
- **Flask-SQLAlchemy** - ORM数据库操作
- **Flask-Migrate** - 数据库迁移

### AI与机器学习
- **OpenAI SDK** - OpenAI API客户端
- **LangChain** - 大语言模型应用框架
- **LLaMA-Index** - 知识检索增强
- **Tiktoken** - Token计算工具
- **Jieba** - 中文分词

### 数据处理与存储
- **PostgreSQL** - 主数据库
- **Redis** - 缓存和会话存储
- **Qdrant** - 向量数据库
- **Weaviate** - 语义搜索引擎

### 系统组件
- **Celery** - 异步任务队列
- **Gunicorn** - WSGI服务器
- **Sentry** - 错误监控
- **Coverage** - 代码覆盖率测试

## 项目结构

```
ai-web/
├── app.py                  # 应用入口文件
├── config.py              # 配置文件
├── requirements.txt       # 依赖包列表
├── controllers/           # 控制器层
│   ├── web/              # Web接口
│   │   ├── login.py      # 登录接口
│   │   ├── logout.py     # 登出接口
│   │   ├── qwen_web.py   # 通义千问对话接口
│   │   └── ...
│   └── service_api/      # 服务API
├── core/                 # 核心业务逻辑
│   └── llm/             # 大语言模型相关
│       ├── qwen_llm_client.py  # 通义千问客户端
│       ├── open_ai_test.py     # OpenAI测试
│       └── init.py              # 初始化
├── constants/            # 常量定义
│   └── configuration.py # 系统配置常量
├── static/              # 静态文件
├── templates/           # 模板文件
└── venv/               # 虚拟环境
```

## 快速开始

### 环境要求

- Python 3.9+
- PostgreSQL 12+
- Redis 6+
- Node.js 14+ (可选，用于前端开发)

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd ai_web
```

2. **创建虚拟环境**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **配置环境变量**
```bash
# 复制配置文件
cp config.py.example config.py

# 编辑配置文件，设置数据库连接、API密钥等
```

5. **初始化数据库**
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

6. **启动应用**
```bash
# 开发模式
python app.py

# 生产模式
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### API接口

#### 对话接口
```
POST /api/chat/stream
Content-Type: application/json

{
    "messages": [
        {"role": "user", "content": "你好"}
    ]
}
```

#### 用户认证
```
POST /api/login    # 用户登录
POST /api/logout   # 用户登出
```

## 配置说明

### 大语言模型配置

项目默认使用通义千问模型，可在 `constants/configuration.py` 中配置：

```python
SYS_API_KEY = "your-api-key-here"
```

支持的模型：
- qwen3-max (默认)
- qwen-plus
- qwen-turbo

### 数据库配置

```python
# PostgreSQL配置
SQLALCHEMY_DATABASE_URI = "postgresql://user:password@localhost/dbname"

# Redis配置
REDIS_URL = "redis://localhost:6379/0"
```

## 开发指南

### 代码规范

项目遵循PEP 8编码规范，建议使用以下工具：

```bash
# 代码格式化
black .

# 代码检查
flake8 .

# 测试覆盖率
coverage run -m pytest
coverage report
```

### 测试

```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_api.py

# 生成覆盖率报告
coverage html
```

## 部署

### Docker部署

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:app"]
```

### 生产环境部署

1. **使用Gunicorn作为WSGI服务器**
2. **配置Nginx作为反向代理**
3. **使用Redis作为缓存和会话存储**
4. **配置Sentry进行错误监控**

## 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 联系方式

- 项目主页：[GitHub Repository]
- 问题反馈：[Issues]
- 邮箱：[your-email@example.com]

## 更新日志

### v1.0.0 (2024-12-17)
- 初始版本发布
- 集成通义千问大语言模型
- 实现流式对话功能
- 添加用户认证系统
- 完善API接口设计

---

**注意**：请确保在使用前正确配置所有必要的环境变量和API密钥。