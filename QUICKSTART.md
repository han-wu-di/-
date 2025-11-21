# 知悟 - 快速启动指南

本文档提供快速启动前后端的步骤。

## 目录结构

```
大创 智能体/
├── README.md              # 完整架构说明和 AI 生成指令
├── QUICKSTART.md          # 本文件：快速启动指南
├── frontend/              # 前端 React 项目
│   ├── src/
│   │   ├── components/    # UI 组件
│   │   ├── services/      # API 客户端
│   │   └── types/         # TypeScript 类型定义
│   ├── package.json
│   └── vite.config.ts
└── backend/               # 后端 FastAPI 项目
    ├── app/
    │   ├── api/           # API 路由
    │   ├── models/        # 数据库模型
    │   ├── services/      # LLM & RAG 服务
    │   └── main.py        # 应用入口
    ├── requirements.txt
    └── .env               # 环境配置（需创建）
```

---

## 后端启动步骤

### 1. 安装 Python 依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 配置环境变量

复制并编辑环境配置：

```bash
cp .env.example .env
```

**必须配置的关键变量：**

```env
# 数据库（可用 SQLite 快速测试）
DATABASE_URL=sqlite:///./zhiwu.db
# 或 PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost:5432/zhiwu_db

# LLM API（必须配置）
OPENAI_API_KEY=sk-xxxxx
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-4

# JWT 密钥（随机字符串）
SECRET_KEY=your-random-secret-key-change-this
```

### 3. 初始化数据库

```bash
python -m app.db.init_db
```

按提示选择是否插入测试数据（推荐选 `y`）。

### 4. 启动后端服务

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

访问 API 文档：http://localhost:8000/docs

### 5. 测试 API（可选）

```bash
python test_api.py
```

---

## 前端启动步骤

### 1. 安装 Node.js 依赖

```bash
cd frontend
npm install
```

### 2. 配置环境变量（可选）

```bash
cp .env.example .env
```

默认配置已指向 `http://localhost:8000/api`。

### 3. 启动开发服务器

```bash
npm run dev
```

打开浏览器访问：http://localhost:5173

---

## 功能演示流程

1. **启动后端**：确保后端在 `http://localhost:8000` 运行。
2. **启动前端**：访问 `http://localhost:5173`。
3. **选择课程**：页面顶部显示 "正在学习：数据结构与算法 (CS101)"（测试数据）。
4. **提问**：
   - 在底部输入框输入问题，例如："什么是二叉搜索树？"
   - 点击发送按钮。
5. **查看回答**：
   - 中间区域显示 AI 生成的 Markdown 格式答案。
   - 下方显示推荐的知识点卡片。
   - 底部显示"猜你想问"的追问建议。
6. **历史记录**：
   - 点击左上角菜单按钮（移动端）或直接查看左侧边栏（桌面端）。
   - 可以搜索和浏览历史问答。

---

## 核心技术栈

### 前端
- **React 18** + **TypeScript**
- **Vite**（构建工具）
- **Tailwind CSS**（样式）
- **Lucide React**（图标）
- **React Markdown**（Markdown 渲染）

### 后端
- **FastAPI**（Web 框架）
- **SQLAlchemy**（ORM）
- **OpenAI API**（LLM 调用）
- **Sentence Transformers**（RAG embedding）
- **PostgreSQL / SQLite**（数据库）

---

## 常见问题

### Q1: LLM 调用失败？
**A:** 检查 `.env` 中的 `OPENAI_API_KEY` 是否正确配置，网络是否可访问 OpenAI API。

### Q2: 前端无法连接后端？
**A:** 确认：
- 后端在 8000 端口运行（`uvicorn` 启动成功）
- 前端 `.env` 中 `VITE_API_BASE_URL` 指向正确地址
- CORS 已配置（已在 `app/main.py` 中设置）

### Q3: 数据库连接失败？
**A:** 
- SQLite 模式：无需额外配置，会自动创建 `zhiwu.db` 文件
- PostgreSQL/MySQL：确保数据库服务运行，连接字符串正确

### Q4: RAG 检索不准确？
**A:** 当前使用简化的内存检索。生产环境建议：
- 使用 Qdrant / Milvus / pgvector 等专业向量数据库
- 优化 embedding 模型（使用针对中文的模型）
- 扩充课程资料数据

---

## 下一步

1. **接入真实 LLM**：配置 OpenAI、Azure OpenAI 或自建模型。
2. **扩充课程资料**：将真实的课件、教材导入数据库。
3. **优化 RAG**：集成向量数据库，提升检索精度。
4. **添加用户认证**：实现登录、权限管理。
5. **部署上线**：使用 Docker 容器化部署。

---

## 迭代规划（示例 Sprint）

为便于团队快速推进，建议按 2 周一个 Sprint 执行，以下计划可直接写入项目周报 / 说明书。

### Sprint 1（第 1-2 周）：真实可用链路

| 目标 | 产出物 | 负责人 | 依赖/备注 |
| --- | --- | --- | --- |
| 接入真实 LLM | `.env` 支持多模型参数；`llm_client` 可配置 base URL/模型/Key，含异常重试；示例 Key 配置文档 | 后端 | 需要可用的 OpenAI/通义/智谱等账户 |
| 导入真实课程数据 | `init_db.py`/新脚本可解析 CSV/JSON；提供导入指南 | 数据/后端 | 依赖课程资料准备 |
| 升级 RAG 框架 | `retriever.py` 支持“内存/向量库”双模式、适配 Qdrant/pgvector；提供部署指引 | 后端 | 需提前准备向量库服务 |
| 前端状态反馈 | QuestionInput/AnswerDisplay 显示检索/生成阶段 loading；错误信息组件 | 前端 | 依赖后端返回结构稳定 |
| Demo & QA | 更新《快速演示》文档；录制真实 LLM 演示视频 | PM/QA | 需以上功能稳定 |

**验收标准**

1. `.env` 填入真实 Key 后即可端到端调用真实 LLM。
2. 指定课程资料导入后，前端回答会引用真实内容。
3. Demo 录屏展示“检索结果 + Markdown 答案 + 知识点卡片”。

### Sprint 2（第 3-4 周）：上线最小可行版本

| 目标 | 产出物 | 负责人 | 依赖/备注 |
| --- | --- | --- | --- |
| 用户体系与会话隔离 | 登录/注册 API（JWT）；会话与历史记录按用户隔离 | 后端 | 需要扩展 `users` 表字段 |
| 管理后台 MVP | React 后台页面（课程/章节/知识点 CRUD）；对应 API | 前端/后端 | 可选用 Ant Design、React Admin |
| 课程资料上传流程 | 后台上传 PDF/PPT → 后端切片向量化（可先同步版）；`documents.status` 字段 | 全栈 | 依赖 RAG 模块稳定 |
| 监控与日志 | 结构化日志；LLM 调用统计；健康检查覆盖 DB/向量库 | 后端 | 为部署做准备 |
| 部署脚本 | Dockerfile + docker-compose（前端/后端/向量库/数据库） | DevOps/后端 | 依赖上述功能完成 |

**验收标准**

1. docker-compose 可一键启动整套系统（含真实 LLM/RAG 流程）。
2. 管理后台完成课程与知识点 CRUD，并可触发资料导入。
3. 登录后才能访问问答界面，历史记录按用户隔离。

### 后续 Sprint 方向（示例）

1. 多模态支持：语音问答、图片题目解析、白板输入。
2. 学习路径推荐：错题本、知识盲点分析、个性化推荐。
3. 企业级能力：SAML/LDAP、审计日志、限流与配额、AB 测试。
4. 运营工具：题库生成、推送消息、数据仪表盘。

---

## 技术支持

参考完整架构文档：`README.md`

- 前端组件说明：`frontend/src/components/`
- 后端 API 文档：http://localhost:8000/docs
- LLM Prompt 定义：`backend/app/services/llm/prompts.py`
