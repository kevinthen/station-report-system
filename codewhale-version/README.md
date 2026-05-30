# 加油站信息采集系统

## 项目简介
一个 Web 应用，用于管理 10 个加油站的日常数据填报。管理员创建和管理油站账号，各加油站站长登录后填报各自站点的运营数据。

## 技术栈
- **后端**: FastAPI + SQLAlchemy + SQLite
- **前端**: Vue 3 + Naive UI（构建到 backend/static/）
- **认证**: JWT token
- **部署**: 单机运行，前后端合一

## 快速启动

### 1. 安装后端依赖
```bash
cd backend
pip install -r requirements.txt
```

### 2. 启动后端
```bash
cd backend
python main.py
# 或
uvicorn main:app --host 0.0.0.0 --port 8001
```

服务启动在 http://localhost:8001

### 3. 前端开发（可选）
```bash
cd frontend
npm install
npm run dev
```

### 4. 构建前端（部署用）
```bash
cd frontend
npm install
npm run build
```

构建产物输出到 `backend/static/`。

## 默认管理员账号
- 用户名: `admin`
- 密码: `admin123`

## 预置油站 (10个)
QK, ZSL, HS, BL, CJ, XH, DT, JY, XF, YD

## 项目结构
```
codewhale-version/
├── backend/
│   ├── main.py              # FastAPI 入口
│   ├── database.py          # SQLAlchemy 配置
│   ├── models.py            # 数据模型
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # JWT 认证逻辑
│   ├── seed.py              # 初始数据种子
│   ├── routers/
│   │   ├── auth.py          # 登录/用户信息
│   │   ├── stations.py      # 油站 CRUD
│   │   ├── users.py         # 用户 CRUD
│   │   ├── sales.py         # 销量日报
│   │   ├── inventory.py     # 库存管理
│   │   ├── prices.py        # 价格信息
│   │   ├── attendance.py    # 考勤排班
│   │   ├── repairs.py       # 设备报修
│   │   ├── other_ops.py     # 其他运营
│   │   └── admin.py         # 管理总览
│   ├── static/              # 前端构建产物
│   ├── requirements.txt     # 后端依赖
│   └── .env                 # 环境变量配置
├── frontend/
│   ├── src/
│   │   ├── views/           # 页面组件 (17个)
│   │   ├── components/      # 布局组件
│   │   ├── stores/          # Pinia 状态管理
│   │   ├── router/          # Vue Router
│   │   └── api/             # axios 封装
│   ├── package.json
│   └── vite.config.js
├── requirements.txt         # 后端依赖
└── README.md
```

## 环境变量
在 `backend/.env` 或系统环境中配置：
- `SECRET_KEY`: JWT 密钥
- `ADMIN_PASSWORD`: 管理员密码
- `DATABASE_URL`: 数据库连接地址（默认 SQLite）
