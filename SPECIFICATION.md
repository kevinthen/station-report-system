# 加油站信息采集系统 - 技术规格书

## 项目概述
一个 Web 应用，用于管理 10 个加油站的日常数据填报。管理员创建和管理油站账号，各加油站站长登录后填报各自站点的运营数据，管理员在后台查看所有数据。

## 技术栈
- **后端**: FastAPI + SQLAlchemy + SQLite
- **前端**: Vue 3 + Naive UI（前端构建到后端 static 目录，单一部署）
- **认证**: JWT token（简单用户名+密码）
- **部署**: 单机运行，前后端合一

## 数据库设计（SQLite: `station_data.db`）

### 表结构

#### users（用户表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| username | TEXT UNIQUE | 登录用户名 |
| password_hash | TEXT | bcrypt 哈希密码 |
| role | TEXT | 'admin' 或 'manager' |
| station_id | INTEGER FK | 关联油站（管理员为 NULL）|
| display_name | TEXT | 显示名称 |
| created_at | DATETIME | 创建时间 |

#### stations（油站表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| name | TEXT | 油站名称（如 QK, ZSL, HS 等缩写）|
| full_name | TEXT | 油站全称 |
| created_at | DATETIME | 创建时间 |

#### daily_sales（销量日报表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| station_id | INTEGER FK | 油站 |
| report_date | DATE | 日报日期 |
| product_92_volume | REAL | 92# 汽油销量（升）|
| product_92_amount | REAL | 92# 金额（元）|
| product_95_volume | REAL | 95# 汽油销量（升）|
| product_95_amount | REAL | 95# 金额（元）|
| product_98_volume | REAL | 98# 汽油销量（升）|
| product_98_amount | REAL | 98# 金额（元）|
| diesel_volume | REAL | 柴油销量（升）|
| diesel_amount | REAL | 柴油金额（元）|
| notes | TEXT | 备注 |
| reporter_id | INTEGER FK | 填报人 |
| created_at | DATETIME | 创建时间 |

#### inventory（库存表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| station_id | INTEGER FK | 油站 |
| record_date | DATE | 记录日期 |
| tank_no | TEXT | 油罐编号 |
| product_type | TEXT | 油品类型 |
| tank_level | REAL | 液位高度（cm）|
| stock_volume | REAL | 库存量（升）|
| temperature | REAL | 油温（℃）|
| notes | TEXT | 备注 |
| reporter_id | INTEGER FK | 填报人 |
| created_at | DATETIME | 创建时间 |

#### prices（价格信息表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| station_id | INTEGER FK | 油站 |
| effective_date | DATE | 生效日期 |
| product_92_price | REAL | 92# 挂牌价 |
| product_92_promo | REAL | 92# 促销价（可为空）|
| product_95_price | REAL | 95# 挂牌价 |
| product_95_promo | REAL | 95# 促销价（可为空）|
| product_98_price | REAL | 98# 挂牌价 |
| product_98_promo | REAL | 98# 促销价（可为空）|
| diesel_price | REAL | 柴油挂牌价 |
| diesel_promo | REAL | 柴油促销价（可为空）|
| reporter_id | INTEGER FK | 填报人 |
| created_at | DATETIME | 创建时间 |

#### attendance（考勤/排班表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| station_id | INTEGER FK | 油站 |
| record_date | DATE | 日期 |
| staff_name | TEXT | 员工姓名 |
| shift | TEXT | 班次（早班/中班/晚班）|
| status | TEXT | 出勤/请假/休息 |
| notes | TEXT | 备注 |
| reporter_id | INTEGER FK | 填报人 |
| created_at | DATETIME | 创建时间 |

#### repairs（设备报修表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| station_id | INTEGER FK | 油站 |
| report_date | DATE | 报修日期 |
| equipment | TEXT | 设备名称/编号 |
| issue_description | TEXT | 故障描述 |
| severity | TEXT | 紧急程度（紧急/普通/低）|
| status | TEXT | 待处理/处理中/已完成 |
| resolution | TEXT | 处理结果 |
| reporter_id | INTEGER FK | 填报人 |
| created_at | DATETIME | 创建时间 |

#### other_ops（其他运营数据表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| station_id | INTEGER FK | 油站 |
| record_date | DATE | 记录日期 |
| category | TEXT | 类别（便利店/洗车/其他）|
| item_name | TEXT | 项目名称 |
| amount | REAL | 金额（元）|
| quantity | INTEGER | 数量 |
| notes | TEXT | 备注 |
| reporter_id | INTEGER FK | 填报人 |
| created_at | DATETIME | 创建时间 |

## 页面/路由设计

### 前端路由（Vue Router）

| 路径 | 页面 | 权限 |
|------|------|------|
| /login | 登录页 | 公开 |
| / | 仪表盘 | 全部已登录 |
| /sales | 销量日报填报 | manager |
| /sales/history | 销量日报历史 | 全部 |
| /inventory | 库存填报 | manager |
| /inventory/history | 库存历史 | 全部 |
| /prices | 价格信息填报 | manager |
| /prices/history | 价格信息历史 | 全部 |
| /attendance | 考勤排班 | manager |
| /attendance/history | 考勤历史 | 全部 |
| /repairs | 设备报修 | manager |
| /repairs/history | 报修历史 | 全部 |
| /other-ops | 其他运营数据 | manager |
| /other-ops/history | 运营数据历史 | 全部 |
| /admin/stations | 油站管理 | admin |
| /admin/users | 用户管理 | admin |
| /admin/overview | 全局数据概览 | admin |

### 后端 API

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/auth/login | 登录 |
| GET | /api/auth/me | 当前用户信息 |
| GET | /api/stations | 油站列表 |
| POST | /api/stations | 创建油站（admin）|
| DELETE | /api/stations/{id} | 删除油站（admin）|
| GET | /api/users | 用户列表（admin）|
| POST | /api/users | 创建用户（admin）|
| DELETE | /api/users/{id} | 删除用户（admin）|
| GET/POST | /api/sales | 销量日报 CRUD |
| GET/POST | /api/inventory | 库存 CRUD |
| GET/POST | /api/prices | 价格 CRUD |
| GET/POST | /api/attendance | 考勤 CRUD |
| GET/POST | /api/repairs | 报修 CRUD |
| GET/POST | /api/other-ops | 其他运营 CRUD |
| GET | /api/admin/overview | 所有站数据总览（admin）|

## UI/UX 要求

### 整体风格
- 基于 Naive UI 的深色/浅色主题
- 左侧导航栏，右侧内容区（经典后台管理布局）
- 响应式设计，至少适配桌面端良好

### 登录页
- 简洁的登录表单
- 管理员和站长使用同一入口，根据角色跳转不同主页

### 站长端
- 登录后看到自己所属油站的名称
- 左侧导航显示所有可填报模块
- 每个模块的填报页面：表单 + 提交按钮
- 每个模块的历史页面：表格列表，可按日期筛选
- 填报后显示成功提示

### 管理员端
- 左侧导航包含：数据总览、油站管理、用户管理
- 数据总览：表格展示所有站的最新数据
- 油站管理：CRUD 油站
- 用户管理：CRUD 用户，分配角色和所属油站

## 初始数据
- 默认管理员账号：admin / admin123
- 预置 10 个油站：QK, ZSL, HS, BL, CJ, XH, DT, JY, XF, YD

## 项目结构

```
station-report-system/
├── backend/
│   ├── main.py              # FastAPI 入口
│   ├── database.py          # SQLAlchemy 配置
│   ├── models.py            # 数据模型
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # JWT 认证逻辑
│   ├── routers/
│   │   ├── auth.py
│   │   ├── stations.py
│   │   ├── users.py
│   │   ├── sales.py
│   │   ├── inventory.py
│   │   ├── prices.py
│   │   ├── attendance.py
│   │   ├── repairs.py
│   │   ├── other_ops.py
│   │   └── admin.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   ├── router/
│   │   │   └── index.js
│   │   ├── views/
│   │   │   ├── Login.vue
│   │   │   ├── Dashboard.vue
│   │   │   ├── SalesReport.vue
│   │   │   ├── SalesHistory.vue
│   │   │   ├── InventoryReport.vue
│   │   │   ├── InventoryHistory.vue
│   │   │   ├── PricesReport.vue
│   │   │   ├── PricesHistory.vue
│   │   │   ├── AttendanceReport.vue
│   │   │   ├── AttendanceHistory.vue
│   │   │   ├── RepairsReport.vue
│   │   │   ├── RepairsHistory.vue
│   │   │   ├── OtherOpsReport.vue
│   │   │   ├── OtherOpsHistory.vue
│   │   │   ├── AdminStations.vue
│   │   │   ├── AdminUsers.vue
│   │   │   └── AdminOverview.vue
│   │   ├── components/
│   │   │   └── AppLayout.vue  # 侧边栏布局
│   │   ├── stores/
│   │   │   └── auth.js       # Pinia 认证状态
│   │   └── api/
│   │       └── index.js      # axios 封装
│   ├── package.json
│   └── vite.config.js
├── requirements.txt           # 后端依赖
└── README.md
```

## 关键注意事项
1. 不要硬编码密钥和密码（使用环境变量）
2. 前端构建到 backend/static/ 目录，FastAPI 挂载 StaticFiles
3. 所有金额、数量显示整数（不保留小数）
4. 日期选择器默认为今天
5. 油站名使用英文缩写（QK, ZSL 等）
6. 日志记录到文件
