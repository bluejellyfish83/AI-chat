#knows how to draw the web page. 
#Each file = one job. When something breaks, you know which file to open.
import streamlit as st
from backend import chat_stream

st.title("My First AI App!😃")

if "messages" not in st.session_state:
    st.session_state.messages = []

for messages in st.session_state.messages: # display chat history for each app rerun
    with st.chat_message(messages["role"]):
        st.write(messages["content"])


prompt = st.chat_input("Say something")
if prompt:
    with st.chat_message("user"):
         st.write(prompt)
     
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        response = st.write_stream(chat_stream(st.session_state.messages)) #write with stream and save the full response in a variable

    st.session_state.messages.append({"role": "assistant", "content": response})




#List of Streamlit Functions: https://docs.streamlit.io/library/api-reference