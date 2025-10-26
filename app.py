import streamlit as st
from main import get_agentic_response

st.set_page_config(page_title="Agentic Chatbot", layout="centered")
st.title("🤖 Agentic Chatbot (Cohere + Tools + Human Approval)")

if "history" not in st.session_state:
    st.session_state["history"] = []
if "pending_approval" not in st.session_state:
    st.session_state["pending_approval"] = None

def handle_user_message(user_input):
    response, pending_approval = get_agentic_response(user_input, None, st.session_state)
    if pending_approval:
        st.session_state["pending_approval"] = pending_approval
    elif response:
        if user_input and user_input.strip():
            st.session_state["history"].append(("You", user_input))
        st.session_state["history"].append(("Bot", response))

if st.session_state["pending_approval"]:
    tool_name, tool_input, reason = st.session_state["pending_approval"]
    st.warning(f"Tool proposal: **{tool_name}**\n\nInput: `{tool_input}`\n\n_Reason: {reason}_")
    col1, col2, col3 = st.columns(3)
    if col1.button("Approve"):
        response, _ = get_agentic_response(None, ("approve", (tool_name, tool_input, reason)), st.session_state)
        st.session_state["history"].append(("Bot", f"Tool approved. Result:\n{response}"))
        st.session_state["pending_approval"] = None
    if col2.button("Edit & Approve"):
        new_input = st.text_input("Edit tool input:", value=tool_input, key="edit_tool_input")
        if st.button("Submit Edit"):
            response, _ = get_agentic_response(None, ("edit", (tool_name, new_input, reason)), st.session_state)
            st.session_state["history"].append(("Bot", f"Tool approved after edit. Result:\n{response}"))
            st.session_state["pending_approval"] = None
    if col3.button("Reject"):
        st.session_state["history"].append(("Bot", "Tool call rejected by human reviewer."))
        st.session_state["pending_approval"] = None
    st.stop()

with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("You:", key="user_input_chat")
    submitted = st.form_submit_button("Send")
    if submitted and user_input.strip():
        handle_user_message(user_input)

for speaker, text in st.session_state["history"]:
    st.markdown(f"**{speaker}:** {text}")
