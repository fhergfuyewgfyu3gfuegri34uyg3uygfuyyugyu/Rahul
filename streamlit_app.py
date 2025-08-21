# streamlit_app.py

import streamlit as st

def main():
    st.title("Welcome to Streamlit")

    # Text input
    name = st.text_input("Enter your name:")

    # Button
    if st.button("Greet Me"):
        if name:
            st.success(f"Hello, {name}! Great to see you here. 😊")
        else:
            st.warning("Please enter your name to get a greeting.")

if __name__ == "__main__":
    main()
