import streamlit as st
from agent import create_agent_executor # Import our agent creator

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Customer Support Agent",
    page_icon="🤖",
    layout="centered"
)

# --- Title and Description ---
st.title("AI Customer Support Agent 🤖")
st.write("Ask me about our policies, or check the status of your order.")

# --- Agent Initialization ---
# Initialize the agent executor once and store it in session state
if "agent_executor" not in st.session_state:
    st.session_state.agent_executor = create_agent_executor()

# --- Chat History Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Display Chat History ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- User Input ---
if prompt := st.chat_input("What can I help you with?"):
    # Add and display the user's message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # --- Get and Display Agent's Response ---
    with st.chat_message("assistant"):
        # This is the new part that calls the real agent
        with st.spinner("Thinking..."):
            response = st.session_state.agent_executor.invoke({"input": prompt})
            st.markdown(response['output'])
    
    # Add the agent's real response to the chat history
    st.session_state.messages.append({"role": "assistant", "content": response['output']})