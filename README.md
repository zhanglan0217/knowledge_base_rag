# KnowledgeBase-RAG-LLM-System

## 基于 Streamlit 的本地知识库上传与 RAG 问答系统

适合作为本地知识库问答与 RAG 检索增强的入门实践

- 在网页端上传 `txt` 文件，自动切分后写入 Chroma 向量库
- 在网页端以聊天形式提问，基于知识库内容进行检索增强回答（RAG）
- 支持会话历史查看，流式输出
- 支持多页面跳转（入口页 → 上传页 / 问答页）
- 技术栈：Python / Streamlit / LangChain / Chroma / Embeddings / Qwen ChatModel

---

## 功能一览

### 入口首页 (home.py)
- 简洁的项目介绍
- 两个功能入口按钮，一键跳转

### 知识库更新服务 (pages/upload.py)
- Streamlit 页面上传文件，显示基本格式
- 自动读取文本内容
- 根据配置进行分段（RecursiveCharacterTextSplitter）
- 写入 Chroma 向量库（本地持久化）
- 使用 **MD5 去重**：相同内容不重复入库

### 智能客服 (pages/chat.py)
- Streamlit Chat UI
- 显示历史消息（session_state）
- LangChain 链式调用：`Retrieval -> Prompt -> LLM -> Output`
- 支持 **流式输出**
- 支持 **对话历史记录**

---

## 项目结构

```
KnowledgeBase-RAG-LLM-System/
│
├── home.py                    # 入口首页（点击按钮跳转功能页）
│
├── pages/                     # Streamlit 多页面
│   ├── chat.py               # 智能客服问答
│   └── upload.py             # 知识库上传
│
├── core/                      # 核心模块
│   ├── __init__.py
│   ├── config_data.py        # 模型、路径、chunk 等参数配置
│   ├── knowledge_base.py      # 知识库处理：读取、切分、写库、去重
│   ├── rag.py                 # RAG 链组装
│   ├── vector_stores.py       # 向量库检索封装（持久化）
│   └── file_history_store.py # 会话历史存储
│
├── assets/                    # 演示图片与示例素材文本
├── requirements.txt           # 项目依赖
├── README.md
└── LICENSE
```

---

## 环境准备

### 1) 安装依赖

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

建议在虚拟环境中运行，清华镜像源加速。

### 2) 配置 API Key

需要配置通义千问的 API Key：

```bash
# Windows
set DASHSCOPE_API_KEY=你的API_KEY

# Linux/Mac
export DASHSCOPE_API_KEY=你的API_KEY
```

---

## 配置说明

在 `core/config_data.py` 中包含核心配置：

- `embedding_model_name`: 嵌入模型（默认 text-embedding-v4）
- `chat_model_name`: 对话模型（默认 qwen3-max）
- `chunk_size`: 文本分割大小
- `chunk_overlap`: 文本重叠大小
- `similarity_threshold`: 检索返回数量

---

## 快速运行

### 方式一：从入口页启动（推荐）

```bash
streamlit run home.py
```

点击首页按钮跳转到对应功能页面。

### 方式二：单独启动各功能

```bash
# 知识库上传
streamlit run pages/upload.py

# 智能客服
streamlit run pages/chat.py
```

---

## 在线体验

本项目已部署到 Streamlit Community Cloud，可在线体验：

**待部署后补充链接**

---

## 效果预览

### 入口首页
![入口首页](./assets/home_demo.png)

### 知识库上传
![上传界面](./assets/upload_demo.png)

### 智能问答
![问答界面](./assets/chat_demo.png)

---

## 常见问题

### Q1：上传文件后，聊天问答仍然显示"没有检索到资料"？

可能原因：
- 上传服务和问答服务使用了不同的向量库持久化目录
- `collection_name` 配置不一致
- 上传文件后未正确写入本地数据目录

### Q2：回答显示较慢或没有正常输出？

可能原因：
- 文本切分参数或检索参数设置不合适
- 模型接口或网络请求响应较慢
- API Key 配置有误

### Q3：如何切换其他模型？

修改 `core/config_data.py` 中的：
- `embedding_model_name`: 嵌入模型名称
- `chat_model_name`: 对话模型名称

---

## 优化方向

- 增加深度 Rerank，提升检索结果质量
- 支持更多文件类型（PDF / Markdown / Word）
- 混合检索（向量 + 关键词）
- Docker 容器化部署
- FastAPI 后端 + 前端分离架构
- Agent 模式扩展

---

## License

本项目仅用于学习与交流，如需商用请自行补全安全、合规与授权相关内容。

---

## 致谢

- Streamlit
- LangChain
- Chroma
- 阿里云 / 通义千问
