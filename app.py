import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# .env 読み込み（ローカル実行用）
load_dotenv()

# OpenAIクライアント
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="Streamlit LLM App", page_icon="🤖")
st.title("🤖 Streamlit LLM Chat")

# チャット履歴（セッションに保持）
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "system", "content": "あなたは丁寧で親切なアシスタントです。"}
    ]

# これまでのやり取りを表示
for m in st.session_state["messages"]:
    if m["role"] != "system":
        with st.chat_message("user" if m["role"] == "user" else "assistant"):
            st.markdown(m["content"])

# 入力欄
user_input = st.chat_input("メッセージを入力してください...")

if user_input:
    # ユーザー発言を履歴へ追加
    st.session_state["messages"].append({"role": "user", "content": user_input})

    # 表示
    with st.chat_message("user"):
        st.markdown(user_input)

    # OpenAIへリクエスト
    with st.chat_message("assistant"):
        with st.spinner("考えています..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state["messages"]
            )
            answer = response.choices[0].message.content
            st.markdown(answer)

    # AI回答を履歴へ追加
    st.session_state["messages"].append({"role": "assistant", "content": answer})