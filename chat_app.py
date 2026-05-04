import streamlit as st
import time
import random



st.set_page_config(
    page_title="Mock ChatGPT App",
    page_icon="💬",
    layout="centered"
)



def generate_mock_response(user_message: str) -> str:
    """
    Generate a local mock assistant response.

    This function does NOT call any external API or LLM.
    It uses simple Python rules, keyword matching, and session state
    to simulate chatbot behavior locally.
    """

    message = user_message.lower().strip()

    if not message:
        return "Please type something so I can respond."

    intents = {
        "greeting": ["hello", "hi", "hey", "مرحبا", "هلا", "السلام"],
        "thanks": ["thanks", "thank you", "شكرا", "يسلمو"],
        "goodbye": ["bye", "goodbye", "مع السلامة"],
        "name": ["name", "اسمك"],
        "streamlit": ["streamlit", "ستريمليت"],
        "api_llm": ["api", "llm", "openai", "chatgpt", "external"],
        "python": ["python", "بايثون"],
        "state": ["session", "state", "history", "ذاكرة", "محادثة"],
        "help": ["help", "مساعدة", "what can you do"],
        "more": ["more", "explain more", "what about it", "وضح أكثر", "اشرح أكثر"],
    }

    def has_any(words):
        return any(word in message for word in words)

    if has_any(intents["greeting"]):
        st.session_state.last_topic = "greeting"
        return random.choice([
            "Hello! How can I help you today?",
            "Hi there! I am a local mock assistant.",
            "Hey! Ask me about Streamlit, Python, or how this app works."
        ])

    if has_any(intents["name"]):
        st.session_state.last_topic = "name"
        return (
            "My name is MockGPT. I am not a real AI model. "
            "I am a local rule-based chatbot built with Python and Streamlit."
        )

    if has_any(intents["streamlit"]):
        st.session_state.last_topic = "streamlit"
        return (
            "Streamlit is a Python framework used to build interactive web apps quickly. "
            "This app uses st.chat_input for user messages and st.chat_message to display the conversation."
        )

    if has_any(intents["api_llm"]):
        st.session_state.last_topic = "api_llm"
        return (
            "This project does not use any external API or LLM. "
            "All responses are generated locally using simple Python conditions and keyword matching."
        )

    if has_any(intents["python"]):
        st.session_state.last_topic = "python"
        return (
            "Python is used to build the app logic, handle user input, store messages, "
            "and generate mock responses locally."
        )

    if has_any(intents["state"]):
        st.session_state.last_topic = "state"
        return (
            "Chat history is stored in st.session_state.messages. "
            "This keeps previous messages visible during the same session."
        )

    if has_any(intents["help"]):
        st.session_state.last_topic = "help"
        return (
            "I can explain Streamlit, Python, session state, and how this mock chatbot works. "
            "I can also respond to greetings, thanks, goodbyes, and simple predefined questions."
        )

    if has_any(intents["thanks"]):
        st.session_state.last_topic = "thanks"
        return random.choice([
            "You're welcome!",
            "Glad to help!",
            "Anytime!"
        ])

    if has_any(intents["goodbye"]):
        st.session_state.last_topic = "goodbye"
        return "Goodbye! Thanks for trying the mock chat app."

    if has_any(intents["more"]):
        last_topic = st.session_state.get("last_topic", None)

        if last_topic == "streamlit":
            return (
                "More about Streamlit: it reruns the script after each interaction. "
                "That is why session_state is important to keep chat messages visible."
            )

        if last_topic == "api_llm":
            return (
                "More about APIs and LLMs: this app avoids them completely. "
                "It works locally after installing Streamlit because the response logic is written in Python."
            )

        if last_topic == "python":
            return (
                "More about Python: the app uses a Python function to check the user's message "
                "and return a suitable mock response."
            )

        if last_topic == "state":
            return (
                "More about session state: st.session_state works like temporary memory. "
                "It keeps data while the Streamlit session is active."
            )

        return "Tell me which topic you want me to explain more about."

    return (
        "I am a rule-based mock assistant. "
        f"You said: '{user_message}'. "
        "Try asking me about Streamlit, Python, APIs, LLMs, or session state."
    )



if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I am a ChatGPT-like mock assistant. "
                "Type a message to start chatting."
            )
        }
    ]

if "last_topic" not in st.session_state:
    st.session_state.last_topic = None



with st.sidebar:
    st.title("💬 Mock Chat App")
    st.write("A ChatGPT-style app built with Streamlit.")

   

    if st.button("Clear Chat"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat cleared. Start a new conversation!"
            }
        ]
        st.session_state.last_topic = None
        st.rerun()



st.title("Mock ChatGPT App")




for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])



user_prompt = st.chat_input("Type your message here...")

if user_prompt:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    assistant_response = generate_mock_response(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            time.sleep(0.5)
        st.markdown(assistant_response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_response
        }
    )