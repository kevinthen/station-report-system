# 加油站信息采集系统

管理 10 个加油站的日常数据填报平台。

## 两个实现版本

本项目包含两个工具生成的独立实现，用于对比体验：

### CodeWhale 版（推荐）
- 端口: 8001
- 目录: `codewhale-version/`
- 后端: FastAPI + SQLAlchemy + SQLite
- 前端: Vue 3 + Naive UI

### Claude Code 版
- 端口: 8765
- 目录: `claude-version/`
- 同上技术栈

## 快速启动

```bash
# CodeWhale 版
cd codewhale-version/backend
python -m uvicorn main:app --host 0.0.0.0 --port 8001

# Claude Code 版
cd claude-version/backend
python -m uvicorn main:app --host 0.0.0.0 --port 8765
```

## 账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| QK 站长 | qk_mgr | 123456 |
