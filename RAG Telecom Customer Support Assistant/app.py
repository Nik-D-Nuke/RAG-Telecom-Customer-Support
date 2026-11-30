
import streamlit as st
import requests
import uuid

# ---------------------------------- #

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="RAG Assistant",
    page_icon="🤖"
)

st.title("🤖 RAG-Based Customer Support Assistant")
st.caption("Ask questions about your knowledge base.")

# ---------------------------------- #
# SESSION INITIALIZATION
# ---------------------------------- #

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------- #
# DISPLAY CHAT HISTORY
# ---------------------------------- #

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------------- #
# CHAT INPUT
# ---------------------------------- #

if prompt := st.chat_input("Ask something..."):

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Send request to FastAPI
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={
                        "session_id": st.session_state.session_id,
                        "message": prompt
                    },
                    timeout=120
                )

                response.raise_for_status()

                answer = response.json()["message"]

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.RequestException as e:
                st.error(f"Something went wrong: {e}")
