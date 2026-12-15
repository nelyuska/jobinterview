import streamlit as st

st.title("Nested Buttons Example")

if 'button1_clicked' not in st.session_state:
    st.session_state.button1_clicked = False
if 'button2_clicked' not in st.session_state:
    st.session_state.button2_clicked = False

# First button
if st.button("First Button"):
    st.session_state.button1_clicked = True

# Check the state of the first button
if st.session_state.button1_clicked:
    st.write("Revealed")

    # Second button
    if st.button("Second Button"):
        st.session_state.button2_clicked = True

# Check the state of the second button
if st.session_state.button2_clicked:
    st.write("Second Button Clicked!")
