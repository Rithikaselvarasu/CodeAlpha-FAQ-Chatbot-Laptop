import streamlit as st
from chatbot import FAQChatbot

bot = FAQChatbot()

st.set_page_config(page_title="faq_chatbot", page_icon="💻")

st.title("💻 faq_chatbot - Laptop Assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

EXIT_WORDS = ["bye", "ok", "okay", "thank you", "thanks", "exit", "quit"]

def is_exit(text):
    return any(word in text.lower() for word in EXIT_WORDS)

user_input = st.text_input("Ask your question:")

if st.button("Send"):
    if user_input:

        st.session_state.chat_history.append(("You", user_input))

        if is_exit(user_input):
            response = "You're welcome 😊 Come back anytime!"
            st.session_state.chat_history.append(("Bot", response))
            st.session_state.chat_history.append(("Bot", "👋 Chat ended. Refresh to restart."))

        else:
            response = bot.get_response(user_input)
            st.session_state.chat_history.append(("Bot", response))

for sender, msg in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"🧑 You: {msg}")
    else:
        st.markdown(f"🤖 Bot: {msg}")