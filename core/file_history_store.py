"""
文件历史存储模块
用于管理对话历史记录
"""
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables import RunnablePassthrough

# 创建一个全局字典来存储会话历史
store = {}

def get_history(session_id: str) -> ChatMessageHistory:
    """获取或创建指定会话ID的聊天历史"""
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]
