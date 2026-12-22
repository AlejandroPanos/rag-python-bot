import streamlit as st

from backend.core import ChatMessage, run_llm

st.set_page_config(page_title="LangChain Documentation Chat", page_icon="💬")
st.title("LangChain Documentation Chat")
st.caption(
    "Ask questions about LangChain and get answers grounded in its documentation."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about LangChain..."):
    history: list[ChatMessage] = st.session_state.messages.copy()
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching the documentation..."):
            response = run_llm(prompt, conversation_history=history)
            answer = response["answer"]
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
