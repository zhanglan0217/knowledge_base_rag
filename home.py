"""
RAG 智能问答系统 - 入口页面
"""
import streamlit as st

# 页面配置
st.set_page_config(
    page_title="RAG 智能问答系统",
    page_icon="🎓",
    layout="centered"
)

# 隐藏默认导航栏（可选，让界面更干净）
# st.markdown("""
# <style>
#     [data-testid="stMainMenu"] {display: none;}
# </style>
# """, unsafe_allow_html=True)

st.title("🎓 RAG 智能问答系统")
st.markdown("---")

# 项目介绍
st.markdown("""
### 项目简介

基于检索增强生成（RAG）技术的智能问答系统，支持：

- 📄 文档上传与管理
- 🔍 语义向量检索
- 💬 智能问答交互
- 🌊 流式输出响应
""")

st.markdown("---")

# 功能入口
st.markdown("### 🚀 请选择功能")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background-color: #f0f2f6; border-radius: 10px;'>
        <h3>💬 知识问答</h3>
        <p>基于已上传的文档进行智能问答</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("进入问答系统", use_container_width=True, type="primary"):
        st.switch_page("pages/chat.py")

with col2:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background-color: #f0f2f6; border-radius: 10px;'>
        <h3>📤 文档上传</h3>
        <p>上传文档到知识库</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("进入上传页面", use_container_width=True):
        st.switch_page("pages/upload.py")

st.markdown("---")

# 底部信息
st.markdown("""
<div style='text-align: center; color: gray; margin-top: 50px;'>
    <p>技术栈：Python · LangChain · Chroma · Streamlit · 通义千问</p>
</div>
""", unsafe_allow_html=True)
