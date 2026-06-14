import streamlit as st
from agent import ask_agent

st.markdown("""
<style>
.stApp {
    background-image: linear-gradient(
        rgba(15,23,42,0.92),
        rgba(15,23,42,0.92)
    ),
    url("https://images.unsplash.com/photo-1516321318423-f06f85e504b3");
    background-size: cover;
}

h1 {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)
st.set_page_config(
    page_title="AI Customer Support Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Customer Support Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

for role, message in st.session_state.messages:
    with st.chat_message(role):
        st.write(message)

user_input = st.chat_input("Type your message...")

if user_input:

    st.session_state.messages.append(
        ("user", user_input)
    )

    response = ask_agent(user_input)

    st.session_state.messages.append(
        ("assistant", response)
    )

    st.rerun()