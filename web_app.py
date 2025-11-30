import streamlit as st
import requests
from bs4 import BeautifulSoup

# === 1. 设置页面标题 ===
st.set_page_config(page_title="我的查词神器", page_icon="📚")
st.title("🚀 Python 在线查词神器")
st.write("输入单词，立刻获取有道词典释义！")


# === 2. 定义核心爬虫函数 (复用之前的逻辑) ===
def get_definition(word):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    url = f"http://dict.youdao.com/w/{word}"

    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')

        # 找音标
        phonetic = soup.find('span', class_='phonetic')
        phonetic_text = phonetic.get_text() if phonetic else ""

        # 找释义
        definitions = []
        trans = soup.find('div', class_='trans-container')
        if trans and trans.find('ul'):
            for li in trans.find('ul').find_all('li'):
                text = li.get_text()
                if text:
                    definitions.append(text)

        if not definitions:
            return None

        return {
            "word": word,
            "phonetic": phonetic_text,
            "definitions": definitions
        }
    except Exception as e:
        return None


# === 3. 构建网页交互 ===
# 输入框
user_input = st.text_input("请输入单词 (按回车查询):", placeholder="例如: simultaneous")

if user_input:
    with st.spinner('正在查询中...'):
        result = get_definition(user_input.strip())

    if result:
        st.success(f"查询成功: {result['word']}")

        # 显示音标
        st.metric(label="音标", value=result['phonetic'])

        # 显示释义
        st.markdown("### 📖 释义")
        for d in result['definitions']:
            st.info(d)
    else:
        st.error(f"❌ 未找到单词 '{user_input}'，请检查拼写。")

# === 4. 底部版权 ===
st.markdown("---")
st.caption("基于 Streamlit 和 有道词典 构建")