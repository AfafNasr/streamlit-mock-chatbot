# 💬 Mock ChatGPT App with Streamlit

A simple ChatGPT-style chat app built using Python and Streamlit.

## Overview
This app simulates a chatbot without using any external LLM or API.  
All responses are generated locally using a rule-based Python function.

## Features
- Chat interface using Streamlit chat components
- User input with `st.chat_input`
- Message display with `st.chat_message`
- Chat history stored in `st.session_state`
- Local mock responses (no AI or API)

## Run Locally
```bash
pip install -r requirements.txt
streamlit run chat_app.py
```
Open:
```bash
http://localhost:8501
```
## Note

No external APIs or AI models are used. All responses are generated locally .