"""
文档上传页面
上传文档到知识库
"""
import streamlit as st
import sys
import os
import time

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.knowledge_base import KnowledgeBaseService

st.title("📤 知识库上传")
st.divider()

st.info("💡 请上传 TXT 格式的文本文档，系统会自动进行分词、向量化后存入知识库。")

uploader_file = st.file_uploader(
    "请上传TXT文件",
    type=['txt'],
    accept_multiple_files=False,
)

if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploader_file is not None:
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024
    st.subheader(f"📄 文件信息")
    st.write(f"**文件名:** {file_name}")
    st.write(f"**格式:** {file_type}  |  **大小:** {file_size:.2f} KB")

    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中..."):
        time.sleep(0.5)
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.success(result)
