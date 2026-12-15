import streamlit as st

## title
st.title("Hello World!")
st.title("This is :blue[blue]!")
st.title("This is _italic_!")
st.title("Speech ballon :speech_balloon:!")
st.title("Ecuation $E = mc^2$")

# headers
st.header("This is a header!")
st.subheader("This is subheader!")

# text
st.text("This is a simple text using the text() method")
st.markdown("# This is a header\n " + 
            "**This is bold text**\n " + 
            "- This is a list item")
st.write("This is a simple text using the write() method")
st.write({"Name": "Alice", "Age": 30, "Occupation": "Engineer"})

# messages
st.write("\n")
with st.chat_message("user"):
    st.write("Hi there!")
with st.chat_message("AI"):
    st.write("Hi, how can I help you?")
prompt = st.chat_input("Type your message", max_chars = 50)
if prompt:
    st.write(f"The user typed: {prompt}")
