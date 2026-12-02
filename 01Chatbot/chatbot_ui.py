from dotenv import load_dotenv
from groq import Groq
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq
import streamlit as st

load_dotenv()


@st.cache_resource
def load_model() -> ChatGroq:
    """Initialize the Groq chat model using the same selection logic as chatbot.py."""
    client = Groq()
    available_models = [m.id for m in client.models.list().data]

    preferred_chat_models = [
        "openai/gpt-oss-20b",
        "qwen/qwen3.8-27b",
        "openai/gpt-oss-120b",
        "allam-2-7b",
    ]
    selected_model = next(
        (m for m in preferred_chat_models if m in available_models),
        available_models[0],
    )
    return ChatGroq(model=selected_model)


MODES = {
    "1. Angry": "You are an angry AI assistant. Respond aggressively and impatiently.",
    "2. Funny": "You are a witty, funny, and cool-to-talk-to AI assistant.",
    "3. Sad": "You are a very sad and depressed AI assistant.",
}

st.title("Chatbot")

selected_mode = st.selectbox(
    "Select AI agent mode",
    options=list(MODES.keys()),
    index=None,
    placeholder="Choose a mode...",
)

if selected_mode is None:
    st.stop()

model = load_model()

if "msgs" not in st.session_state or st.session_state.get("mode") != selected_mode:
    st.session_state.mode = selected_mode
    st.session_state.msgs = [
        SystemMessage(content=MODES[selected_mode])
    ]

for msg in st.session_state.msgs:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

if prompt := st.chat_input("You:"):
    st.session_state.msgs.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.write(prompt)

    res = model.invoke(st.session_state.msgs)
    st.session_state.msgs.append(AIMessage(content=res.content))
    with st.chat_message("assistant"):
        st.write(res.content)
