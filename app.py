import streamlit as st
import random
import time
import script2 as t

st.title(":violet[TalkToKids] ChatBot 👾")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
 # Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Welcome to TalkToKids! Ask me anything:) "):

    with st.spinner('Compiling Answer...'):
        #Getting answer
        answer = t.get_answer(prompt)

        time.sleep(5)

    # Add user message to chat history
    max=0
    st.session_state.messages.append({"role": "user", "content": prompt})
    t.chat_history.append({"user_name": "User", "text": prompt})
    t.chat_history.append({"user_name": "Chatbot", "text": answer})
    max=max+1
    if(max>10):
      t.chat_history.pop(0)
      t.chat_history.pop(0)
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)


    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        assistant_response = answer
        
        
        # Simulate stream of response with milliseconds delay
        for chunk in assistant_response.split():
            full_response += chunk + " "
            # time.sleep(0.05)
            # Add a blinking cursor to simulate typing
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})